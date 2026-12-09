"""t11 S1: t08's theta_Q panel alone, for a slide, and the range of p_j over every (Lambda, j) pair.

Reads tasks/t08-population-surprise/S3/draws_gwtc5_2026-12-02.npz (400 hyperparameter draws x 50 GW231123
samples = 20000 values p_j, each kept separate). Writes the plot and theta_Q_p_range_gwtc5_<DATE>.json.

Run from the repo root: pixi run python tasks/t11-group-meeting-slides/S1/population_theta_Q.py
"""
import json

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save  # noqa: E402

OUT = "tasks/t11-group-meeting-slides/S1"
DATE = "2026-12-02"
DEG = np.pi / 180
Z = np.load("tasks/t08-population-surprise/S3/draws_gwtc5_2026-12-02.npz")

p = Z["p_theta_Q0"]
summ = {"source": "tasks/t08-population-surprise/S3/draws_gwtc5_2026-12-02.npz, key p_theta_Q0",
        "n": int(len(p)), "mean": float(p.mean()), "median": float(np.median(p)),
        "min": float(p.min()), "max": float(p.max()),
        "p5_p95": np.percentile(p, [5, 95]).tolist(), "p2.5_p97.5": np.percentile(p, [2.5, 97.5]).tolist()}
json.dump(summ, open(f"{OUT}/theta_Q_p_range_gwtc5_{DATE}.json", "w"), indent=1)
print(json.dumps(summ, indent=1))

bins = Z["bins"]
c = 0.5 * (bins[1:] + bins[:-1])
iso = np.cos(c * DEG)
apply_style(figsize=(10, 6))
fig, ax = plt.subplots(dpi=200)
ax.step(c, Z["pred_hist_theta_Q0"], where="mid", color="C0", lw=2.5,
        label="detected BBHs at GW231123's mass")
ax.step(c, iso * DEG / np.sum(iso * DEG), where="mid", color="0.5", ls=":", lw=2.5,
        label="isotropic, no selection")
ax.hist(Z["obs_theta_Q0"] / DEG, bins=bins, density=True, histtype="step", color="black", lw=2.5,
        label="GW231123 (population-informed)")
ax.set_xlim(0, 90)
ax.set_ylim(0, None)
ax.set_xlabel(r"$\theta_Q=|\iota_Q(0)-90^\circ|$ [deg]", fontsize=18)
ax.set_ylabel("probability per degree", fontsize=18)
ax.legend(fontsize=15, loc="upper right")
fig.tight_layout()
save(fig, f"{OUT}/theta_Q_detected_vs_gw231123_gwtc5_{DATE}.png")
save(fig, f"{OUT}/theta_Q_detected_vs_gw231123_gwtc5_{DATE}.pdf")
