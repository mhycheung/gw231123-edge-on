"""t05 S3: why the NRSur7dq4 h_+ vs h_x panel differs from arXiv:2607.21834 Fig. 12 (unL).

Generates, with the S3 time-domain pipeline (lalsimulation NRSur7dq4), the max-L sample of
(a) the release `C00:NRSur7dq4` posterior (f_ref = 10 Hz) and (b) the paper's unlensed run
(bilby result json, f_ref = 15 Hz), and plots both side by side with the same window.
If (b) reproduces the paper's panel, the difference comes from the sample, not the code.

Run from the repo root: pixi run python tasks/t05-other-wf-edge-on/S3/compare_paper.py RESULT_JSON
"""
import json
import sys

import lal
import lalsimulation as ls
import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, "tasks/t05-other-wf-edge-on/S3")
import lissajous as L  # noqa: E402

OUT = "tasks/t05-other-wf-edge-on/S3"
KEYS = ["mass_1", "mass_2", "theta_jn", "phi_jl", "tilt_1", "tilt_2", "phi_12", "a_1", "a_2",
        "phase", "luminosity_distance", "ra", "dec", "psi", "geocent_time", "log_likelihood"]


def paper_maxl(path):
    with open(path) as f:
        r = json.load(f)
    post = r["posterior"]["content"]
    i = int(np.argmax(post["log_likelihood"]))
    p = {k: float(post[k][i]) for k in KEYS}
    p["f_ref"] = float(r["meta_data"]["likelihood"]["waveform_arguments"]["reference_frequency"])
    p["index"] = i
    iota, *sp = ls.SimInspiralTransformPrecessingNewInitialConditions(
        p["theta_jn"], p["phi_jl"], p["tilt_1"], p["tilt_2"], p["phi_12"], p["a_1"], p["a_2"],
        p["mass_1"] * lal.MSUN_SI, p["mass_2"] * lal.MSUN_SI, p["f_ref"], p["phase"])
    p["iota"] = iota
    for k, v in zip(["spin_1x", "spin_1y", "spin_1z", "spin_2x", "spin_2y", "spin_2z"], sp):
        p[k] = v
    return p


def main(path):
    L.apply_style()
    pr, _ = L.max_l("NRSur7dq4")
    pp = paper_maxl(path)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.5), dpi=200)
    for ax, (name, p) in zip(axes, [("release C00:NRSur7dq4", pr), ("paper unL run", pp)]):
        # f_min = 0: NRSur7dq4 starts at its own earliest time, as in the paper's run
        t, hp, hc = L.polarizations("NRSur7dq4", p, None)
        sc = ax.scatter(hp, hc, c=t, s=1, cmap="Greys", vmin=-250, vmax=100)
        for d, th in L.projection_angles(p).items():
            th %= np.pi
            ax.plot([-1.1 * np.cos(th), 1.1 * np.cos(th)], [-1.1 * np.sin(th), 1.1 * np.sin(th)],
                    "--", color="gray", lw=1)
            ax.text(0.9 * np.cos(th), 0.9 * np.sin(th), d, color="gray")
        ax.set_xlim(-1.08, 1.08)
        ax.set_ylim(-1.08, 1.08)
        ax.set_aspect("equal")
        ax.set_xlabel(r"$h_+$", fontsize=16)
        ax.set_ylabel(r"$h_\times$", fontsize=16)
        ax.set_title(name, fontsize=13)
        print(name, {k: round(p[k], 4) for k in ("mass_1", "mass_2", "a_1", "a_2", "theta_jn",
              "iota", "phase", "psi", "f_ref", "log_likelihood")},
              f"|iota-90| = {abs(np.degrees(p['iota']) - 90):.1f} deg")
    fig.colorbar(sc, ax=axes, label=r"$t - t_{\rm peak}$ [ms]")
    L.save(fig, f"{OUT}/compare_paper_maxL_{L.DATE}.png")


if __name__ == "__main__":
    main(sys.argv[1])
