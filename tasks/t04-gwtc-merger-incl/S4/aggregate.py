"""t04 S4: aggregate the S3 chunks with GW231123 from t02, tabulate per event, and plot.

Run from the repo root: pixi run python tasks/t04-gwtc-merger-incl/S4/aggregate.py [CHUNKS_DIR]
Angles: x = |iota(f_ref) - 90 deg| (the input inclination), y = |iota_Q(0) - 90 deg|, degrees.
Smoothing: histogram on [0, 90] deg in BIN-deg bins, Gaussian filter with reflecting edges
(equivalent to a KDE reflected at 0 and 90 deg), bandwidth by Scott's rule per event and axis.
"""
import csv
import glob
import json
import sys

import numpy as np
from scipy.ndimage import gaussian_filter, gaussian_filter1d

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plot_style import apply_style, save

from merger_inclination.coverage import extrapolated
from merger_inclination.params import FIELDS, read_posterior

DATE = "2026-09-27"
CHUNKS = sys.argv[1] if len(sys.argv) > 1 else "data/t04-gwtc-merger-incl/chunks"
SEL = "data/t04-gwtc-merger-incl/selection_2026-09-27.npz"
SEL_CSV = "tasks/t04-gwtc-merger-incl/S2/selection_2026-09-27.csv"
T02 = "data/t02-posterior-inclination/post_2026-09-25.npz"
GW = "GW231123_135430"
GW_PE = ("data/t01-merger-inclination/posterior_samples.h5", "C00:NRSur7dq4")
OUT, DATA_OUT = "tasks/t04-gwtc-merger-incl/S4", "data/t04-gwtc-merger-incl"
EDGE = 20.0      # deg: "within 20 deg of edge-on", as in t02
BIN = 0.25       # deg, smoothing grid
LEVEL = 0.9      # highest-density region of the 2D plot
GW_COLOR, OTHER = "C3", "0.5"


def fold(a):
    return np.abs(np.degrees(a) - 90.0)


def load():
    sel = np.load(SEL)
    info = {r["event"]: r for r in csv.DictReader(open(SEL_CSV)) if r["included"] == "True"}
    C = [np.load(f) for f in sorted(glob.glob(f"{CHUNKS}/chunk_*.npz"))]
    cat = {k: np.concatenate([c[k] for c in C]) for k in
           ("event", "row", "iota_input", "iota_Q0", "M", "q", "failed", "extrapolated")}
    E = {}
    for e in info:
        if e == GW:
            continue
        m = cat["event"] == e
        E[e] = {"x": fold(cat["iota_input"][m]), "y": fold(cat["iota_Q0"][m]),
                "M": cat["M"][m], "failed": cat["failed"][m], "ext": cat["extrapolated"][m]}
    t = np.load(T02)
    gi = sel["gw231123_index"]
    assert np.array_equal(t["index"], np.arange(len(t["index"])))  # t02 rows = posterior rows
    S = read_posterior(*GW_PE)
    E[GW] = {"x": fold(t["iota_input"][gi]), "y": fold(t["iota_Q0"][gi]), "M": t["M"][gi],
             "failed": t["failed"][gi],
             "ext": extrapolated({k: S[k][gi] for k in FIELDS})}
    assert np.allclose(t["iota_input"][gi], S["iota"][gi])  # same samples as the PE file
    n_expected = len(sel["index"])
    return E, info, cat, n_expected


def smooth1d(v):
    v = v[np.isfinite(v)]
    h, edges = np.histogram(v, bins=int(90 / BIN), range=(0, 90), density=True)
    bw = max(1.06 * np.std(v) * len(v) ** -0.2, BIN)  # Scott's rule
    return 0.5 * (edges[1:] + edges[:-1]), gaussian_filter1d(h, bw / BIN, mode="reflect")


def smooth2d(x, y):
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    nb = int(90 / BIN)
    h, xe, ye = np.histogram2d(x, y, bins=nb, range=[[0, 90], [0, 90]], density=True)
    f = len(x) ** (-1 / 6)
    s = [max(np.std(x) * f, BIN) / BIN, max(np.std(y) * f, BIN) / BIN]
    d = gaussian_filter(h, s, mode="reflect")
    z = np.sort(d.ravel())[::-1]
    c = np.cumsum(z) / z.sum()
    level = z[np.searchsorted(c, LEVEL)]
    return 0.5 * (xe[1:] + xe[:-1]), 0.5 * (ye[1:] + ye[:-1]), d.T, level


def interval(v):
    return np.nanpercentile(v, [5, 50, 95])


