"""Independent numerical check using true anomaly and physical scaled spin."""

import json
import numpy as np
from scipy.integrate import solve_ivp


def inspect(eta):
    data = json.load(open("chain.json"))
    levels = np.array(data["levels"]) / 100
    tests = []
    for j, v in enumerate(data["rows"]):
        a, b, c, d, r, s = np.array(v) / 1e6
        for i in [0, 1]:
            for sign in [-1, 1]:
                for z in np.linspace(-1, 1, 65):
                    l1, l2 = (sign, z) if i == 0 else (z, sign)
                    tests.append(
                        [
                            a + c * l1 + d * l2,
                            (b + r * l1 + s * l2) / np.sqrt(2),
                            i,
                            levels[j + i],
                            sign,
                        ]
                    )
    tests.extend([[a, 0, 1, 0.26, sign] for a, sign in [(-0.7, -1), (-0.1, 1)]])
    angles, speeds, mode, targets, signs = np.array(tests).T
    n = len(tests)
    direction = 2 * mode - 1

    def rhs(g, y):
        f = g * direction
        ecc = (1 - eta) / (1 + eta)
        r = (1 + ecc) / (1 + ecc * np.cos(f))
        return np.r_[
            direction * y[n:] * r * r / np.sqrt(1 + ecc),
            direction * 0.3 * np.sin(2 * f - 2 * y[:n]) / (np.sqrt(1 + ecc) * r),
        ]

    gaps = []
    for tol in [1e-9, 1e-12]:
        sol = solve_ivp(
            rhs,
            [0, 2 * np.arctan(4)],
            np.r_[angles, speeds],
            method="DOP853",
            rtol=tol,
            atol=tol / 100,
        )
        assert sol.success
        gaps.append(signs * (sol.y[n:, -1] * np.sqrt(2) - targets))
    print(
        eta,
        n,
        "samples; minimum signed gap",
        min(gaps[-1]),
        "largest tolerance change",
        max(abs(gaps[0] - gaps[1])),
    )
    assert min(gaps[-1]) > 0.007 and max(abs(gaps[0] - gaps[1])) < 1e-6


if __name__ == "__main__":
    for eta in [0, 1 / 3998, 1 / 1999]:
        inspect(eta)
