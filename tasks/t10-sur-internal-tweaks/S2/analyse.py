"""t10 S2: collect the max-L fits of tweaked NRSur7dq4 models and plot where they lie in iota_Q(t_peak).

Per (sigma, seed) the max-L fit is the best of its starts. Outputs (S2/): summary_<date>.json,
iotaQ_maxL_<date>.png, maxL_whitened_<date>.png, faceon_control_<date>.png, captions written by hand.

Run from the repo root: pixi run python tasks/t10-sur-internal-tweaks/S2/analyse.py
"""
import glob
import json
import sys
import warnings
from collections import defaultdict

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save, SAVE_DPI  # noqa: E402

sys.path.insert(0, "tasks/t10-sur-internal-tweaks/S1")
from tweaked_sur import Tweak, TweakedNRSur  # noqa: E402
from like import Like, evaluate, DT_M, DETS, D_REF  # noqa: E402

warnings.filterwarnings("ignore")
OUT = "tasks/t10-sur-internal-tweaks/S2"
DATE = "2026-12-02"
SIGMAS = [0.02, 0.05, 0.1, 0.2]
COLS = {0.0: "k", 0.02: "C0", 0.05: "C2", 0.1: "C1", 0.2: "C3"}


def chi_p(p):
    q = p["mass_1"] / p["mass_2"]
    a1 = np.hypot(p["spin_1x"], p["spin_1y"])
    a2 = np.hypot(p["spin_2x"], p["spin_2y"])
    return max(a1, (4 + 3 * q) / (4 * q * q + 3 * q) * a2)


def chi_eff(p):
    m1, m2 = p["mass_1"], p["mass_2"]
    return (m1 * p["spin_1z"] + m2 * p["spin_2z"]) / (m1 + m2)


def load():
    # out/: first runs; out_v2/: reruns, with a t_c-phase pre-alignment, of runs whose start had lnL < 150.
    # A rerun counts as one more start of the same (sigma, seed).
    R = [json.load(open(f)) for f in glob.glob("data/t10-sur-internal-tweaks/S2/out/*.json")
         + glob.glob("data/t10-sur-internal-tweaks/S2/out_v2/*.json")]
    groups = defaultdict(list)
    for r in R:
        groups[(r["data"], r["sigma"], r["seed"])].append(r)
    best = {k: max(v, key=lambda r: r["logL"]) for k, v in groups.items()}
    return R, groups, best


