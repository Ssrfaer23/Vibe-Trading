"""Threat scenarios and receiver configurations."""
from __future__ import annotations

import numpy as np

from .filter import FilterConfig
from .measurements import Jammer, Spoofer, generate
from .trajectory import make_truth

CONFIGS = {
    "A": FilterConfig("A", "A: GPS L1 only + IMU (typical drone)", systems=("GPS",), signals=("L1",),
                      osnma=False, aoa=False, cn0_check=False),
    "B0": FilterConfig("B0", "B0: multi-GNSS multi-band, no spoof detectors", osnma=False,
                       aoa=False, cn0_check=False),
    "B": FilterConfig("B", "B: multi-GNSS multi-band + integrity"),
    "E": FilterConfig("E", "E: B + visual odometry", use_vo=True),
    "F": FilterConfig("F", "F: B + Iridium PNT (10 m)", use_iridium="nominal"),
    "F30": FilterConfig("F30", "F30: B + Iridium PNT (30 m, pessimistic)", use_iridium="pessimistic"),
    "G": FilterConfig("G", "G: B + Iridium + VO (small multirotor)", use_iridium="nominal", use_vo=True),
    "C": FilterConfig("C", "C: B + Starlink Doppler", use_leo="diff"),
    "C_raw": FilterConfig("C_raw", "C_raw: B + Starlink Doppler, raw TLE ephemeris", use_leo="raw"),
    "D": FilterConfig("D", "D: C + visual odometry", use_leo="diff", use_vo=True),
    "H": FilterConfig("H", "H: B + Iridium + Starlink + VO (full stack)", use_iridium="nominal",
                      use_leo="diff", use_vo=True),
}

SCENARIO_CONFIGS = {
    "nominal": ["A", "B", "F", "C", "H"],
    "l1_jam": ["A", "B", "F", "C"],
    "wideband_jam": ["A", "B", "E", "F", "F30", "G", "C", "C_raw", "D", "H"],
    "wideband_jam_iridium": ["B", "E", "F", "G", "C", "H"],
    "spoof": ["A", "B0", "B", "F", "H"],
    "jam_and_spoof": ["A", "B0", "B", "E", "F", "G", "C", "D", "H"],
}

# Jammer bands [MHz]. A jammer's EIRP is spread evenly over all of its bands.
L1_BAND = [(1565.0, 1585.0)]                                  # cheap jammer: GPS L1 / Galileo E1 / BeiDou B1C
ALL_GNSS = [(1164.0, 1260.0), (1559.0, 1610.0)]               # L5 + L2 + L1 incl. GLONASS G1
ALL_GNSS_AND_IRIDIUM = [(1164.0, 1260.0), (1559.0, 1627.0)]   # ... and the Iridium band
ALL_BUT_1575 = [(1164.0, 1260.0), (1595.0, 1610.0)]           # L5/L2 + GLONASS G1, leaves 1575.42


def build_scenarios(duration: float = 600.0, seed: int = 7, only=None) -> dict:
    truth = make_truth(duration)
    centre = np.r_[truth.p[:, :2].mean(axis=0), 2.0]
    spoofer_pos = centre + np.array([-1500.0, 1000.0, 3.0])
    pull = np.array([np.cos(np.radians(30)), np.sin(np.radians(30)), 0.0])

    specs = {
        "nominal": dict(title="Nominal", window=(0.0, duration)),
        "l1_jam": dict(
            title="L1-band jammer (10 W EIRP, 20 MHz), 150-400 s",
            jammers=[Jammer(centre, 10.0, L1_BAND, 150.0, 400.0)], window=(150.0, 400.0)),
        "wideband_jam": dict(
            title="All-GNSS-band jammer (100 W EIRP), 150-400 s",
            jammers=[Jammer(centre, 20.0, ALL_GNSS, 150.0, 400.0)], window=(150.0, 400.0)),
        "spoof": dict(
            title="GPS L1 + Galileo E1 pull-off spoofer from 200 s",
            spoofers=[Spoofer(spoofer_pos, [("GPS", "L1"), ("GAL", "E1")], 200.0, pull)],
            window=(200.0, duration)),
        "jam_and_spoof": dict(
            title="Jam L5/L2/G1 (100 W) from 180 s + spoof all 1575.42 MHz signals from 200 s",
            jammers=[Jammer(centre, 20.0, ALL_BUT_1575, 180.0, 1e9)],
            spoofers=[Spoofer(spoofer_pos, [("GPS", "L1"), ("GAL", "E1"), ("BDS", "B1C")], 200.0, pull)],
            window=(180.0, duration)),
        "wideband_jam_iridium": dict(
            title="All-GNSS + Iridium band jammer (100 W EIRP), 150-400 s",
            jammers=[Jammer(centre, 20.0, ALL_GNSS_AND_IRIDIUM, 150.0, 400.0)], window=(150.0, 400.0)),
    }
    out = {}
    for i, (name, kw) in enumerate(specs.items()):
        if only and name not in only:
            continue
        out[name] = generate(name, kw.pop("title"), duration=duration, seed=seed + i, truth=truth, **kw)
    return out
