"""t05 S3: h_+ vs h_x of the maximum-likelihood sample of each waveform-model posterior,
each generated with its own model, in the style of arXiv:2607.21834 Fig. 12 (unlensed only).

Run from the repo root (SEOBNRv5PHM needs an environment with pyseobnr, as S2):
  SEOB_PYTHON=... [SEOB_LD_LIBRARY_PATH=... SEOB_LD_PRELOAD=...] \
  pixi run python tasks/t05-other-wf-edge-on/S3/lissajous.py
"""
import sys

import lal
import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from plot_style import apply_style, save

sys.path.insert(0, "tasks/t05-other-wf-edge-on/S2")
import phase_check as pc  # noqa: E402

DATE = "2026-11-26"
OUT = "tasks/t05-other-wf-edge-on/S3"
FS = 8192.0
pc.DT = 1 / FS  # finer sampling than S2 for a smooth curve
WINDOW_MS = (-150.0, 100.0)  # relative to the peak of |h|, as in arXiv:2607.21834 Fig. 12
PANELS = [("NRSur7dq4", "k"), ("IMRPhenomTPHM", "C0"), ("IMRPhenomXO4a", "C2"),
          ("IMRPhenomXPHM-SpinTaylor", "C3"), ("SEOBNRv5PHM", "C4")]
APPROX = {"NRSur7dq4": "NRSur7dq4", "IMRPhenomTPHM": "IMRPhenomTPHM",
          "IMRPhenomXO4a": "IMRPhenomXO4a", "IMRPhenomXPHM-SpinTaylor": "IMRPhenomXPHM"}
DETS = {"H1": "Hanford", "L1": "Livingston"}


def max_l(label):
    """Max-likelihood sample (spins from the sampled angles), its sky angles and wf args."""
    samples, wf_args = pc.pick_samples("C00:" + label)
    p = samples[0]
    with pc.h5py.File(pc.PE, "r") as f:
        s = f["C00:" + label]["posterior_samples"][p["index"]]
        for k in ("ra", "dec", "psi", "geocent_time"):
            p[k] = float(s[k])
    return p, (None if wf_args == "None" else wf_args)


def polarizations(label, p, wf_args):
    if label == "SEOBNRv5PHM":
        res, err = pc.seob_waveforms([p])
        if res is None:
            raise RuntimeError(err)
        hp, hc, epoch = res[0]
    else:
        hp, hc, epoch = pc.lal_td(p, APPROX[label], p["phase"], pc.F_MIN_MODEL, wf_args)
    t = epoch + np.arange(len(hp)) / FS
    amp = np.hypot(hp, hc)
    t_ms = (t - t[np.argmax(amp)]) * 1e3
    m = (t_ms >= WINDOW_MS[0]) & (t_ms <= WINDOW_MS[1])
    scale = amp[m].max()
    return t_ms[m], hp[m] / scale, hc[m] / scale


def projection_angles(p):
    """Slant arctan2(F_x, F_+) of each detector's projection line in the h_+, h_x plane."""
    gmst = lal.GreenwichMeanSiderealTime(lal.LIGOTimeGPS(p["geocent_time"]))
    out = {}
    for d in DETS:
        det = lal.cached_detector_by_prefix[d]
        fp, fx = lal.ComputeDetAMResponse(det.response, p["ra"], p["dec"], p["psi"], gmst)
        out[d] = float(np.arctan2(fx, fp))
    return out


def shade_cmap(base):
    rgb = np.array(mcolors.to_rgb(base))
    return mcolors.LinearSegmentedColormap.from_list("shade", [0.25 * rgb + 0.75, 0.35 * rgb])


def main():
    apply_style()
    fig, axes = plt.subplots(2, 3, figsize=(18, 10.5), dpi=200)
    axes = axes.ravel()
    info = {}
    for ax, (label, color) in zip(axes, PANELS):
        p, wf_args = max_l(label)
        t_ms, hp, hc = polarizations(label, p, wf_args)
        info[label] = {k: p[k] for k in ("index", "log_likelihood", "iota", "theta_jn", "psi")}
        cmap = shade_cmap(color)
        norm = mcolors.Normalize(t_ms.min(), t_ms.max())
        pts = np.array([hp, hc]).T.reshape(-1, 1, 2)
        lc = LineCollection(np.concatenate([pts[:-1], pts[1:]], axis=1), cmap=cmap, norm=norm)
        lc.set_array(t_ms[:-1])
        lc.set_linewidth(1.5)
        lc.set_zorder(3)
        line = ax.add_collection(lc)
        m = 1.08
        ax.set_xlim(-m, m)
        ax.set_ylim(-m, m)
        ax.set_aspect("equal")
        ax.set_xlabel(r"$h_+$", fontsize=16)
        ax.set_ylabel(r"$h_\times$", fontsize=16)
        for d, th in projection_angles(p).items():
            th %= np.pi
            dx, dy = np.cos(th), np.sin(th)
            span = m / max(abs(dx), abs(dy))
            ax.plot([-span * dx, span * dx], [-span * dy, span * dy], color="gray",
                    alpha=0.7, ls="--", lw=1.0, zorder=1)
            rot = np.degrees(th) - (180 if np.degrees(th) > 90 else 0)
            sgn = 1.0 if d == "H1" else -1.0
            perp = np.array([-dy, dx]) * (1 if dx >= 0 else -1)
            ax.text(sgn * 0.68 * span * dx + 0.05 * perp[0], sgn * 0.68 * span * dy + 0.05 * perp[1],
                    DETS[d], color="gray", fontsize=10, rotation=rot, rotation_mode="anchor",
                    ha="center", va="center", zorder=2)
        cbar = fig.colorbar(line, ax=ax, pad=0.02, fraction=0.046)
        cbar.set_label(r"$t - t_{\rm peak}\ [\mathrm{ms}]$", fontsize=14)
        iq = abs(np.degrees(p["iota"]) - 90)
        ax.text(0.97, 0.04, label, color=color, fontsize=14, ha="right", va="bottom",
                transform=ax.transAxes)
        ax.text(0.03, 0.96, rf"$|\iota - 90^\circ| = {iq:.0f}^\circ$ at $f_{{\rm ref}}$",
                fontsize=12, ha="left", va="top", transform=ax.transAxes)
        print(label, info[label], f"|iota-90| at f_ref = {iq:.1f}")
    axes[-1].axis("off")
    fig.subplots_adjust(left=0.05, right=0.97, bottom=0.07, top=0.98, wspace=0.42, hspace=0.18)
    for ext in ("pdf", "png"):
        save(fig, f"{OUT}/hp_hc_maxL_models_{DATE}.{ext}")


if __name__ == "__main__":
    main()
