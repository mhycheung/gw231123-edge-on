"""t10 S1: what the tweaks do to NRSur7dq4's internal fits and to the waveform, at the GW231123 max-L sample.

For each width sigma in SIGMAS, N_DRAW tweak realizations (seeds 1..N_DRAW). Per draw: the dynamics
state y(t) (coprecessing quaternion, orbital phase, spins), the nine fitted derivatives at each output
dynamics node evaluated as the tweaked model evaluates them, the coorbital (2,2) and (2,1) modes, and
the H1/L1 strain at the max-L extrinsic parameters. Controls run first (zero tweak exact; a low-spin
binary is untouched at any sigma).

Run from the repo root: pixi run python tasks/t10-sur-internal-tweaks/S1/plot_tweaks.py
"""
import json
import sys
import warnings

import numpy as np
from scipy.signal import find_peaks

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save, SAVE_DPI  # noqa: E402

sys.path.insert(0, "tasks/t10-sur-internal-tweaks/S1")
from tweaked_sur import Tweak, TweakedNRSur, displace  # noqa: E402
from like import Like, read_sample, iota_Q_peak, DT_M, DETS  # noqa: E402

from gwsurrogate.precessing_utils import _utils  # noqa: E402
from gwsurrogate.new.precessing_surrogate import (  # noqa: E402
    splinterp_many, normalize_spin, coorb_spins_from_copr_spins)
from gwsurrogate.new.surrogate import _splinterp_Cwrapper  # noqa: E402

from merger_inclination.frames import quat_rotate_z, angle_between  # noqa: E402
from merger_inclination.waveform import MTSUN_SI, evaluate, load_surrogate  # noqa: E402

warnings.filterwarnings("ignore", message="Spin magnitude")
OUT = "tasks/t10-sur-internal-tweaks/S1"
DATE = "2026-12-02"
SIGMAS = [0.02, 0.05, 0.1, 0.2]
MAX_SEED = 400
N_DRAW = 40
N_SHOW = 12
COLS = {0.02: "C0", 0.05: "C2", 0.1: "C1", 0.2: "C3"}


def internals(p, tw=None):
    """Internal quantities of (tweaked) NRSur7dq4 at sample p."""
    sur = load_surrogate("NRSur7dq4")
    ps = sur._sur_dimless
    ds, cs = ps.dynamics_sur, ps.coorb_sur
    m1, m2 = p["mass_1"], p["mass_2"]
    q = m1 / m2
    chiA0 = np.array([p["spin_1x"], p["spin_1y"], p["spin_1z"]])
    chiB0 = np.array([p["spin_2x"], p["spin_2y"], p["spin_2z"]])
    fM_ref = p["f_ref"] * (m1 + m2) * MTSUN_SI
    quat, orb, cA, cB, _ = ds(q, chiA0, chiB0, init_orbphase=0.0, init_quat=None,
                              t_ref=None, omega_ref=np.pi * fM_ref, omega_low=None)
    y = np.column_stack([quat.T, orb, cA, cB])
    k_fit = [int(np.argmin(np.abs(ds.t - t))) for t in ps.tds]
    fits = np.zeros((len(ps.tds), 9))
    for i, k in enumerate(k_fit):
        x = np.asarray(_utils.get_ds_fit_x(y[i], q), float)
        fs = ds._fit_settings
        bat = ds.fit_data_batch[k]

        def fp(g):
            return ds._get_fit_params(x if tw is None else displace(x.copy(), tw.d_dyn[g][k]))
        ev = lambda j, f: _utils.eval_fit(bat[j][0], bat[j][1], f, *fs)  # noqa: E731
        fO, fw, fA, fB = fp("Omega"), fp("omega"), fp("chiA"), fp("chiB")
        fits[i] = [ev(2, fw), ev(0, fO), ev(1, fO), ev(3, fA), ev(4, fA), ev(5, fA),
                   ev(6, fB), ev(7, fB), ev(8, fB)]
    tc = ps.t_coorb
    cAc = splinterp_many(tc, ps.tds, cA.T).T
    cBc = splinterp_many(tc, ps.tds, cB.T).T
    normalize_spin(cAc, np.linalg.norm(chiA0))
    normalize_spin(cBc, np.linalg.norm(chiB0))
    orbc = _splinterp_Cwrapper(tc, ps.tds, orb)
    cA_co, cB_co = coorb_spins_from_copr_spins(cAc, cBc, orbc)
    h_co = cs(q, cA_co, cB_co, ellMax=4)
    zc = quat_rotate_z(quat)
    beta = np.degrees(np.arccos(np.clip(zc[:, 2], -1, 1)))
    return dict(t=ps.tds, y=y, fits=fits, beta=beta, zc=zc, tc=tc, orbc=orbc,
                h22=h_co[4 + 2], h21=h_co[4 + 1], h33=h_co[12 - 4 + 3])