def whiten_td(L, Hf, d):
    """Whitened time series (unit-variance noise) of a band-limited FD array on L's band."""
    full = np.zeros(L.n // 2 + 1, complex)
    full[L.sl] = Hf * np.sqrt(L.D[d][1]) * np.sqrt(4 * L.df)
    return np.fft.irfft(full, L.n) * L.n / np.sqrt(2) * 1.0


def main():
    apply_style()
    R, groups, best = load()
    summ = {"n_runs": len(R)}
    base = best.get(("real", 0.0, 0))
    summ["untweaked"] = {"per_start": {r["start"]: dict(logL=r["logL"], iota_Q_peak=r["iota_Q_peak"],
                                                         chi_p=chi_p(r["p"]), chi_eff=chi_eff(r["p"]))
                                       for r in groups[("real", 0.0, 0)]}}
    if base:
        summ["untweaked"]["best"] = dict(logL=base["logL"], iota_Q_peak=base["iota_Q_peak"], start=base["start"])
    rows = {}
    for s in SIGMAS:
        b = [v for (dd, ss, k), v in best.items() if dd == "real" and ss == s]
        if not b:
            continue
        iq = np.array([r["iota_Q_peak"] for r in b])
        dev = np.abs(iq - 90)
        ll = np.array([r["logL"] for r in b])
        nst = [len(groups[("real", s, r["seed"])]) for r in b]
        # do the starts agree? spread of iota_Q among starts within 1 of the best logL
        spread = []
        for r in b:
            g = [x for x in groups[("real", s, r["seed"])] if x["logL"] > r["logL"] - 1]
            spread.append(max(x["iota_Q_peak"] for x in g) - min(x["iota_Q_peak"] for x in g))
        rows[s] = b
        summ[str(s)] = dict(
            n_real=len(b), n_starts_min=int(min(nst)),
            iota_Q_peak_5_50_95=np.percentile(iq, [5, 50, 95]).tolist(),
            dev_median=float(np.median(dev)), frac_dev_gt_20=float(np.mean(dev > 20)),
            frac_dev_gt_30=float(np.mean(dev > 30)), frac_dev_gt_45=float(np.mean(dev > 45)),
            logL_5_50_95=np.percentile(ll, [5, 50, 95]).tolist(),
            dlogL_vs_untweaked_5_50_95=(np.percentile(ll, [5, 50, 95]) - (base["logL"] if base else np.nan)).tolist(),
            start_of_best={st: int(sum(r["start"] == st for r in b)) for st in ("ml", "r2", "r50", "faceon")},
            iota_spread_within_1_of_best_median=float(np.median(spread)),
            chi_p_5_50_95=np.percentile([chi_p(r["p"]) for r in b], [5, 50, 95]).tolist(),
            chi_eff_5_50_95=np.percentile([chi_eff(r["p"]) for r in b], [5, 50, 95]).tolist(),
            Mtot_5_50_95=np.percentile([r["p"]["mass_1"] + r["p"]["mass_2"] for r in b], [5, 50, 95]).tolist())
    inj = {s: [v for (dd, ss, k), v in best.items() if dd == "inj_faceon" and ss == s] for s in (0.0, 0.1)}
    summ["faceon_injection"] = {str(s): dict(n=len(v), iota_Q_peak=[r["iota_Q_peak"] for r in v],
                                             logL=[r["logL"] for r in v],
                                             start_of_best=[r["start"] for r in v]) for s, v in inj.items()}
    print(json.dumps({k: v for k, v in summ.items()}, indent=1, default=float))
    json.dump(summ, open(f"{OUT}/summary_{DATE}.json", "w"), indent=1, default=float)

    # Figure 1: iota_Q(t_peak) of the max-L fits, and logL against iota_Q
    fig, ax = plt.subplots(1, 2, figsize=(15, 5.5), dpi=SAVE_DPI)
    bins = np.arange(0, 181, 5)
    for k, s in enumerate(SIGMAS):
        if s not in rows:
            continue
        iq = [r["iota_Q_peak"] for r in rows[s]]
        ax[0].hist(iq, bins=bins, histtype="step", lw=2, color=COLS[s], label=f"$\\sigma={s}$ ({len(iq)} models)")
        ax[1].scatter(iq, [r["logL"] for r in rows[s]], s=18, color=COLS[s], label=f"$\\sigma={s}$")
    if base:
        for a in ax:
            a.axvline(base["iota_Q_peak"], color="k", lw=1.5, ls="--", label="untweaked NRSur7dq4")
        ax[1].axhline(base["logL"], color="k", lw=0.8, ls=":")
    for a in ax:
        a.axvspan(70, 110, color="0.9", zorder=0)
        a.set_xlim(0, 180)
        a.set_xlabel("$\\iota_Q(t_{\\rm peak})$ of the max-L fit [deg]")
    ax[0].set_ylabel("number of tweaked models")
    ax[1].set_ylabel("max $\\ln\\mathcal{L}$ (likelihood ratio)")
    ax[0].legend(fontsize=10, loc="upper left")
    fig.tight_layout()
    save(fig, f"{OUT}/iotaQ_maxL_{DATE}.png")
    plt.close(fig)

    # Figure 2: whitened max-L waveforms of 10 tweaked models per sigma, with the whitened data
    L = Like()
    t_ms = (L.t_gps - 1384782888.6186) * 1e3
    sel = (t_ms > -250) & (t_ms < 60)
    fig, axs = plt.subplots(len(SIGMAS), 2, figsize=(15, 3.2 * len(SIGMAS)), sharex=True, dpi=SAVE_DPI)
    wd = {d: whiten_td(L, L.D[d][0], d) for d in DETS}
    # unit noise: divide by the std of the whitened data at -5.5 to -1.5 s from the trigger (no signal there)
    tt = L.t_gps - 1384782888.634277
    quiet = (tt > -5.5) & (tt < -1.5)
    norm = {d: np.std(wd[d][quiet]) for d in DETS}
    wd = {d: wd[d] / norm[d] for d in DETS}

    def model_w(r):
        p = dict(r["p"])
        with TweakedNRSur(Tweak(r["sigma"], r["seed"])):
            wf = evaluate(p, model="NRSur7dq4", dt=DT_M)
        H, _ = L.template(dict(p, luminosity_distance=D_REF), wf)
        sc = D_REF / p["luminosity_distance"]
        return {d: whiten_td(L, sc * H[d], d) / norm[d] for d in DETS}
    wb = model_w(base) if base else None
    for i, s in enumerate(SIGMAS):
        for c, d in enumerate(DETS):
            a = axs[i, c]
            a.plot(t_ms[sel], wd[d][sel], color="0.6", lw=0.8, label="whitened data")
            for r in rows.get(s, [])[:10]:
                a.plot(t_ms[sel], model_w(r)[d][sel], color=COLS[s], lw=0.7, alpha=0.8)
            if wb:
                a.plot(t_ms[sel], wb[d][sel], color="k", lw=1.3, label="untweaked max-L")
            a.set_title(f"{d}, $\\sigma={s}$: max-L fits of 10 tweaked models")
            if c == 0:
                a.set_ylabel("whitened strain [noise $\\sigma$]")
    for a in axs[-1]:
        a.set_xlabel("time from GPS 1384782888.6186 [ms]")
    axs[0, 0].legend(fontsize=9, loc="upper left")
    fig.tight_layout()
    save(fig, f"{OUT}/maxL_whitened_{DATE}.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
