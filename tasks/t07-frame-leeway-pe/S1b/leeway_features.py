"""t07 S1b: do the S1 leeway draws keep the features of precessing NR waveforms?

Diagnostics (features.py) of the NRSur7dq4 GW231123 max-L waveform and of leeway draws
(S1/leeway.py), compared with SXS NR and NRSur at the NR parameters (nr_features.py output).
Metrics over [-600, 0] M from the peak:
  frac_dw_neg   fraction of the window where d omega22/dt < 0 (NR: 0);
  t_peak22      time of the maximum of |h^cop_22| (M);
  dbeta0_max    max |beta0 - beta0_base| (deg), against NR - NRSur;
  zspeed_max    max |d zhat/dt| on [-600, -50] M (1/M);
  dphi22_max    max |phase22 - phase22_base| after removing the mean (rad);
  dA22_max      max |A22 / A22_base - 1|.

Run from the repo root: pixi run python tasks/t07-frame-leeway-pe/S1b/leeway_features.py
"""
import json
import sys
from multiprocessing import Pool

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save  # noqa: E402

sys.path.insert(0, "tasks/t07-frame-leeway-pe/S1b")
sys.path.insert(0, "tasks/t07-frame-leeway-pe/S1")
sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S1")
import flex_plots as t06  # noqa: E402
from features import diagnostics, sxs_from_modes  # noqa: E402
from leeway import copr_modes, draw_leeway, leeway_H  # noqa: E402
from nr_features import WINDOW, finish  # noqa: E402

from merger_inclination.waveform import evaluate  # noqa: E402

DATE = "2026-11-27"
OUT = "tasks/t07-frame-leeway-pe/S1b"
N_DRAW = 100
SEED = 2
CASES = [("frame 2 deg", dict(sigma_omega=np.radians(2))),
         ("frame 5 deg", dict(sigma_omega=np.radians(5))),
         ("frame 10 deg", dict(sigma_omega=np.radians(10))),
         ("frame 20 deg", dict(sigma_omega=np.radians(20))),
         ("copr 0.03, 0.1 rad", dict(sigma_A=0.03, sigma_phi=0.1))]
M_WIN = (-600.0, 0.0)
KEYS = ["t", "beta0", "zspeed", "A22", "w22", "r21", "r33"]

_WF = _HCOP = None


def _init():
    global _WF, _HCOP
    _WF = evaluate(t06.ml_sample())
    _HCOP = copr_modes(_WF)


def _diag(H):
    d = finish(diagnostics(sxs_from_modes(_WF.t, _WF.modes, H), WINDOW, t_peak=0.0))
    return {k: d[k] for k in KEYS}


def _one(args):
    om, dA, dp = args
    H, _ = leeway_H(_WF, _HCOP, om, dA, dp)
    return _diag(H)


def _base(_):
    return _diag(_WF.H)


def phase22(d):
    return np.cumsum(d["w22"] * np.gradient(d["t"]))


def metrics(d, base):
    t = d["t"]
    m = (t >= M_WIN[0]) & (t <= M_WIN[1])
    dw = np.gradient(d["w22"], t)[m]
    dphi = phase22(d)[m] - phase22(base)[m]
    return dict(frac_dw_neg=float(np.mean(dw < 0)),
                t_peak22=float(t[np.argmax(np.where(t <= 15, d["A22"], 0))]),
                dbeta0_max=float(np.max(np.abs(d["beta0"][m] - base["beta0"][m]))),
                zspeed_max=float(np.max(d["zspeed"][m & (t <= -50)])),
                dphi22_max=float(np.max(np.abs(dphi - dphi.mean()))),
                dA22_max=float(np.max(np.abs(d["A22"][m] / base["A22"][m] - 1))))


def nr_reference(base):
    """The same metrics for NR against NRSur at the NR parameters, and NR alone."""
    z = np.load(f"data/t07-frame-leeway-pe/S1b/nr_features_{DATE}.npz")
    sims = [m["id"] for m in json.load(open(f"{OUT}/nr_sims_{DATE}.json"))]
    out = {}
    for s in sims:
        tn = z[f"NR|{s}|t"]
        ts = z[f"NRSur|{s}|t"]
        nr = {k: z[f"NR|{s}|{k}"] for k in KEYS if k != "t"}
        ns = {k: np.interp(tn, ts, z[f"NRSur|{s}|{k}"]) for k in KEYS if k != "t"}
        nr["t"] = ns["t"] = tn
        out[s] = dict(nr_vs_nrsur=metrics(nr, ns),
                      nrsur_frac_dw_neg=metrics(ns, ns)["frac_dw_neg"])
    return out, z, sims


def main():
    apply_style()
    rng = np.random.default_rng(SEED)
    draws = {name: [draw_leeway(rng, **kw) for _ in range(N_DRAW)] for name, kw in CASES}
    with Pool(16, initializer=_init) as pool:
        base = pool.map(_base, [0])[0]
        res = {name: pool.map(_one, draws[name]) for name, _ in CASES}
    met = {name: [metrics(d, base) for d in res[name]] for name in res}
    ref, z, sims = nr_reference(base)
    summary = dict(n_draw=N_DRAW, seed=SEED, window_M=M_WIN, base=metrics(base, base), nr=ref,
                   leeway={name: {k: np.percentile([m[k] for m in met[name]], [5, 50, 95]).tolist()
                                  for k in met[name][0]} for name in met})
    for name in met:
        summary["leeway"][name]["frac_draws_any_dw_neg_beyond_base"] = float(np.mean(
            [m["frac_dw_neg"] > summary["base"]["frac_dw_neg"] + 0.01 for m in met[name]]))
    json.dump(summary, open(f"{OUT}/summary_{DATE}.json", "w"), indent=1)
    print(json.dumps(summary["leeway"], indent=1))

    show = ["frame 5 deg", "frame 10 deg", "copr 0.03, 0.1 rad"]
    rows = [("beta0", r"$\beta_0$ [deg]", None), ("zspeed", r"$\lvert d\hat z/dt\rvert\;[M^{-1}]$", (0, 0.012)),
            ("A22", r"$\lvert h^{\rm cop}_{22}\rvert\,r/M$", None), ("w22", r"$\omega_{22}\;[M^{-1}]$", (0, 0.6))]
    fig, axs = plt.subplots(len(rows), len(show), figsize=(16, 13), sharex=True, sharey="row", dpi=200)
    s0 = "SXS:BBH:4048"
    for j, name in enumerate(show):
        for i, (key, lab, yl) in enumerate(rows):
            ax = axs[i, j]
            for d in res[name][:20]:
                ax.plot(d["t"], d[key], color="C0", lw=0.5, alpha=0.5)
            ax.plot(base["t"], base[key], "k-", lw=1.3, label="NRSur max-L, no leeway")
            ax.plot(z[f"NR|{s0}|t"], z[f"NR|{s0}|{key}"], color="C1", lw=1.0,
                    label=f"{s0} (NR, nearest SXS run)")
            ax.axvline(0, color="grey", ls=":", lw=0.8)
            if yl:
                ax.set_ylim(*yl)
            if j == 0:
                ax.set_ylabel(lab)
        axs[0, j].set_title(name, fontsize=12)
        axs[-1, j].set_xlabel(r"$t - t_{\rm peak}\;[M]$")
    axs[0, 0].plot([], [], color="C0", lw=0.8, label="leeway draws (20 of 100)")
    axs[0, 0].legend(fontsize=9, loc="upper left")
    fig.tight_layout()
    save(fig, f"{OUT}/leeway_features_{DATE}.png")


if __name__ == "__main__":
    main()
