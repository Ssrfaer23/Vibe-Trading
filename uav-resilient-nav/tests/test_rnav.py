import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rnav.constellations import GNSS_SHELLS, Constellation  # noqa: E402
from rnav.filter import FilterConfig, ResilientNavFilter, run_filter  # noqa: E402
from rnav.geo import ecef_to_enu_rotation, lla_to_ecef  # noqa: E402
from rnav.scenarios import CONFIGS, build_scenarios  # noqa: E402


@pytest.fixture(scope="module")
def scenarios():
    return build_scenarios(seed=7)


def _err_h(res):
    return np.linalg.norm(res["p"][:, :2] - res["p_true"][:, :2], axis=1)


def _window(res, data):
    return (res["t"] >= data.window[0]) & (res["t"] < data.window[1])


def test_constellation_geometry():
    ref = lla_to_ecef(45.0, 10.0, 0.0)
    r_enu = ecef_to_enu_rotation(45.0, 10.0)
    for name, shell in GNSS_SHELLS.items():
        c = Constellation([shell], ref, r_enu)
        radius = np.linalg.norm(c._ecef(123.0), axis=1)
        assert np.allclose(radius, shell.semi_major_m)
        p = c.enu(0.0)
        el = np.degrees(np.arcsin(p[:, 2] / np.linalg.norm(p, axis=1)))
        assert (el > 5).sum() >= 5, name


def test_perfect_imu_reproduces_truth(scenarios):
    data = scenarios["nominal"]
    tr = data.truth
    data_perfect = type(data)(**{**data.__dict__, "f_m": tr.f, "w_m": tr.w,
                                 "init": {**data.init, "p": tr.p[0].copy(), "v": tr.v[0].copy(),
                                          "att_err": np.zeros(3)}})
    flt = ResilientNavFilter(FilterConfig("free", "free-inertial"), data_perfect)
    for k in range(len(tr.t) - 1):
        flt.predict(tr.f[k], tr.w[k], tr.dt)
    assert np.linalg.norm(flt.p - tr.p[-1]) < 0.5


def test_nominal_accuracy(scenarios):
    data = scenarios["nominal"]
    assert np.sqrt(np.mean(_err_h(run_filter(CONFIGS["A"], data)) ** 2)) < 5.0
    res_b = run_filter(CONFIGS["B"], data)
    err = _err_h(res_b)
    assert np.sqrt(np.mean(err ** 2)) < 2.0
    assert not res_b["alarms"], "no false alarms in nominal conditions"
    # covariance should bound the error most of the time (integrity sanity check)
    assert np.mean(err < 3 * res_b["sigma_h"]) > 0.9


def test_spoofing_detected_and_rejected(scenarios):
    data = scenarios["spoof"]
    res_a = run_filter(CONFIGS["A"], data)
    assert _err_h(res_a)[-1] > 300.0, "single-constellation receiver should be pulled off"
    res_b = run_filter(CONFIGS["B"], data)
    kinds = {k for _, k, _ in res_b["alarms"]}
    assert {"OSNMA", "AOA"} <= kinds
    assert min(t for t, _, _ in res_b["alarms"]) <= data.window[0] + 2.0
    assert sum(s["spoof_used"] for s in res_b["stats"]) == 0
    assert _err_h(res_b)[_window(res_b, data)].max() < 5.0


def test_leo_bounds_drift_under_wideband_jamming(scenarios):
    data = scenarios["wideband_jam"]
    res_b = run_filter(CONFIGS["B"], data)
    res_c = run_filter(CONFIGS["C"], data)
    assert any(k == "JAM" for _, k, _ in res_b["alarms"])
    rms_b = np.sqrt(np.mean(_err_h(res_b)[_window(res_b, data)] ** 2))
    rms_c = np.sqrt(np.mean(_err_h(res_c)[_window(res_c, data)] ** 2))
    assert rms_c < 0.25 * rms_b
    assert rms_c < 30.0


def test_jam_and_spoof(scenarios):
    data = scenarios["jam_and_spoof"]
    res_b0 = run_filter(CONFIGS["B0"], data)
    assert _err_h(res_b0)[-1] > 300.0, "without detectors the forced-lock attack succeeds"
    res_c = run_filter(CONFIGS["C"], data)
    assert sum(s["spoof_used"] for s in res_c["stats"]) == 0
    assert _err_h(res_c)[_window(res_c, data)].max() < 50.0
