"""iota_Q and the node-based angles at t = 0 for many samples (t08, t09), in chunks.

Input: an npz of flat parameter arrays (params.FIELDS, with f_ref as an array) written by a
task script. Run:
pixi run python -m merger_inclination.nodes_batch --inp FILE --start i0 --stop i1 --out DIR \
    [--model NRSur7dq4]
Writes DIR/chunk_<i0:07d>_<i1:07d>.npz atomically; skips the chunk if that file exists.
"""

import argparse
import os
import time
import traceback
import warnings

import numpy as np

from .frames import angle_between, line_of_sight
from .inclination import z_copr
from .nodes import find_nodes, node_angles
from .params import FIELDS
from .waveform import evaluate

T_EVAL = 0.0  # M; the surrogate's peak of the total amplitude
OUT_KEYS = ["iota_Q0", "theta_Q0", "theta_node0", "theta_plane0", "n_nodes", "pair_sep0",
            "plane_rms0", "normal_dot_zcopr0", "iota_Q_tref", "t_ref", "seconds"]


def sample_angles(p, model="NRSur7dq4", t=T_EVAL):
    wf = evaluate(p, model=model)
    N = line_of_sight(p["iota"], p["phase"])
    z = z_copr(wf, t)
    iq = float(angle_between(z, N))
    nodes, _, _ = find_nodes(wf.modes, wf.modes_at(t))
    r = node_angles(nodes, N)
    nrm = r.get("plane_normal")
    return {"iota_Q0": iq, "theta_Q0": abs(iq - np.pi / 2),
            "theta_node0": r["theta_node"], "theta_plane0": r["theta_plane"],
            "n_nodes": r["n_nodes"], "pair_sep0": r["pair_sep"], "plane_rms0": r["plane_rms"],
            "normal_dot_zcopr0": np.nan if nrm is None else float(abs(nrm @ z)),
            "iota_Q_tref": float(angle_between(z_copr(wf, wf.t_ref), N)), "t_ref": wf.t_ref}


def run_chunk(inp, start, stop, out_dir, model="NRSur7dq4"):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"chunk_{start:07d}_{stop:07d}.npz")
    if os.path.exists(path):
        print("exists, skipping:", path)
        return path
    S = np.load(inp)
    stop = min(stop, len(S["iota"]))
    idx = np.arange(start, stop)
    R = {k: np.full(len(idx), np.nan) for k in OUT_KEYS}
    R["failed"] = np.zeros(len(idx), bool)
    errors = [""] * len(idx)
    for j, i in enumerate(idx):
        t0 = time.time()
        p = {k: float(S[k][i]) for k in FIELDS + ["f_ref"]}
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                for k, v in sample_angles(p, model).items():
                    R[k][j] = v
        except Exception:  # recorded and counted downstream
            R["failed"][j] = True
            errors[j] = traceback.format_exc(limit=2)[-400:]
        R["seconds"][j] = time.time() - t0
    np.savez(path + ".tmp.npz", index=idx, errors=np.array(errors), model=model, **R)
    os.replace(path + ".tmp.npz", path)
    print(f"wrote {path}: {len(idx)} samples, {R['failed'].sum()} failed, "
          f"{np.nanmean(R['seconds']):.2f} s/sample")
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--inp", required=True)
    ap.add_argument("--start", type=int, required=True)
    ap.add_argument("--stop", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default="NRSur7dq4")
    a = ap.parse_args(argv)
    run_chunk(a.inp, a.start, a.stop, a.out, a.model)


if __name__ == "__main__":
    main()
