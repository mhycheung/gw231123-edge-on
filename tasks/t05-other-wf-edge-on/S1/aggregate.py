"""t05 S1: aggregate the chunks per waveform-model label and plot |iota_Q(t) - 90 deg| bands
for every model, with the t02 NRSur7dq4 posterior and prior for reference.

Run from the repo root: pixi run python tasks/t05-other-wf-edge-on/S1/aggregate.py
"""
import glob
import json

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from plot_style import apply_style, save

DATE = "2026-11-26"
N_SUB = 2000
CHUNKS = "data/t05-other-wf-edge-on/chunks"
DATA_OUT = "data/t05-other-wf-edge-on"
OUT = "tasks/t05-other-wf-edge-on/S1"
T02 = "data/t02-posterior-inclination"
MODELS = ["IMRPhenomTPHM", "IMRPhenomXO4a", "IMRPhenomXPHM-SpinTaylor", "SEOBNRv5PHM"]
COLOR = {"NRSur7dq4": "k", "IMRPhenomTPHM": "C0", "IMRPhenomXO4a": "C2",
         "IMRPhenomXPHM-SpinTaylor": "C3", "SEOBNRv5PHM": "C4", "prior": "C1"}


def aggregate(m):
    parts = [np.load(f) for f in sorted(glob.glob(f"{CHUNKS}/{m}/post_*.npz"))]
    keys = [k for k in parts[0].files if k not in ("T_Q", "T_E", "model")]
    out = {k: np.concatenate([p[k] for p in parts]) for k in keys}
    order = np.argsort(out["index"])
    out = {k: v[order] for k, v in out.items()}
    assert len(out["index"]) == N_SUB and len(np.unique(out["index"])) == N_SUB, m
    out["T_Q"] = parts[0]["T_Q"]
    np.savez(f"{DATA_OUT}/{m}_{DATE}.npz", **out)
    return out


def fold(x):
    return np.abs(np.degrees(x) - 90)


def numbers(d):
    ok = ~d["failed"]
    res = {"n": int(len(ok)), "n_failed": int((~ok).sum())}
    for name, x in [("fref", d["iota_input"]), ("Q0", d["iota_Q0"])]:
        a = fold(x[ok])
        lo, med, hi = np.percentile(a, [5, 50, 95])
        res[name] = {"median": float(med), "lo90": float(lo), "hi90": float(hi),
                     "P_lt10": float(np.mean(a < 10)), "P_lt20": float(np.mean(a < 20))}
    q = np.nanpercentile(fold(d["iota_Q"][ok]), 50, axis=0)
    i = np.nanargmin(np.where(d["T_Q"] <= 20, q, np.inf))
    res["median_min"] = {"value": float(q[i]), "t_M": float(d["T_Q"][i])}
    return res


