"""t07 S1c: NRSur7dq4's or NRSur7dq4v2's internal quantities for the GW231123 max-L sample and its four nearest
neighbours in log-likelihood (C00:NRSur7dq4 release analysis).

Calls gwsurrogate's dynamics and coorbital surrogates directly, in the order of
PrecessingSurrogate.__call__, and keeps the intermediate arrays:
  y(t) on the dynamics nodes: quaternion q_copr (4), orbital phase phi, chiA_copr (3), chiB_copr (3);
  the nine fitted derivatives at each node: omega, Omega^coorb_{x,y}, dchiA^coorb/dt, dchiB^coorb/dt;
  the coorbital modes and the (2,2), (2,1) datapieces (Re+, Re-, Im+, Im-). For NRSur7dq4v2 each
  datapiece has an inspiral (sd_0) and a ringdown (sd_1) time subdomain, blended with the stored masks
  [arXiv:2609.07873]; both are kept.
Control: the inertial modes rebuilt from these pieces equal gwsurrogate's own output.

Run from the repo root: pixi run python tasks/t07-frame-leeway-pe/S1c/internals.py [NRSur7dq4|NRSur7dq4v2]
"""
import json
import sys

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save, SAVE_DPI  # noqa: E402

from gwsurrogate.precessing_utils import _utils  # noqa: E402
from gwsurrogate.new.precessing_surrogate import (  # noqa: E402
    _eval_scalar_fit, _eval_vector_fit, splinterp_many, normalize_spin,
    coorb_spins_from_copr_spins, inertial_waveform_modes)
from gwsurrogate.new.surrogate import _splinterp_Cwrapper  # noqa: E402
import h5py  # noqa: E402

from merger_inclination.params import read_pe_sample  # noqa: E402
from merger_inclination.waveform import load_surrogate, MTSUN_SI  # noqa: E402

PE = "data/t01-merger-inclination/posterior_samples.h5"
LABEL = "C00:NRSur7dq4"
MODEL = sys.argv[1] if len(sys.argv) > 1 else "NRSur7dq4v2"
N_SAMPLES = 5
OUT = "tasks/t07-frame-leeway-pe/S1c"
DATE = "2026-11-30"
ZOOM = (-600.0, 100.0)
ZOOM2 = (-60.0, 60.0)  # NRSur7dq4v2: around the inspiral/ringdown subdomain overlap
T_PN = -100.0  # spins after this time are PN-extended in the training data [Blackman+ 2017, Sec. III]


def top_samples(n):
    with h5py.File(PE, "r") as f:
        logL = f[LABEL]["posterior_samples"]["log_likelihood"][()]
    idx = np.argsort(logL)[::-1][:n]
    return [read_pe_sample(PE, LABEL, index=int(i)) for i in idx]


