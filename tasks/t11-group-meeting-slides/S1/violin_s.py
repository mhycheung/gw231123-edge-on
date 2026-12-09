"""t11 S1: t03 figure 1 (log10 s against |cos iota_Q(0)|, W points) as violins, median marked.

Same points, bins and chi_p groups as tasks/t03-mismatch-volume/S3/aggregate.py fig_s; the violins show the
full distribution of log10 s in each (|cos iota_Q(0)| bin, chi_p group) instead of the mean and median; the three
groups' violins overlap at the bin centre.

Run from the repo root: pixi run python tasks/t11-group-meeting-slides/S1/violin_s.py
"""
import json
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save  # noqa: E402

sys.path.insert(0, "tasks/t03-mismatch-volume/S3")
from aggregate import CHI_LABELS, CHI_COLORS, chi_bins  # noqa: E402
from mismatch_metric import defaults as D  # noqa: E402

OUT = "tasks/t11-group-meeting-slides/S1"
DATE = "2026-12-02"

W = np.load("data/t03-mismatch-volume/win_2026-09-25.npz")
log10s = W["log_s"] / np.log(10)
c = np.abs(np.cos(W["iota_Q0"]))
ok = np.isfinite(log10s)
edges = np.linspace(0, 1, D.N_COS_BINS + 1)
width = edges[1] - edges[0]

apply_style(figsize=(10, 6))
fig, ax = plt.subplots(dpi=200)
counts = {}
for g, (lab, col, b) in enumerate(zip(CHI_LABELS, CHI_COLORS, chi_bins(W["chi_p"]))):
    pos, data, meds = [], [], []
    for i in range(D.N_COS_BINS):
        sel = ok & b & (c >= edges[i]) & ((c < edges[i + 1]) if i < D.N_COS_BINS - 1 else (c <= 1))
        counts[f"{lab} bin {i}"] = int(sel.sum())
        if sel.sum() < 10:
            continue
        pos.append(0.5 * (edges[i] + edges[i + 1]))
        data.append(log10s[sel])
        meds.append(np.median(log10s[sel]))
    parts = ax.violinplot(data, positions=pos, widths=0.8 * width, showextrema=False)
    for p in parts["bodies"]:
        p.set_facecolor(col)
        p.set_edgecolor(col)
        p.set_alpha(0.3)
    ax.scatter(pos, meds, color=col, edgecolor="k", s=40, zorder=3, label=lab)
    ax.plot(pos, meds, color=col, lw=1.5, zorder=2)
ax.set_xlim(0, 1)
ax.set_xlabel(r"$|\cos\iota_Q(0)|$", fontsize=16)
ax.set_ylabel(r"$\log_{10} s$", fontsize=16)
ax.legend(fontsize=14, loc="upper right")
fig.tight_layout()
save(fig, f"{OUT}/s_vs_cos_violin_W_{DATE}.png")
save(fig, f"{OUT}/s_vs_cos_violin_W_{DATE}.pdf")
json.dump({"n_points": int(len(log10s)), "n_finite": int(ok.sum()), "counts": counts},
          open(f"{OUT}/s_vs_cos_violin_W_{DATE}.json", "w"), indent=1)
print("done", int(ok.sum()), "of", len(log10s))
