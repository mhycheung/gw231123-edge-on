"""t10 S2: maximum-likelihood fit of GW231123 with one tweaked NRSur7dq4 realization from one start.

Usage (repo root): pixi run python tasks/t10-sur-internal-tweaks/S2/run_ml.py JOBFILE LINE [LINE ...]
JOBFILE: jobs.txt, one job per line: "<tag> <sigma> <seed> <start> <data>", data 'real' or 'inj_faceon'.
Writes data/t10-sur-internal-tweaks/S2/out/<tag>.json (skips if it exists).
Starts: 'ml' (release max-L sample), 'r2' (2nd highest likelihood), 'r50' (50th), 'faceon' (highest-likelihood
release sample with |iota_Q(0)-90 deg|>40 deg in t02), 'inj' (the injected parameters; injection only).
"""
import json
import os
import sys
import time
import warnings

import h5py
import numpy as np

sys.path.insert(0, "tasks/t10-sur-internal-tweaks/S1")
from tweaked_sur import Tweak, TweakedNRSur  # noqa: E402
from like import (Like, read_sample, vec_from_p, p_from_vec, maximise, iota_Q_peak, evaluate,  # noqa: E402
                  DT_M, PE, LABEL, DETS, D_REF)

warnings.filterwarnings("ignore", message="Spin magnitude")
OUT = os.environ.get("T10_OUT", "data/t10-sur-internal-tweaks/S2/out")  # out_v2: reruns with pre-alignment
INJ = "tasks/t10-sur-internal-tweaks/S2/injection_faceon.json"


STARTS = "tasks/t10-sur-internal-tweaks/S2/starts.json"


def start_index(name):
    """Release-sample index of a start, cached in STARTS (so batch nodes need not read the t02 file)."""
    if os.path.exists(STARTS):
        return json.load(open(STARTS))[name]
    return _start_index(name)


def _start_index(name):
    with h5py.File(PE, "r") as f:
        logL = f[LABEL]["posterior_samples"]["log_likelihood"][()]
    order = np.argsort(logL)[::-1]
    if name == "ml":
        return int(order[0])
    if name == "r2":
        return int(order[1])
    if name == "r50":
        return int(order[49])
    if name == "faceon":
        d = np.load("data/t02-posterior-inclination/post_2026-09-25.npz", allow_pickle=True)
        dev = np.abs(np.degrees(d["iota_Q0"]) - 90)
        ok = (dev > 40) & ~d["failed"]
        idx = d["index"][ok]
        return int(idx[np.argmax(logL[idx])])
    raise ValueError(name)


def injected_data(L, inj):
    """Replace L's data by the zero-noise injection of untweaked NRSur7dq4 at inj['p']."""
    p = dict(inj["p"])
    H, _ = L.template(p)
    s = D_REF / p["luminosity_distance"]
    for d in DETS:
        L.D[d] = (s * H[d], L.D[d][1])


def run(line):
    tag, sigma, seed, start, data = line.split()
    sigma, seed = float(sigma), int(seed)
    out = f"{OUT}/{tag}.json"
    if os.path.exists(out):
        return
    L = Like()
    if data == "inj_faceon":
        inj = json.load(open(INJ))
        injected_data(L, inj)
        p0 = dict(inj["p"]) if start == "inj" else read_sample(start_index("ml"))
    else:
        p0 = read_sample(start_index(start))
    t0 = time.time()
    with TweakedNRSur(Tweak(sigma, seed)):
        v, ll, nfev = maximise(L, vec_from_p(p0))
        pb = p_from_vec(v)
        wf = evaluate(pb, model="NRSur7dq4", dt=DT_M)
        ll_check, dL = L.logL_max_distance(pb, wf)
        iq, tp = iota_Q_peak(wf, pb)
        ll0, _ = L.logL_max_distance(p0)
        wf0 = evaluate(p0, model="NRSur7dq4", dt=DT_M)
        iq_start, _ = iota_Q_peak(wf0, p0)
    pb["luminosity_distance"] = dL
    res = dict(tag=tag, sigma=sigma, seed=seed, start=start, data=data, logL=ll, logL_check=ll_check,
               logL_start=ll0, iota_Q_peak=iq, t_peak=tp, iota_Q_peak_start=iq_start, nfev=nfev,
               seconds=time.time() - t0, p=pb, start_index=p0.get("index"),
               a1=float(np.linalg.norm([pb["spin_1x"], pb["spin_1y"], pb["spin_1z"]])),
               a2=float(np.linalg.norm([pb["spin_2x"], pb["spin_2y"], pb["spin_2z"]])))
    with open(out + ".tmp", "w") as fh:
        json.dump(res, fh, indent=1, default=float)
    os.replace(out + ".tmp", out)
    print(tag, ll, iq, f"{time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "--starts":
        json.dump({k: _start_index(k) for k in ("ml", "r2", "r50", "faceon")}, open(STARTS, "w"), indent=1)
        sys.exit()
    lines = open(sys.argv[1]).read().splitlines()
    for k in sys.argv[2:]:
        run(lines[int(k)])
