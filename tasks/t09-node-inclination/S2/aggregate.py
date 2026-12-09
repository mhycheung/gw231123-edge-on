"""Aggregate the t09 chunks and plot the distributions of theta_Q and theta_plane at t = 0
for every GW231123 waveform-model posterior and the NRSur prior. theta_node stays in the
summary JSON but is no longer plotted (dropped as a definition of edge-on, 2026-12-02).
pixi run python tasks/t09-node-inclination/S2/aggregate.py CHUNK_ROOT OUT_DIR DATE"""
import glob
import json
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plot_style import apply_style, save

root, out, date = sys.argv[1:4]
SETS = ["post_NRSur7dq4", "post_IMRPhenomTPHM", "post_IMRPhenomXO4a",
        "post_IMRPhenomXPHM-SpinTaylor", "post_SEOBNRv5PHM", "prior_NRSur7dq4"]
SIZES = dict(zip(SETS, [18185, 18298, 16656, 19774, 17939, 5000]))
KEYS = ["theta_Q0", "theta_node0", "theta_plane0", "n_nodes", "pair_sep0", "plane_rms0",
        "normal_dot_zcopr0", "iota_Q_tref", "failed", "seconds"]
D, summary = {}, {}
for s in SETS:
    files = sorted(glob.glob(f"{root}/{s}/chunk_*.npz"))
    parts = [np.load(f) for f in files]
    idx = np.concatenate([p["index"] for p in parts])
    assert len(idx) == len(np.unique(idx)) == SIZES[s], (s, len(idx), SIZES[s])
    d = {k: np.concatenate([p[k] for p in parts]) for k in KEYS}
    iota_in = np.load(f"{root}/../{s}.npz")["iota"][idx]
    dt = np.degrees(np.abs(d["iota_Q_tref"] - iota_in))
    ok = ~d["failed"]
    D[s] = {k: v[ok] for k, v in d.items()}
    e = D[s]
    deg = lambda x: np.degrees(x)
    summary[s] = {
        "n": int(len(idx)), "failed": int(d["failed"].sum()),
        "n_nodes_counts": {str(int(k)): int(v) for k, v in zip(*np.unique(e["n_nodes"], return_counts=True))},
        "max_abs_iotaQ_tref_minus_iota_deg": float(np.nanmax(dt[ok])),
        "median_normal_dot_zcopr": float(np.nanmedian(e["normal_dot_zcopr0"])),
        "frac_normal_dot_zcopr_gt_0.99": float(np.nanmean(e["normal_dot_zcopr0"] > 0.99)),
    }
    for k in ["theta_Q0", "theta_node0", "theta_plane0"]:
        x = deg(e[k])
        summary[s][k] = {"median": float(np.nanmedian(x)), "p5": float(np.nanpercentile(x, 5)),
                         "p95": float(np.nanpercentile(x, 95)),
                         "P_lt_20": float(np.nanmean(x < 20)), "P_lt_10": float(np.nanmean(x < 10))}
import os
if not os.path.exists(f"{out}/summary_{date}.json"):
    json.dump(summary, open(f"{out}/summary_{date}.json", "w"), indent=1)
print(json.dumps(summary, indent=1))

apply_style(figsize=(13, 5.5))
fig, axes = plt.subplots(1, 2, sharey=False, dpi=200)
bins = np.linspace(0, 90, 31)
colors = {"post_NRSur7dq4": "black", "post_IMRPhenomTPHM": "C0", "post_IMRPhenomXO4a": "C1",
          "post_IMRPhenomXPHM-SpinTaylor": "C2", "post_SEOBNRv5PHM": "C3", "prior_NRSur7dq4": "0.5"}
labels = {s: s.split("_", 1)[1] + (" (prior)" if s.startswith("prior") else "") for s in SETS}
xx = np.linspace(0, 90, 200)
iso = {"theta_Q0": np.cos(np.radians(xx)), "theta_plane0": np.cos(np.radians(xx)),
       "theta_node0": np.sin(np.radians(xx))}
titles = {"theta_Q0": r"$\theta_Q=|\iota_Q(0)-90^\circ|$",
          "theta_node0": r"$\theta_{\rm node}$ (closest node pair)",
          "theta_plane0": r"$\theta_{\rm plane}$ (node plane)"}
for ax, k in zip(axes, ["theta_Q0", "theta_plane0"]):
    for s in SETS:
        ax.hist(np.degrees(D[s][k]), bins=bins, density=True, histtype="step", lw=2,
                color=colors[s], ls="--" if s.startswith("prior") else "-", label=labels[s])
    ax.plot(xx, iso[k] * np.pi / 180, color="0.5", ls=":", lw=2, label="isotropic $\\hat N$")
    ax.set_xlabel(titles[k] + " [deg]")
    ax.set_xlim(0, 90)
axes[0].set_ylabel("probability density [1/deg]")
axes[1].legend(fontsize=11, loc="upper right")
fig.subplots_adjust(left=0.08, right=0.99, bottom=0.16, top=0.97, wspace=0.2)
save(fig, f"{out}/theta_Q_plane_models_{date}.png")
save(fig, f"{out}/theta_Q_plane_models_{date}.pdf")
