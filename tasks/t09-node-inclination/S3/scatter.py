"""theta_node and theta_plane against theta_Q, sample by sample (t09 S3).
Run: pixi run python tasks/t09-node-inclination/S3/scatter.py CHUNKDIR OUTDIR DATE"""
import glob, json, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

chunks, out, date = sys.argv[1:4]
sets = {"prior_NRSur7dq4": "NRSur7dq4 prior", "post_NRSur7dq4": "NRSur7dq4 posterior"}
fig, ax = plt.subplots(1, 3, figsize=(15, 4.8))
stats = {}
for k, (s, lab) in enumerate(sets.items()):
    fs = sorted(glob.glob(f"{chunks}/{s}/*.npz"))
    R = {q: np.degrees(np.concatenate([np.load(f)[q] for f in fs]))
         for q in ["theta_Q0", "theta_node0", "theta_plane0"]}
    tq, tn, tp = R["theta_Q0"], R["theta_node0"], R["theta_plane0"]
    ax[k].scatter(tq, tn, s=2, alpha=0.3, c="C0", rasterized=True, label=r"$\theta_{\rm node}$")
    ax[k].scatter(tq, tp, s=2, alpha=0.3, c="C1", rasterized=True, label=r"$\theta_{\rm plane}$")
    ax[k].plot([0, 90], [0, 90], "k--", lw=1)
    ax[k].set(xlim=(0, 90), ylim=(0, 90), xlabel=r"$\theta_Q=|\iota_Q(0)-90^\circ|$ [deg]",
              ylabel="node-based angle [deg]", title=f"{lab} ({len(tq)} samples)")
    ax[k].legend(markerscale=5, loc="lower right")
    stats[s] = {"n": len(tq), "corr_Q_node": float(np.corrcoef(tq, tn)[0, 1]),
                "corr_Q_plane": float(np.corrcoef(tq, tp)[0, 1]),
                "median_abs_Q_minus_plane": float(np.median(abs(tq - tp))),
                "frac_node_below_plane_by_1deg": float(np.mean(tn < tp - 1)),
                "P20": {q: float(np.mean(R[q] < 20)) for q in R}}
    if s.startswith("prior"):
        x = np.linspace(0, 90, 200)
        for v, c, nm in [(tq, "C2", r"$\theta_Q$"), (tp, "C1", r"$\theta_{\rm plane}$"),
                         (tn, "C0", r"$\theta_{\rm node}$")]:
            ax[2].plot(np.sort(v), np.arange(1, len(v) + 1) / len(v), c=c, label=f"prior {nm}")
        ax[2].plot(x, np.sin(np.radians(x)), "k--", lw=1, label=r"isotropic, angle to a plane: $\sin\theta$")
        ax[2].plot(x, 1 - np.cos(np.radians(x)), "k:", lw=1.5, label=r"isotropic, angle to a line: $1-\cos\theta$")
ax[2].set(xlim=(0, 90), ylim=(0, 1), xlabel="angle [deg]", ylabel="cumulative fraction",
          title="prior CDFs vs isotropic")
ax[2].legend(fontsize=8, loc="upper left")
fig.tight_layout()
fig.savefig(f"{out}/theta_node_vs_Q_{date}.png", dpi=150)
json.dump(stats, open(f"{out}/scatter_stats_{date}.json", "w"), indent=1)
print(json.dumps(stats, indent=1))
