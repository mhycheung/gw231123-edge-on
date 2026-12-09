"""t11 S2: KDE versions of the slide histograms.

Boundary treatment. theta = |iota - 90 deg| lies in [0, 90]. The KDE is taken in y = sin(theta) = |cos iota|,
in which an isotropic line of sight is uniform, with reflection at y = 0 and y = 1, and mapped back with the
Jacobian: p(theta) = p_y(sin theta) cos theta. So a density that rails at theta = 0 keeps its full height there,
and every density falls to 0 at theta = 90 deg as cos theta, as it must for an isotropic measure.
For iota in [0, 180] (max-L fits): y = cos(iota) in [-1, 1], reflected at -1 and 1, p(iota) = p_y(cos iota) sin iota.
Bandwidth: Silverman's rule in y, h = 0.9 min(std, IQR/1.34) n_eff^(-1/5).

Control (run first): samples drawn isotropically must give p(theta) = cos(theta) to within 3 %, and samples
piled at theta = 0 (|N(0, 3 deg)|) must keep their height at 0 (KDE(0)/KDE(3 deg) > 0.9).

Run from the repo root: pixi run python tasks/t11-group-meeting-slides/S2/kde_plots.py
"""
import json
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save  # noqa: E402

OUT = "tasks/t11-group-meeting-slides/S2"
DATE = "2026-12-02"
DEG = np.pi / 180
T02 = "data/t02-posterior-inclination"
T05 = "data/t05-other-wf-edge-on"
MODELS = ["IMRPhenomTPHM", "IMRPhenomXO4a", "IMRPhenomXPHM-SpinTaylor", "SEOBNRv5PHM"]
COLOR = {"NRSur7dq4": "k", "IMRPhenomTPHM": "C0", "IMRPhenomXO4a": "C2",
         "IMRPhenomXPHM-SpinTaylor": "C3", "SEOBNRv5PHM": "C4", "prior": "0.55"}


def bandwidth(y, w):
    w = w / w.sum()
    m = np.sum(w * y)
    sd = np.sqrt(np.sum(w * (y - m) ** 2))
    o = np.argsort(y)
    c = np.cumsum(w[o])
    iqr = np.interp(0.75, c, y[o]) - np.interp(0.25, c, y[o])
    neff = 1 / np.sum(w ** 2)
    return 0.9 * min(sd, iqr / 1.34 if iqr > 0 else sd) * neff ** -0.2


def kde_reflect(y, u, lo, hi, w=None):
    """Weighted Gaussian KDE of y on [lo, hi], reflected at both ends, evaluated at u."""
    w = np.ones_like(y) if w is None else np.asarray(w, float)
    h = bandwidth(y, w)
    w = w / w.sum()
    out = np.zeros_like(u)
    for c in (y, 2 * lo - y, 2 * hi - y):
        for i in range(0, len(c), 4000):
            z = (u[:, None] - c[None, i:i + 4000]) / h
            out += np.exp(-0.5 * z ** 2) @ w[i:i + 4000]
    return out / (h * np.sqrt(2 * np.pi))


def kde_theta(theta_deg, grid_deg, w=None):
    """Density per degree of theta = |iota - 90| in [0, 90]."""
    y = np.sin(np.asarray(theta_deg) * DEG)
    return kde_reflect(y, np.sin(grid_deg * DEG), 0.0, 1.0, w) * np.cos(grid_deg * DEG) * DEG


def kde_iota(iota_deg, grid_deg, w=None):
    """Density per degree of iota in [0, 180]."""
    y = np.cos(np.asarray(iota_deg) * DEG)
    return kde_reflect(y, np.cos(grid_deg * DEG), -1.0, 1.0, w) * np.sin(grid_deg * DEG) * DEG


def control():
    rng = np.random.default_rng(0)
    g = np.linspace(0, 90, 181)
    iso = np.degrees(np.arcsin(rng.uniform(0, 1, 200000)))
    k = kde_theta(iso, g)
    err = np.max(np.abs(k[g < 85] / (np.cos(g[g < 85] * DEG) * DEG) - 1))
    pile = np.abs(rng.normal(0, 3, 20000))
    kp = kde_theta(pile, np.array([0.0, 3.0]))
    res = {"isotropic_max_rel_err_below_85deg": float(err), "piled_ratio_0_over_3deg": float(kp[0] / kp[1])}
    assert err < 0.03 and kp[0] / kp[1] > 0.9, res
    # A KDE without the reflection must fail the same test (control of the control).
    y = np.sin(pile * DEG)
    h = bandwidth(y, np.ones_like(y))
    naive = [np.mean(np.exp(-0.5 * ((np.sin(t * DEG) - y) / h) ** 2)) for t in (0.0, 3.0)]
    res["unreflected_ratio_0_over_3deg"] = float(naive[0] / naive[1])
    assert naive[0] / naive[1] < 0.9, res
    return res


def fold(x):
    return np.abs(np.degrees(x) - 90)