def plot(D):
    fig, axes = plt.subplots(1, 3, figsize=(18, 6), dpi=200,
                             gridspec_kw={"width_ratios": [2, 1.2, 1.1], "wspace": 0.08})
    for ax, (x0, x1) in zip(axes[:2], [(-4300, 100), (-250, 50)]):
        for m, d in D.items():
            ok = ~d["failed"]
            q = np.nanpercentile(fold(d["iota_Q"][ok]), [16, 50, 84], axis=0)
            ls = "--" if m == "prior" else "-"
            if m in ("NRSur7dq4", "prior"):
                ax.fill_between(d["T_Q"], q[0], q[2], color=COLOR[m], alpha=0.12, lw=0)
            ax.plot(d["T_Q"], q[1], color=COLOR[m], ls=ls, lw=2.0)
        ax.set_xlim(x0, x1)
        ax.set_ylim(0, 90)
        ax.set_xlabel(r"$t/M$", fontsize=16)
    axes[1].set_yticklabels([])
    # median |iota - 90| at f_ref per model, as short bars at the left edge
    for m, d in D.items():
        if m == "prior":
            continue
        med = np.median(fold(d["iota_input"]))
        axes[0].plot([-4300, -4200], [med] * 2, color=COLOR[m], lw=4)
    axes[0].set_ylabel(r"$|\iota_Q - 90^\circ|\ [\mathrm{deg}]$", fontsize=16)
    # cumulative distributions at t = 0
    ax = axes[2]
    for m, d in D.items():
        a = np.sort(fold(d["iota_Q0"][~d["failed"]]))
        ax.plot(a, np.arange(1, len(a) + 1) / len(a), color=COLOR[m],
                ls="--" if m == "prior" else "-", lw=2.0)
    ax.axvline(20, color="gray", lw=0.8, ls=":")
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 1)
    ax.set_xlabel(r"$|\iota_Q(t=0) - 90^\circ|\ [\mathrm{deg}]$", fontsize=16)
    ax.set_ylabel("cumulative fraction", fontsize=16)
    ax.yaxis.set_label_position("right")
    ax.yaxis.tick_right()
    handles = [Line2D([], [], color=COLOR[m], lw=2, ls="--" if m == "prior" else "-",
                      label=(m + " (NRSur7dq4 PE)" if m == "prior" else m))
               for m in D]
    handles.append(Patch(color="k", alpha=0.12, label="68\\,\\% (NRSur7dq4, prior)"))
    axes[1].legend(handles=handles, fontsize=11, loc="upper left")
    fig.subplots_adjust(left=0.05, right=0.95, bottom=0.12, top=0.97)
    for ext in ("pdf", "png"):
        save(fig, f"{OUT}/folded_bands_models_{DATE}.{ext}")
    plt.close(fig)


def density_plot(D):
    """Posterior densities of |iota - 90 deg| at f_ref (as sampled) and of |iota_Q(0) - 90 deg|."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.5), sharey=True, dpi=200,
                             gridspec_kw={"wspace": 0.05})
    bins = np.linspace(0, 90, 46)
    for ax, key, lab in [(axes[0], "iota_input", r"$|\iota - 90^\circ|$ at $f_{\rm ref}$"),
                         (axes[1], "iota_Q0", r"$|\iota_Q(t=0) - 90^\circ|$")]:
        for m, d in D.items():
            a = fold(d[key][~d["failed"]])
            ls = "--" if m == "prior" else "-"
            ax.hist(a, bins=bins, density=True, histtype="step", color=COLOR[m], ls=ls, lw=2.0,
                    label=(m + " (NRSur7dq4 PE)" if m == "prior" else m))
        ax.set_xlim(0, 90)
        ax.set_xlabel(lab + r"$\ [\mathrm{deg}]$", fontsize=16)
    axes[0].set_ylabel(r"density $[\mathrm{deg}^{-1}]$", fontsize=16)
    axes[1].legend(fontsize=12, loc="upper right")
    fig.subplots_adjust(left=0.07, right=0.98, bottom=0.13, top=0.97)
    for ext in ("pdf", "png"):
        save(fig, f"{OUT}/folded_density_models_{DATE}.{ext}")
    plt.close(fig)


if __name__ == "__main__":
    apply_style()
    D = {"NRSur7dq4": dict(np.load(f"{T02}/post_2026-09-25.npz"))}
    D.update({m: aggregate(m) for m in MODELS})
    D["prior"] = dict(np.load(f"{T02}/prior_2026-09-25.npz"))
    summary = {m: numbers(d) for m, d in D.items()}
    with open(f"{OUT}/summary_{DATE}.json", "w") as f:
        json.dump(summary, f, indent=1)
    for m, s in summary.items():
        print(f"{m:26s} n={s['n']} failed={s['n_failed']} "
              f"fref med={s['fref']['median']:.1f} P20={s['fref']['P_lt20']:.3f} | "
              f"t=0 med={s['Q0']['median']:.1f} [{s['Q0']['lo90']:.1f},{s['Q0']['hi90']:.1f}] "
              f"P10={s['Q0']['P_lt10']:.3f} P20={s['Q0']['P_lt20']:.3f} | "
              f"min med {s['median_min']['value']:.1f} at {s['median_min']['t_M']:.0f}M")
    plot(D)
    density_plot(D)