def internals(sur, p):
    ps = sur._sur_dimless
    ds, cs = ps.dynamics_sur, ps.coorb_sur
    m1, m2 = p["mass_1"], p["mass_2"]
    q = m1 / m2
    chiA0 = np.array([p["spin_1x"], p["spin_1y"], p["spin_1z"]])
    chiB0 = np.array([p["spin_2x"], p["spin_2y"], p["spin_2z"]])
    fM_ref = p["f_ref"] * (m1 + m2) * MTSUN_SI

    quat, orb, cA, cB, _ = ds(q, chiA0, chiB0, init_orbphase=0.0, init_quat=None,
                              t_ref=None, omega_ref=np.pi * fM_ref, omega_low=None)
    y = np.column_stack([quat.T, orb, cA, cB])  # (n_nodes, 11): the ODE state

    # The nine fitted quantities at each node, evaluated at the state y there.
    # ds.t (233) also holds the RK4 half-step nodes at the start; the output nodes are ps.tds (230).
    k_fit = [int(np.argmin(np.abs(ds.t - t))) for t in ps.tds]
    assert np.allclose(ds.t[k_fit], ps.tds)
    fits = np.zeros((len(ps.tds), 9))
    for i, k in enumerate(k_fit):
        fp = ds._get_fit_params(_utils.get_ds_fit_x(y[i], q))
        d = ds.fit_data[k]
        fits[i, 0] = _eval_scalar_fit(d["omega"], fp, ds._fit_settings)
        fits[i, 1:3] = _eval_vector_fit(d["omega_orb"], 2, fp, ds._fit_settings)
        fits[i, 3:6] = _eval_vector_fit(d["chiA"], 3, fp, ds._fit_settings)
        fits[i, 6:9] = _eval_vector_fit(d["chiB"], 3, fp, ds._fit_settings)

    # Coorbital surrogate, as in PrecessingSurrogate.__call__.
    tc = ps.t_coorb
    cAc = splinterp_many(tc, ps.tds, cA.T).T
    cBc = splinterp_many(tc, ps.tds, cB.T).T
    normalize_spin(cAc, np.linalg.norm(chiA0))
    normalize_spin(cBc, np.linalg.norm(chiB0))
    orbc = _splinterp_Cwrapper(tc, ps.tds, orb)
    quatc = splinterp_many(tc, ps.tds, quat)
    quatc = quatc / np.sqrt((quatc * quatc).sum(0))
    cA_coorb, cB_coorb = coorb_spins_from_copr_spins(cAc, cBc, orbc)
    lmax = cs.ellMax
    h_coorb = cs(q, cA_coorb, cB_coorb, ellMax=lmax)
    h_inert = inertial_waveform_modes(tc, orbc, quatc, h_coorb)
    keys = [f"2_{m}_{p}" for m in (2, 1) for p in ("Re+", "Re-", "Im+", "Im-")]
    split = hasattr(cs, "masks")  # NRSur7dq4v2: inspiral (sd_0) and ringdown (sd_1) subdomains
    pieces, nodes, sub = {}, {}, {}
    for k in keys:
        if split:
            p0 = cs._eval_comp(cs.data[k + "_sd_0"], q, cA_coorb, cB_coorb)
            p1 = cs._eval_comp(cs.data[k + "_sd_1"], q, cA_coorb, cB_coorb)
            pieces[k] = p0 * cs.masks[0] + p1 * cs.masks[1]
            sub[k] = (p0, p1)
            nodes[k] = (tc[cs.data[k + "_sd_0"]["nodeIndices"]], tc[cs.data[k + "_sd_1"]["nodeIndices"]])
        else:
            pieces[k] = cs._eval_comp(cs.data[k], q, cA_coorb, cB_coorb)
            nodes[k] = (tc[cs.data[k]["nodeIndices"]],)
    masks = cs.masks if split else None

    # Control: gwsurrogate's own evaluation on the same grid.
    _, h_ref, _ = ps((q, chiA0, chiB0), fM_ref=fM_ref)
    H_ref = np.array([h_ref[(l, m)] for l in range(2, lmax + 1) for m in range(-l, l + 1)])
    rel = float(np.max(np.abs(h_inert - H_ref)) / np.max(np.abs(H_ref)))

    # Coprecessing z axis in the inertial frame (rotate z by quat): polar angle beta.
    w, x, yq, z = quat
    zx = 2 * (x * z + w * yq)
    zy = 2 * (yq * z - w * x)
    zz = 1 - 2 * (x * x + yq * yq)
    beta = np.degrees(np.arccos(np.clip(zz, -1, 1)))
    alpha = np.degrees(np.unwrap(np.arctan2(zy, zx)))
    return dict(t=ps.tds, y=y, fits=fits, beta=beta, alpha=alpha, tc=tc, orbc=orbc,
                h_coorb=h_coorb, h_inert=h_inert, pieces=pieces, nodes=nodes, sub=sub,
                masks=masks, lmax=lmax,
                rel_err=rel, M=m1 + m2, q=q, chiA0=chiA0, chiB0=chiB0, fM_ref=fM_ref)


def idx(l, m):
    return l * (l + 1) - 4 + m


