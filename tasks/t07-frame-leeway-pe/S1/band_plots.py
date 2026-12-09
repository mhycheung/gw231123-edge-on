"""t07 S1: H1 and L1 waveform of the GW231123 NRSur7dq4 max-L sample with the pointwise band
spanned by draws of the leeway model (leeway.py), and the spread it induces in iota_Q(0).

Everything except the leeway is fixed at the max-L sample of C00:NRSur7dq4 (intrinsics,
line of sight, distance, sky, psi, geocent_time). Leeway node priors: frame rotation vector
N(0, sigma_omega^2) per component at the nodes -300..+40 M (pinned to 0 at -600 M);
coprecessing dA ~ N(0, 0.03^2), dphi ~ N(0, 0.1^2) rad at all six nodes, groups (2,2),
(2,1), (3,3). No calibration correction is applied to the waveform.

Run from the repo root: pixi run python tasks/t07-frame-leeway-pe/S1/band_plots.py
"""
import json
import sys

import h5py
import lal
import numpy as np
from scipy.signal.windows import tukey

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save  # noqa: E402

sys.path.insert(0, "tasks/t07-frame-leeway-pe/S1")
sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S1")
import flex_plots as t06  # noqa: E402
from leeway import (copr_modes, draw_leeway, leeway_H, rotate_vec, with_modes)  # noqa: E402

from merger_inclination.frames import angle_between, angles, line_of_sight  # noqa: E402
from merger_inclination.inclination import z_copr  # noqa: E402
from merger_inclination.waveform import MTSUN_SI, evaluate  # noqa: E402

DATE = "2026-11-27"
OUT = "tasks/t07-frame-leeway-pe/S1"
DATA = "data/t07-frame-leeway-pe"
PE = "data/t01-merger-inclination/posterior_samples.h5"
LABEL = "C00:NRSur7dq4"
SIG_OMEGA_DEG = [2, 5, 10, 20]
SIG_A, SIG_PHI = 0.03, 0.1
N_DRAW = 200
SEED = 1
DETS = ("H1", "L1")
TRIGGER = 1384782888.634277
SEG = (-6.0, 2.0)          # s from the trigger (LVK: 8 s, 2 s post-trigger)
FS_W = 1024.0
BAND = (20.0, 448.0)
TUKEY_ALPHA = 2 * 1.0 / 8.0  # 1 s roll-off on 8 s
WIN_W = (-0.30, 0.08)      # s from geocent_time, whitened plot


def strain_window(wf, p, H):
    _, s = t06.detector_strain(with_modes(wf, H), p, line_of_sight(p["iota"], p["phase"])[None])
    return {d: s[d][0] for d in DETS}


def strain_segment(wf, p, H):
    """Detector strain on the 8 s analysis segment at 1024 Hz; zero outside NRSur's range,
    100 M taper at its start."""
    N = line_of_sight(p["iota"], p["phase"])
    M_s = (p["mass_1"] + p["mass_2"]) * MTSUN_SI
    amp = M_s * lal.C_SI / (p["luminosity_distance"] * 1e6 * lal.PC_SI)
    gps = lal.LIGOTimeGPS(p["geocent_time"])
    gmst = lal.GreenwichMeanSiderealTime(gps)
    n = int((SEG[1] - SEG[0]) * FS_W)
    t_gps = TRIGGER + SEG[0] + np.arange(n) / FS_W
    w = with_modes(wf, H)
    Y = w.ylm_matrix(*angles(N))[0]
    taper = np.clip((wf.t - wf.t[0]) / 100.0, 0, 1)
    taper = 0.5 - 0.5 * np.cos(np.pi * taper)
    out = {}
    for d in DETS:
        det = lal.cached_detector_by_prefix[d]
        fp, fx = lal.ComputeDetAMResponse(det.response, p["ra"], p["dec"], p["psi"], gmst)
        dt = lal.TimeDelayFromEarthCenter(det.location, p["ra"], p["dec"], gps)
        tM = (t_gps - p["geocent_time"] - dt) / M_s
        inside = (tM >= wf.t[0]) & (tM <= wf.t[-1])
        h = np.zeros(n, complex)
        h[inside] = amp * (w.modes_at(tM[inside]) @ Y) * np.interp(tM[inside], wf.t, taper)
        out[d] = fp * h.real - fx * h.imag
    return t_gps, out


def load_psd(d):
    with h5py.File(PE, "r") as f:
        a = f[LABEL]["psds"][d][()]
    return a[:, 0], a[:, 1]


