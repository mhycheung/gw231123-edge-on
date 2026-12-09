"""t06 S1: H1 and L1 strain of the GW231123 NRSur7dq4 max-likelihood sample when only the
line of sight changes, in bands of the inclination at merger |iota_Q(0) - 90 deg|.

All intrinsic parameters, distance, sky position, psi and geocent_time are fixed at the
max-L sample of C00:NRSur7dq4. The line of sight N in the source frame is drawn uniformly on
the sphere (the PE prior, uniform in cos(iota) and phase) restricted to each band: uniform in
|cos iota_Q(0)| over the band, random sign, uniform azimuth about z_copr(0).

Run from the repo root: pixi run python tasks/t06-merger-incl-flexibility/S1/flex_plots.py
"""
import json

import h5py
import lal
import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plot_style import apply_style, save

from merger_inclination.frames import angle_between, angles, line_of_sight, tangent_basis
from merger_inclination.inclination import z_copr
from merger_inclination.params import read_pe_sample
from merger_inclination.waveform import MTSUN_SI, evaluate

DATE = "2026-11-27"
OUT = "tasks/t06-merger-incl-flexibility/S1"
PE = "data/t01-merger-inclination/posterior_samples.h5"
LABEL = "C00:NRSur7dq4"
BANDS_DEG = [(0, 10), (20, 30), (40, 50), (60, 70), (80, 90)]  # |iota_Q(0) - 90 deg|
N_REAL = 60
SEED = 0
WINDOW_MS = (-150.0, 60.0)  # t - geocent_time
FS = 8192.0
DETS = ("H1", "L1")


def ml_sample():
    p = read_pe_sample(PE, LABEL)
    with h5py.File(PE, "r") as f:
        s = f[LABEL]["posterior_samples"][p["index"]]
        for k in ("ra", "dec", "psi", "geocent_time"):
            p[k] = float(s[k])
    return p


def draw_N(z, band, n, rng):
    """n lines of sight uniform on the sphere with |angle(N, z) - 90 deg| in band (deg)."""
    lo, hi = np.radians(band)
    u = rng.uniform(np.sin(lo), np.sin(hi), n) * rng.choice([-1, 1], n)  # cos iota_Q
    az = rng.uniform(0, 2 * np.pi, n)
    e1, e2 = tangent_basis(z)
    s = np.sqrt(1 - u ** 2)[:, None]
    return u[:, None] * z + s * (np.cos(az)[:, None] * e1 + np.sin(az)[:, None] * e2), az


def detector_strain(wf, p, N):
    """(n_N, n_t) strain in each detector on the window, and the time axis in ms."""
    M = p["mass_1"] + p["mass_2"]
    Ms = M * MTSUN_SI
    amp = Ms * lal.C_SI / (p["luminosity_distance"] * 1e6 * lal.PC_SI)  # (M/r) -> strain
    gps = lal.LIGOTimeGPS(p["geocent_time"])
    gmst = lal.GreenwichMeanSiderealTime(gps)
    t_ms = np.arange(WINDOW_MS[0], WINDOW_MS[1], 1e3 / FS)
    th, ph = angles(N)
    Y = wf.ylm_matrix(th, ph)  # (n_N, n_modes)
    out = {}
    for d in DETS:
        det = lal.cached_detector_by_prefix[d]
        fp, fx = lal.ComputeDetAMResponse(det.response, p["ra"], p["dec"], p["psi"], gmst)
        dt = lal.TimeDelayFromEarthCenter(det.location, p["ra"], p["dec"], gps)
        tM = (t_ms * 1e-3 - dt) / Ms  # source time (M, NRSur t=0 at peak) seen at t_ms
        tM = np.clip(tM, wf.t[0], wf.t[-1])
        h = amp * (wf.modes_at(tM) @ Y.T).T  # h_+ - i h_x
        out[d] = fp * h.real - fx * h.imag
    return t_ms, out


