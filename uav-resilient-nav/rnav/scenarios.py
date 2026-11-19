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
    "C": FilterConfig("C", "C: B + Starlink Doppler", use_leo="diff"),
    "C_raw": FilterConfig("C_raw", "C_raw: B + Starlink Doppler, raw TLE ephemeris", use_leo="raw"),
    "D": FilterConfig("D", "D: C + visual odometry", use_leo="diff", use_vo=True),
    "E": FilterConfig("E", "E: B + visual odometry, no Starlink (small multirotor)", use_vo=True),
}

SCENARIO_CONFIGS = {
    "nominal": ["A", "B", "C", "D"],
    "l1_jam": ["A", "B", "C", "D"],
    "wideband_jam": ["A", "B", "E", "C", "C_raw", "D"],
    "spoof": ["A", "B0", "B", "C", "D"],
    "jam_and_spoof": ["A", "B0", "B", "E", "C", "D"],
}

L1_BAND = [(1565.0, 1585.0)]                 # cheap "GPS jammer": GPS L1 / Galileo E1 / BeiDou B1C
ALL_GNSS = [(1160.0, 1610.0)]                # wideband: every GNSS band
ALL_BUT_1575 = [(1160.0, 1260.0), (1595.0, 1610.0)]  # jams L5/L2 and GLONASS G1, leaves 1575.42


def build_scenarios(duration: float = 600.0, seed: int = 7, only=None) -> dict:
    truth = make_truth(duration)
    centre = np.r_[truth.p[:, :2].mean(axis=0), 2.0]
    spoofer_pos = centre + np.array([-1500.0, 1000.0, 3.0])
    pull = np.array([np.cos(np.radians(30)), np.sin(np.radians(30)), 0.0])

    specs = {
        "nominal": dict(title="Nominal", window=(0.0, duration)),
        "l1_jam": dict(
            title="L1-band jammer (1 W EIRP), 150-400 s",
            jammers=[Jammer(centre, 0.0, L1_BAND, 150.0, 400.0)], window=(150.0, 400.0)),
        "wideband_jam": dict(
            title="Wideband GNSS jammer (20 W EIRP), 150-400 s",
            jammers=[Jammer(centre, 13.0, ALL_GNSS, 150.0, 400.0)], window=(150.0, 400.0)),
        "spoof": dict(
            title="GPS L1 + Galileo E1 pull-off spoofer from 200 s",
            spoofers=[Spoofer(spoofer_pos, [("GPS", "L1"), ("GAL", "E1")], 200.0, pull)],
            window=(200.0, duration)),
        "jam_and_spoof": dict(
            title="Jam L5/L2/G1 from 180 s + spoof all 1575.42 MHz signals from 200 s",
            jammers=[Jammer(centre, 13.0, ALL_BUT_1575, 180.0, 1e9)],
            spoofers=[Spoofer(spoofer_pos, [("GPS", "L1"), ("GAL", "E1"), ("BDS", "B1C")], 200.0, pull)],
            window=(180.0, duration)),
    }
    out = {}
    for i, (name, kw) in enumerate(specs.items()):
        if only and name not in only:
            continue
        out[name] = generate(name, kw.pop("title"), duration=duration, seed=seed + i, truth=truth, **kw)
    return out
