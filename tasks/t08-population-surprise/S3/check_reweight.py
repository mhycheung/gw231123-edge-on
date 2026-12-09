"""Control: GW231123's population-informed posterior from our reweighting (one sample per
hyperparameter draw, weights p_pop / pi_PE) against the LVK popsummary's own
reweighted_event_samples for GW231123 (one per draw). Two-sample KS test per parameter.
pixi run python tasks/t08-population-surprise/S3/check_reweight.py POPSUMMARY OUT_JSON"""
import json
import sys

import h5py
import numpy as np
from scipy.stats import ks_2samp

from population import model as pm

sys.path.insert(0, "tasks/t08-population-surprise/S3")
from analysis import load_gw231123  # noqa: E402

f = h5py.File(sys.argv[1], "r")
names = [str(x) for x in f.attrs["hyperparameters"]]
H = f["posterior/hyperparameter_samples"][()]
ev = [str(e) for e in f.attrs["events"]]
k = [i for i, e in enumerate(ev) if "GW231123" in e][0]
pars = [str(p) for p in f.attrs["event_parameters"]]
R = f["posterior/reweighted_event_samples"][k, 0]  # (n_draw, n_par)
G = load_gw231123("data/t01-merger-inclination/posterior_samples.h5",
                  "data/t09-node-inclination/chunks/post_NRSur7dq4")
rng = np.random.default_rng(7)
ours = {p: [] for p in ["mass_1", "mass_ratio", "a_1", "cos_tilt_1", "redshift"]}
unw = {"mass_1": G["m1"], "mass_ratio": G["q"], "a_1": G["a1"], "cos_tilt_1": G["c1"], "redshift": G["z"]}
for r in range(len(H)):
    L = pm.hyper_dict(names, H[r])
    lg = pm.log_p_pop(G["m1"], G["q"], G["a1"], G["a2"], G["c1"], G["c2"], G["z"], L) - G["lnpi"]
    w = np.exp(lg - lg.max())
    j = rng.choice(len(w), p=w / w.sum())
    for p in ours:
        ours[p].append(unw[p][j])
out = {}
for p in ours:
    lvk = R[:, pars.index(p)]
    out[p] = {"ks_p_ours_vs_lvk": float(ks_2samp(ours[p], lvk).pvalue),
              "ks_p_unweighted_vs_lvk": float(ks_2samp(unw[p], lvk).pvalue),
              "median_ours": float(np.median(ours[p])), "median_lvk": float(np.median(lvk)),
              "median_unweighted": float(np.median(unw[p]))}
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps(out, indent=1))
