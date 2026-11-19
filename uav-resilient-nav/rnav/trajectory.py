"""Fixed-wing / VTOL patrol trajectory and IMU error model.

Truth is generated with exactly the same discrete mechanization the filter uses, so with a
perfect IMU the filter would reproduce the truth: every error you see comes from sensor
errors, not from simulator/filter model mismatch.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .geo import G0, GRAVITY_ENU, euler_to_rot, so3_log


@dataclass(frozen=True)
class ImuSpec:
    name: str
    gyro_arw: float          # rad/s/sqrt(Hz)
    accel_vrw: float         # m/s^2/sqrt(Hz)
    gyro_bias_sigma: float   # rad/s, residual turn-on bias
    accel_bias_sigma: float  # m/s^2
    gyro_bias_rw: float      # rad/s/sqrt(s)
    accel_bias_rw: float     # m/s^2/sqrt(s)


# Roughly a good industrial MEMS IMU (ADIS1647x-class) after factory calibration.
INDUSTRIAL_MEMS = ImuSpec(
    name="industrial MEMS",
    gyro_arw=np.radians(0.3) / 60.0,
    accel_vrw=0.05 / 60.0,
    gyro_bias_sigma=np.radians(0.01),
    accel_bias_sigma=2e-3 * G0,
    gyro_bias_rw=2e-6,
    accel_bias_rw=3e-5,
)

# (segment end time [s], airspeed [m/s], turn rate [deg/s], climb rate [m/s])
DEFAULT_SEGMENTS = [
    (40, 20, 0.0, 2.0),
    (70, 20, 3.0, 0.0),
    (150, 22, 0.0, 0.0),
    (180, 22, -4.0, 0.0),
    (260, 22, 0.0, -0.5),
    (290, 20, 6.0, 0.0),
    (380, 20, 0.0, 0.5),
    (410, 20, 3.0, 0.0),
    (500, 22, 0.0, 0.0),
    (530, 22, -3.0, 0.0),
    (10_000, 20, 0.0, 0.0),
]


@dataclass
class Truth:
    t: np.ndarray       # (K,)
    p: np.ndarray       # (K,3) ENU position
    v: np.ndarray       # (K,3)
    R: np.ndarray       # (K,3,3) body->ENU
    f: np.ndarray       # (K,3) true specific force (body)
    w: np.ndarray       # (K,3) true angular rate (body)
    dt: float


def _smooth(x: np.ndarray, n: int) -> np.ndarray:
    if n <= 1:
        return x
    pad = np.concatenate([np.full(n, x[0]), x, np.full(n, x[-1])])
    kernel = np.ones(n) / n
    return np.convolve(pad, kernel, mode="same")[n:-n]


def make_truth(duration: float = 600.0, dt: float = 0.02, segments=None,
               p0=(0.0, 0.0, 150.0), yaw0_deg: float = 60.0) -> Truth:
    segments = segments or DEFAULT_SEGMENTS
    t = np.arange(0.0, duration + dt / 2, dt)
    speed = np.empty_like(t)
    yaw_rate = np.empty_like(t)
    climb = np.empty_like(t)
    start = 0.0
    for end, spd, rate, clb in segments:
        m = (t >= start) & (t < end)
        speed[m], yaw_rate[m], climb[m] = spd, np.radians(rate), clb
        start = end
    n_smooth = int(4.0 / dt)
    speed, yaw_rate, climb = (_smooth(x, n_smooth) for x in (speed, yaw_rate, climb))

    yaw = np.radians(yaw0_deg) + np.concatenate([[0.0], np.cumsum(yaw_rate[:-1]) * dt])
    v = np.stack([speed * np.cos(yaw), speed * np.sin(yaw), climb], axis=-1)
    a = np.zeros_like(v)
    a[:-1] = (v[1:] - v[:-1]) / dt
    a[-1] = a[-2]
    p = np.zeros_like(v)
    p[0] = p0
    p[1:] = p0 + np.cumsum(0.5 * (v[1:] + v[:-1]) * dt, axis=0)

    pitch = np.arctan2(climb, speed)
    roll = -np.arctan(speed * yaw_rate / G0)  # coordinated turn
    r = euler_to_rot(roll, pitch, yaw)
    w = np.zeros_like(v)
    for k in range(len(t) - 1):
        w[k] = so3_log(r[k].T @ r[k + 1]) / dt
    f = np.einsum("kji,kj->ki", r, a - GRAVITY_ENU)
    return Truth(t=t, p=p, v=v, R=r, f=f, w=w, dt=dt)


def corrupt_imu(truth: Truth, spec: ImuSpec, rng: np.random.Generator):
    k = len(truth.t)
    dt = truth.dt
    ba = rng.normal(0, spec.accel_bias_sigma, 3) + np.cumsum(
        rng.normal(0, spec.accel_bias_rw * np.sqrt(dt), (k, 3)), axis=0)
    bg = rng.normal(0, spec.gyro_bias_sigma, 3) + np.cumsum(
        rng.normal(0, spec.gyro_bias_rw * np.sqrt(dt), (k, 3)), axis=0)
    f_m = truth.f + ba + rng.normal(0, spec.accel_vrw / np.sqrt(dt), (k, 3))
    w_m = truth.w + bg + rng.normal(0, spec.gyro_arw / np.sqrt(dt), (k, 3))
    return f_m, w_m, ba, bg
