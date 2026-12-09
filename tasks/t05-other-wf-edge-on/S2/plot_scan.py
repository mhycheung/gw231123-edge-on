"""Plot the delta scans of phase_check.py.  pixi run python tasks/t05-other-wf-edge-on/S2/plot_scan.py"""
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

D = "tasks/t05-other-wf-edge-on/S2/"
res = json.load(open(D + "phase_check_results_2026-11-26.json"))
labels = ["C00:IMRPhenomTPHM", "C00:IMRPhenomXO4a", "C00:IMRPhenomXPHM-SpinTaylor",
          "C00:SEOBNRv5PHM"]
deg = np.arange(72) * 5.0
fig, axs = plt.subplots(1, 5, figsize=(20, 3.8), sharey=True)
for ax, lab in zip(axs, labels):
    for j, r in enumerate([r for r in res if r["label"] == lab and "error" not in r]):
        c = f"C{j}"
        ax.plot(deg, r["model_Ot_curve"], c=c, lw=1.5, label=f"idx {r['index']}")
        ax.plot(deg, r["v2_Ot_curve"], c=c, ls=":", lw=1.2)
    ax.axvline(0, c="k", lw=0.5)
    ax.set_title(lab.split(":")[1])
    ax.set_xlabel(r"$\delta$ added to NRSur7dq4 phase (deg)")
    ax.legend(fontsize=7)
ax = axs[4]
for j, r in enumerate([r for r in res if r["label"] == labels[0] and "error" not in r]):
    ax.plot(deg, r["ctrl_self_Ot_curve"], c=f"C{j}", lw=1.5)
    ax.plot(deg, r["ctrl_pi3_Ot_curve"], c=f"C{j}", ls="--", lw=1.2)
ax.axvline(60, c="k", lw=0.5)
ax.set_title("controls (TPHM samples)")
ax.set_xlabel(r"$\delta$ (deg)")
axs[0].set_ylabel(r"time-maximised overlap $O_t$")
fig.tight_layout()
fig.savefig(D + "phase_scan_2026-11-26.png", dpi=110)
print("saved")
