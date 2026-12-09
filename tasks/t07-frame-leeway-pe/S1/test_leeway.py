"""t07 S1 controls (a)-(c) for leeway.py, at the GW231123 NRSur7dq4 max-L sample.

(a) zero leeway reproduces the NRSur inertial modes (relative 1e-8);
(b) a constant frame rotation dq equals viewing the unperturbed source from dq^-1 N:
    |h| agrees to relative 1e-6 and the phase difference is constant (a polarisation-basis
    rotation); the same with dq (wrong direction) must fail;
(c) zero leeway reproduces t06's max-L detector strain.

Run from the repo root: pixi run python tasks/t07-frame-leeway-pe/S1/test_leeway.py
"""
import sys

import numpy as np

sys.path.insert(0, "tasks/t07-frame-leeway-pe/S1")
sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S1")
import flex_plots as t06  # noqa: E402
from leeway import (copr_modes, leeway_H, quat_from_rotvec, quat_inv, rotate_vec,  # noqa: E402
                    with_modes, NODES_M)

from merger_inclination.frames import angles, line_of_sight  # noqa: E402
from merger_inclination.waveform import evaluate  # noqa: E402


def main():
    p = t06.ml_sample()
    wf = evaluate(p)
    Hcop = copr_modes(wf)
    out = {}

    # (a)
    H0, _ = leeway_H(wf, Hcop)
    rel_a = np.abs(H0 - wf.H).max() / np.abs(wf.H).max()
    out["a_rel"] = rel_a
    assert rel_a < 1e-8, rel_a

    # (b)
    N = line_of_sight(p["iota"], p["phase"])
    w0 = np.array([0.3, -0.5, 0.2])
    Hb, _ = leeway_H(wf, Hcop, omega_nodes=np.tile(w0, (len(NODES_M), 1)))
    q0 = quat_from_rotvec(w0[None])
    sel = (wf.t > -1000) & (wf.t < 80)
    h_lw = with_modes(wf, Hb).strain(*angles(N))[sel]
    res = {}
    for name, q in (("inverse", quat_inv(q0)), ("wrong", q0)):
        Nb = rotate_vec(q, N[None])[0]
        h_ref = wf.strain(*angles(Nb))[sel]
        rel = np.abs(np.abs(h_lw) - np.abs(h_ref)).max() / np.abs(h_ref).max()
        dph = np.angle(h_lw / h_ref)
        res[name] = (rel, float(np.std(np.unwrap(dph))))
    out["b_inverse_rel_abs, phase_std"] = res["inverse"]
    out["b_wrong_rel_abs, phase_std"] = res["wrong"]
    assert res["inverse"][0] < 1e-6 and res["inverse"][1] < 1e-6, res
    assert res["wrong"][0] > 1e-2, res  # must fail

    # (c)
    _, s06 = t06.detector_strain(wf, p, N[None])
    _, s07 = t06.detector_strain(with_modes(wf, H0), p, N[None])
    rel_c = max(np.abs(s07[d] - s06[d]).max() / np.abs(s06[d]).max() for d in t06.DETS)
    out["c_rel"] = rel_c
    assert rel_c < 1e-8, rel_c
    for k, v in out.items():
        print(k, v)
    print("all controls pass")


if __name__ == "__main__":
    main()
