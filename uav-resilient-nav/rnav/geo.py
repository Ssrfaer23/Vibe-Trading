"""Frames, constants and SO(3) helpers.

Navigation frame: local East-North-Up (ENU) tangent plane at a reference point.
Body frame: x forward, y left, z up (FLU).
"""
from __future__ import annotations

import numpy as np

C_LIGHT = 299_792_458.0
OMEGA_E = 7.2921151467e-5  # Earth rotation rate [rad/s]
MU_E = 3.986004418e14  # Earth gravitational parameter [m^3/s^2]
WGS84_A = 6_378_137.0
WGS84_E2 = 6.69437999014e-3
G0 = 9.80665
GRAVITY_ENU = np.array([0.0, 0.0, -G0])
N0_DBW_HZ = -201.5  # receiver noise density incl. ~2.5 dB noise figure


def lla_to_ecef(lat_deg: float, lon_deg: float, h: float) -> np.ndarray:
    lat, lon = np.radians(lat_deg), np.radians(lon_deg)
    n = WGS84_A / np.sqrt(1.0 - WGS84_E2 * np.sin(lat) ** 2)
    return np.array([
        (n + h) * np.cos(lat) * np.cos(lon),
        (n + h) * np.cos(lat) * np.sin(lon),
        (n * (1.0 - WGS84_E2) + h) * np.sin(lat),
    ])


def ecef_to_enu_rotation(lat_deg: float, lon_deg: float) -> np.ndarray:
    lat, lon = np.radians(lat_deg), np.radians(lon_deg)
    sl, cl = np.sin(lat), np.cos(lat)
    so, co = np.sin(lon), np.cos(lon)
    return np.array([
        [-so, co, 0.0],
        [-sl * co, -sl * so, cl],
        [cl * co, cl * so, sl],
    ])


def skew(v: np.ndarray) -> np.ndarray:
    return np.array([
        [0.0, -v[2], v[1]],
        [v[2], 0.0, -v[0]],
        [-v[1], v[0], 0.0],
    ])


def so3_exp(phi: np.ndarray) -> np.ndarray:
    angle = float(np.sqrt(phi[0] * phi[0] + phi[1] * phi[1] + phi[2] * phi[2]))
    if angle < 1e-12:
        return np.eye(3) + skew(phi)
    k = skew(phi / angle)
    return np.eye(3) + np.sin(angle) * k + (1.0 - np.cos(angle)) * (k @ k)


def so3_log(r: np.ndarray) -> np.ndarray:
    cos_a = np.clip((np.trace(r) - 1.0) / 2.0, -1.0, 1.0)
    angle = np.arccos(cos_a)
    w = np.array([r[2, 1] - r[1, 2], r[0, 2] - r[2, 0], r[1, 0] - r[0, 1]])
    if angle < 1e-9:
        return 0.5 * w
    return angle / (2.0 * np.sin(angle)) * w


def euler_to_rot(roll, pitch, yaw) -> np.ndarray:
    """Body(FLU)->ENU rotation(s). Positive roll = right wing down, positive pitch = nose up,
    yaw measured counter-clockwise from East. Accepts scalars or equal-length arrays."""
    roll, pitch, yaw = np.broadcast_arrays(np.asarray(roll, float), np.asarray(pitch, float),
                                           np.asarray(yaw, float))
    cr, sr = np.cos(roll), np.sin(roll)
    cp, sp = np.cos(-pitch), np.sin(-pitch)
    cy, sy = np.cos(yaw), np.sin(yaw)
    rz = np.stack([np.stack([cy, -sy, 0 * cy], -1), np.stack([sy, cy, 0 * cy], -1),
                   np.stack([0 * cy, 0 * cy, 1 + 0 * cy], -1)], -2)
    ry = np.stack([np.stack([cp, 0 * cp, sp], -1), np.stack([0 * cp, 1 + 0 * cp, 0 * cp], -1),
                   np.stack([-sp, 0 * cp, cp], -1)], -2)
    rx = np.stack([np.stack([1 + 0 * cr, 0 * cr, 0 * cr], -1), np.stack([0 * cr, cr, -sr], -1),
                   np.stack([0 * cr, sr, cr], -1)], -2)
    return rz @ ry @ rx


def fspl_db(distance_m, freq_hz) -> np.ndarray:
    return 20.0 * np.log10(4.0 * np.pi * np.maximum(distance_m, 1.0) * freq_hz / C_LIGHT)