def incl_models():
    D = {"NRSur7dq4": dict(np.load(f"{T02}/post_2026-09-25.npz"))}
    D.update({m: dict(np.load(f"{T05}/{m}_2026-11-26.npz")) for m in MODELS})
    D["prior"] = dict(np.load(f"{T02}/prior_2026-09-25.npz"))
    g = np.linspace(0, 90, 361)
    apply_style()
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.5), dpi=200, gridspec_kw={"wspace": 0.15})
    for ax, key, lab in [(axes[0], "iota_input", r"$|\iota - 90^\circ|$ at $f_{\rm ref}$"),
                         (axes[1], "iota_Q0", r"$|\iota_Q(t=0) - 90^\circ|$")]:
        for m, d in D.items():
            a = fold(d[key][~d["failed"]])
            ax.plot(g, kde_theta(a, g), color=COLOR[m], lw=2.0 if m != "prior" else 2.5,
                    ls="--" if m == "prior" else "-", label=m, zorder=1 if m == "prior" else 2)
        ax.set_xlim(0, 90)
        ax.set_ylim(0, None)
        ax.set_xlabel(lab + r"$\ [\mathrm{deg}]$", fontsize=16)
    axes[0].set_ylabel(r"density $[\mathrm{deg}^{-1}]$", fontsize=16)
    axes[1].legend(fontsize=12, loc="upper right")
    fig.subplots_adjust(left=0.07, right=0.98, bottom=0.13, top=0.97)
    axes[1].set_ylabel(r"density $[\mathrm{deg}^{-1}]$", fontsize=16)
    save(fig, f"{OUT}/incl_models_kde_{DATE}.png")
    save(fig, f"{OUT}/incl_models_kde_{DATE}.pdf")
    plt.close(fig)


def iota_maxl():
    sys.path.insert(0, "tasks/t10-sur-internal-tweaks/S2")
    import analyse as A  # noqa: E402
    _, _, best = A.load()
    base = best[("real", 0.0, 0)]
    g = np.linspace(0, 180, 721)
    apply_style()
    fig, ax = plt.subplots(figsize=(10, 6), dpi=200)
    n = {}
    for s in A.SIGMAS:
        iq = np.array([v["iota_Q_peak"] for (dd, ss, _), v in best.items() if dd == "real" and ss == s])
        n[str(s)] = int(len(iq))
        ax.plot(g, kde_iota(iq, g), color=A.COLS[s], lw=2.5, label=f"$\\sigma={s}$ ({len(iq)} models)")
    ax.axvline(base["iota_Q_peak"], color="k", lw=1.5, ls="--", label="untweaked NRSur7dq4")
    ax.set_xlim(0, 180)
    ax.set_ylim(0, None)
    ax.set_xlabel(r"$\iota_Q(t_{\rm peak})$ of the max-L fit [deg]", fontsize=18)
    ax.set_ylabel(r"density $[\mathrm{deg}^{-1}]$", fontsize=18)
    ax.legend(fontsize=14, loc="upper left")
    fig.tight_layout()
    save(fig, f"{OUT}/iotaQ_maxL_kde_{DATE}.png")
    save(fig, f"{OUT}/iotaQ_maxL_kde_{DATE}.pdf")
    plt.close(fig)
    return n


def population():
    Z = np.load("tasks/t08-population-surprise/S3/draws_gwtc5_2026-12-02.npz")
    bins = Z["bins"]
    c = 0.5 * (bins[1:] + bins[:-1])
    g = np.linspace(0, 90, 361)
    apply_style()
    fig, ax = plt.subplots(figsize=(10, 6), dpi=200)
    # Detected population: only its 1-degree histogram (mean over 400 draws) is stored; the KDE treats the
    # bin centres as samples weighted by the histogram.
    ax.plot(g, kde_theta(c, g, w=Z["pred_hist_theta_Q0"]), color="C0", lw=2.5,
            label="detected BBHs at GW231123's mass")
    ax.plot(g, np.cos(g * DEG) * DEG, color="0.5", ls=":", lw=2.5, label="isotropic, no selection")
    ax.plot(g, kde_theta(Z["obs_theta_Q0"] / DEG, g), color="k", lw=2.5, label="GW231123 (population-informed)")
    ax.set_xlim(0, 90)
    ax.set_ylim(0, None)
    ax.set_xlabel(r"$\theta_Q=|\iota_Q(0)-90^\circ|$ [deg]", fontsize=18)
    ax.set_ylabel("probability per degree", fontsize=18)
    ax.legend(fontsize=15, loc="upper right")
    fig.tight_layout()
    save(fig, f"{OUT}/theta_Q_detected_vs_gw231123_kde_gwtc5_{DATE}.png")
    save(fig, f"{OUT}/theta_Q_detected_vs_gw231123_kde_gwtc5_{DATE}.pdf")
    plt.close(fig)


if __name__ == "__main__":
    summ = {"control": control()}
    print(summ, flush=True)
    incl_models()
    summ["iota_maxL_n"] = iota_maxl()
    population()
    json.dump(summ, open(f"{OUT}/kde_plots_{DATE}.json", "w"), indent=1)
    print("done")
