"""t08 S3 figures.
pixi run python tasks/t08-population-surprise/S3/plots.py POPSUMMARY TAG OUT_DIR DATE
Needs S3/draws_<TAG>_<DATE>.npz from analysis.py.
1. theta at merger: detected binaries at GW231123's mass (population-weighted found injections)
   against GW231123's population-informed posterior, for theta_Q and theta_plane.
2. P_det(theta < 20 deg | M_src) and P_det(theta < theta_obs median) against M_src.
"""
import sys

import h5py
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plot_style import apply_style, save

from population import model as pm

sys.path.insert(0, "tasks/t08-population-surprise/S3")
from analysis import load_injections, lnp_pop_inj, load_gw231123, DEG  # noqa: E402

pop, tag, out, date = sys.argv[1:5]
Z = np.load(f"{out}/draws_{tag}_{date}.npz")
G = load_gw231123("data/t01-merger-inclination/posterior_samples.h5",
                  "data/t09-node-inclination/chunks/post_NRSur7dq4")
apply_style(figsize=(16, 6))
bins = Z["bins"]
c = 0.5 * (bins[1:] + bins[:-1])
fig, axes = plt.subplots(1, 2, dpi=200)
for ax, k, lab, iso in [(axes[0], "theta_Q0", r"$\theta_Q=|\iota_Q(0)-90^\circ|$", np.cos(c * DEG)),
                        (axes[1], "theta_plane0", r"$\theta_{\rm plane}$ (node plane)", np.cos(c * DEG))]:
    ax.step(c, Z[f"pred_hist_{k}"], where="mid", color="C0", lw=2,
            label="detected BBHs at GW231123's mass (population, O4 injections)")
    ax.step(c, iso * DEG / np.sum(iso * DEG), where="mid", color="0.5", ls=":", lw=2,
            label="isotropic, no selection")
    ax.hist(Z[f"obs_{k}"] / DEG, bins=bins, density=True, histtype="step", color="black", lw=2,
            label="GW231123, population-informed")
    ax.hist(G[k] / DEG, bins=bins, density=True, histtype="step", color="black", ls="--", lw=1.5,
            label="GW231123, PE prior")
    ax.set_xlabel(lab + " [deg]")
    ax.set_xlim(0, 90)
axes[0].set_ylabel("probability per degree")
axes[1].legend(fontsize=11, loc="upper right")
fig.subplots_adjust(left=0.07, right=0.99, bottom=0.14, top=0.97, wspace=0.18)
save(fig, f"{out}/theta_Q_plane_detected_vs_gw231123_{tag}_{date}.png")
save(fig, f"{out}/theta_Q_plane_detected_vs_gw231123_{tag}_{date}.pdf")

# 2. against mass
D = load_injections("data/t08-population-surprise/S2/found_M60_sorted",
                    "data/t08-population-surprise/S1/injections_table.npz",
                    "data/t08-population-surprise/inj/samples-rpo4ab-1366933504-55469568-clipped.hdf")
ok = ~D["failed"]
D = {k: v[ok] for k, v in D.items()}
with h5py.File(pop, "r") as f:
    names = [str(x) for x in f.attrs["hyperparameters"]]
    H = f["posterior/hyperparameter_samples"][()]
rows = np.random.default_rng(3).choice(len(H), 50, replace=False)
edges = np.exp(np.linspace(np.log(60), np.log(400), 21))
mc = np.sqrt(edges[1:] * edges[:-1])
ib = np.digitize(D["M"], edges) - 1
curves = {k: [] for k in ["theta_Q0", "theta_plane0"]}
med = {k: np.median(Z[f"obs_{k}"]) for k in curves}
for r in rows:
    L = pm.hyper_dict(names, H[r])
    lw = lnp_pop_inj(D, L) - D["lnpdraw"] + np.log(D["wmix"])
    W = np.exp(lw - lw.max())
    for k in curves:
        num = np.bincount(ib[ib >= 0], weights=(W * (D[k] <= med[k]))[ib >= 0], minlength=20)[:20]
        den = np.bincount(ib[ib >= 0], weights=W[ib >= 0], minlength=20)[:20]
        curves[k].append(num / den)
cnt = np.bincount(ib[ib >= 0], minlength=20)[:20]
apply_style(figsize=(9, 6))
fig, ax = plt.subplots(dpi=200)
for k, col, lab, isov in [("theta_Q0", "C0", r"$\theta_Q$", np.sin(med["theta_Q0"])),
                          ("theta_plane0", "C3", r"$\theta_{\rm plane}$", np.sin(med["theta_plane0"]))]:
    C = np.array(curves[k])
    good = cnt >= 200
    ax.plot(mc[good], np.median(C, 0)[good], color=col, lw=2,
            label=lab + rf" $\le {med[k] / DEG:.1f}^\circ$ (GW231123 median)")
    ax.fill_between(mc[good], np.percentile(C, 5, 0)[good], np.percentile(C, 95, 0)[good], color=col, alpha=0.2)
    ax.axhline(isov, color=col, ls=":", lw=2)
ax.plot([], [], color="0.4", ls=":", lw=2, label="isotropic line of sight, no selection (dotted)")
ax.axvspan(np.percentile(Z["obs_M"], 5), np.percentile(Z["obs_M"], 95), color="0.85", zorder=0,
           label="GW231123 $M_{\\rm src}$, 90\\%")
ax.set_xscale("log")
ax.set_xlabel(r"source-frame total mass $M_{\rm src}$ [$M_\odot$]")
ax.set_ylabel("fraction of detected BBHs")
ax.legend(fontsize=11, loc="upper left")
fig.subplots_adjust(left=0.12, right=0.98, bottom=0.13, top=0.97)
save(fig, f"{out}/edge_fraction_Q_plane_vs_mass_{tag}_{date}.png")
save(fig, f"{out}/edge_fraction_Q_plane_vs_mass_{tag}_{date}.pdf")
np.savez(f"{out}/edge_fraction_Q_plane_vs_mass_{tag}_{date}.npz", M=mc, counts=cnt,
         **{f"curve_{k}": np.array(v) for k, v in curves.items()})
print("done")