def load_data():
    from gwpy.timeseries import TimeSeries
    t0, t1 = TRIGGER + SEG[0], TRIGGER + SEG[1]
    h1 = TimeSeries.read(f"{DATA}/lvk_h1_subtracted/H1_HOFT_C00_BAYESWAVE_S00-1384782888.gwf",
                         "H1:GDS-CALIB_STRAIN_CLEAN_BAYESWAVE_S00")
    l1 = TimeSeries.read(f"{DATA}/gwosc/L-L1_GWOSC_O4a_4KHZ_R1-1384779776-4096.hdf5",
                         format="hdf5.gwosc").crop(t0 - 20, t1 + 20)
    h1raw = TimeSeries.read(f"{DATA}/gwosc/H-H1_GWOSC_O4a_4KHZ_R1-1384779776-4096.hdf5",
                            format="hdf5.gwosc").crop(t0 - 20, t1 + 20)
    off = TimeSeries.read(f"{DATA}/gwosc/L-L1_GWOSC_O4a_4KHZ_R1-1384779776-4096.hdf5",
                          format="hdf5.gwosc").crop(t0 - 120, t1 - 100)  # off-source control
    out = {}
    n = int((SEG[1] - SEG[0]) * FS_W)
    for k, ts, start in (("H1", h1, t0), ("L1", l1, t0), ("H1_gwosc", h1raw, t0),
                         ("L1_off", off, t0 - 100)):
        r = ts.resample(FS_W)
        i0 = int(round((start - r.t0.value) * FS_W))
        out[k] = np.asarray(r.value[i0:i0 + n])
        assert len(out[k]) == n, (k, len(out[k]))
    return out


class Whitener:
    def __init__(self, d):
        f, S = load_psd(d)
        n = int((SEG[1] - SEG[0]) * FS_W)
        self.freqs = np.fft.rfftfreq(n, 1 / FS_W)
        Si = np.interp(self.freqs, f, S, left=np.inf, right=np.inf)
        mask = (self.freqs >= BAND[0]) & (self.freqs <= BAND[1])
        self.w = np.where(mask, 1 / np.sqrt(Si * FS_W / 2), 0.0)
        self.win = tukey(n, TUKEY_ALPHA)
        self.n = n

    def __call__(self, x):
        return np.fft.irfft(np.fft.rfft(x * self.win) * self.w, self.n)


def band_axes(ax, t, Y, ml, color, label=None, n_single=3):
    lo5, lo25, med, hi75, hi95 = np.percentile(Y, [5, 25, 50, 75, 95], axis=0)
    ax.fill_between(t, lo5, hi95, color=color, alpha=0.25, lw=0, label=label and f"{label}: 5–95\\%")
    ax.fill_between(t, lo25, hi75, color=color, alpha=0.5, lw=0, label=label and "25–75\\%")
    for k in range(n_single):
        ax.plot(t, Y[k], color=color, lw=0.6, alpha=0.9)
    ax.plot(t, ml, color="k", lw=1.4, label="NRSur max-L" if label else None)


