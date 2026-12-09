"""t05 S2: does each model's `phase` mean the same as NRSur7dq4's?

For 5 high-likelihood posterior samples of each of four labels, generate the model's
h = h_+ - i h_x with lalsimulation (SEOBNRv5PHM with pyseobnr, in an external environment),
and NRSur7dq4 (lalsimulation, data v1.0) at the same parameters with phase -> phase + delta,
delta on a grid of 72 values in [0, 2 pi). For each delta compute the normalised overlap of the
complex strains, maximised over a time shift only (O_t) and over a time shift and a constant
complex phase (O_tp; a constant phase is a polarisation-angle rotation). Report delta_best.

The same scan is repeated with the project's own line of sight, gwsurrogate NRSur7dq4v2
modes summed along N = n(iota, pi/2 - phase - delta) (src/merger_inclination), so delta is the
azimuth by which our N would have to be rotated.

Controls inside the check, per sample: target = NRSur7dq4 at phase (must give delta_best = 0,
O = 1) and target = NRSur7dq4 at phase + pi/3 (must give delta_best = pi/3); and target = our
own v2 mode sum at azimuth pi/2 - phase - pi/3, scanned with lalsimulation NRSur7dq4 (must give
pi/3: lal phiRef and our azimuth agree).

Noise: aLIGO zero-detuned high-power design PSD (lalsimulation), band 20-448 Hz (the PE band),
both signs of frequency (h is complex). Sampling 2048 Hz.

Run from the repo root:
  SEOB_PYTHON=<python with pyseobnr> [SEOB_LD_LIBRARY_PATH=... SEOB_LD_PRELOAD=...] \
  pixi run python tasks/t05-other-wf-edge-on/S2/phase_check.py
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import h5py
import lal
import lalsimulation as ls
import numpy as np

sys.path.insert(0, "src")
from merger_inclination.params import find_f_ref  # noqa: E402
from merger_inclination.waveform import evaluate, MTSUN_SI  # noqa: E402

PE = "data/t01-merger-inclination/posterior_samples.h5"
OUT = Path("tasks/t05-other-wf-edge-on/S2")
DATA = Path("data/t05-other-wf-edge-on/S2")
LABELS = ["C00:IMRPhenomTPHM", "C00:IMRPhenomXO4a", "C00:IMRPhenomXPHM-SpinTaylor",
          "C00:SEOBNRv5PHM"]
SEED = 20261126
N_PER = 5
TOP_FRAC = 0.02           # samples drawn from the top 2% in log_likelihood (plus the max-L one)
FS = 2048.0
DT = 1 / FS
NT = int(32 * FS)         # 32 s circular buffer
F_LO, F_HI = 20.0, 448.0
F_MIN_MODEL = 10.0        # waveform start frequency of the PE runs (config minimum_frequency)
NDELTA = 72
DELTAS = 2 * np.pi * np.arange(NDELTA) / NDELTA
UPS = 8                   # lag up-sampling for the time maximisation
TAPER_S = 0.5             # cosine taper at the start of every waveform


def pick_samples(label):
    with h5py.File(PE, "r") as f:
        ps = f[label]["posterior_samples"][()]
        f_ref, _ = find_f_ref(f, label)
        meta = f[label]["config_file/config"]
        wf_args = meta["waveform_arguments_dict"][()][0].decode()
    logl = ps["log_likelihood"]
    order = np.argsort(logl)[::-1]
    top = order[:max(N_PER, int(TOP_FRAC * len(logl)))]
    rng = np.random.default_rng(SEED)
    idx = [int(order[0])] + [int(i) for i in rng.choice(top[1:], N_PER - 1, replace=False)]
    out = []
    for i in idx:
        s = ps[i]
        p = {k: float(s[k]) for k in ["mass_1", "mass_2", "theta_jn", "phi_jl", "tilt_1",
                                      "tilt_2", "phi_12", "a_1", "a_2", "phase", "iota",
                                      "luminosity_distance", "spin_1x", "spin_1y", "spin_1z",
                                      "spin_2x", "spin_2y", "spin_2z", "log_likelihood"]}
        p["index"], p["f_ref"] = i, f_ref
        # spins and iota from the sampled angles, as bilby does (bilby_to_lalsimulation_spins)
        r = ls.SimInspiralTransformPrecessingNewInitialConditions(
            p["theta_jn"], p["phi_jl"], p["tilt_1"], p["tilt_2"], p["phi_12"], p["a_1"],
            p["a_2"], p["mass_1"] * lal.MSUN_SI, p["mass_2"] * lal.MSUN_SI, f_ref, p["phase"])
        keys = ["iota", "spin_1x", "spin_1y", "spin_1z", "spin_2x", "spin_2y", "spin_2z"]
        p["conv_maxdiff"] = float(max(abs(a - p[k]) for a, k in zip(r, keys)))
        for a, k in zip(r, keys):
            p[k] = float(a)
        out.append(p)
    return out, wf_args


def lal_td(p, approx, phase, f_min, wf_args=None):
    ld = lal.CreateDict()
    if wf_args:
        args = eval(wf_args, {})  # a literal dict from the PE config
        if "PhenomXHMReleaseVersion" in args:
            ls.SimInspiralWaveformParamsInsertPhenomXHMReleaseVersion(
                ld, args["PhenomXHMReleaseVersion"])
        if "PhenomXPFinalSpinMod" in args:
            ls.SimInspiralWaveformParamsInsertPhenomXPFinalSpinMod(ld, args["PhenomXPFinalSpinMod"])
        if "PhenomXPrecVersion" in args:
            ls.SimInspiralWaveformParamsInsertPhenomXPrecVersion(ld, args["PhenomXPrecVersion"])
    hp, hc = ls.SimInspiralChooseTDWaveform(
        p["mass_1"] * lal.MSUN_SI, p["mass_2"] * lal.MSUN_SI, p["spin_1x"], p["spin_1y"],
        p["spin_1z"], p["spin_2x"], p["spin_2y"], p["spin_2z"],
        p["luminosity_distance"] * 1e6 * lal.PC_SI, p["iota"], phase, 0.0, 0.0, 0.0, DT,
        f_min, p["f_ref"], ld, ls.GetApproximantFromString(approx))
    return hp.data.data.copy(), hc.data.data.copy(), float(hp.epoch)


def on_grid(hp, hc, epoch):
    """h = h_+ - i h_x, tapered at its start, on the circular buffer with t = 0 at index 0."""
    h = (np.asarray(hp) - 1j * np.asarray(hc)).astype(complex)
    nt = min(int(TAPER_S * FS), len(h) // 4)
    h[:nt] *= 0.5 * (1 - np.cos(np.pi * np.arange(nt) / nt))
    buf = np.zeros(NT, complex)
    k0 = int(round(epoch / DT))
    buf[(k0 + np.arange(len(h))) % NT] = h
    return buf


FREQ = np.fft.fftfreq(NT, DT)
_af = np.abs(FREQ)
BAND = (_af >= F_LO) & (_af <= F_HI)
W = np.zeros(NT)
W[BAND] = 1.0 / np.array([ls.SimNoisePSDaLIGOZeroDetHighPower(x) for x in _af[BAND]])


def spec(buf):
    A = np.fft.fft(buf)
    return A, np.sqrt(np.sum(np.abs(A) ** 2 * W))


def overlap(Aa, Bb):
    """(O_t, O_tp): Re and abs of the normalised complex inner product, max over time shift."""
    A, na = Aa
    B, nb = Bb
    prod = A * np.conj(B) * W
    big = np.zeros(NT * UPS, complex)
    half = NT // 2
    big[:half] = prod[:half]
    big[-(NT - half):] = prod[half:]
    z = np.fft.ifft(big) * NT * UPS / (na * nb)
    return float(np.max(z.real)), float(np.max(np.abs(z)))


def v2_grid(p):
    """Project code: NRSur7dq4v2 modes from gwsurrogate on the buffer grid (s)."""
    wf = evaluate(p, model="NRSur7dq4v2", dt=0.1, f_low=0.0)
    Ms = (p["mass_1"] + p["mass_2"]) * MTSUN_SI
    t_s = np.arange(np.ceil(wf.t[0] * Ms / DT), np.floor(wf.t[-1] * Ms / DT)) * DT
    H = wf.modes_at(t_s / Ms)
    return wf, H, t_s[0]


def v2_strain(wf, H, epoch, iota, phi):
    h = H @ wf.ylm_matrix(iota, phi)[0]
    return on_grid(h.real, -h.imag, epoch)


def seob_waveforms(samples):
    py = os.environ.get("SEOB_PYTHON")
    if not py:
        return None, "SEOB_PYTHON not set"
    DATA.mkdir(parents=True, exist_ok=True)
    jin, nout = DATA / "seob_in.json", DATA / "seob_out.npz"
    plist = [dict(p, f_min=F_MIN_MODEL, deltaT=DT) for p in samples]
    jin.write_text(json.dumps(plist))
    env = dict(os.environ)
    for k in ["LD_LIBRARY_PATH", "LD_PRELOAD"]:
        if os.environ.get("SEOB_" + k):
            env[k] = os.environ["SEOB_" + k]
    r = subprocess.run([py, "-I", str((OUT / "seob_gen.py").resolve()), str(jin.resolve()),
                        str(nout.resolve())],
                       env=env, capture_output=True, text=True, cwd="/tmp")
    if r.returncode:
        return None, r.stderr[-3000:]
    d = np.load(nout)
    return [(d[f"hp{i}"], d[f"hc{i}"], float(d[f"epoch{i}"])) for i in range(len(samples))], ""


def best(curve):
    k = int(np.argmax(curve))
    return k, float(DELTAS[k])


def main():
    results = []
    for label in LABELS:
        approx = label.split(":")[1].replace("-SpinTaylor", "")
        samples, wf_args = pick_samples(label)
        wf_args = None if wf_args in ("{}", "None") else wf_args
        if approx == "SEOBNRv5PHM":
            seob, err = seob_waveforms(samples)
            if seob is None:
                print("SEOBNRv5PHM generation failed:\n" + err)
        for j, p in enumerate(samples):
            rec = {"label": label, "index": p["index"], "log_likelihood": p["log_likelihood"],
                   "conv_maxdiff": p["conv_maxdiff"], "mass_1": p["mass_1"],
                   "mass_2": p["mass_2"], "iota": p["iota"], "theta_jn": p["theta_jn"],
                   "phase": p["phase"], "a_1": p["a_1"], "a_2": p["a_2"]}
            try:
                if approx == "SEOBNRv5PHM":
                    if seob is None:
                        raise RuntimeError("no SEOBNRv5PHM waveform")
                    mod = on_grid(*seob[j])
                else:
                    mod = on_grid(*lal_td(p, approx, p["phase"], F_MIN_MODEL, wf_args))
            except Exception as e:  # report, do not work around
                rec["error"] = repr(e)
                results.append(rec)
                print(label, p["index"], "ERROR", e)
                continue
            M = spec(mod)
            # NRSur7dq4 (lalsimulation) scanned over delta
            scan = [spec(on_grid(*lal_td(p, "NRSur7dq4", p["phase"] + d, 0.0))) for d in DELTAS]
            # our convention: v2 modes along n(iota, pi/2 - phase - delta)
            wf, H, ep = v2_grid(p)
            scan_v2 = [spec(v2_strain(wf, H, ep, p["iota"], np.pi / 2 - p["phase"] - d))
                       for d in DELTAS]
            targets = {"model": M, "ctrl_self": scan[0], "ctrl_pi3": scan[12],
                       "ctrl_v2_pi3": scan_v2[12]}
            for name, T in targets.items():
                c = np.array([overlap(T, S) for S in scan])
                for col, tag in [(0, "Ot"), (1, "Otp")]:
                    k, d = best(c[:, col])
                    rec[f"{name}_{tag}_dbest"] = d
                    rec[f"{name}_{tag}_at0"] = float(c[0, col])
                    rec[f"{name}_{tag}_atbest"] = float(c[k, col])
                rec[f"{name}_Ot_curve"] = c[:, 0].tolist()
                rec[f"{name}_Otp_curve"] = c[:, 1].tolist()
            c2 = np.array([overlap(M, S) for S in scan_v2])
            for col, tag in [(0, "Ot"), (1, "Otp")]:
                k, d = best(c2[:, col])
                rec[f"v2_{tag}_dbest"], rec[f"v2_{tag}_at0"] = d, float(c2[0, col])
                rec[f"v2_{tag}_atbest"] = float(c2[k, col])
            rec["v2_Ot_curve"] = c2[:, 0].tolist()
            results.append(rec)
            print(f"{label} idx={p['index']} lnL={p['log_likelihood']:.1f} "
                  f"Ot: dbest={np.degrees(rec['model_Ot_dbest']):.0f} deg "
                  f"O(0)={rec['model_Ot_at0']:.3f} O(best)={rec['model_Ot_atbest']:.3f} | "
                  f"Otp: dbest={np.degrees(rec['model_Otp_dbest']):.0f} "
                  f"O(0)={rec['model_Otp_at0']:.3f} O(best)={rec['model_Otp_atbest']:.3f} | "
                  f"v2 Ot dbest={np.degrees(rec['v2_Ot_dbest']):.0f} | "
                  f"ctrl self {np.degrees(rec['ctrl_self_Ot_dbest']):.0f} "
                  f"{rec['ctrl_self_Ot_atbest']:.4f}, pi/3 "
                  f"{np.degrees(rec['ctrl_pi3_Ot_dbest']):.0f}, v2 pi/3 "
                  f"{np.degrees(rec['ctrl_v2_pi3_Ot_dbest']):.0f} "
                  f"{rec['ctrl_v2_pi3_Ot_atbest']:.3f} | convdiff {p['conv_maxdiff']:.1e}",
                  flush=True)
    out = OUT / "phase_check_results_2026-11-26.json"
    out.write_text(json.dumps(results, indent=1))
    print("wrote", out)


if __name__ == "__main__":
    main()
