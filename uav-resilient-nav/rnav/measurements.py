"""Signal environment: GNSS signals, Starlink-like LEO Doppler, baro, visual odometry,
plus jammers and a pull-off spoofer.

Simplifications (deliberate, documented in README): no ionosphere/troposphere/multipath,
GNSS broadcast ephemeris assumed exact, a 1-D dual-antenna phase observable instead of full
carrier-phase AoA processing, OSNMA modeled as a per-signal pass/fail flag.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .constellations import GNSS_SHELLS, STARLINK_SHELLS, Constellation
from .geo import N0_DBW_HZ, ecef_to_enu_rotation, fspl_db, lla_to_ecef
from .trajectory import INDUSTRIAL_MEMS, ImuSpec, Truth, corrupt_imu, make_truth


@dataclass(frozen=True)
class SignalDef:
    system: str
    name: str
    freq_hz: float
    chip_rate: float
    band: str            # "L1" (1559-1610 MHz), "L5" (1164-1215), "L2" (1227-1256)
    cn0_offset: float
    pr_sigma45: float    # pseudorange sigma at 45 dB-Hz [m]
    rr_sigma45: float    # range-rate sigma at 45 dB-Hz [m/s]
    availability: float  # fraction of the constellation broadcasting it


SIGNALS = [
    SignalDef("GPS", "L1", 1575.42e6, 1.023e6, "L1", 0.0, 1.0, 0.05, 1.0),
    SignalDef("GPS", "L5", 1176.45e6, 10.23e6, "L5", 1.5, 0.35, 0.04, 0.6),
    SignalDef("GLO", "G1", 1602.0e6, 0.511e6, "L1", -1.0, 1.5, 0.06, 1.0),
    SignalDef("GLO", "G2", 1246.0e6, 0.511e6, "L2", -2.0, 1.5, 0.06, 1.0),
    SignalDef("GAL", "E1", 1575.42e6, 1.023e6, "L1", 0.0, 0.8, 0.05, 1.0),
    SignalDef("GAL", "E5a", 1176.45e6, 10.23e6, "L5", 1.5, 0.35, 0.04, 1.0),
    SignalDef("BDS", "B1C", 1575.42e6, 1.023e6, "L1", 0.0, 0.9, 0.05, 1.0),
    SignalDef("BDS", "B2a", 1176.45e6, 10.23e6, "L5", 1.5, 0.35, 0.04, 1.0),
]
SIGNAL_BY_KEY = {(s.system, s.name): s for s in SIGNALS}
TRACK_THRESHOLD_DBHZ = 26.0
ISB_TRUE = {"GPS": 0.0, "GLO": 12.0, "GAL": -6.0, "BDS": 18.0}

# Time-correlated residual range error per satellite after standard corrections
# (orbit/clock + ionosphere/troposphere residuals), first-order Gauss-Markov.
URE_SIGMA = {"GPS": 1.5, "GLO": 2.5, "GAL": 1.2, "BDS": 1.5}   # [m]
URE_TAU = 600.0                                                 # [s]
MP_SIGMA = {"L1": 0.5, "L2": 0.5, "L5": 0.3}                    # multipath per signal [m]
MP_TAU = 30.0
RR_BIAS_SIGMA = 0.02                                            # [m/s]


def cn0_to_sigma(sigma45: float, cn0):
    return sigma45 * np.sqrt(10.0 ** ((45.0 - np.minimum(cn0, 50.0)) / 10.0))


def pr_sigma_total(sdef: "SignalDef", cn0) -> float:
    return float(np.sqrt(cn0_to_sigma(sdef.pr_sigma45, cn0) ** 2 + URE_SIGMA[sdef.system] ** 2
                         + MP_SIGMA[sdef.band] ** 2))


def rr_sigma_total(sdef: "SignalDef", cn0) -> float:
    return float(np.sqrt(cn0_to_sigma(sdef.rr_sigma45, cn0) ** 2 + RR_BIAS_SIGMA ** 2))


class _GaussMarkov:
    def __init__(self, rng, shape, sigma, tau, dt=1.0):
        self.rng, self.sigma = rng, np.asarray(sigma, float)
        self.phi = np.exp(-dt / tau)
        self.x = rng.normal(0, 1, shape) * self.sigma

    def step(self):
        self.x = self.phi * self.x + self.rng.normal(0, 1, self.x.shape) * self.sigma * np.sqrt(1 - self.phi ** 2)


def antenna_gain_db(el_rad):
    """Upward-looking patch on top of the airframe with a ground plane:
    +3 dBi zenith, -4 dBi horizon, -20 dBi nadir."""
    s = np.sin(el_rad)
    return np.where(el_rad >= 0, -4.0 + 7.0 * s, -4.0 + 16.0 * s)


@dataclass
class Jammer:
    pos: np.ndarray
    eirp_dbw: float
    bands_mhz: list
    t_on: float
    t_off: float

    def covers(self, freq_hz: float) -> bool:
        return any(lo * 1e6 <= freq_hz <= hi * 1e6 for lo, hi in self.bands_mhz)

    def active(self, t: float) -> bool:
        return self.t_on <= t < self.t_off

    @property
    def bandwidth_hz(self) -> float:
        return sum(hi - lo for lo, hi in self.bands_mhz) * 1e6


def jam_degradation_db(jammers, t: float, p: np.ndarray, freq_hz: float) -> float:
    """C/N0 loss [dB] at receiver position p for a signal at freq_hz.

    Noise-like (or fast-swept) jammer: its EIRP is spread evenly over all the bands it
    covers, so it raises the noise floor by a density J0 = J / B_jam and
    (C/N0)_eff = C / (N0 + J0). This holds for narrowband signals (Iridium) as well as
    spread-spectrum GNSS whenever the jammer is at least as wide as the signal."""
    j0 = 0.0
    for jm in jammers:
        if jm.active(t) and jm.covers(freq_hz):
            dj = jm.pos - p
            dist = np.linalg.norm(dj)
            el_j = np.arcsin(dj[2] / dist)
            j_dbw = jm.eirp_dbw - fspl_db(dist, freq_hz) + antenna_gain_db(el_j)
            j0 += 10.0 ** (j_dbw / 10.0) / jm.bandwidth_hz
    return float(10.0 * np.log10(1.0 + j0 / 10.0 ** (N0_DBW_HZ / 10.0)))


@dataclass
class Spoofer:
    """Seamless-takeover pull-off spoofer: starts aligned with truth, then drags the
    apparent position away with a small acceleration."""
    pos: np.ndarray
    signals: list
    t_start: float
    direction: np.ndarray
    accel: float = 0.05
    vmax: float = 3.0
    cn0: float = 46.5

    def active(self, t: float) -> bool:
        return t >= self.t_start

    def offset(self, t: float):
        tau = max(0.0, t - self.t_start)
        t_ramp = self.vmax / self.accel
        if tau < t_ramp:
            s, sd = 0.5 * self.accel * tau ** 2, self.accel * tau
        else:
            s, sd = 0.5 * self.accel * t_ramp ** 2 + self.vmax * (tau - t_ramp), self.vmax
        return s * self.direction, sd * self.direction


@dataclass
class LeoModel:
    ephemeris_sigma_m: float   # along-track ephemeris error left after corrections
    sat_bias_sigma: float      # per-satellite frequency offset left after corrections [m/s]
    noise_sigma: float = 0.05  # Doppler tracking noise [m/s]
    el_mask_deg: float = 30.0
    max_tracked: int = 8


LEO_DIFFERENTIAL = LeoModel(ephemeris_sigma_m=20.0, sat_bias_sigma=0.02)
LEO_RAW_TLE = LeoModel(ephemeris_sigma_m=1000.0, sat_bias_sigma=0.3)


@dataclass(frozen=True)
class IridiumModel:
    """Iridium PNT receiver (e.g. the Iridium PNT ASIC) used as a black box that outputs
    position fixes; loosely coupled. Fix error = slowly varying Gauss-Markov bias + white.
    Vendor material quotes ~10 m (1 sigma, static) and 'within 30 m' stand-alone; dynamic
    performance on a UAV is not published, so both are simulated."""
    name: str
    sigma_h: float          # per horizontal axis, GM bias [m]
    sigma_v: float          # vertical GM bias [m]
    tau: float = 300.0      # [s]
    white: float = 3.0      # per axis [m] at nominal signal level


IRIDIUM_MODELS = {
    "nominal": IridiumModel("nominal", sigma_h=7.0, sigma_v=10.0),          # ~10 m horiz. 1-sigma
    "pessimistic": IridiumModel("pessimistic", sigma_h=21.0, sigma_v=30.0),  # ~30 m
}
IRIDIUM_FREQ_HZ = 1621.25e6   # Iridium L-band downlink 1616-1626.5 MHz
# Nominal C/N0 margin above the receiver's tracking threshold. Assumption: the signal is
# marketed as ~30 dB stronger than GPS and designed to work indoors; GPS has ~20 dB margin.
IRIDIUM_MARGIN_DB = 32.0


@dataclass
class Epoch:
    t: float
    k_imu: int
    gnss: dict
    leo: dict = field(default_factory=dict)
    leo_raw: dict = field(default_factory=dict)
    baro: float = 0.0
    vo: np.ndarray = None
    iridium: dict = field(default_factory=dict)


@dataclass
class ScenarioData:
    name: str
    title: str
    truth: Truth
    f_m: np.ndarray
    w_m: np.ndarray
    epochs: list
    epoch_stride: int
    imu_spec: ImuSpec
    jammers: list
    spoofers: list
    window: tuple
    init: dict
    vo_model: dict  # VO error model the filter assumes: white sigma, GM bias sigma and tau


def _empty_gnss():
    return {"sys": np.array([], dtype="<U3"), "sig": np.array([], dtype="<U3"),
            "band": np.array([], dtype="<U2"), "pr": np.zeros(0), "rr": np.zeros(0),
            "cn0": np.zeros(0), "spos": np.zeros((0, 3)), "svel": np.zeros((0, 3)),
            "auth": np.zeros(0, bool), "aoa": np.zeros(0), "spoofed": np.zeros(0, bool)}


def _leo_epoch(model: LeoModel, rng, p, v, ldf, spos_all, svel_all, eph_err, sat_bias):
    los = spos_all - p
    rng_ = np.linalg.norm(los, axis=1)
    u = los / rng_[:, None]
    el = np.degrees(np.arcsin(u[:, 2]))
    vis = np.where(el > model.el_mask_deg)[0]
    vis = vis[np.argsort(-el[vis])][: model.max_tracked]
    if len(vis) == 0:
        return {"rr": np.zeros(0), "spos": np.zeros((0, 3)), "svel": np.zeros((0, 3))}
    sp, sv, uu = spos_all[vis], svel_all[vis], u[vis]
    rr = np.einsum("ij,ij->i", sv - v, uu) + ldf + sat_bias[vis] + rng.normal(0, model.noise_sigma, len(vis))
    vhat = sv / np.linalg.norm(sv, axis=1)[:, None]
    sp_pred = sp + eph_err[vis][:, None] * vhat
    return {"rr": rr, "spos": sp_pred, "svel": sv.copy()}


def generate(name: str, title: str, jammers=(), spoofers=(), window=(0.0, 0.0),
             duration: float = 600.0, seed: int = 7, imu_spec: ImuSpec = INDUSTRIAL_MEMS,
             ref_lla=(45.0, 10.0, 0.0), vo_sigma: float = 0.2, vo_scale_err: float = 0.01,
             vo_bias_sigma: float = 0.3, vo_bias_tau: float = 60.0, vo_scale_rw: float = 1e-4,
             truth: Truth | None = None) -> ScenarioData:
    rng = np.random.default_rng(seed)
    truth = truth or make_truth(duration)
    f_m, w_m, _, _ = corrupt_imu(truth, imu_spec, rng)
    stride = int(round(1.0 / truth.dt))

    ref_ecef = lla_to_ecef(*ref_lla)
    r_enu = ecef_to_enu_rotation(ref_lla[0], ref_lla[1])
    gnss_const = {s: Constellation([sh], ref_ecef, r_enu) for s, sh in GNSS_SHELLS.items()}
    leo_const = Constellation(STARLINK_SHELLS, ref_ecef, r_enu)

    eph_diff = rng.normal(0, LEO_DIFFERENTIAL.ephemeris_sigma_m, leo_const.size)
    bias_diff = rng.normal(0, LEO_DIFFERENTIAL.sat_bias_sigma, leo_const.size)
    eph_raw = rng.normal(0, LEO_RAW_TLE.ephemeris_sigma_m, leo_const.size)
    bias_raw = rng.normal(0, LEO_RAW_TLE.sat_bias_sigma, leo_const.size)

    ure = {s: _GaussMarkov(rng, c.size, URE_SIGMA[s], URE_TAU) for s, c in gnss_const.items()}
    mp = {(sg.system, sg.name): _GaussMarkov(rng, gnss_const[sg.system].size, MP_SIGMA[sg.band], MP_TAU)
          for sg in SIGNALS}
    rrb = {(sg.system, sg.name): _GaussMarkov(rng, gnss_const[sg.system].size, RR_BIAS_SIGMA, MP_TAU)
           for sg in SIGNALS}

    # Visual odometry: white noise + time-correlated velocity error + slowly drifting scale,
    # which together give the ~1 %-of-distance drift typical of VO without map matching.
    vo_bias = _GaussMarkov(rng, 3, [vo_bias_sigma, vo_bias_sigma, 0.1], vo_bias_tau)
    vo_scale = vo_scale_err
    iri_bias = {k: _GaussMarkov(rng, 3, [m.sigma_h, m.sigma_h, m.sigma_v], m.tau)
                for k, m in IRIDIUM_MODELS.items()}

    cb, cd, ldf = 1500.0, 0.3, 0.2
    epochs = []
    n_epochs = int((len(truth.t) - 1) // stride) + 1
    for e in range(n_epochs):
        k = e * stride
        t = truth.t[k]
        p, v, r = truth.p[k], truth.v[k], truth.R[k]
        baseline = r[:, 0]  # fore-aft dual-antenna baseline (unit) in ENU
        jam_loss = {f: jam_degradation_db(jammers, t, p, f)
                    for f in {sg.freq_hz for sg in SIGNALS} | {IRIDIUM_FREQ_HZ}}
        rows = {key: [] for key in _empty_gnss()}
        for sys_name, const in gnss_const.items():
            spos, svel = const.enu_pos_vel(t)
            los = spos - p
            rng_ = np.linalg.norm(los, axis=1)
            u = los / rng_[:, None]
            el = np.arcsin(u[:, 2])
            for sig in (s for s in SIGNALS if s.system == sys_name):
                n_avail = int(round(sig.availability * const.size))
                spoofer = next((sp for sp in spoofers
                                if sp.active(t) and (sys_name, sig.name) in sp.signals), None)
                for i in np.where(el > np.radians(5.0))[0]:
                    if i >= n_avail:
                        continue
                    if spoofer is not None:
                        dpos, dvel = spoofer.offset(t)
                        pf, vf = p + dpos, v + dvel
                        lf = spos[i] - pf
                        rf = np.linalg.norm(lf)
                        uf = lf / rf
                        cn0 = spoofer.cn0 + rng.normal(0, 0.3)
                        pr = rf + cb + ISB_TRUE[sys_name]
                        rr = (svel[i] - vf) @ uf + cd
                        to_sp = spoofer.pos - p
                        src = to_sp / np.linalg.norm(to_sp)
                        auth, spoofed = False, True
                    else:
                        cn0 = 33.0 + 14.0 * np.sin(el[i]) + sig.cn0_offset + rng.normal(0, 0.7)
                        cn0 -= jam_loss[sig.freq_hz]
                        if cn0 < TRACK_THRESHOLD_DBHZ:
                            continue
                        pr = rng_[i] + cb + ISB_TRUE[sys_name] + ure[sys_name].x[i] \
                            + mp[(sys_name, sig.name)].x[i]
                        rr = (svel[i] - v) @ u[i] + cd + rrb[(sys_name, sig.name)].x[i]
                        src = u[i]
                        auth, spoofed = (sys_name == "GAL"), False
                    pr += rng.normal(0, cn0_to_sigma(sig.pr_sigma45, cn0))
                    rr += rng.normal(0, cn0_to_sigma(sig.rr_sigma45, cn0))
                    rows["sys"].append(sys_name)
                    rows["sig"].append(sig.name)
                    rows["band"].append(sig.band)
                    rows["pr"].append(pr)
                    rows["rr"].append(rr)
                    rows["cn0"].append(cn0)
                    rows["spos"].append(spos[i])
                    rows["svel"].append(svel[i])
                    rows["auth"].append(auth)
                    rows["aoa"].append(baseline @ src + rng.normal(0, 0.02))
                    rows["spoofed"].append(spoofed)
        if rows["pr"]:
            gnss = {kk: np.array(vv) for kk, vv in rows.items()}
        else:
            gnss = _empty_gnss()

        lpos, lvel = leo_const.enu_pos_vel(t)
        leo = _leo_epoch(LEO_DIFFERENTIAL, rng, p, v, ldf, lpos, lvel, eph_diff, bias_diff)
        leo_raw = _leo_epoch(LEO_RAW_TLE, rng, p, v, ldf, lpos, lvel, eph_raw, bias_raw)
        baro = p[2] + rng.normal(0, 1.0)
        vo = v * np.array([1 + vo_scale, 1 + vo_scale, 1.0]) + vo_bias.x + rng.normal(0, vo_sigma, 3)
        vo_bias.step()
        vo_scale += rng.normal(0, vo_scale_rw)

        loss = jam_loss[IRIDIUM_FREQ_HZ]
        iridium = {"ok": loss < IRIDIUM_MARGIN_DB, "noise_scale": float(10.0 ** (loss / 20.0))}
        white = rng.normal(0, 1.0, 3)
        for key, model in IRIDIUM_MODELS.items():
            iridium[key] = p + iri_bias[key].x + white * model.white * iridium["noise_scale"]
            iri_bias[key].step()
        epochs.append(Epoch(t=t, k_imu=k, gnss=gnss, leo=leo, leo_raw=leo_raw, baro=baro, vo=vo,
                            iridium=iridium))

        for proc in (*ure.values(), *mp.values(), *rrb.values()):
            proc.step()
        # clock truth for the next epoch (1 s step)
        cb += cd * 1.0 + rng.normal(0, 0.05)
        cd += rng.normal(0, 0.01)
        ldf += rng.normal(0, 0.002)

    init = {
        "p": truth.p[0] + rng.normal(0, 2.0, 3),
        "v": truth.v[0] + rng.normal(0, 0.2, 3),
        "att_err": np.radians([1.0, 1.0, 3.0]) * rng.normal(0, 1.0, 3),
        "cb": 1500.0 + rng.normal(0, 50.0),
        "cd": 0.3 + rng.normal(0, 0.5),
    }
    return ScenarioData(name=name, title=title, truth=truth, f_m=f_m, w_m=w_m, epochs=epochs,
                        epoch_stride=stride, imu_spec=imu_spec, jammers=list(jammers),
                        spoofers=list(spoofers), window=window, init=init,
                        vo_model={"white": vo_sigma, "bias_sigma": vo_bias_sigma,
                                  "bias_tau": vo_bias_tau})
