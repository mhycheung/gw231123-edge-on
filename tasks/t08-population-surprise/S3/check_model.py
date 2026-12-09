"""Check src/population/model.py against the popsummary rates_on_grids, for N_DRAW
hyperparameter draws: normalised 1D marginals of m1, q, a, cos tilt; shape of z.
pixi run python tasks/t08-population-surprise/S3/check_model.py POPSUMMARY OUT_JSON"""
import json
import sys
import h5py
import numpy as np
from population import model as pm

N_DRAW = 200
f = h5py.File(sys.argv[1], "r")
names = [str(x) for x in f.attrs["hyperparameters"]]
H = f["posterior/hyperparameter_samples"][()]
G = f["posterior/rates_on_grids"]
rng = np.random.default_rng(1)
rows = rng.choice(len(H), N_DRAW, replace=False)
trap = getattr(np, "trapezoid", None) or np.trapz
res = {k: [] for k in ["mass_1", "mass_1_above_30", "mass_ratio", "a_1", "cos_tilt_1", "redshift"]}
for r in rows:
    L = pm.hyper_dict(names, H[r])
    def cmp(key, model_vals, x, shape_only=False, xmin=None):
        g = G[key]["rates"][r]
        ok = (g > 0) & np.isfinite(model_vals) & (model_vals > 0)
        gn, mn = g / trap(g, x), model_vals / trap(model_vals, x)
        if shape_only:  # compare log-ratio spread
            lr = np.log(gn[ok] / mn[ok])
            return float(lr.max() - lr.min())
        # max relative error where the grid density exceeds 1e-3 of its max
        w = ok & (gn > 1e-3 * gn.max())
        if xmin is not None:
            w &= x > xmin
        return float(np.max(np.abs(mn[w] / gn[w] - 1)))
    x = G["mass_1"]["positions"][0]
    res["mass_1"].append(cmp("mass_1", np.exp(pm.log_p_m1(x, L)), x))
    res["mass_1_above_30"].append(cmp("mass_1", np.exp(pm.log_p_m1(x, L)), x, xmin=30.0))
    xq = G["mass_ratio"]["positions"][0]
    mg = np.linspace(2, 305, 3000)
    pm1 = np.exp(pm.log_p_m1(mg, L))
    pq = np.array([trap(pm1 * np.exp(pm.log_p_q_given_m1(np.full_like(mg, q), mg, L)), mg) for q in xq])
    res["mass_ratio"].append(cmp("mass_ratio", pq, xq))
    xa = G["a_1"]["positions"][0]
    res["a_1"].append(cmp("a_1", pm._trunc_norm(xa, L["mu_chi"], L["sigma_chi"], 0, L["amax"]), xa))
    xc = G["cos_tilt_1"]["positions"][0]
    xi = L["xi_spin"]
    res["cos_tilt_1"].append(cmp("cos_tilt_1", xi * pm._trunc_norm(xc, L["mu_spin"], L["sigma_spin"], -1, 1) + (1 - xi) / 2, xc))
    xz = G["redshift"]["positions"][0]
    res["redshift"].append(cmp("redshift", (1 + xz) ** L["lamb"], xz, shape_only=True))
out = {k: {"max": max(v), "median": float(np.median(v)), "frac_above_1e-2": float(np.mean(np.array(v) > 1e-2))} for k, v in res.items()}
out["note"] = "max relative error of normalised marginals where grid > 1e-3 max; redshift: spread of log ratio of the grid R(z) to (1+z)^lamb"
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps(out, indent=1))
