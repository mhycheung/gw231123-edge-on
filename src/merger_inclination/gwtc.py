"""iota_Q at merger for selected posterior samples of many events (t04), in chunks.

pixi run python -m merger_inclination.gwtc --selection FILE --chunk k --size n --out DIR
The selection file (npz) holds flat per-sample arrays: event, pe (path relative to the repo
root), label, index (row in the label's posterior_samples). Chunk k is rows [k n, (k+1) n).
Writes DIR/chunk_<k:05d>.npz; skips the chunk if that file exists.
"""

import argparse
import os
import time
import traceback
import warnings

import numpy as np

from .batch import sample_inclination
from .coverage import extrapolated
from .params import FIELDS, read_posterior

SCALARS = ("iota_Q0", "t_ref", "iota_Q_tref", "seconds")


def run_chunk(selection, k, size, out_dir, model="NRSur7dq4v2", root="."):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"chunk_{k:05d}.npz")
    if os.path.exists(path):
        print("exists, skipping:", path)
        return path
    sel = np.load(selection)
    rows = np.arange(k * size, min((k + 1) * size, len(sel["index"])))
    n = len(rows)
    R = {s: np.full(n, np.nan) for s in SCALARS + ("iota_input", "M", "q", "f_ref")}
    R["failed"] = np.zeros(n, bool)
    R["extrapolated"] = np.zeros(n, bool)
    errors = [""] * n
    cache = {}
    for j, r in enumerate(rows):
        key = (str(sel["pe"][r]), str(sel["label"][r]))
        if key not in cache:
            cache.clear()  # rows are sorted by event: one posterior in memory at a time
            cache[key] = read_posterior(os.path.join(root, key[0]), key[1])
        S = cache[key]
        i = int(sel["index"][r])
        p = {f: float(S[f][i]) for f in FIELDS}
        p["f_ref"] = S["f_ref"]
        R["iota_input"][j], R["f_ref"][j] = p["iota"], p["f_ref"]
        R["M"][j], R["q"][j] = p["mass_1"] + p["mass_2"], p["mass_1"] / p["mass_2"]
        R["extrapolated"][j] = extrapolated({f: np.array([p[f]]) for f in FIELDS})[0]
        t0 = time.time()
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)
                res = sample_inclination(p, model=model, emission=False)
            for s, v in res.items():
                R[s][j] = v
        except Exception:  # record and continue; failures are counted in S3
            R["failed"][j] = True
            errors[j] = traceback.format_exc(limit=2)[-500:]
        R["seconds"][j] = time.time() - t0
    np.savez(path + ".tmp.npz", row=rows, event=sel["event"][rows], index=sel["index"][rows],
             errors=np.array(errors), model=model, **R)
    os.replace(path + ".tmp.npz", path)  # atomic: a chunk file exists only when complete
    print(f"wrote {path}: {n} samples, {R['failed'].sum()} failed, "
          f"{np.nanmean(R['seconds']):.2f} s/sample")
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--selection", required=True)
    ap.add_argument("--chunk", type=int, required=True)
    ap.add_argument("--size", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default="NRSur7dq4v2")
    ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    run_chunk(a.selection, a.chunk, a.size, a.out, a.model, a.root)


if __name__ == "__main__":
    main()