def vlines(ax, t_ref):
    ax.axvline(0, color="k", ls=":", lw=1)
    ax.axvline(T_PN, color="0.5", ls="--", lw=1)
    ax.axvline(t_ref, color="m", ls="-.", lw=1)


def two_col(nrows, height):
    fig, axes = plt.subplots(nrows, 2, figsize=(15, height), sharex="col", dpi=SAVE_DPI,
                             gridspec_kw=dict(width_ratios=[1.4, 1]))
    return fig, axes


def finish(fig, axes, t_ref, xlabel=r"$t$ [$M$] (0 = peak of $\sum_{\ell m}\lvert h_{\ell m}\rvert^2$)"):
    for ax in axes.flat:
        vlines(ax, t_ref)
    for c in range(axes.shape[1]):
        axes[-1, c].set_xlabel(xlabel)
    axes[0, 0].set_xlim(-4300, 100)
    axes[0, 1].set_xlim(*ZOOM)
    axes[0, 0].set_title(f"{MODEL}: full surrogate length")
    axes[0, 1].set_title(rf"zoom: ${ZOOM[0]:.0f}\,M$ to ${ZOOM[1]:+.0f}\,M$")
    if axes.shape[1] == 3:
        axes[0, 2].set_xlim(*ZOOM2)
        axes[0, 2].set_title(rf"zoom: ${ZOOM2[0]:.0f}\,M$ to ${ZOOM2[1]:+.0f}\,M$ (grey: subdomain overlap)")
    fig.tight_layout()


COMP = ["C0", "C1", "C2", "C3"]


def plot_state(R):
    ml = R[0]
    t_ref = ml["t_ref"]
    fig, axes = two_col(5, 19)
    for k, r in enumerate(R):
        lw, al = (2.0, 1.0) if k == 0 else (0.8, 0.45)
        lab = k == 0
        for c in range(2):
            ax = axes[0, c]
            for j, n in enumerate(["q_0", "q_x", "q_y", "q_z"]):
                ax.plot(r["t"], r["y"][:, j], color=COMP[j], lw=lw, alpha=al,
                        label=rf"${n}$" if lab else None)
            ax = axes[1, c]
            ax.plot(r["t"], r["beta"], color="C0", lw=lw, alpha=al,
                    label=r"$\beta$: polar angle of $\hat z_{\rm copr}$" if lab else None)
            ax = axes[2, c]
            ax.plot(r["t"], r["y"][:, 4], color="k", lw=lw, alpha=al)
            for row, sl, name in [(3, slice(5, 8), "A"), (4, slice(8, 11), "B")]:
                for j, comp in enumerate("xyz"):
                    axes[row, c].plot(r["t"], r["y"][:, sl][:, j], color=COMP[j], lw=lw, alpha=al,
                                      label=rf"$\chi^{{\rm copr}}_{{{name}{comp}}}$" if lab else None)
    axes[0, 0].set_ylabel("coprecessing-frame\nquaternion $\\hat q(t)$")
    axes[1, 0].set_ylabel("tilt of coprecessing\n$\\hat z$ from inertial $\\hat z$ [deg]")
    axes[2, 0].set_ylabel("orbital phase\n$\\varphi(t)$ [rad]")
    axes[3, 0].set_ylabel("spin A (heavier) in\ncoprecessing frame")
    axes[4, 0].set_ylabel("spin B (lighter) in\ncoprecessing frame")
    for r in [0, 3, 4]:
        axes[r, 1].legend(loc="center left", fontsize=11, ncol=1)
    finish(fig, axes, t_ref)
    return fig


