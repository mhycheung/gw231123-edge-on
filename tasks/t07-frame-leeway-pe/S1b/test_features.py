"""t07 S1b control (b): the diagnostics of features.py do not depend on the inertial frame.

A constant rotation of SXS:BBH:4048 must leave beta0, |d zhat/dt|, |h^cop_22| and omega22
unchanged (relative 1e-6); a rotation growing in time (0.2 rad over the window, about an axis
perpendicular to zhat) must change beta0 by degrees (must fail the same test).

Run from the repo root: pixi run python tasks/t07-frame-leeway-pe/S1b/test_features.py
"""
import sys

import numpy as np
import quaternionic
import sxs

sys.path.insert(0, "tasks/t07-frame-leeway-pe/S1b")
from features import diagnostics  # noqa: E402
from nr_features import WINDOW, finish  # noqa: E402

KEYS = ["beta0", "zspeed", "A22", "w22"]


def compare(a, b):
    m = (a["t"] >= -600) & (a["t"] <= 0)
    return {k: float(np.max(np.abs(a[k][m] - b[k][m])) / np.max(np.abs(a[k][m]))) for k in KEYS}


def main():
    h = sxs.load("SXS:BBH:4048", tag="3.0.0").h
    base = finish(diagnostics(h, WINDOW))
    R = quaternionic.array.from_rotation_vector([0.3, -0.7, 1.1])
    const = compare(base, finish(diagnostics(h.rotate(R), WINDOW)))
    tp = h.max_norm_time()
    s = np.clip((h.t - tp + 1000) / 1000, 0, 1)[:, None]
    Rt = quaternionic.array.from_rotation_vector(0.2 * s * np.array([[1.0, 0.0, 0.0]]))
    grow = compare(base, finish(diagnostics(h.rotate(Rt), WINDOW)))
    print("constant rotation, max rel diff:", const)
    print("growing rotation, max rel diff:", grow)
    assert all(v < 1e-6 for v in const.values()), "constant rotation changed a diagnostic"
    assert grow["beta0"] > 0.05, "growing rotation did not change beta0"
    print("PASS")


if __name__ == "__main__":
    main()