def table(E, info):
    rows = []
    for e, d in E.items():
        ok = ~d["failed"]
        xi, yi = interval(d["x"][ok]), interval(d["y"][ok])
        rows.append({"event": e, "label": info[e]["label"], "f_ref": info[e]["f_ref"],
                     "M_det_median": f"{np.median(d['M']):.1f}", "n_evaluated": int(ok.sum()),
                     "x_median": f"{xi[1]:.2f}", "x_5": f"{xi[0]:.2f}", "x_95": f"{xi[2]:.2f}",
                     "y_median": f"{yi[1]:.2f}", "y_5": f"{yi[0]:.2f}", "y_95": f"{yi[2]:.2f}",
                     "P_y_lt_20": f"{np.mean(d['y'][ok] < EDGE):.3f}",
                     "P_x_lt_20": f"{np.mean(d['x'][ok] < EDGE):.3f}",
                     "extrapolated_frac": f"{np.mean(d['ext']):.3f}"})
    rows.sort(key=lambda r: float(r["y_median"]))
    with open(f"{OUT}/events_{DATE}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return rows


def hist_plot(E):
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5), dpi=200)
    for ax, norm in zip(axes, ("area", "peak")):
        for e, d in sorted(E.items(), key=lambda kv: kv[0] == GW):
            g, k = smooth1d(d["y"][~d["failed"]])
            if norm == "peak":
                k = k / k.max()
            gw = e == GW
            ax.plot(g, k, color=GW_COLOR if gw else OTHER, lw=2.5 if gw else 0.6,
                    alpha=1 if gw else 0.45, zorder=3 if gw else 1,
                    label="GW231123" if gw else None)
        ax.set_xlim(0, 90)
        ax.set_ylim(0, None)
        ax.set_xlabel(r"$|\iota_Q(0)-90^\circ|\ [{\rm deg}]$", fontsize=16)
        ax.set_ylabel(r"density $[{\rm deg}^{-1}]$" if norm == "area"
                      else r"density / peak density", fontsize=16)
    axes[0].plot([], [], color=OTHER, lw=0.6, label=f"other events ({len(E) - 1})")
    axes[0].legend(fontsize=14, loc="upper right")
    fig.tight_layout(pad=0.5)
    for ext in ("pdf", "png"):
        save(fig, f"{OUT}/hist_{DATE}.{ext}")
    plt.close(fig)


def contour_plot(E):
    fig, ax = plt.subplots(figsize=(7, 7), dpi=200)
    for e, d in sorted(E.items(), key=lambda kv: kv[0] == GW):
        ok = ~d["failed"]
        gx, gy, z, lev = smooth2d(d["x"][ok], d["y"][ok])
        gw = e == GW
        ax.contour(gx, gy, z, levels=[lev], colors=[GW_COLOR if gw else OTHER],
                   linewidths=2.5 if gw else 0.6, alpha=1 if gw else 0.45,
                   zorder=3 if gw else 1)
    ax.plot([0, 90], [0, 90], "k--", lw=1.2, label="no change")
    ax.plot([], [], color=GW_COLOR, lw=2.5, label="GW231123")
    ax.plot([], [], color=OTHER, lw=0.6, label=f"other events ({len(E) - 1})")
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 90)
    ax.set_aspect("equal")
    ax.set_xlabel(r"$|\iota(f_{\rm ref})-90^\circ|\ [{\rm deg}]$", fontsize=16)
    ax.set_ylabel(r"$|\iota_Q(0)-90^\circ|\ [{\rm deg}]$", fontsize=16)
    ax.legend(fontsize=14, loc="upper left")
    fig.tight_layout(pad=0.5)
    for ext in ("pdf", "png"):
        save(fig, f"{OUT}/contours_{DATE}.{ext}")
    plt.close(fig)


def main():
    apply_style()
    E, info, cat, n_expected = load()
    n_fail = int(cat["failed"].sum())
    rows = table(E, info)
    med = sorted(rows, key=lambda r: float(r["y_median"]))
    p20 = sorted(rows, key=lambda r: -float(r["P_y_lt_20"]))
    summary = {
        "events": len(rows), "samples_expected": n_expected, "samples_in_chunks": len(cat["row"]),
        "failed": n_fail,
        "events_below_990": [r["event"] for r in rows if r["n_evaluated"] < 990],
        "GW231123_rank_by_median_y": 1 + [r["event"] for r in med].index(GW),
        "GW231123_rank_by_P_y_lt_20": 1 + [r["event"] for r in p20].index(GW),
        "GW231123": next(r for r in rows if r["event"] == GW),
        "top5_by_median_y": [(r["event"], r["y_median"], r["P_y_lt_20"]) for r in med[:5]],
        "top5_by_P_y_lt_20": [(r["event"], r["P_y_lt_20"], r["y_median"]) for r in p20[:5]],
        "ties_at_GW231123_P": sum(r["P_y_lt_20"] == next(
            q for q in rows if q["event"] == GW)["P_y_lt_20"] for r in rows),
    }
    json.dump(summary, open(f"{OUT}/summary_{DATE}.json", "w"), indent=1)
    np.savez(f"{DATA_OUT}/samples_{DATE}.npz",
             **{f"{e}/{k}": v for e, d in E.items() for k, v in d.items()})
    hist_plot(E)
    contour_plot(E)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
