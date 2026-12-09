"""t06 S3: the S2 draws (equal-prior-volume bands of |cos iota_Q(0)|, one side per figure),
each aligned in time and phase to the band's reference waveform by maximising the network
overlap, and the minimised mismatch per band.

Overlap: white-noise inner product of H1 and L1 strain over a tapered window, summed over the
two detectors, maximised over one common time shift tau and one constant phase phi (a phase
rotation of the analytic signal, as in a standard mismatch). Reference of a band: its medoid,
the draw with the largest summed overlap with the other draws.

Run from the repo root: pixi run python tasks/t06-merger-incl-flexibility/S3/aligned_bands.py
"""
import json
import sys

import numpy as np
from scipy.signal.windows import tukey

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plot_style import apply_style, save

sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S1")
sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S2")
import flex_plots as fp  # noqa: E402
import signed_bands as sb  # noqa: E402
from merger_inclination.frames import line_of_sight  # noqa: E402
from merger_inclination.inclination import z_copr  # noqa: E402
from merger_inclination.waveform import evaluate  # noqa: E402

DATE = "2026-11-27"
OUT = "tasks/t06-merger-incl-flexibility/S3"
DETS = fp.DETS
BUFFER_MS = (-400.0, 200.0)  # strain computed here; overlap on the tapered buffer
TUKEY_ALPHA = 0.2
UPSAMPLE = 8                  # time resolution of the lag search: 1 / (FS * UPSAMPLE)
PLOT_MS = (-150.0, 60.0)


class Spectra:
    """One-sided spectra of the tapered, zero-padded strains: dict det -> (n_wf, n_f)."""

    def __init__(self, s):
        n = next(iter(s.values())).shape[1]
        self.w = tukey(n, TUKEY_ALPHA)
        self.npad = 2 * n
        self.F = {d: np.fft.rfft(s[d] * self.w, self.npad, axis=1) for d in DETS}
        self.norm = np.sqrt(sum(np.sum(np.abs(self.F[d]) ** 2, axis=1) for d in DETS))


def complex_overlap(Fa, Fb, npad):
    """z(k) = sum over positive f of A conj(B) exp(2 pi i f k / n_up) (analytic correlation)."""
    n_up = UPSAMPLE * npad
    prod = Fa * np.conj(Fb)
    full = np.zeros(prod.shape[:-1] + (n_up,), complex)
    full[..., :prod.shape[-1]] = prod
    return np.fft.ifft(full, axis=-1) * n_up


def best(S, i, J):
    """Max over (tau, phi) of the normalised network overlap of draws J against draw i."""
    z = sum(complex_overlap(S.F[d][i][None], S.F[d][J], S.npad) for d in DETS)
    k = np.argmax(np.abs(z), axis=-1)
    zk = z[np.arange(len(J)), k]
    return np.abs(zk) / (S.norm[i] * S.norm[J]), k, np.angle(zk)