def plot_fits(R):
    t_ref = R[0]["t_ref"]
    fig, axes = two_col(4, 16)
    for k, r in enumerate(R):
        lw, al, ms = (1.5, 1.0, 3.5) if k == 0 else (0.7, 0.4, 0)
        lab = k == 0
        F = r["fits"]
        for c in range(2):
            axes[0, c].plot(r["t"], F[:, 0], "k.-", lw=lw, alpha=al, ms=ms)
            for j, comp in enumerate("xy"):
                axes[1, c].plot(r["t"], F[:, 1 + j], ".-", color=COMP[j], lw=lw, alpha=al, ms=ms,
                                label=rf"$\Omega^{{\rm coorb}}_{comp}$" if lab else None)
            for row, off, name in [(2, 3, "A"), (3, 6, "B")]:
                for j, comp in enumerate("xyz"):
                    axes[row, c].plot(r["t"], F[:, off + j], ".-", color=COMP[j], lw=lw, alpha=al,
                                      ms=ms, label=rf"$\dot\chi^{{\rm coorb}}_{{{name}{comp}}}$" if lab else None)
    axes[0, 0].set_yscale("log")
    axes[0, 1].set_yscale("log")
    # Full length: symlog, so that the small inspiral values are visible next to the merger.
    for row in [1, 2, 3]:
        axes[row, 0].set_yscale("symlog", linthresh=1e-4)
    # Zoom: y range from the max-L sample.
    F = R[0]["fits"]
    sel = (R[0]["t"] >= ZOOM[0]) & (R[0]["t"] <= ZOOM[1])
    for row, sl in [(1, slice(1, 3)), (2, slice(3, 6)), (3, slice(6, 9))]:
        a = 1.3 * np.max(np.abs(F[sel, sl]))
        axes[row, 1].set_ylim(-a, a)
    axes[0, 0].set_ylabel("orbital frequency\n$\\omega=d\\varphi/dt$ [rad/$M$]")
    axes[1, 0].set_ylabel("angular velocity of\ncopr. frame, coorbital\ncomponents [rad/$M$]")
    axes[2, 0].set_ylabel("$d\\vec\\chi_A/dt$, coorbital\ncomponents [$1/M$]")
    axes[3, 0].set_ylabel("$d\\vec\\chi_B/dt$, coorbital\ncomponents [$1/M$]")
    for r in [1, 2, 3]:
        axes[r, 1].legend(loc="upper left", fontsize=11)
    finish(fig, axes, t_ref)
    return fig


