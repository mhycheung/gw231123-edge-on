"""t08 S3: how likely is a detected BBH at GW231123's mass to be as edge-on at merger as
GW231123, under the population (GW231123 included) with selection from the LVK found
injections of O4a+O4b.

pixi run python tasks/t08-population-surprise/S3/analysis.py POPSUMMARY TAG OUT_DIR DATE \
    [--n-draw 400] [--n-obs 50] [--kernel 0.05] [--s2 data/t08-population-surprise/S2/found_M60_sorted]

For each hyperparameter draw Lambda and each of n_obs GW231123 samples j drawn with weights
w_j = p_pop(lambda_j | Lambda) / pi_PE(lambda_j) (population-informed posterior):
    p_j = sum_i W_i K(ln M_i - ln M_j) 1[theta_i <= theta_j] / sum_i W_i K(...)
over found injections i, W_i = weights_i p_pop(lambda_i | Lambda) / p_draw(lambda_i), K Gaussian
of width KERNEL in ln M_src. p_edge = mean of p_j over (Lambda, j). Same for theta_Q, theta_node,
theta_plane. Odds edge/face: sum 1[theta_i <= theta_j] / sum 1[theta_i >= 90 deg - theta_j].
Control: replacing theta_j by theta of a random found injection at that mass must give
p_edge = 0.5 within Monte Carlo error.
"""
import argparse
import glob
import json

import h5py
import numpy as np

from population import model as pm

ANGLES = ["theta_Q0", "theta_node0", "theta_plane0"]
DEG = np.pi / 180


def load_injections(s2_dir, table, inj_file):
    T = np.load(table)
    S = np.load("data/t08-population-surprise/S1/found_M60_sorted.npz")
    parts = [np.load(f) for f in sorted(glob.glob(f"{s2_dir}/chunks/chunk_*.npz"))]
    pos = np.concatenate([p["index"] for p in parts])          # rows of the sorted file
    R = {k: np.concatenate([p[k] for p in parts]) for k in ANGLES + ["failed", "n_nodes"]}
    row = S["index"][pos]                                      # rows of the injection table
    with h5py.File(inj_file, "r") as f:
        wmix = f["events"]["weights"][()]
    m1, m2, z = T["mass1_source"][row], T["mass2_source"][row], T["z"][row]
    D = dict(m1=m1, q=m2 / m1, z=z, M=m1 + m2,
             a1=T["spin1_magnitude"][row], a2=T["spin2_magnitude"][row],
             t1=T["spin1_polar_angle"][row], t2=T["spin2_polar_angle"][row],
             wmix=wmix[row], failed=R["failed"], **{k: R[k] for k in ANGLES})
    # draw density in (m1, m2, a1, t1, phi1, a2, t2, phi2, z); orientation terms cancel
    lnpd = sum(T[k][row] for k in ["lnpdraw_mass1_source", "lnpdraw_mass2_source_GIVEN_mass1_source",
                                   "lnpdraw_spin1_magnitude", "lnpdraw_spin1_polar_angle",
                                   "lnpdraw_spin1_azimuthal_angle", "lnpdraw_spin2_magnitude",
                                   "lnpdraw_spin2_polar_angle", "lnpdraw_spin2_azimuthal_angle",
                                   "lnpdraw_z"])
    D["lnpdraw"] = lnpd
    return D


def lnp_pop_inj(D, L):
    """Population density in the injections' coordinates (m1, m2, a, polar angle, azimuth, z)."""
    return (pm.log_p_pop(D["m1"], D["q"], D["a1"], D["a2"], np.cos(D["t1"]), np.cos(D["t2"]), D["z"], L)
            - np.log(D["m1"])                       # p(m1, m2) = p(m1, q) / m1
            + np.log(np.sin(D["t1"])) + np.log(np.sin(D["t2"]))  # p(polar) = p(cos) sin
            - 2 * np.log(2 * np.pi))                # uniform azimuths