def shift(S, d, j, k, phi):
    """Strain j of detector d moved by lag k (upsampled samples) and rotated by phase phi."""
    f = np.arange(S.F[d].shape[1]) / S.npad  # cycles per sample
    n_up = UPSAMPLE * S.npad
    lag = (k if k < n_up // 2 else k - n_up) / UPSAMPLE  # samples
    B = S.F[d][j] * np.exp(-2j * np.pi * f * lag) * np.exp(1j * phi)
    return np.fft.irfft(B, S.npad)[: len(S.w)], lag


def control(S):
    """A draw moved by a known lag and phase must be found again with overlap 1."""
    d0 = {d: S.F[d][0] for d in DETS}
    f = np.arange(S.F[DETS[0]].shape[1]) / S.npad
    lag0, phi0 = 37.25, 1.1
    moved = {d: d0[d] * np.exp(-2j * np.pi * f * lag0) * np.exp(1j * phi0) for d in DETS}
    z = sum(complex_overlap(moved[d][None], d0[d][None], S.npad) for d in DETS)[0]
    k = int(np.argmax(np.abs(z)))
    n_up = UPSAMPLE * S.npad
    lag = (k if k < n_up // 2 else k - n_up) / UPSAMPLE
    ov = np.abs(z[k]) / S.norm[0] ** 2
    assert abs(ov - 1) < 1e-3 and abs(lag - lag0) < 1 / UPSAMPLE, (ov, lag)
    assert abs(np.angle(np.exp(1j * (np.angle(z[k]) - phi0)))) < 0.05, np.angle(z[k])
    # Wrong draw must not match: overlap with a different line of sight is below 1.
    z1 = sum(complex_overlap(S.F[d][1][None], d0[d][None], S.npad) for d in DETS)[0]
    assert np.abs(z1).max() / (S.norm[0] * S.norm[1]) < 0.999
    return float(ov), float(lag)


def main():
    apply_style()
    fp.WINDOW_MS = BUFFER_MS
    p = fp.ml_sample()
    wf = evaluate(p)
    z0 = z_copr(wf, 0.0)
    N_ml = line_of_sight(p["iota"], p["phase"])
    d_ml = np.degrees(np.arccos(np.clip(z0 @ N_ml, -1, 1))) - 90
    cmap = plt.get_cmap("twilight")
    summary = {"reference": "band medoid", "inner_product": "white, Tukey(0.2) on "
               f"{BUFFER_MS} ms, H1+L1", "bands_abs_cos": sb.COS_EDGES.tolist()}
    for side, tag in ((-1, "neg"), (1, "pos")):
        rng = np.random.default_rng(fp.SEED)  # the same draws as S2
        fig, axes = plt.subplots(len(sb.BANDS_DEG), 2, figsize=(14, 3.0 * len(sb.BANDS_DEG)),
                                 sharex=True, sharey=True, dpi=200)
        summary[tag] = []
        for r, band in enumerate(sb.BANDS_DEG):
            N, az = sb.draw_N_signed(z0, band, side, fp.N_REAL, rng)
            ml_in = band[0] <= side * d_ml <= band[1]
            if ml_in:
                N = np.vstack([N, N_ml])
            t_ms, s = fp.detector_strain(wf, p, N)
            S = Spectra(s)
            if r == 0 and tag == "neg":
                summary["control"] = control(S)
            n = fp.N_REAL
            O = np.array([best(S, i, np.arange(n))[0] for i in range(n)])
            ref = int(np.argmax(O.sum(axis=1)))
            ov, ks, phis = best(S, ref, np.arange(len(N)))
            mm = 1 - ov[:n]
            pk = [np.sqrt(sum(s[d] ** 2 for d in DETS)).max(axis=1)][0]
            m = (t_ms >= PLOT_MS[0]) & (t_ms <= PLOT_MS[1])
            lo_s, hi_s = sorted((side * band[0], side * band[1]))
            lo_s, hi_s = lo_s + 0.0, hi_s + 0.0
            for c, d in enumerate(DETS):
                ax = axes[r, c]
                for j in range(len(N)):
                    y, _ = shift(S, d, j, ks[j], phis[j])
                    y = y / pk[j]
                    if j == ref:
                        ax.plot(t_ms[m], y[m], color="k", lw=1.4, zorder=5,
                                label="band reference" if c == 0 else None)
                    elif j == n:  # max-L line of sight
                        ax.plot(t_ms[m], y[m], color="C2", lw=1.4, zorder=6,
                                label="max-L line of sight")
                    else:
                        ax.plot(t_ms[m], y[m], color=cmap(az[j] / (2 * np.pi)), lw=0.7,
                                alpha=0.6)
                ax.axvline(0, color="gray", ls=":", lw=1)
                ax.text(0.98, 0.95, rf"{d}, $\iota_Q(0)-90^\circ\in[{lo_s:.1f},{hi_s:.1f}]^\circ$",
                        transform=ax.transAxes, ha="right", va="top", fontsize=12,
                        bbox=dict(fc="white", ec="none", alpha=0.8))
                if c == 0:
                    ax.text(0.02, 0.05, rf"mismatch to reference: median {np.median(mm):.3f}, "
                            rf"90\% {np.quantile(mm, 0.9):.3f}", transform=ax.transAxes,
                            fontsize=11, bbox=dict(fc="white", ec="none", alpha=0.8))
                    ax.set_ylabel(r"$h/h_{\rm peak}$ (aligned)")
                if r == 0 or ml_in:
                    ax.legend(loc="upper left", fontsize=10)
            row = {"band_abs_cos": sb.COS_EDGES[r:r + 2].tolist(),
                   "band_deg_signed": [lo_s, hi_s], "reference_index": ref,
                   "mismatch_median": float(np.median(mm)),
                   "mismatch_q10_q90": [float(np.quantile(mm, 0.1)), float(np.quantile(mm, 0.9))],
                   "mismatch_max": float(mm.max()),
                   "pairwise_mismatch_median": float(np.median(1 - O[np.triu_indices(n, 1)]))}
            if ml_in:
                row["ml_mismatch_to_reference"] = float(1 - ov[n])
                row["ml_rank_among_draws"] = int(np.sum(mm < 1 - ov[n]))
            summary[tag].append(row)
            print(tag, row)
        for ax in axes[-1]:
            ax.set_xlabel(r"$t - t_{\rm c}$ of reference $[\mathrm{ms}]$")
        fig.subplots_adjust(left=0.07, right=0.98, bottom=0.05, top=0.99, hspace=0.08, wspace=0.05)
        path = f"{OUT}/strain_bands_aligned_{tag}_{DATE}.png"
        save(fig, path)
        plt.close(fig)
        from PIL import Image  # palette PNG, under the 5 MiB Notion upload limit
        Image.open(path).convert("RGB").quantize(256).save(path, optimize=True)
    with open(f"{OUT}/summary_{DATE}.json", "w") as fh:
        json.dump(summary, fh, indent=1)


if __name__ == "__main__":
    main()