def draw(p, sigma, seed):
    tw = TweakedNRSur(Tweak(sigma, seed))
    with tw:
        I = internals(p, tw)
        wf = evaluate(p, model="NRSur7dq4", dt=DT_M)
    return I, wf


def features(I):
    """Qualitative features of the untweaked model at the max-L sample, over the window where the tweak acts:
    fitted omega strictly increasing on [-1000, 0] M; one peak (prominence 1% of the maximum) of
    |h22^coorb| on [-1000, +20] M. omega_monotonic_full (whole surrogate) is reported only: untweaked
    NRSur7dq4 breaks it before -2800 M for 15 of 30 random GW231123 posterior samples."""
    t, om = I["t"], I["fits"][:, 0]
    w1 = (t >= -1000) & (t <= 0)
    mono = bool(np.all(np.diff(om[w1]) > 0))
    mono_full = bool(np.all(np.diff(om[t <= 0]) > 0))
    a = np.abs(I["h22"])
    w = (I["tc"] > -1000) & (I["tc"] < 20)
    pk, _ = find_peaks(a[w], prominence=0.01 * a.max())
    return {"omega_monotonic": mono, "n_peaks_h22": int(len(pk)), "omega_monotonic_full": mono_full,
            "accept": bool(mono and len(pk) == 1)}


def controls(p):
    I0 = internals(p)
    with TweakedNRSur(Tweak(0.0, 1)) as tw:
        Iz = internals(p, tw)
    ok0 = np.array_equal(I0["fits"], Iz["fits"]) and np.array_equal(I0["h22"], Iz["h22"])
    plo = dict(p)
    for k in ["spin_1x", "spin_1y", "spin_1z", "spin_2x", "spin_2y", "spin_2z"]:
        plo[k] = p[k] * 0.3 / 0.99
    w0 = evaluate(plo, model="NRSur7dq4", dt=DT_M)
    with TweakedNRSur(Tweak(0.1, 7)):
        w1 = evaluate(plo, model="NRSur7dq4", dt=DT_M)
    oklo = np.array_equal(w0.H, w1.H)
    # must-fail: the same tweak at the max-L spins does change the waveform
    wm0 = evaluate(p, model="NRSur7dq4", dt=DT_M)
    with TweakedNRSur(Tweak(0.1, 7)):
        wm1 = evaluate(p, model="NRSur7dq4", dt=DT_M)
    changed = float(np.max(np.abs(wm1.H - wm0.H)) / np.max(np.abs(wm0.H)))
    return {"zero_tweak_exact": bool(ok0), "low_spin_untouched": bool(oklo),
            "high_spin_changed_max_rel": changed, "pass": bool(ok0 and oklo and changed > 1e-3)}


