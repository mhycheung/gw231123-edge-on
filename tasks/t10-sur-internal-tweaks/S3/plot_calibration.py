"""t10 S3: plot NR-vs-NRSur7dq4 differences against tweak-vs-NRSur7dq4 differences (calibration_<date>.json).

Run from the repo root: pixi run python tasks/t10-sur-internal-tweaks/S3/plot_calibration.py
"""
import json

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save, SAVE_DPI  # noqa: E402

OUT = "tasks/t10-sur-internal-tweaks/S3"
DATE = "2026-12-02"
SIGMAS = [0.02, 0.05, 0.1, 0.2]
COLS = {0.02: "C0", 0.05: "C2", 0.1: "C1", 0.2: "C3"}
KEYS = [("dbeta0_max", "max $\\lvert\\Delta\\beta_0\\rvert$ [deg]\n(coprecessing axis)"),
        ("dphi22_max", "max $\\lvert\\Delta\\phi_{22}\\rvert$ [rad]\n(coprecessing (2,2) phase)"),
        ("dA22_max", "max $\\lvert\\Delta A_{22}/A_{22}\\rvert$\n(coprecessing (2,2) amplitude)")]


def main():
    apply_style()
    C = json.load(open(f"{OUT}/calibration_{DATE}.json"))
    sims = list(C["nr_vs_nrsur7dq4"])
    fig, axs = plt.subplots(1, 3, figsize=(17, 5.5), dpi=SAVE_DPI)
    for a, (k, lab) in zip(axs, KEYS):
        data = [[v[k] for L in C["tweak_vs_nrsur7dq4"][str(s)].values() for v in L] for s in SIGMAS]
        vp = a.violinplot(data, positions=range(len(SIGMAS)), showmedians=True, widths=0.8)
        for b, s in zip(vp["bodies"], SIGMAS):
            b.set_color(COLS[s])
            b.set_alpha(0.5)
        nr = [C["nr_vs_nrsur7dq4"][s][k] for s in sims]
        x = len(SIGMAS) + np.linspace(-0.2, 0.2, len(nr))
        a.scatter(x, nr, color="k", s=30, zorder=3)
        a.axhspan(min(nr), max(nr), color="0.85", zorder=0)
        a.set_xticks(list(range(len(SIGMAS))) + [len(SIGMAS)])
        a.set_xticklabels([f"tweak\n$\\sigma={s}$" for s in SIGMAS] + ["NR"])
        a.set_ylabel(lab)
        a.set_yscale("log")
    fig.tight_layout()
    save(fig, f"{OUT}/calibration_{DATE}.png")


if __name__ == "__main__":
    main()
