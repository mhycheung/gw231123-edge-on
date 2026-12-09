"""t07 S1b: precession-frame and coprecessing diagnostics (features.py) of highly precessing SXS
simulations, of NRSur7dq4 at the same parameters, and of the NRSur7dq4 GW231123 max-L waveform.

NRSur at an NR simulation's parameters: NRSur7dq4 cannot start before omega_orb = 0.0161, later
than the SXS reference time, so the spins are read from the SXS horizon data where the
coordinate orbital frequency |r x v|/r^2 reaches OMEGA_REF, and expressed in NRSur's coorbital
frame there (z along r x v, x from the lighter BH B to the heavier A). The coordinate orbital
frequency is gauge-dependent, so this matching is approximate.

Run from the repo root: pixi run python tasks/t07-frame-leeway-pe/S1b/nr_features.py
"""
import json
import sys

import numpy as np
import sxs

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save  # noqa: E402

sys.path.insert(0, "tasks/t07-frame-leeway-pe/S1b")
sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S1")
import flex_plots as t06  # noqa: E402
from features import diagnostics, sxs_from_modes  # noqa: E402

from merger_inclination.waveform import evaluate, load_surrogate  # noqa: E402

DATE = "2026-11-27"
OUT = "tasks/t07-frame-leeway-pe/S1b"
TAG = "3.0.0"
# Largest chi_p at q <= 2.5 in SXS v3.0.0 (all with |chi_1|, |chi_2| ~ 0.95), spread in chi_eff;
# SXS:BBH:4048 is the nearest to the GW231123 max-L intrinsics (q = 1.1, chi_eff ~ 0).
SIMS = ["SXS:BBH:4048", "SXS:BBH:4044", "SXS:BBH:4051", "SXS:BBH:4046", "SXS:BBH:4055",
        "SXS:BBH:4019", "SXS:BBH:4285"]
COMPARE = ["SXS:BBH:4048", "SXS:BBH:4044", "SXS:BBH:4051", "SXS:BBH:4285"]
WINDOW = (-1000.0, 15.0)
OMEGA_REF = 0.02
PANELS = [("beta0", r"$\beta_0$ [deg]"), ("zspeed", r"$\lvert d\hat z/dt\rvert\;[M^{-1}]$"),
          ("A22", r"$\lvert h^{\rm cop}_{22}\rvert\,r/M$"),
          ("r21", r"$\lvert h^{\rm cop}_{21}\rvert/\lvert h^{\rm cop}_{22}\rvert$"),
          ("r33", r"$\lvert h^{\rm cop}_{33}\rvert/\lvert h^{\rm cop}_{22}\rvert$"),
          ("w22", r"$\omega_{22}\;[M^{-1}]$")]
YLIM = {"zspeed": (0, 0.012), "r21": (0, 0.25), "r33": (0, 0.25), "w22": (0, 0.6)}


def finish(d):
    """beta0: angle between zhat(t) and zhat(0); amplitude ratios."""
    z0 = d["zhat"][np.argmin(np.abs(d["t"]))]
    d["beta0"] = np.degrees(np.arccos(np.clip(d["zhat"] @ z0, -1, 1)))
    d["r21"] = d["A21"] / d["A22"]
    d["r33"] = d["A33"] / d["A22"]
    return d


def nrsur_params(sim):
    """(q, chiA, chiB, omega) from the horizons at coordinate orbital frequency OMEGA_REF."""
    A, B = sim.horizons.A, sim.horizons.B
    t = np.asarray(A.time)
    r = np.asarray(A.coord_center_inertial) - np.asarray(B.coord_center_inertial)
    v = np.gradient(r, t, axis=0)
    Om = np.cross(r, v) / np.sum(r * r, axis=1)[:, None]
    i = int(np.argmax(np.linalg.norm(Om, axis=1) >= OMEGA_REF))
    z = Om[i] / np.linalg.norm(Om[i])
    x = r[i] - (r[i] @ z) * z
    x /= np.linalg.norm(x)
    basis = np.vstack([x, np.cross(z, x), z])
    md = sim.metadata
    return (float(md.reference_mass_ratio), basis @ np.asarray(A.chi_inertial)[i],
            basis @ np.asarray(B.chi_inertial)[i], float(np.linalg.norm(Om[i])), float(t[i]))


