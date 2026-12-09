"""t10 S3: how far is NRSur7dq4 from NR in GW231123's regime, and which tweak width sigma matches that?

Seven SXS simulations with spins ~0.95 mostly in the orbital plane, q ~ 1-2.5 (t07 S1b's set,
`tasks/t07-frame-leeway-pe/S1b/nr_sims_2026-11-27.json`, with NRSur parameters read from the horizons at
coordinate orbital frequency 0.02). For each: NR; NRSur7dq4 at the same parameters (S1b used NRSur7dq4v2);
and N_DRAW tweaked NRSur7dq4 per sigma. The diagnostics are t07 S1b's (sxs coprecessing frame, frame
independent), compared over [-600, 0] M from the peak:
  dbeta0_max  max |beta0 - beta0_ref| (deg), beta0 the angle of the coprecessing axis from its direction at the peak;
  dphi22_max  max |phi22 - phi22_ref| after removing the mean (rad), coprecessing (2,2) phase;
  dA22_max    max |A22 / A22_ref - 1|.
NR vs NRSur7dq4 gives the size of NRSur7dq4's errors there; tweak vs NRSur7dq4 gives the size of the tweaks.

Run from the repo root: pixi run python tasks/t10-sur-internal-tweaks/S3/calibrate.py
"""
import json
import sys
import warnings
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, "tasks/t07-frame-leeway-pe/S1b")
sys.path.insert(0, "tasks/t07-frame-leeway-pe/S1")
sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S1")
sys.path.insert(0, "tasks/t10-sur-internal-tweaks/S1")
warnings.filterwarnings("ignore")
from features import diagnostics, sxs_from_modes  # noqa: E402
from nr_features import finish, WINDOW, TAG  # noqa: E402
from leeway_features import metrics, KEYS  # noqa: E402
from tweaked_sur import Tweak, TweakedNRSur  # noqa: E402
from merger_inclination.waveform import load_surrogate  # noqa: E402

OUT = "tasks/t10-sur-internal-tweaks/S3"
DATE = "2026-12-02"
SIGMAS = [0.02, 0.05, 0.1, 0.2]
N_DRAW = 20
META = json.load(open("tasks/t07-frame-leeway-pe/S1b/nr_sims_2026-11-27.json"))


def nrsur_diag(m, sigma=0.0, seed=0):
    sur = load_surrogate("NRSur7dq4")
    with TweakedNRSur(Tweak(sigma, seed)):
        t, h, _ = sur(m["q"], m["nrsur_chiA"], m["nrsur_chiB"], dt=0.1, f_low=0,
                      f_ref=m["nrsur_omega_ref"] / np.pi, precessing_opts={"return_dynamics": True})
    modes = sorted(h)
    d = finish(diagnostics(sxs_from_modes(t, modes, np.stack([h[k] for k in modes], -1)), WINDOW, t_peak=0.0))
    return {k: d[k] for k in KEYS}


def nr_diag(m):
    import sxs
    sim = sxs.load(m["id"], tag=TAG)
    d = finish(diagnostics(sim.h, WINDOW))
    return {k: d[k] for k in KEYS}


def on(d, t):
    return {k: (t if k == "t" else np.interp(t, d["t"], d[k])) for k in KEYS}


def job(a):
    i, s, k = a
    return (i, s, k, nrsur_diag(META[i], s, k))


def main():
    with Pool(12) as pool:
        nr = pool.map(nr_diag, META)
        base = pool.map(lambda_base, range(len(META)))
        res = pool.map(job, [(i, s, k) for i in range(len(META)) for s in SIGMAS for k in range(1, N_DRAW + 1)])
    out = {"nr_vs_nrsur7dq4": {}, "tweak_vs_nrsur7dq4": {str(s): {} for s in SIGMAS}}
    for i, m in enumerate(META):
        t = nr[i]["t"]
        out["nr_vs_nrsur7dq4"][m["id"]] = metrics(nr[i], on(base[i], t))
    for i, s, k, d in res:
        out["tweak_vs_nrsur7dq4"][str(s)].setdefault(META[i]["id"], []).append(metrics(d, base[i]))
    keys = ["dbeta0_max", "dphi22_max", "dA22_max"]
    summ = {"NR": {q: np.percentile([v[q] for v in out["nr_vs_nrsur7dq4"].values()], [0, 50, 100]).tolist()
                   for q in keys}}
    for s in SIGMAS:
        allv = [v for L in out["tweak_vs_nrsur7dq4"][str(s)].values() for v in L]
        summ[str(s)] = {q: np.percentile([v[q] for v in allv], [5, 50, 95]).tolist() for q in keys}
    out["summary"] = summ
    print(json.dumps(summ, indent=1))
    json.dump(out, open(f"{OUT}/calibration_{DATE}.json", "w"), indent=1)
    np.savez_compressed(f"data/t10-sur-internal-tweaks/S3/diag_{DATE}.npz",
                        **{f"NR|{m['id']}|{q}": nr[i][q] for i, m in enumerate(META) for q in KEYS},
                        **{f"NRSur7dq4|{m['id']}|{q}": base[i][q] for i, m in enumerate(META) for q in KEYS},
                        **{f"tw|{s}|{k}|{META[i]['id']}|{q}": d[q] for i, s, k, d in res if k <= 5 for q in KEYS})


def lambda_base(i):
    return nrsur_diag(META[i])


if __name__ == "__main__":
    main()