def plot_coorb(r):
    t_ref = r["t_ref"]
    tc = r["tc"]
    split = r["masks"] is not None
    ncol = 3 if split else 2
    fig, axes = plt.subplots(5, ncol, figsize=(7.5 * ncol, 20), sharex="col", dpi=SAVE_DPI,
                             gridspec_kw=dict(width_ratios=[1.4, 1, 1][:ncol]))
    hc = r["h_coorb"]
    hcop22 = hc[idx(2, 2)] * np.exp(-2j * r["orbc"])
    lmax_modes = [(l, m) for l in range(2, r["lmax"] + 1) for m in range(0, l + 1)]
    cmap = plt.get_cmap("tab20")
    LS = {2: "-", 3: "--", 4: ":", 5: "-."}
    for c in range(ncol):
        ax = axes[0, c]
        ax.plot(tc, hcop22.real, color="C0", lw=1.6, label=r"coprecessing")
        ax.plot(tc, r["h_inert"][idx(2, 2)].real, color="k", lw=0.8, ls="--", label=r"inertial")
        ax.plot(tc, hc[idx(2, 2)].real, color="C3", lw=2.0, label=r"coorbital")
        ax = axes[1, c]
        for n, (l, m) in enumerate(lmax_modes):
            ax.plot(tc, np.abs(hc[idx(l, m)]), color=cmap(n), lw=1.6 if (l, m) == (2, 2) else 1.0,
                    ls=LS[l], label=rf"$({l},{m})$")
        ax.set_yscale("log")
        ax.set_ylim(1e-4, 5)
        ax = axes[2, c]
        for n, (l, m) in enumerate(lmax_modes):
            if (l, m) not in [(2, 2), (2, 1), (3, 3), (3, 2), (4, 4)]:
                continue
            ax.plot(tc, np.unwrap(np.angle(hc[idx(l, m)])), color=cmap(n), lw=1.0,
                    ls=LS[l], label=rf"$({l},{m})$")
        for row, lm in [(3, "2_2"), (4, "2_1")]:
            ax = axes[row, c]
            for j, part in enumerate(["Re+", "Re-", "Im+", "Im-"]):
                key = f"{lm}_{part}"
                ax.plot(tc, r["pieces"][key], color=COMP[j], lw=1.4, label=part)
                if split:
                    # each subdomain's own surrogate, where its blending mask is nonzero
                    for sd, ls in [(0, "--"), (1, ":")]:
                        on = r["masks"][sd] > 0
                        ax.plot(tc[on], r["sub"][key][sd][on], color=COMP[j], lw=1.0, ls=ls)
                for sd, mk in enumerate("os"[:len(r["nodes"][key])]):
                    tn = r["nodes"][key][sd]
                    yn = r["sub"][key][sd] if split else r["pieces"][key]
                    ax.plot(tn, np.interp(tn, tc, yn), mk, color=COMP[j], ms=4, mfc="none")
        if split:
            ov = (r["masks"][0] > 0) & (r["masks"][1] > 0)
            for row in range(5):
                axes[row, c].axvspan(tc[ov][0], tc[ov][-1], color="0.85", zorder=0)
    axes[0, 0].set_ylabel("$\\mathrm{Re}\\,h_{22}\\;r/M$\nin three frames")
    axes[1, 0].set_ylabel("$\\lvert h^{\\rm coorb}_{\\ell m}\\rvert\\;r/M$")
    axes[2, 0].set_ylabel("$\\arg h^{\\rm coorb}_{\\ell m}$ [rad]\n(unwrapped)")
    nl = "o: inspiral nodes, s: ringdown nodes" if split else "o: EIM nodes"
    axes[3, 0].set_ylabel(f"datapieces of $(2,\\pm2)$\n$r/M$ ({nl})")
    axes[4, 0].set_ylabel(f"datapieces of $(2,\\pm1)$\n$r/M$ ({nl})")
    axes[0, 1].legend(loc="upper left", fontsize=11)
    axes[1, 0].legend(loc="upper center", fontsize=10, ncol=6)
    axes[2, 1].legend(loc="lower left", fontsize=11, ncol=2)
    axes[3, 1].legend(loc="upper left", fontsize=11)
    axes[4, 1].legend(loc="upper left", fontsize=11)
    finish(fig, axes, t_ref)
    return fig


def main():
    apply_style()
    sur = load_surrogate(MODEL)
    samples = top_samples(N_SAMPLES)
    R = []
    for p in samples:
        r = internals(sur, p)
        dist = np.linalg.norm(r["y"][:, :4] - np.array([1.0, 0, 0, 0]), axis=1)
        r["t_ref"] = float(r["t"][np.argmin(dist)])
        R.append(r)
    summary = []
    for p, r in zip(samples, R):
        summary.append(dict(index=p["index"], log_likelihood=p["log_likelihood"], q=r["q"],
                            M_det_Msun=r["M"], chiA0=r["chiA0"].tolist(), chiB0=r["chiB0"].tolist(),
                            f_ref_Hz=p["f_ref"], fM_ref=r["fM_ref"], t_ref_M=r["t_ref"],
                            n_dyn_nodes=len(r["t"]), n_coorb_times=len(r["tc"]),
                            control_max_rel_err=r["rel_err"]))
    print(json.dumps(summary, indent=1))
    worst = max(s["control_max_rel_err"] for s in summary)
    assert worst < 1e-10, worst
    with open(f"{OUT}/summary_{MODEL}_{DATE}.json", "w") as fh:
        json.dump(dict(model=MODEL, label=LABEL, samples=summary, control_worst=worst), fh, indent=1)
    save(plot_state(R), f"{OUT}/state_y_{MODEL}_{DATE}.png")
    save(plot_fits(R), f"{OUT}/fitted_derivs_{MODEL}_{DATE}.png")
    save(plot_coorb(R[0]), f"{OUT}/coorbital_modes_{MODEL}_{DATE}.png")


if __name__ == "__main__":
    main()