def main():
    apply_style()
    sur = load_surrogate("NRSur7dq4v2")
    nr, ns, meta = {}, {}, []
    for sid in SIMS:
        sim = sxs.load(sid, tag=TAG)
        md = sim.metadata
        nr[sid] = finish(diagnostics(sim.h, WINDOW))
        q, cA, cB, om, t_h = nrsur_params(sim)
        t, h, _ = sur(q, list(cA), list(cB), dt=0.1, f_low=0, f_ref=om / np.pi,
                      precessing_opts={"return_dynamics": True})
        modes = sorted(h)
        ns[sid] = finish(diagnostics(sxs_from_modes(t, modes, np.stack([h[k] for k in modes], -1)),
                                     WINDOW, t_peak=0.0))
        m = dict(id=sid, location=str(sim.location), q=q, chi_eff=float(md.reference_chi_eff),
                 chi1_ref=list(map(float, md.reference_dimensionless_spin1)),
                 chi2_ref=list(map(float, md.reference_dimensionless_spin2)),
                 nrsur_chiA=cA.tolist(), nrsur_chiB=cB.tolist(), nrsur_omega_ref=om,
                 horizon_time=t_h, nrsur_t_start=float(t[0]))
        meta.append(m)
        print(m, flush=True)
    wf = evaluate(t06.ml_sample())
    ml = finish(diagnostics(sxs_from_modes(wf.t, wf.modes, wf.H), WINDOW, t_peak=0.0))
    np.savez_compressed(f"data/t07-frame-leeway-pe/S1b/nr_features_{DATE}.npz",
                        **{f"{tag}|{k}|{q}": v[q] for tag, D in (("NR", nr), ("NRSur", ns))
                           for k, v in D.items() for q in v if q != "zhat"},
                        **{f"ML|{q}": ml[q] for q in ml if q != "zhat"})
    json.dump(meta, open(f"{OUT}/nr_sims_{DATE}.json", "w"), indent=1)

    # Figure 1: all NR simulations and the NRSur max-L waveform
    fig, axs = plt.subplots(3, 2, figsize=(13, 11), sharex=True, dpi=200)
    cols = plt.cm.viridis(np.linspace(0, 0.9, len(SIMS)))
    for ax, (key, lab) in zip(axs.flat, PANELS):
        for c, sid, m in zip(cols, SIMS, meta):
            ax.plot(nr[sid]["t"], nr[sid][key], color=c, lw=1.0,
                    label=f"{sid[4:]} $q$={m['q']:.1f} $\\chi_{{\\rm eff}}$={m['chi_eff']:+.2f}")
        ax.plot(ml["t"], ml[key], "k--", lw=1.2, label="NRSur7dq4, GW231123 max-L")
        ax.set_ylabel(lab)
        ax.axvline(0, color="grey", ls=":", lw=0.8)
        if key in YLIM:
            ax.set_ylim(*YLIM[key])
    for ax in axs[-1]:
        ax.set_xlabel(r"$t - t_{\rm peak}\;[M]$")
    axs[0, 0].legend(fontsize=9, loc="upper right")
    fig.tight_layout()
    save(fig, f"{OUT}/nr_features_{DATE}.png")

    # Figure 2: NR against NRSur at the same parameters
    fig, axs = plt.subplots(len(PANELS), len(COMPARE), figsize=(16, 16), sharex=True, sharey="row",
                            dpi=200)
    for j, sid in enumerate(COMPARE):
        m = meta[SIMS.index(sid)]
        for i, (key, lab) in enumerate(PANELS):
            ax = axs[i, j]
            ax.plot(nr[sid]["t"], nr[sid][key], "k-", lw=1.0, label="SXS NR")
            ax.plot(ns[sid]["t"], ns[sid][key], "C3--", lw=1.0, label="NRSur7dq4, same parameters")
            ax.axvline(0, color="grey", ls=":", lw=0.8)
            if key in YLIM:
                ax.set_ylim(*YLIM[key])
            if j == 0:
                ax.set_ylabel(lab)
        axs[0, j].set_title(f"{sid}: $q$={m['q']:.1f}, $\\chi_{{\\rm eff}}$={m['chi_eff']:+.2f}",
                            fontsize=12)
        axs[-1, j].set_xlabel(r"$t - t_{\rm peak}\;[M]$")
    axs[0, 0].legend(fontsize=9, loc="upper right")
    fig.tight_layout()
    save(fig, f"{OUT}/nr_vs_nrsur_{DATE}.png")


if __name__ == "__main__":
    main()
