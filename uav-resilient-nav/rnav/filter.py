"""Tightly coupled error-state Kalman filter (ESKF) with integrity and anti-spoofing layers.

Error state (27):
    0:3 dp, 3:6 dv, 6:9 dtheta (body), 9:12 accel bias, 12:15 gyro bias,
    15 clock bias [m], 16 clock drift [m/s], 17:20 inter-system biases GLO/GAL/BDS [m],
    20 LEO receiver frequency offset [m/s], 21 visual-odometry horizontal scale error [-],
    22:24 visual-odometry horizontal velocity bias (first-order Gauss-Markov) [m/s],
    24:27 Iridium PNT fix error (first-order Gauss-Markov, ENU) [m]

Raw observables (pseudorange, range-rate, LEO Doppler, baro, VO velocity) and Iridium PNT
position fixes (loosely coupled: the commercial chip outputs fixes, not raw ranges) are fused
one by one, each behind a chi-square innovation gate. Before fusion, each GNSS signal group
(system x signal) is screened by:
    OSNMA   - Galileo navigation-message authentication flag
    AOA     - dual-antenna phase observable vs. expected satellite direction
    CN0     - spoofer signature: implausibly strong and uniform C/N0 across satellites
    RAIM    - repeated innovation-gate failures of most of a group -> group exclusion
"""
from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass

import numpy as np

from .geo import GRAVITY_ENU, skew, so3_exp
from .measurements import (IRIDIUM_MODELS, MP_SIGMA, SIGNAL_BY_KEY, URE_SIGMA, ScenarioData,
                           pr_sigma_total, rr_sigma_total)

N = 27
ISB_IDX = {"GLO": 17, "GAL": 18, "BDS": 19}
ALL_SYSTEMS = ("GPS", "GLO", "GAL", "BDS")


@dataclass
class FilterConfig:
    name: str
    label: str
    systems: tuple = ALL_SYSTEMS
    signals: tuple | None = None   # e.g. ("L1",) to restrict; None = every signal of the systems
    use_leo: str | None = None      # None | "diff" | "raw"
    use_vo: bool = False
    use_iridium: str | None = None  # None | "nominal" | "pessimistic"
    use_baro: bool = True
    osnma: bool = True
    aoa: bool = True
    cn0_check: bool = True
    raim: bool = True
    gate_chi2: float = 15.1        # 1-dof, ~99.99 %
    exclusion_s: float = 60.0
    aoa_threshold: float = 0.15
    jam_detect: bool = True
    # Residual range errors are correlated over minutes; treating them as white noise makes
    # the covariance (and any protection level derived from it) overconfident. Inflate.
    pr_corr_inflation: float = 2.5
    # Starlink Doppler errors are dominated by ephemeris error that is nearly constant over a
    # pass; weighting them as white noise over-trusts them (adding Starlink to Iridium then
    # made results worse). 1.5 m/s was chosen by sweep; per-satellite bias states are the
    # principled fix.
    leo_sigma_diff: float = 1.5
    leo_sigma_raw: float = 12.0


