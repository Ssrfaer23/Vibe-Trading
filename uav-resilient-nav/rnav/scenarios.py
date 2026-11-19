"""Threat scenarios and receiver configurations."""
from __future__ import annotations

import numpy as np

from .filter import FilterConfig
from .measurements import Jammer, Spoofer, generate
from .trajectory import make_truth

CONFIGS = {
    "A": FilterConfig("A", "A：仅 GPS L1 + IMU（典型无人机）", systems=("GPS",), signals=("L1",),
                      osnma=False, aoa=False, cn0_check=False),
    "B0": FilterConfig("B0", "B0：多系统多频，无欺骗检测", osnma=False,
                       aoa=False, cn0_check=False),
    "B": FilterConfig("B", "B：多系统多频 + 完整性检测"),
    "E": FilterConfig("E", "E：B + 视觉里程计", use_vo=True),
    "F": FilterConfig("F", "F：B + Iridium（10 m 档）", use_iridium="nominal"),
    "F30": FilterConfig("F30", "F30：B + Iridium（30 m 悲观档）", use_iridium="pessimistic"),
    "G": FilterConfig("G", "G：B + Iridium + 视觉（小型多旋翼）", use_iridium="nominal", use_vo=True),
    "C": FilterConfig("C", "C：B + Starlink 多普勒", use_leo="diff"),
    "C_raw": FilterConfig("C_raw", "C_raw：B + Starlink 多普勒（原始 TLE 星历）", use_leo="raw"),
    "D": FilterConfig("D", "D：C + 视觉里程计", use_leo="diff", use_vo=True),
    "H": FilterConfig("H", "H：B + Iridium + Starlink + 视觉（全栈）", use_iridium="nominal",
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
        "nominal": dict(title="无干扰", window=(0.0, duration)),
        "l1_jam": dict(
            title="L1 频段干扰器（10 W，20 MHz），150–400 秒",
            jammers=[Jammer(centre, 10.0, L1_BAND, 150.0, 400.0)], window=(150.0, 400.0)),
        "wideband_jam": dict(
            title="全 GNSS 频段干扰器（100 W），150–400 秒",
            jammers=[Jammer(centre, 20.0, ALL_GNSS, 150.0, 400.0)], window=(150.0, 400.0)),
        "spoof": dict(
            title="GPS L1 + Galileo E1 拉偏式欺骗，200 秒起",
            spoofers=[Spoofer(spoofer_pos, [("GPS", "L1"), ("GAL", "E1")], 200.0, pull)],
            window=(200.0, duration)),
        "jam_and_spoof": dict(
            title="180 秒起压制 L5/L2/G1（100 W）+ 200 秒起欺骗 1575.42 MHz 全部信号",
            jammers=[Jammer(centre, 20.0, ALL_BUT_1575, 180.0, 1e9)],
            spoofers=[Spoofer(spoofer_pos, [("GPS", "L1"), ("GAL", "E1"), ("BDS", "B1C")], 200.0, pull)],
            window=(180.0, duration)),
        "wideband_jam_iridium": dict(
            title="全 GNSS + Iridium 频段干扰器（100 W），150–400 秒",
            jammers=[Jammer(centre, 20.0, ALL_GNSS_AND_IRIDIUM, 150.0, 400.0)], window=(150.0, 400.0)),
    }
    out = {}
    for i, (name, kw) in enumerate(specs.items()):
        if only and name not in only:
            continue
        out[name] = generate(name, kw.pop("title"), duration=duration, seed=seed + i, truth=truth, **kw)
    return out