def load_gw231123(pe, t09_chunks, label="C00:NRSur7dq4"):
    with h5py.File(pe, "r") as f:
        ps = f[label]["posterior_samples"][()]
    parts = [np.load(x) for x in sorted(glob.glob(f"{t09_chunks}/chunk_*.npz"))]
    idx = np.concatenate([p["index"] for p in parts])
    o = np.argsort(idx)
    assert np.array_equal(idx[o], np.arange(len(ps)))
    G = {k: np.concatenate([p[k] for p in parts])[o] for k in ANGLES}
    m1s, q, z = ps["mass_1_source"], ps["mass_ratio"], ps["redshift"]
    G.update(m1=m1s, q=q, z=z, M=m1s * (1 + q), a1=ps["a_1"], a2=ps["a_2"],
             c1=ps["cos_tilt_1"], c2=ps["cos_tilt_2"])
    # PE prior: uniform in detector-frame m1, m2 -> m1_src (1+z)^2 in (m1_src, q);
    # uniform a, cos tilt; UniformSourceFrame: dVc/dz / (1+z). Product: m1_src (1+z) dVc/dz.
    G["lnpi"] = np.log(m1s) + np.log1p(z) + np.log(np.interp(z, pm._ZG, pm._DVC))
    return G


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("popsummary"); ap.add_argument("tag"); ap.add_argument("out"); ap.add_argument("date")
    ap.add_argument("--n-draw", type=int, default=400)
    ap.add_argument("--n-obs", type=int, default=50)
    ap.add_argument("--kernel", type=float, default=0.05)
    ap.add_argument("--s2", default="data/t08-population-surprise/S2/found_M60_sorted")
    ap.add_argument("--label", default="C00:NRSur7dq4",
                    help="GW231123 analysis whose posterior is the observed side (t09 angles)")
    ap.add_argument("--no-reweight", action="store_true",
                    help="observed side: GW231123 posterior under its PE prior (sensitivity test)")
    ap.add_argument("--fixed-theta-deg", type=float, default=None,
                    help="replace theta_obs by a fixed threshold (sensitivity test)")
    a = ap.parse_args()
    rng = np.random.default_rng(20261202)

    D = load_injections(a.s2, "data/t08-population-surprise/S1/injections_table.npz",
                        "data/t08-population-surprise/inj/samples-rpo4ab-1366933504-55469568-clipped.hdf")
    G = load_gw231123("data/t01-merger-inclination/posterior_samples.h5",
                      "data/t09-node-inclination/chunks/post_" + a.label.split(":")[1], a.label)
    if a.fixed_theta_deg is not None:
        for k in ANGLES:
            G[k] = np.full_like(G[k], a.fixed_theta_deg * DEG)
    # injections in the mass range GW231123's population-informed posterior can reach
    lo, hi = np.log(G["M"].min()) - 4 * a.kernel, np.log(G["M"].max()) + 4 * a.kernel
    win = (np.log(D["M"]) > lo) & (np.log(D["M"]) < hi)
    cover = {"found_in_window": int(win.sum()), "failed_in_window": int((win & D["failed"]).sum())}
    ok = win & ~D["failed"]
    Dw = {k: v[ok] for k, v in D.items()}
    lnM_i = np.log(Dw["M"])

    with h5py.File(a.popsummary, "r") as f:
        names = [str(x) for x in f.attrs["hyperparameters"]]
        H = f["posterior/hyperparameter_samples"][()]
    rows = rng.choice(len(H), min(a.n_draw, len(H)), replace=False)

    res = {k: [] for k in ANGLES}
    odds = {k: [] for k in ANGLES}
    ctrl = {k: [] for k in ANGLES}
    ess_inj, ess_obs, failed_w = [], [], []
    obs_draws = {k: [] for k in ANGLES + ["M"]}
    pred_hist = {k: np.zeros(90) for k in ANGLES}
    bins = np.linspace(0, 90, 91)
    for r in rows:
        L = pm.hyper_dict(names, H[r])
        lw = lnp_pop_inj(Dw, L) - Dw["lnpdraw"] + np.log(Dw["wmix"])
        W = np.exp(lw - lw.max())
        # failed injections' share of the population weight in the window (coverage)
        Df = {k: v[win & D["failed"]] for k, v in D.items()}
        if len(Df["M"]):
            lwf = lnp_pop_inj(Df, L) - Df["lnpdraw"] + np.log(Df["wmix"])
            failed_w.append(float(np.exp(lwf - lw.max()).sum() / (W.sum() + np.exp(lwf - lw.max()).sum())))
        lg = pm.log_p_pop(G["m1"], G["q"], G["a1"], G["a2"], G["c1"], G["c2"], G["z"], L) - G["lnpi"]
        wg = np.exp(lg - lg.max()) if not a.no_reweight else np.ones_like(lg)
        wg /= wg.sum()
        ess_obs.append(float(1 / np.sum(wg ** 2)))
        js = rng.choice(len(wg), a.n_obs, p=wg)
        for k in ["M"] + ANGLES:
            obs_draws[k].append(G[k][js])
        # kernel weights, one row per GW231123 sample j: (n_obs, n_window)
        K = W[None, :] * np.exp(-0.5 * ((lnM_i[None, :] - np.log(G["M"][js])[:, None]) / a.kernel) ** 2)
        Ks = K.sum(1)
        ess_inj.extend((Ks ** 2 / np.sum(K ** 2, 1)).tolist())
        # control: one detected binary per row, drawn with the kernel weights
        cum = np.cumsum(K, 1)
        jr = np.array([np.searchsorted(cum[i], rng.uniform(0, Ks[i])) for i in range(len(js))])
        jr = np.minimum(jr, K.shape[1] - 1)
        Kn = (K / Ks[:, None]).sum(0)
        for k in ANGLES:
            th = Dw[k]
            tj = G[k][js][:, None]
            edge = (K * (th[None, :] <= tj)).sum(1)
            face = (K * (th[None, :] >= np.pi / 2 - tj)).sum(1)
            res[k].extend((edge / Ks).tolist())
            odds[k].extend(np.where(face > 0, edge / np.where(face > 0, face, 1), np.inf).tolist())
            ctrl[k].extend(((K * (th[None, :] <= th[jr][:, None])).sum(1) / Ks).tolist())
            pred_hist[k] += np.histogram(th / DEG, bins, weights=Kn)[0]
    nd = len(rows)
    out = {"tag": a.tag, "popsummary": a.popsummary, "s2": a.s2, "label": a.label, "no_reweight": a.no_reweight,
           "fixed_theta_deg": a.fixed_theta_deg, "n_draw": nd, "n_obs": a.n_obs,
           "kernel_lnM": a.kernel, "coverage": cover,
           "failed_weight_frac_in_window": {"median": float(np.median(failed_w)) if failed_w else 0.0,
                                            "max": float(np.max(failed_w)) if failed_w else 0.0},
           "ess_injections_kernel": {"min": float(np.min(ess_inj)), "p5": float(np.percentile(ess_inj, 5)),
                                     "median": float(np.median(ess_inj))},
           "ess_gw231123_reweight": {"min": float(np.min(ess_obs)), "median": float(np.median(ess_obs))},
           "M_obs_reweighted": {"median": float(np.median(np.concatenate(obs_draws["M"]))),
                                "p5": float(np.percentile(np.concatenate(obs_draws["M"]), 5)),
                                "p95": float(np.percentile(np.concatenate(obs_draws["M"]), 95))}}
    for k in ANGLES:
        p = np.array(res[k]).reshape(nd, a.n_obs)
        o = np.array(odds[k])
        c = np.array(ctrl[k])
        th_obs = np.concatenate(obs_draws[k]) / DEG
        out[k] = {
            "p_edge_mean": float(p.mean()),
            "p_edge_mc_err": float(p.mean(1).std() / np.sqrt(nd)),
            "p_edge_per_draw_median": float(np.median(p.mean(1))),
            "p_edge_per_draw_90": [float(np.percentile(p.mean(1), 5)), float(np.percentile(p.mean(1), 95))],
            "p_edge_over_obs_samples_median": float(np.median(p)),
            "p_edge_over_obs_samples_90": [float(np.percentile(p, 5)), float(np.percentile(p, 95))],
            "odds_edge_over_face_median": float(np.median(o[np.isfinite(o)])),
            "odds_edge_over_face_90": [float(np.percentile(o[np.isfinite(o)], 5)), float(np.percentile(o[np.isfinite(o)], 95))],
            "theta_obs_reweighted_median_deg": float(np.median(th_obs)),
            "theta_obs_reweighted_90_deg": [float(np.percentile(th_obs, 5)), float(np.percentile(th_obs, 95))],
            "control_mean_should_be_0.5": float(c.mean()),
            "control_mc_err": float(c.std() / np.sqrt(len(c))),
        }
    json.dump(out, open(f"{a.out}/summary_{a.tag}_{a.date}.json", "w"), indent=1)
    np.savez(f"{a.out}/draws_{a.tag}_{a.date}.npz", bins=bins,
             **{f"p_{k}": np.array(res[k]) for k in ANGLES},
             **{f"pred_hist_{k}": pred_hist[k] / pred_hist[k].sum() for k in ANGLES},
             **{f"obs_{k}": np.concatenate(obs_draws[k]) for k in ANGLES + ["M"]})
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