class ResilientNavFilter:
    def __init__(self, cfg: FilterConfig, data: ScenarioData):
        self.cfg = cfg
        spec = data.imu_spec
        ini = data.init
        tr = data.truth
        self.p = ini["p"].copy()
        self.v = ini["v"].copy()
        self.R = tr.R[0] @ so3_exp(ini["att_err"])
        self.ba = np.zeros(3)
        self.bg = np.zeros(3)
        self.cb = ini["cb"]
        self.cd = ini["cd"]
        self.isb = np.zeros(3)
        self.ldf = 0.0
        self.vos = 0.0
        self.vob = np.zeros(2)
        self.irb = np.zeros(3)
        p0 = np.zeros(N)
        p0[0:3] = 3.0 ** 2
        p0[3:6] = 0.3 ** 2
        p0[6:8] = np.radians(2.0) ** 2
        p0[8] = np.radians(5.0) ** 2
        p0[9:12] = (spec.accel_bias_sigma * 1.5) ** 2
        p0[12:15] = (spec.gyro_bias_sigma * 1.5) ** 2
        p0[15] = 100.0 ** 2
        p0[16] = 1.0 ** 2
        p0[17:20] = 30.0 ** 2
        p0[20] = 1.0 ** 2
        p0[21] = 0.03 ** 2
        vo = data.vo_model
        p0[22:24] = vo["bias_sigma"] ** 2
        self.iri = IRIDIUM_MODELS[cfg.use_iridium or "nominal"]
        iri_sig = np.array([self.iri.sigma_h, self.iri.sigma_h, self.iri.sigma_v])
        p0[24:27] = iri_sig ** 2
        self.P = np.diag(p0)

        dt = tr.dt
        q = np.zeros(N)
        q[3:6] = spec.accel_vrw ** 2 * dt
        q[6:9] = spec.gyro_arw ** 2 * dt
        q[9:12] = spec.accel_bias_rw ** 2 * dt
        q[12:15] = spec.gyro_bias_rw ** 2 * dt
        q[15] = 0.05 ** 2 * dt
        q[16] = 0.01 ** 2 * dt
        q[17:20] = 0.001 ** 2 * dt
        q[20] = 0.002 ** 2 * dt
        q[21] = 1e-5 ** 2 * dt
        self.vo_phi = np.exp(-dt / vo["bias_tau"])
        q[22:24] = vo["bias_sigma"] ** 2 * (1.0 - self.vo_phi ** 2)
        self.iri_phi = np.exp(-dt / self.iri.tau)
        q[24:27] = iri_sig ** 2 * (1.0 - self.iri_phi ** 2)
        self.Qd = np.diag(q)
        self.vo_sigma = 1.2 * vo["white"]

        self.excluded_until: dict = {}
        self.strikes = defaultdict(lambda: deque(maxlen=5))
        self.band_count_hist = defaultdict(lambda: deque(maxlen=60))
        self.band_cn0_hist = defaultdict(lambda: deque(maxlen=60))
        self.alarms: list = []
        self._alarm_seen: set = set()
        self._steps = 0
        self.sigma_floor_h = 0.0

    # ------------------------------------------------------------------ propagation
    def predict(self, f_m: np.ndarray, w_m: np.ndarray, dt: float):
        f = f_m - self.ba
        w = w_m - self.bg
        r = self.R
        a = r @ f + GRAVITY_ENU
        self.p = self.p + self.v * dt + 0.5 * a * dt * dt
        self.v = self.v + a * dt
        self.R = r @ so3_exp(w * dt)
        self.cb += self.cd * dt
        self.vob *= self.vo_phi
        self.irb *= self.iri_phi

        phi = np.eye(N)
        phi[0:3, 3:6] = np.eye(3) * dt
        phi[3:6, 6:9] = -r @ skew(f) * dt
        phi[3:6, 9:12] = -r * dt
        phi[6:9, 6:9] = so3_exp(-w * dt)
        phi[6:9, 12:15] = -np.eye(3) * dt
        phi[15, 16] = dt
        phi[22, 22] = phi[23, 23] = self.vo_phi
        phi[24, 24] = phi[25, 25] = phi[26, 26] = self.iri_phi
        self.P = phi @ self.P @ phi.T + self.Qd

        self._steps += 1
        if self._steps % 1000 == 0:
            u, _, vt = np.linalg.svd(self.R)
            self.R = u @ vt

    # ------------------------------------------------------------------ update helpers
    def _inject(self, dx: np.ndarray):
        self.p += dx[0:3]
        self.v += dx[3:6]
        self.R = self.R @ so3_exp(dx[6:9])
        self.ba += dx[9:12]
        self.bg += dx[12:15]
        self.cb += dx[15]
        self.cd += dx[16]
        self.isb += dx[17:20]
        self.ldf += dx[20]
        self.vos += dx[21]
        self.vob += dx[22:24]
        self.irb += dx[24:27]

    def _update(self, h: np.ndarray, y: float, r: float, gate: bool = True) -> bool:
        ph = self.P @ h
        s = h @ ph + r
        if gate and y * y / s > self.cfg.gate_chi2:
            return False
        k = ph / s
        self.P = self.P - np.outer(k, ph)
        self._inject(k * y)
        return True

    def _alarm(self, t: float, kind: str, group: str):
        key = (kind, group, int(t // self.cfg.exclusion_s))
        if key not in self._alarm_seen:
            self._alarm_seen.add(key)
            self.alarms.append((t, kind, group))

    def _jam_check(self, t: float, g: dict, allowed: np.ndarray):
        """Band-level jamming monitor: sudden loss of tracked signals or a broad C/N0 drop
        relative to the last minute (a real receiver would also watch its AGC)."""
        bands = {"L1"} if self.cfg.signals == ("L1",) else {"L1", "L5", "L2"}
        for band in bands:
            m = allowed & (g["band"] == band)
            n = int(m.sum())
            cn0 = float(g["cn0"][m].mean()) if n else 0.0
            hist_n, hist_c = self.band_count_hist[band], self.band_cn0_hist[band]
            if len(hist_n) >= 10:
                base_n, base_c = max(hist_n), float(np.median(hist_c))
                if base_n >= 4 and (n < 0.5 * base_n or (n and cn0 < base_c - 6.0)):
                    self._alarm(t, "JAM", band)
                    continue  # don't let jammed epochs become the new baseline
            hist_n.append(n)
            if n:
                hist_c.append(cn0)

    def _pr_update(self, sp, z, sys_name, sigma) -> bool:
        los = sp - self.p
        rng_ = np.linalg.norm(los)
        u = los / rng_
        zhat = rng_ + self.cb + (self.isb[ISB_IDX[sys_name] - 17] if sys_name in ISB_IDX else 0.0)
        h = np.zeros(N)
        h[0:3] = -u
        h[15] = 1.0
        if sys_name in ISB_IDX:
            h[ISB_IDX[sys_name]] = 1.0
        return self._update(h, z - zhat, sigma * sigma)

    def _rr_update(self, sp, sv, z, sigma, clock_idx: int) -> bool:
        los = sp - self.p
        rng_ = np.linalg.norm(los)
        u = los / rng_
        dv = sv - self.v
        clock = self.cd if clock_idx == 16 else self.ldf
        zhat = dv @ u + clock
        h = np.zeros(N)
        h[3:6] = -u
        h[0:3] = -(dv - u * (u @ dv)) / rng_
        h[clock_idx] = 1.0
        return self._update(h, z - zhat, sigma * sigma)

    # ------------------------------------------------------------------ epoch processing
    def process_epoch(self, ep) -> dict:
        cfg = self.cfg
        t = ep.t
        stats = {"gnss_used": 0, "gnss_rejected": 0, "spoof_used": 0, "leo_used": 0}
        self.sigma_floor_h = 0.0

        if cfg.use_baro:
            h = np.zeros(N)
            h[2] = 1.0
            self._update(h, ep.baro - self.p[2], 1.0)
        if cfg.use_vo:
            for i in range(3):
                h = np.zeros(N)
                scale = 1.0 + self.vos if i < 2 else 1.0
                bias = self.vob[i] if i < 2 else 0.0
                h[3 + i] = scale
                if i < 2:
                    h[21] = self.v[i]
                    h[22 + i] = 1.0
                sigma = self.vo_sigma if i < 2 else np.hypot(self.vo_sigma, 0.1)
                self._update(h, ep.vo[i] - scale * self.v[i] - bias, sigma ** 2)
        if cfg.use_iridium and ep.iridium.get("ok"):
            z = ep.iridium[cfg.use_iridium]
            sigma = 1.2 * self.iri.white * ep.iridium["noise_scale"]
            used = 0
            for i in range(3):
                h = np.zeros(N)
                h[i] = 1.0
                h[24 + i] = 1.0
                used += self._update(h, z[i] - self.p[i] - self.irb[i], sigma ** 2)
            stats["iridium_used"] = used
        if cfg.use_leo:
            leo = ep.leo if cfg.use_leo == "diff" else ep.leo_raw
            sig = cfg.leo_sigma_diff if cfg.use_leo == "diff" else cfg.leo_sigma_raw
            for i in range(len(leo["rr"])):
                if self._rr_update(leo["spos"][i], leo["svel"][i], leo["rr"][i], sig, 20):
                    stats["leo_used"] += 1

        g = ep.gnss
        allowed = np.isin(g["sys"], cfg.systems)
        if cfg.signals is not None:
            allowed &= np.isin(g["sig"], cfg.signals)
        if cfg.jam_detect:
            self._jam_check(t, g, allowed)
        if not allowed.any():
            return stats
        groups = {}
        baseline = self.R[:, 0]
        for key in sorted({(s, n) for s, n in zip(g["sys"][allowed], g["sig"][allowed])}):
            gname = f"{key[0]}-{key[1]}"
            if self.excluded_until.get(gname, -1.0) > t:
                continue
            idx = np.where(allowed & (g["sys"] == key[0]) & (g["sig"] == key[1]))[0]
            if cfg.osnma and key[0] == "GAL":
                bad = ~g["auth"][idx]
                if bad.any():
                    self._alarm(t, "OSNMA", gname)
                    idx = idx[~bad]
            if cfg.aoa and len(idx):
                los = g["spos"][idx] - self.p
                u = los / np.linalg.norm(los, axis=1)[:, None]
                flagged = np.abs(g["aoa"][idx] - u @ baseline) > cfg.aoa_threshold
                if flagged.sum() >= 3 and flagged.mean() >= 0.5:
                    self._alarm(t, "AOA", gname)
                    self.excluded_until[gname] = t + cfg.exclusion_s
                    continue
                idx = idx[~flagged]
            if cfg.cn0_check and len(idx) >= 4:
                c = g["cn0"][idx]
                if c.std() < 1.0 and c.mean() > 43.0:
                    self._alarm(t, "CN0", gname)
                    self.excluded_until[gname] = t + cfg.exclusion_s
                    continue
            if len(idx):
                groups[gname] = (key, idx)

        def trust(item):
            (sys_name, sig_name), idx = item[1]
            if cfg.osnma and sys_name == "GAL":
                return 0
            return 1 if SIGNAL_BY_KEY[(sys_name, sig_name)].band != "L1" else 2

        used_sats: dict = {}
        for gname, ((sys_name, sig_name), idx) in sorted(groups.items(), key=trust):
            sdef = SIGNAL_BY_KEY[(sys_name, sig_name)]
            rejected = 0
            for i in idx:
                cn0 = g["cn0"][i]
                ok_pr = self._pr_update(g["spos"][i], g["pr"][i], sys_name,
                                        pr_sigma_total(sdef, cn0) * cfg.pr_corr_inflation)
                if ok_pr:
                    used_sats[(sys_name, tuple(np.round(g["spos"][i], -2)))] = (
                        sys_name, g["spos"][i], np.hypot(URE_SIGMA[sys_name], MP_SIGMA[sdef.band]))
                ok_rr = self._rr_update(g["spos"][i], g["svel"][i], g["rr"][i],
                                        rr_sigma_total(sdef, cn0), 16)
                if ok_pr or ok_rr:
                    stats["gnss_used"] += 1
                    stats["spoof_used"] += int(g["spoofed"][i])
                else:
                    rejected += 1
            stats["gnss_rejected"] += rejected
            if cfg.raim and len(idx) >= 3:
                self.strikes[gname].append(rejected / len(idx) >= 0.5)
                if sum(self.strikes[gname]) >= 3:
                    self._alarm(t, "RAIM", gname)
                    self.excluded_until[gname] = t + cfg.exclusion_s
                    self.strikes[gname].clear()
        self.sigma_floor_h = self._correlated_error_floor(list(used_sats.values()))
        self.P = 0.5 * (self.P + self.P.T)
        return stats

    def _correlated_error_floor(self, sats) -> float:
        """Horizontal 1-sigma of a snapshot solution driven only by the slowly varying range
        errors (one row per satellite: signals of one satellite share its orbit/clock/atmosphere
        error). The filter averages over time as if errors were white, so its own covariance
        cannot see this term; it is added to the reported uncertainty, like the nominal-bias
        terms in ARAIM protection levels."""
        systems = sorted({s for s, _, _ in sats})
        if len(sats) < 4 + len(systems):
            return 0.0
        col = {s: 3 + k for k, s in enumerate(systems)}
        g_rows = np.zeros((len(sats), 3 + len(systems)))
        w = np.zeros(len(sats))
        for r, (sys_name, sp, sig) in enumerate(sats):
            los = sp - self.p
            g_rows[r, 0:3] = -los / np.linalg.norm(los)
            g_rows[r, col[sys_name]] = 1.0
            w[r] = 1.0 / sig ** 2
        try:
            cov = np.linalg.inv(g_rows.T @ (w[:, None] * g_rows))
        except np.linalg.LinAlgError:
            return 0.0
        return float(np.sqrt(cov[0, 0] + cov[1, 1]))


def run_filter(cfg: FilterConfig, data: ScenarioData) -> dict:
    flt = ResilientNavFilter(cfg, data)
    tr = data.truth
    ep_by_k = {ep.k_imu: ep for ep in data.epochs}
    log_t, log_p, log_true, log_sig, log_stats = [], [], [], [], []
    for k in range(len(tr.t) - 1):
        ep = ep_by_k.get(k)
        if ep is not None:
            st = flt.process_epoch(ep)
            log_t.append(tr.t[k])
            log_p.append(flt.p.copy())
            log_true.append(tr.p[k].copy())
            log_sig.append(np.sqrt(flt.P[0, 0] + flt.P[1, 1] + flt.sigma_floor_h ** 2))
            log_stats.append(st)
        flt.predict(data.f_m[k], data.w_m[k], tr.dt)
    return {"cfg": cfg, "t": np.array(log_t), "p": np.array(log_p), "p_true": np.array(log_true),
            "sigma_h": np.array(log_sig), "stats": log_stats, "alarms": flt.alarms}
