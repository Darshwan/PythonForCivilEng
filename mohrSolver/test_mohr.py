import numpy as np
from mohr_solver import mohr


def testHandCalculatedCase():
    res = mohr(80.0, -20.0, 30.0, 30.0)
    expected_r = np.sqrt(3400.0)

    assert np.isclose(res["c"], 30.0)
    assert np.isclose(res["R"], expected_r)
    assert np.isclose(res["s1"], 30.0 + expected_r)
    assert np.isclose(res["s2"], 30.0 - expected_r)
    assert np.isclose(res["tauMax"], expected_r)
    expected_theta_p = np.degrees(0.5 * np.arctan2(30.0, 50.0))
    assert np.isclose(res["thetaP"], expected_theta_p)

    assert np.isclose(res["sigmaXp"], 80.9808, atol=1e-4)
    assert np.isclose(res["sigmaYp"], -20.9808, atol=1e-4)
    assert np.isclose(res["tauP"], -28.3013, atol=1e-4)


def testStressInvariants():
    sx, sy, txy = 80.0, -20.0, 30.0
    det_orig = sx * sy - txy**2

    for angle in [-60.0, 0.0, 15.4816, 30.0, 45.0, 90.0]:
        res = mohr(sx, sy, txy, angle)
        # First invariant: trace stays constant
        assert np.isclose(res["sigmaXp"] + res["sigmaYp"], sx + sy)
        # Second invariant: determinant stays constant
        assert np.isclose(res["sigmaXp"] * res["sigmaYp"] - res["tauP"] ** 2, det_orig)


def testZeroShearAtPrincipalAngle():
    res_init = mohr(80.0, -20.0, 30.0, 0.0)
    res_principal = mohr(80.0, -20.0, 30.0, res_init["thetaP"])
    assert np.isclose(res_principal["tauP"], 0.0, atol=1e-12)   