def main():
    apply_style()
    p = ml_sample()
    wf = evaluate(p)
    z0 = z_copr(wf, 0.0)
    N_ml = line_of_sight(p["iota"], p["phase"])
    iq_ml = np.degrees(angle_between(z0, N_ml))
    rng = np.random.default_rng(SEED)
    draws = []
    for band in BANDS_DEG:
        N, az = draw_N(z0, band, N_REAL, rng)
        dev = np.abs(np.degrees(angle_between(z0[None], N)) - 90)
        assert np.all((dev >= band[0] - 1e-9) & (dev <= band[1] + 1e-9)), band
        draws.append((band, N, az))
    # Control: a band-0 line of sight must not land in the face-on band.
    assert np.all(np.abs(np.degrees(angle_between(z0[None], draws[0][1])) - 90) < 10.0001)

    _, ml = detector_strain(wf, p, N_ml[None])
    strains = [detector_strain(wf, p, N) for _, N, _ in draws]
    t_ms = strains[0][0]
    ymax = max(np.abs(s[d]).max() for _, s in strains for d in DETS) / 1e-21 * 1.05
    cmap = plt.get_cmap("twilight")

    for norm in (False, True):
        fig, axes = plt.subplots(len(BANDS_DEG), 2, figsize=(14, 3.0 * len(BANDS_DEG)),
                                 sharex=True, sharey=True, dpi=200)
        for r, ((band, N, az), (_, s)) in enumerate(zip(draws, strains)):
            for c, d in enumerate(DETS):
                ax = axes[r, c]
                y = s[d] / 1e-21
                if norm:  # each realization over its own peak network |h|
                    peak = np.sqrt(sum(s[k] ** 2 for k in DETS)).max(axis=1) / 1e-21
                    y = y / peak[:, None]
                for k in range(N_REAL):
                    ax.plot(t_ms, y[k], color=cmap(az[k] / (2 * np.pi)), lw=0.7, alpha=0.6)
                if band[0] <= abs(iq_ml - 90) <= band[1]:
                    yml = ml[d][0] / 1e-21
                    if norm:
                        yml = yml / (np.sqrt(sum(ml[k][0] ** 2 for k in DETS)).max() / 1e-21)
                    ax.plot(t_ms, yml, color="k", lw=1.6, label="max-L line of sight")
                    ax.legend(loc="upper left", fontsize=11)
                ax.axvline(0, color="gray", ls=":", lw=1)
                ax.text(0.98, 0.95, rf"{d}, $\lvert\iota_Q(0)-90^\circ\rvert\in[{band[0]},{band[1]}]^\circ$",
                        transform=ax.transAxes, ha="right", va="top", fontsize=12)
                if not norm:
                    ax.set_ylim(-ymax, ymax)
                if c == 0:
                    ax.set_ylabel(r"$h/h_{\rm peak}$" if norm else r"$h\ [10^{-21}]$")
        for ax in axes[-1]:
            ax.set_xlabel(r"$t - t_{\rm c}\ [\mathrm{ms}]$")
        fig.subplots_adjust(left=0.07, right=0.98, bottom=0.05, top=0.99, hspace=0.08, wspace=0.05)
        name = "strain_bands_norm" if norm else "strain_bands"
        save(fig, f"{OUT}/{name}_{DATE}.png")
        plt.close(fig)

    info = {"label": LABEL, "index": p["index"], "log_likelihood": p["log_likelihood"],
            "iota_Q0_ml_deg": float(iq_ml), "bands_deg": BANDS_DEG, "n_real": N_REAL,
            "seed": SEED, "M_det": p["mass_1"] + p["mass_2"],
            "M_s": (p["mass_1"] + p["mass_2"]) * MTSUN_SI,
            "peak_abs_strain_per_band_1e-21": {
                f"{b[0]}-{b[1]}": {d: [float(np.abs(s[d]).max(axis=1).min() / 1e-21),
                                       float(np.median(np.abs(s[d]).max(axis=1)) / 1e-21),
                                       float(np.abs(s[d]).max(axis=1).max() / 1e-21)]
                                   for d in DETS}
                for (b, _, _), (_, s) in zip(draws, strains)}}
    with open(f"{OUT}/summary_{DATE}.json", "w") as fh:
        json.dump(info, fh, indent=1)
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
