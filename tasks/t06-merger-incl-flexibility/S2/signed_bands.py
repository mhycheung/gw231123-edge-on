"""t06 S2: as S1, peak-normalised, but (i) the bands have equal prior volume: equal-width bins
in |cos iota_Q(0)| (each 1/10 of the sphere), and (ii) each band holds one sign of
iota_Q(0) - 90 deg instead of both. One figure per side: iota_Q(0) - 90 deg in [-b, -a] (the side of the max-L
line of sight, iota_Q(0) = 88.7 deg) and in [a, b].

Run from the repo root: pixi run python tasks/t06-merger-incl-flexibility/S2/signed_bands.py
"""
import sys

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plot_style import apply_style, save

sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S1")
import flex_plots as fp  # noqa: E402
from merger_inclination.frames import angle_between, line_of_sight, tangent_basis  # noqa: E402
from merger_inclination.inclination import z_copr  # noqa: E402
from merger_inclination.waveform import evaluate  # noqa: E402

DATE = "2026-11-27"
COS_EDGES = np.linspace(0, 1, 6)  # |cos iota_Q(0)|; band [c0, c1] <=> |iota_Q - 90| in [asin c0, asin c1]
BANDS_DEG = [tuple(np.degrees(np.arcsin(COS_EDGES[i:i + 2]))) for i in range(5)]
OUT = "tasks/t06-merger-incl-flexibility/S2"
DETS = fp.DETS


def draw_N_signed(z, band, side, n, rng):
    """Uniform on the sphere with iota_Q - 90 deg in side * band (deg); side = -1 or +1."""
    lo, hi = np.radians(band)
    u = -side * rng.uniform(np.sin(lo), np.sin(hi), n)  # cos iota_Q; iota_Q < 90 deg <=> u > 0
    az = rng.uniform(0, 2 * np.pi, n)
    e1, e2 = tangent_basis(z)
    s = np.sqrt(1 - u ** 2)[:, None]
    return u[:, None] * z + s * (np.cos(az)[:, None] * e1 + np.sin(az)[:, None] * e2), az


def main():
    apply_style()
    p = fp.ml_sample()
    wf = evaluate(p)
    z0 = z_copr(wf, 0.0)
    N_ml = line_of_sight(p["iota"], p["phase"])
    d_ml = np.degrees(angle_between(z0, N_ml)) - 90
    _, ml = fp.detector_strain(wf, p, N_ml[None])
    cmap = plt.get_cmap("twilight")
    for side, tag in ((-1, "neg"), (1, "pos")):
        rng = np.random.default_rng(fp.SEED)
        fig, axes = plt.subplots(len(BANDS_DEG), 2, figsize=(14, 3.0 * len(BANDS_DEG)),
                                 sharex=True, sharey=True, dpi=200)
        for r, band in enumerate(BANDS_DEG):
            N, az = draw_N_signed(z0, band, side, fp.N_REAL, rng)
            dev = np.degrees(angle_between(z0[None], N)) - 90
            # Control: every draw on the requested side and inside the band.
            assert np.all(side * dev >= band[0] - 1e-9) and np.all(side * dev <= band[1] + 1e-9)
            t_ms, s = fp.detector_strain(wf, p, N)
            peak = np.sqrt(sum(s[k] ** 2 for k in DETS)).max(axis=1)
            pk_ml = np.sqrt(sum(ml[k][0] ** 2 for k in DETS)).max()
            lo_s, hi_s = sorted((side * band[0], side * band[1]))
            lo_s, hi_s = lo_s + 0.0, hi_s + 0.0  # no -0.0 in labels
            for c, d in enumerate(DETS):
                ax = axes[r, c]
                for k in range(fp.N_REAL):
                    ax.plot(t_ms, s[d][k] / peak[k], color=cmap(az[k] / (2 * np.pi)), lw=0.7,
                            alpha=0.6)
                if band[0] <= side * d_ml <= band[1]:
                    ax.plot(t_ms, ml[d][0] / pk_ml, color="k", lw=1.6, label="max-L line of sight")
                    ax.legend(loc="upper left", fontsize=11)
                ax.axvline(0, color="gray", ls=":", lw=1)
                ax.text(0.98, 0.95, rf"{d}, $\iota_Q(0)-90^\circ\in[{lo_s:.1f},{hi_s:.1f}]^\circ$, $\lvert\cos\iota_Q(0)\rvert\in[{COS_EDGES[r]:.1f},{COS_EDGES[r+1]:.1f}]$",
                        transform=ax.transAxes, ha="right", va="top", fontsize=12)
                if c == 0:
                    ax.set_ylabel(r"$h/h_{\rm peak}$")
        for ax in axes[-1]:
            ax.set_xlabel(r"$t - t_{\rm c}\ [\mathrm{ms}]$")
        fig.subplots_adjust(left=0.07, right=0.98, bottom=0.05, top=0.99, hspace=0.08, wspace=0.05)
        path = f"{OUT}/strain_bands_norm_{tag}_{DATE}.png"
        save(fig, path)
        plt.close(fig)
        from PIL import Image  # palette PNG, under the 5 MiB Notion upload limit
        Image.open(path).convert("RGB").quantize(256).save(path, optimize=True)
    print(f"iota_Q(0) - 90 at max-L: {d_ml:.2f} deg")


if __name__ == "__main__":
    main()
