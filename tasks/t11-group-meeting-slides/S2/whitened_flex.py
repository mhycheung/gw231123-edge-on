"""t11 S2: whitened version of t06 S3 (equal-prior-volume bands of |cos iota_Q(0)|, max-L side), for a slide.

Same draws as t06 S2/S3 (seed 0, 60 lines of sight per band, iota_Q(0) < 90 deg, all other parameters at the
C00:NRSur7dq4 max-L sample). Each H1, L1 strain is whitened with the release PSD of C00:NRSur7dq4 (20-448 Hz,
Tukey taper on [-1500, 300] ms), in units of the standard deviation of whitened Gaussian noise of that PSD
(measured on a simulated noise realisation passed through the same filter). Within each band every draw is
aligned in time and phase to the band's medoid by maximising the white overlap of the whitened strains (a
PSD-weighted overlap), as in t06 S3, then divided by its own peak network whitened amplitude.

Run from the repo root: pixi run python tasks/t11-group-meeting-slides/S2/whitened_flex.py
"""
import json
import sys

import h5py
import numpy as np
from scipy.signal.windows import tukey

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import apply_style, save  # noqa: E402

sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S1")
sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S2")
sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S3")
import flex_plots as fp  # noqa: E402
import signed_bands as sb  # noqa: E402
import aligned_bands as ab  # noqa: E402
from merger_inclination.inclination import z_copr  # noqa: E402
from merger_inclination.waveform import evaluate  # noqa: E402

OUT = "tasks/t11-group-meeting-slides/S2"
DATE = "2026-12-02"
FS = 4096.0
WIN_MS = (-1500.0, 300.0)
BAND = (20.0, 448.0)
PLOT_MS = (-200.0, 60.0)
PE = "data/t01-merger-inclination/posterior_samples.h5"
DETS = fp.DETS


def whitener(n):
    f = np.fft.rfftfreq(n, 1 / FS)
    m = (f >= BAND[0]) & (f <= BAND[1])
    w = tukey(n, 0.2)
    filt = {}
    with h5py.File(PE, "r") as fh:
        for d in DETS:
            a = fh["C00:NRSur7dq4"]["psds"][d][()]
            S = np.interp(f, a[:, 0], a[:, 1])
            filt[d] = np.where(m, 1 / np.sqrt(np.where(m, S, 1.0)), 0.0)
    # Unit: std of whitened noise. Coloured Gaussian noise of PSD S (one-sided): X_k ~ N(0, S n fs / 4) per
    # real and imaginary part; whitening gives a stationary series whose std is measured away from the taper.
    rng = np.random.default_rng(1)
    unit = {}
    for d in DETS:
        with h5py.File(PE, "r") as fh:
            a = fh["C00:NRSur7dq4"]["psds"][d][()]
        S = np.interp(f, a[:, 0], a[:, 1])
        X = (rng.normal(size=len(f)) + 1j * rng.normal(size=len(f))) * np.sqrt(S * n * FS / 4)
        y = np.fft.irfft(X * filt[d], n)
        unit[d] = np.std(y[n // 5: 4 * n // 5])
    return w, filt, unit


def main():
    apply_style()
    fp.FS = FS
    fp.WINDOW_MS = WIN_MS
    p = fp.ml_sample()
    wf = evaluate(p)
    z0 = z_copr(wf, 0.0)
    rng = np.random.default_rng(fp.SEED)  # the same draws as t06 S2/S3 (side "neg" first)
    nb = len(sb.BANDS_DEG)
    fig, axes = plt.subplots(2, nb, figsize=(20, 7.2), sharex=True, sharey=True, dpi=200)
    cmap = plt.get_cmap("twilight")
    summ = {"bands": []}
    w = None
    for r, band in enumerate(sb.BANDS_DEG):
        N, az = sb.draw_N_signed(z0, band, -1, fp.N_REAL, rng)
        t_ms, s = fp.detector_strain(wf, p, N)
        if w is None:
            w, filt, unit = whitener(len(t_ms))
            summ["noise_unit"] = {d: float(unit[d]) for d in DETS}
        sw = {d: np.fft.irfft(np.fft.rfft(s[d] * w, axis=1) * filt[d], len(t_ms), axis=1) / unit[d] for d in DETS}
        S = ab.Spectra(sw)
        n = fp.N_REAL
        O = np.array([ab.best(S, i, np.arange(n))[0] for i in range(n)])
        ref = int(np.argmax(O.sum(axis=1)))
        ov, ks, phis = ab.best(S, ref, np.arange(n))
        mm = 1 - ov
        pk = np.sqrt(sum(sw[d] ** 2 for d in DETS)).max(axis=1)
        m = (t_ms >= PLOT_MS[0]) & (t_ms <= PLOT_MS[1])
        for c, d in enumerate(DETS):
            ax = axes[c, nb - 1 - r]   # face-on band at the left, edge-on at the right
            for j in range(n):
                y, _ = ab.shift(S, d, j, ks[j], phis[j])
                y = y / pk[j]
                if j == ref:
                    ax.plot(t_ms[m], y[m], color="k", lw=2.0, zorder=5)
                else:
                    ax.plot(t_ms[m], y[m], color=cmap(az[j] / (2 * np.pi)), lw=0.8, alpha=0.6)
            ax.axvline(0, color="gray", ls=":", lw=1)
            if c == 0:
                lo, hi = band
                ax.set_title(rf"$|\iota_Q(0)-90^\circ|\in[{lo:.0f}^\circ,{hi:.0f}^\circ]$", fontsize=17)
            if r == nb - 1:
                ax.set_ylabel(f"{d} whitened, $/$ peak", fontsize=16)
        summ["bands"].append({"band_deg": list(map(float, band)), "reference_index": ref,
                              "mismatch_median": float(np.median(mm[np.arange(n) != ref])),
                              "mismatch_q90": float(np.quantile(mm[np.arange(n) != ref], 0.9)),
                              "peak_whitened_median": float(np.median(pk))})
        print(summ["bands"][-1], flush=True)
    for ax in axes[1]:
        ax.set_xlabel(r"$t - t_{\rm c}$ [ms]", fontsize=16)
    fig.subplots_adjust(left=0.05, right=0.99, bottom=0.1, top=0.93, hspace=0.06, wspace=0.05)
    save(fig, f"{OUT}/whitened_bands_aligned_neg_{DATE}.png")
    save(fig, f"{OUT}/whitened_bands_aligned_neg_{DATE}.pdf")
    json.dump(summ, open(f"{OUT}/whitened_bands_aligned_neg_{DATE}.json", "w"), indent=1)


if __name__ == "__main__":
    main()