def main():
    apply_style()
    p = t06.ml_sample()
    wf = evaluate(p)
    Hcop = copr_modes(wf)
    N = line_of_sight(p["iota"], p["phase"])
    i0 = int(np.argmin(np.abs(wf.t)))
    z0 = z_copr(wf, 0.0)
    iq_ml = float(np.degrees(angle_between(z0, N)))
    rng = np.random.default_rng(SEED)
    H_ml = wf.H

    cases = [(f"frame {s}", dict(sigma_omega=np.radians(s))) for s in SIG_OMEGA_DEG]
    cases += [("copr", dict(sigma_A=SIG_A, sigma_phi=SIG_PHI)),
              ("frame 5 + copr", dict(sigma_omega=np.radians(5), sigma_A=SIG_A, sigma_phi=SIG_PHI)),
              ("frame 10 + copr", dict(sigma_omega=np.radians(10), sigma_A=SIG_A, sigma_phi=SIG_PHI))]
    win, seg, iq = {}, {}, {}
    for name, kw in cases:
        Ws, Ss, Is = {d: [] for d in DETS}, {d: [] for d in DETS}, []
        for _ in range(N_DRAW):
            om, dA, dp = draw_leeway(rng, **kw)
            H, dq = leeway_H(wf, Hcop, om, dA, dp)
            sw = strain_window(wf, p, H)
            _, ss = strain_segment(wf, p, H)
            for d in DETS:
                Ws[d].append(sw[d])
                Ss[d].append(ss[d])
            zq = rotate_vec(dq[:, [i0]], z0[None])[0]
            Is.append(np.degrees(angle_between(zq, N)))
        win[name] = {d: np.array(Ws[d]) for d in DETS}
        seg[name] = {d: np.array(Ss[d]) for d in DETS}
        iq[name] = np.array(Is)
        print(name, "done", flush=True)
    t_ms = np.arange(t06.WINDOW_MS[0], t06.WINDOW_MS[1], 1e3 / t06.FS)
    ml_w = strain_window(wf, p, H_ml)
    t_gps, ml_s = strain_segment(wf, p, H_ml)

    # --- detector strain bands
    colors = {"frame": "C0", "copr": "C1", "both": "C2"}
    for fname, names in (("band_frame", [f"frame {s}" for s in SIG_OMEGA_DEG]),
                         ("band_copr", ["copr", "frame 5 + copr", "frame 10 + copr"])):
        fig, axes = plt.subplots(len(names), 2, figsize=(14, 3.0 * len(names)), sharex=True,
                                 sharey=True, dpi=200)
        for r, name in enumerate(names):
            col = colors["frame"] if name.startswith("frame") and "copr" not in name else (
                colors["copr"] if name == "copr" else colors["both"])
            for c, d in enumerate(DETS):
                ax = axes[r, c]
                band_axes(ax, t_ms, win[name][d] / 1e-21, ml_w[d] / 1e-21, col,
                          label="leeway" if (r == 0 and c == 0) or c == 0 else None)
                ax.axvline(0, color="gray", ls=":", lw=1)
                lab = name.replace("frame ", r"$\sigma_\omega=").replace(" + copr", r"^\circ$ + copr")
                if name.startswith("frame") and "copr" not in name:
                    lab += r"^\circ$"
                if name == "copr":
                    lab = rf"copr: $\sigma_A={SIG_A}$, $\sigma_\phi={SIG_PHI}$ rad"
                ax.text(0.98, 0.95, f"{d}, {lab}", transform=ax.transAxes, ha="right", va="top",
                        fontsize=12)
                if c == 0:
                    ax.set_ylabel(r"$h\ [10^{-21}]$")
            axes[r, 0].legend(loc="upper left", fontsize=10)
        for ax in axes[-1]:
            ax.set_xlabel(r"$t - t_{\rm c}\ [\mathrm{ms}]$")
        fig.subplots_adjust(left=0.07, right=0.98, bottom=0.06, top=0.99, hspace=0.08, wspace=0.05)
        save(fig, f"{OUT}/{fname}_{DATE}.png")
        plt.close(fig)

    # --- whitened, with data
    data = load_data()
    Wt = {d: Whitener(d) for d in DETS}
    tw = t_gps - p["geocent_time"]
    sel = (tw >= WIN_W[0]) & (tw <= WIN_W[1])
    wd = {d: Wt[d](data[d]) for d in DETS}
    wml = {d: Wt[d](ml_s[d]) for d in DETS}
    w_h1_gwosc = Wt["H1"](data["H1_gwosc"])
    w_off = Wt["L1"](data["L1_off"])
    mid = slice(int(2 * FS_W), int(6 * FS_W))
    wnames = ["frame 5", "frame 10", "frame 10 + copr"]
    fig, axes = plt.subplots(len(wnames), 2, figsize=(14, 3.0 * len(wnames)), sharex=True,
                             sharey=True, dpi=200)
    wstats = {}
    for r, name in enumerate(wnames):
        col = colors["both"] if "copr" in name else colors["frame"]
        wstats[name] = {}
        for c, d in enumerate(DETS):
            ax = axes[r, c]
            Yw = np.array([Wt[d](x) for x in seg[name][d]])
            ax.plot(tw[sel] * 1e3, wd[d][sel], color="0.6", lw=0.8, label="data (whitened)")
            band_axes(ax, tw[sel] * 1e3, Yw[:, sel], wml[d][sel], col, label="leeway")
            ax.axvline(0, color="gray", ls=":", lw=1)
            ax.text(0.98, 0.95, f"{d}, " + (r"$\sigma_\omega=" + name.split()[1] + r"^\circ$")
                    + (" + copr" if "copr" in name else ""), transform=ax.transAxes, ha="right",
                    va="top", fontsize=12)
            if c == 0:
                ax.set_ylabel(r"whitened strain [$\sigma_{\rm noise}$]")
            lo, hi = np.percentile(Yw[:, sel], [5, 95], axis=0)
            wstats[name][d] = {"max_half_width_5_95": float(((hi - lo) / 2).max()),
                               "rms_half_width_5_95": float(np.sqrt(np.mean(((hi - lo) / 2) ** 2)))}
        axes[r, 0].legend(loc="upper left", fontsize=10)
    for ax in axes[-1]:
        ax.set_xlabel(r"$t - t_{\rm c}\ [\mathrm{ms}]$")
    fig.subplots_adjust(left=0.07, right=0.98, bottom=0.07, top=0.99, hspace=0.08, wspace=0.05)
    save(fig, f"{OUT}/band_whitened_{DATE}.png")
    plt.close(fig)

    # --- iota_Q(0) spread
    fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
    bins = np.linspace(0, 180, 91)
    for k, s in enumerate(SIG_OMEGA_DEG):
        ax.hist(iq[f"frame {s}"], bins=bins, histtype="step", lw=1.6, color=f"C{k}",
                label=rf"$\sigma_\omega={s}^\circ$")
    ax.axvline(iq_ml, color="k", lw=1.4, label=rf"NRSur max-L, {iq_ml:.1f}$^\circ$")
    ax.axvline(90, color="gray", ls=":", lw=1)
    ax.set_xlim(40, 140)
    ax.set_xlabel(r"$\iota_Q(0)$ [deg]")
    ax.set_ylabel(f"draws (of {N_DRAW})")
    ax.legend(fontsize=11)
    fig.tight_layout()
    save(fig, f"{OUT}/iotaQ_spread_{DATE}.png")
    plt.close(fig)

    info = {
        "label": LABEL, "index": p["index"], "seed": SEED, "n_draw": N_DRAW,
        "iota_Q0_ml_deg": iq_ml,
        "M_det": p["mass_1"] + p["mass_2"],
        "ms_per_M": (p["mass_1"] + p["mass_2"]) * MTSUN_SI * 1e3,
        "iota_Q0_quantiles_5_50_95_deg": {k: np.percentile(v, [5, 50, 95]).tolist()
                                         for k, v in iq.items()},
        "abs_dev_iotaQ0_from_ml_median_deg": {k: float(np.median(np.abs(v - iq_ml)))
                                              for k, v in iq.items()},
        "strain_band_5_95_half_width_at_peak_over_peak": {
            k: {d: float(np.ptp(np.percentile(win[k][d], [5, 95], axis=0)[:, np.argmax(np.abs(ml_w[d]))]) / 2
                         / np.abs(ml_w[d]).max()) for d in DETS} for k in win},
        "whitened_band": wstats,
        "whitened_noise_rms_controls": {
            "L1_offsource_mid4s": float(np.std(w_off[mid])),
            "H1_onsource_mid4s": float(np.std(wd["H1"][mid])),
            "L1_onsource_mid4s": float(np.std(wd["L1"][mid])),
        },
        "whitened_rms_minus2_to_minus1s": {
            "H1_lvk_subtracted": float(np.std(wd["H1"][(tw > -2) & (tw < -1)])),
            "H1_gwosc_unsubtracted": float(np.std(w_h1_gwosc[(tw > -2) & (tw < -1)])),
        },
        "whitened_residual_rms_window": {d: float(np.std((wd[d] - wml[d])[sel])) for d in DETS},
        "whitened_data_rms_window": {d: float(np.std(wd[d][sel])) for d in DETS},
        "whitened_ml_peak": {d: float(np.abs(wml[d]).max()) for d in DETS},
        "whitened_snr_ml_approx": {d: float(np.sqrt(np.sum(wml[d] ** 2))) for d in DETS},
        "whitened_overlap_data_ml": {d: float(np.sum(wd[d] * wml[d]) / np.sqrt(np.sum(wml[d] ** 2)))
                                     for d in DETS},
        "release_snr_ml": {},
    }
    with h5py.File(PE, "r") as f:
        s = f[LABEL]["posterior_samples"][p["index"]]
        for d in DETS:
            info["release_snr_ml"][d] = {"optimal": float(s[f"{d}_optimal_snr"]),
                                         "matched_filter_abs": float(s[f"{d}_matched_filter_abs_snr"])}
    with open(f"{OUT}/summary_{DATE}.json", "w") as fh:
        json.dump(info, fh, indent=1)
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
