"""t11 S1: the sigma = 0.2 column of t10's tweaked_internals_zoom figure alone, as 2 x 4 panels for a slide.

Same sample, model and tweaks as tasks/t10-sur-internal-tweaks/S1/plot_tweaks.py: the first N_SHOW accepted
seeds at sigma = 0.2 (from S1/summary_2026-12-02.json), recomputed with its functions.

Run from the repo root: pixi run python tasks/t11-group-meeting-slides/S1/internals_sigma02.py
"""
import json
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save  # noqa: E402

sys.path.insert(0, "tasks/t10-sur-internal-tweaks/S1")
import plot_tweaks as T  # noqa: E402

OUT = "tasks/t11-group-meeting-slides/S1"
DATE = "2026-12-02"
SIGMA = 0.2
ZOOM = (-600, 80)

seeds = json.load(open("tasks/t10-sur-internal-tweaks/S1/summary_2026-12-02.json"))[str(SIGMA)]["accepted_seeds"][:T.N_SHOW]
apply_style()
p = T.read_sample()
I0 = T.internals(p)
D = []
for s in seeds:
    I, _ = T.draw(p, SIGMA, s)
    assert T.features(I)["accept"], s
    D.append(I)

rows = [("orbital frequency $\\omega$ [$1/M$]", lambda I: (I["t"], I["fits"][:, 0])),
        ("precession rate $\\lvert\\Omega^{\\rm coorb}\\rvert$ [$1/M$]",
         lambda I: (I["t"], np.hypot(I["fits"][:, 1], I["fits"][:, 2]))),
        ("coprecessing-axis angle $\\beta$ [deg]", lambda I: (I["t"], I["beta"])),
        ("$\\chi_A\\cdot\\hat z_{\\rm copr}$", lambda I: (I["t"], I["y"][:, 7])),
        ("$\\chi_B\\cdot\\hat z_{\\rm copr}$", lambda I: (I["t"], I["y"][:, 10])),
        ("$\\lvert h^{\\rm coorb}_{22}\\rvert$", lambda I: (I["tc"], np.abs(I["h22"]))),
        ("$\\lvert h^{\\rm coorb}_{21}\\rvert$", lambda I: (I["tc"], np.abs(I["h21"]))),
        ("$\\lvert h^{\\rm coorb}_{33}\\rvert$", lambda I: (I["tc"], np.abs(I["h33"])))]
fig, axes = plt.subplots(2, 4, figsize=(20, 8.4), sharex=True, dpi=200)
for ax, (lab, fn) in zip(axes.flat, rows):
    for I in D:
        x, yv = fn(I)
        ax.plot(x, yv, color="C3", lw=0.9, alpha=0.7)
    x, yv = fn(I0)
    ax.plot(x, yv, color="k", lw=2)
    ax.set_xlim(*ZOOM)
    allv = np.concatenate([fn(I)[1][(fn(I)[0] > ZOOM[0]) & (fn(I)[0] < ZOOM[1])] for I in D]
                          + [yv[(x > ZOOM[0]) & (x < ZOOM[1])]])
    lo, hi = allv.min(), allv.max()
    ax.set_ylim(lo - 0.05 * (hi - lo), hi + 0.05 * (hi - lo))
    ax.axvline(0, color="0.5", ls=":", lw=1)
    ax.set_title(lab, fontsize=17)
for ax in axes[1]:
    ax.set_xlabel("$t$ [$M$]", fontsize=17)
fig.tight_layout()
save(fig, f"{OUT}/internals_sigma0.2_{DATE}.png")
save(fig, f"{OUT}/internals_sigma0.2_{DATE}.pdf")
print("seeds", seeds)
