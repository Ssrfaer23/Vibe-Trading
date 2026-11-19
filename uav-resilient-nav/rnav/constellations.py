"""Simplified Walker-delta constellations (circular orbits).

These are geometry stand-ins, not real ephemerides: good enough to reproduce the number of
visible satellites, their elevation spread and their Doppler dynamics, which is what the
fusion and integrity logic depends on. Swap in SGP4 + real TLEs/ephemerides for field work.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .geo import MU_E, OMEGA_E, WGS84_A


@dataclass(frozen=True)
class WalkerShell:
    system: str
    semi_major_m: float
    inc_deg: float
    planes: int
    sats_per_plane: int
    phasing: int = 1
    raan_offset_deg: float = 0.0


GNSS_SHELLS = {
    "GPS": WalkerShell("GPS", 26_559_700.0, 55.0, 6, 5, 1, 0.0),
    "GLO": WalkerShell("GLO", 25_508_200.0, 64.8, 3, 8, 1, 15.0),
    "GAL": WalkerShell("GAL", 29_599_800.0, 56.0, 3, 8, 1, 40.0),
    "BDS": WalkerShell("BDS", 27_906_100.0, 55.0, 3, 8, 1, 75.0),
}

# A Starlink-like LEO population (a subset of the real ~10k satellites).
STARLINK_SHELLS = [
    WalkerShell("LEO", WGS84_A + 550e3, 53.0, 72, 22, 17, 0.0),
    WalkerShell("LEO", WGS84_A + 540e3, 53.2, 72, 22, 17, 2.5),
    WalkerShell("LEO", WGS84_A + 570e3, 70.0, 36, 20, 11, 5.0),
]


class Constellation:
    def __init__(self, shells, ref_ecef: np.ndarray, r_enu: np.ndarray, theta0: float = 0.3):
        a, inc, raan, m0 = [], [], [], []
        for sh in shells:
            for j in range(sh.planes):
                for k in range(sh.sats_per_plane):
                    a.append(sh.semi_major_m)
                    inc.append(np.radians(sh.inc_deg))
                    raan.append(np.radians(sh.raan_offset_deg) + 2 * np.pi * j / sh.planes)
                    m0.append(2 * np.pi * k / sh.sats_per_plane
                              + 2 * np.pi * sh.phasing * j / (sh.planes * sh.sats_per_plane))
        self.a = np.array(a)
        self.inc = np.array(inc)
        self.raan = np.array(raan)
        self.m0 = np.array(m0)
        self.n = np.sqrt(MU_E / self.a ** 3)
        self.ref_ecef = ref_ecef
        self.r_enu = r_enu
        self.theta0 = theta0
        self.size = len(a)

    def _ecef(self, t: float) -> np.ndarray:
        u = self.m0 + self.n * t
        cu, su = np.cos(u), np.sin(u)
        co, so = np.cos(self.raan), np.sin(self.raan)
        ci, si = np.cos(self.inc), np.sin(self.inc)
        x = self.a * (cu * co - su * ci * so)
        y = self.a * (cu * so + su * ci * co)
        z = self.a * (su * si)
        th = self.theta0 + OMEGA_E * t
        ct, st = np.cos(th), np.sin(th)
        return np.stack([ct * x + st * y, -st * x + ct * y, z], axis=-1)

    def enu(self, t: float) -> np.ndarray:
        return (self._ecef(t) - self.ref_ecef) @ self.r_enu.T

    def enu_pos_vel(self, t: float, h: float = 0.05):
        p = self.enu(t)
        v = (self.enu(t + h) - self.enu(t - h)) / (2 * h)
        return p, v