def match(L, H1, H2):
    """Network match maximised over a common time shift and an overall phase."""
    n = L.n
    num = np.zeros(n, complex)
    n1 = n2 = 0.0
    for d in DETS:
        w = L.D[d][1]
        full = np.zeros(n // 2 + 1, complex)
        full[L.sl] = H1[d] * np.conj(H2[d]) * w
        num += np.fft.ifft(np.concatenate([full, np.zeros(n - len(full))])) * n
        n1 += np.sum(np.abs(H1[d]) ** 2 * w)
        n2 += np.sum(np.abs(H2[d]) ** 2 * w)
    return float(np.max(np.abs(num)) / np.sqrt(n1 * n2))


def plot_internals(I0, D, zoom, fname):
    rows = [("fitted orbital frequency\n$\\omega$ [$1/M$]", lambda I: (I["t"], I["fits"][:, 0])),
            ("fitted precession rate\n$\\lvert\\Omega^{\\rm coorb}\\rvert$ [$1/M$]",
             lambda I: (I["t"], np.hypot(I["fits"][:, 1], I["fits"][:, 2]))),
            ("polar angle $\\beta$ of the\ncoprecessing axis [deg]", lambda I: (I["t"], I["beta"])),
            ("$\\chi_A\\cdot\\hat z_{\\rm copr}$", lambda I: (I["t"], I["y"][:, 7])),
            ("$\\chi_B\\cdot\\hat z_{\\rm copr}$", lambda I: (I["t"], I["y"][:, 10])),
            ("$\\lvert h^{\\rm coorb}_{22}\\rvert$", lambda I: (I["tc"], np.abs(I["h22"]))),
            ("$\\lvert h^{\\rm coorb}_{21}\\rvert$", lambda I: (I["tc"], np.abs(I["h21"]))),
            ("$\\lvert h^{\\rm coorb}_{33}\\rvert$", lambda I: (I["tc"], np.abs(I["h33"])))]
    fig, axes = plt.subplots(len(rows), len(SIGMAS), figsize=(20, 2.4 * len(rows)), sharex=True, dpi=SAVE_DPI)
    for c, s in enumerate(SIGMAS):
        for r, (lab, fn) in enumerate(rows):
            ax = axes[r, c]
            for I in D[s][:N_SHOW]:
                x, yv = fn(I)
                ax.plot(x, yv, color=COLS[s], lw=0.7, alpha=0.7)
            x, yv = fn(I0)
            ax.plot(x, yv, color="k", lw=1.3)
            ax.set_xlim(*zoom)
            sel = (x > zoom[0]) & (x < zoom[1])
            allv = np.concatenate([fn(I)[1][(fn(I)[0] > zoom[0]) & (fn(I)[0] < zoom[1])] for I in D[s][:N_SHOW]] + [yv[sel]])
            lo, hi = np.min(allv), np.max(allv)
            ax.set_ylim(lo - 0.05 * (hi - lo), hi + 0.05 * (hi - lo))
            ax.axvline(0, color="0.5", ls=":", lw=1)
            if c == 0:
                ax.set_ylabel(lab)
        axes[0, c].set_title(f"$\\sigma={s}$: NRSur7dq4 (black), {N_SHOW} tweaks")
        axes[-1, c].set_xlabel("$t$ [$M$] (0 = NRSur7dq4 peak)")
    fig.tight_layout()
    save(fig, f"{OUT}/{fname}")
    plt.close(fig)


def plot_strain(L, p, wf0, W, fname):
    t_ms = (L.t_gps - p["geocent_time"]) * 1e3
    sel = (t_ms > -150) & (t_ms < 60)
    M_s = (p["mass_1"] + p["mass_2"]) * MTSUN_SI

    def td(wf):
        H, _ = L.template(dict(p, luminosity_distance=p["luminosity_distance"]), wf)
        return H
    fig, axes = plt.subplots(len(SIGMAS), 2, figsize=(15, 3.2 * len(SIGMAS)), sharex=True, dpi=SAVE_DPI)
    from like import load_data_fd  # noqa
    for c, d in enumerate(DETS):
        H0 = strain_td(L, p, wf0, d)
        for r, s in enumerate(SIGMAS):
            ax = axes[r, c]
            Y = np.array([strain_td(L, p, w, d) for w in W[s]])
            lo, hi = np.percentile(Y, [5, 95], axis=0)
            ax.fill_between(t_ms[sel], lo[sel] * 1e21, hi[sel] * 1e21, color=COLS[s], alpha=0.3, lw=0,
                            label=f"5–95\\% of {N_DRAW} tweaks")
            for y in Y[:3]:
                ax.plot(t_ms[sel], y[sel] * 1e21, color=COLS[s], lw=0.7)
            ax.plot(t_ms[sel], H0[sel] * 1e21, color="k", lw=1.3, label="NRSur7dq4")
            ax.set_title(f"{d}, $\\sigma={s}$")
            if c == 0:
                ax.set_ylabel("strain [$10^{-21}$]")
        axes[-1, c].set_xlabel("$t-t_c$ [ms] (geocentre, max-L sample)")
    axes[0, 0].legend(loc="upper left", fontsize=10)
    fig.tight_layout()
    save(fig, f"{OUT}/{fname}")
    plt.close(fig)


def strain_td(L, p, wf, d):
    """Detector strain in the time domain (no window), as in like.Like.template, at the sample's distance."""
    import lal
    from scipy.interpolate import CubicSpline
    from merger_inclination.frames import angles, line_of_sight
    from merger_inclination.waveform import sYlm
    M_s = (p["mass_1"] + p["mass_2"]) * MTSUN_SI
    amp = M_s * lal.C_SI / (p["luminosity_distance"] * 1e6 * lal.PC_SI)
    th, ph = angles(line_of_sight(p["iota"], p["phase"]))
    Y = np.array([sYlm(-2, l, m, th, ph) for l, m in wf.modes])
    spl = CubicSpline(wf.t, wf.H @ Y)
    gps = lal.LIGOTimeGPS(p["geocent_time"])
    gmst = lal.GreenwichMeanSiderealTime(gps)
    det = lal.cached_detector_by_prefix[d]
    fp, fx = lal.ComputeDetAMResponse(det.response, p["ra"], p["dec"], p["psi"], gmst)
    dt = lal.TimeDelayFromEarthCenter(det.location, p["ra"], p["dec"], gps)
    tM = np.clip((L.t_gps - p["geocent_time"] - dt) / M_s, wf.t[0], wf.t[-1])
    h = amp * spl(tM)
    return fp * h.real - fx * h.imag


def main():
    apply_style()
    p = read_sample()
    ctl = controls(p)
    print("controls", ctl, flush=True)
    assert ctl["pass"], ctl
    L = Like()
    I0 = internals(p)
    wf0 = evaluate(p, model="NRSur7dq4", dt=DT_M)
    H0, _ = L.template(p, wf0)
    iq0 = iota_Q_peak(wf0, p)
    D, W, summ = {}, {}, {"controls": ctl, "untweaked": {"iota_Q_peak": iq0, "features": features(I0)}}
    for s in SIGMAS:
        D[s], W[s], rows = [], [], []
        rejected = []
        for seed in range(1, MAX_SEED + 1):
            if len(D[s]) == N_DRAW:
                break
            I, wf = draw(p, s, seed)
            f = features(I)
            if not f["accept"]:
                rejected.append(dict(seed=seed, **f))
                continue
            D[s].append(I)
            W[s].append(wf)
            H, _ = L.template(p, wf)
            iq = iota_Q_peak(wf, p)
            rows.append(dict(seed=seed, match=match(L, H, H0), iota_Q_peak=iq[0], t_peak=iq[1], **f,
                             dbeta_peak=float(np.interp(0, I["t"], I["beta"]) - np.interp(0, I0["t"], I0["beta"]))))
        summ[str(s)] = {
            "draws": rows,
            "accepted_seeds": [r["seed"] for r in rows],
            "rejected": rejected,
            "acceptance": len(rows) / (len(rows) + len(rejected)),
            "median_mismatch": float(np.median([1 - r["match"] for r in rows])),
            "mismatch_5_95": np.percentile([1 - r["match"] for r in rows], [5, 95]).tolist(),
            "frac_omega_monotonic_full": float(np.mean([r["omega_monotonic_full"] for r in rows])),
            "iota_Q_peak_fixed_params_5_50_95": np.percentile([r["iota_Q_peak"] for r in rows], [5, 50, 95]).tolist(),
        }
        print(s, {k: v for k, v in summ[str(s)].items() if k not in ("draws", "rejected")}, flush=True)
    plot_internals(I0, D, (-4300, 100), f"tweaked_internals_full_{DATE}")
    plot_internals(I0, D, (-600, 80), f"tweaked_internals_zoom_{DATE}")
    plot_strain(L, p, wf0, W, f"tweaked_strain_{DATE}")
    with open(f"{OUT}/summary_{DATE}.json", "w") as fh:
        json.dump(summ, fh, indent=1)


if __name__ == "__main__":
    main()
