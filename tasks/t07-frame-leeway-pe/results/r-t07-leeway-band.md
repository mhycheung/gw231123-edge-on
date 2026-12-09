---
id: r-t07-leeway-band
title: 'Frame leeway of a few degrees gives a waveform band comparable to the noise near merger at the GW231123 max-L parameters; it moves $\iota_Q(0)$ by a few degrees a priori'
type: result
kind: value
status: done
depends_on: [r-t01-nrsur-extrapolation]
uses: [GW231123PE2025, GWOSC_GW231123, Varma2019, gwsurrogate, lalsuite, Kumar2025]
artifacts: [tasks/t07-frame-leeway-pe/S1/band_frame_2026-11-27.png, tasks/t07-frame-leeway-pe/S1/band_copr_2026-11-27.png, tasks/t07-frame-leeway-pe/S1/band_whitened_2026-11-27.png, tasks/t07-frame-leeway-pe/S1/iotaQ_spread_2026-11-27.png, tasks/t07-frame-leeway-pe/S1/summary_2026-11-27.json]
code: [tasks/t07-frame-leeway-pe/S1/leeway.py, tasks/t07-frame-leeway-pe/S1/band_plots.py, tasks/t07-frame-leeway-pe/S1/test_leeway.py]
summary: 'At the NRSur7dq4 max-L sample, smooth frame rotations pinned at $-600\,M$ with $\sigma_\omega=2,5,10,20^\circ$ per node give a 5–95% strain band of 0.03–0.04, 0.08–0.09, 0.18–0.21, 0.38–0.43 of the peak strain. Whitened, the band near merger reaches 1.7–2.5 noise units at $5^\circ$ and 3.2–4.3 at $10^\circ$. The band is narrow after merger. $\iota_Q(0)$ moves by a median 1.2, 3.5, 6.9, 12.4 deg. Coprecessing corrections at 3% and 0.1 rad add a band of about 0.04 of the peak and leave $\iota_Q(0)$ unchanged.'
verification: unverified
---

# Waveform error band from frame and coprecessing leeway at the GW231123 max-L parameters

**Statement.** For the NRSur7dq4 max-L sample of GW231123, perturb the precession frame by a smooth rotation. The rotation is zero at $-600\,M$ and grows toward merger, with Gaussian node widths $\sigma_\omega$ per component. This changes the H1/L1 strain near merger by an amount comparable to the noise already at $\sigma_\omega=5^\circ$. The change is much smaller after merger. All numbers are MEASURED: `pixi run python tasks/t07-frame-leeway-pe/S1/band_plots.py` → `S1/summary_2026-11-27.json`, 200 draws per case, seed 1.

| leeway | 5–95% half-width at peak, / peak (H1, L1) | whitened max 5–95% half-width (H1, L1) | $\iota_Q(0)$ 5–95% [deg] | median $\lvert\Delta\iota_Q(0)\rvert$ [deg] |
|---|---|---|---|---|
| $\sigma_\omega=2^\circ$ | 0.03, 0.04 | | 85.3–92.0 | 1.2 |
| $\sigma_\omega=5^\circ$ | 0.07, 0.09 | 1.7, 2.5 | 79.8–97.2 | 3.5 |
| $\sigma_\omega=10^\circ$ | 0.18, 0.21 | 3.2, 4.3 | 73.6–105.6 | 6.9 |
| $\sigma_\omega=20^\circ$ | 0.38, 0.43 | | 60.9–121.7 | 12.4 |
| copr ($\sigma_A=0.03$, $\sigma_\phi=0.1$) | 0.04, 0.04 | | 88.7 (unchanged) | 0 |
| $10^\circ$ + copr | 0.17, 0.21 | 3.1, 4.3 | 73.4–103.6 | 6.6 |

![Frame-leeway band](../S1/band_frame_2026-11-27.png)

**How it was obtained.** See the captions beside each plot and `tasks/t07-frame-leeway-pe/plan.md`, "Design". Controls (`S1/test_leeway.py`, all pass, MEASURED):
- (a) Zero leeway reproduces the NRSur modes (relative $2.5\times10^{-15}$).
- (b) A constant rotation $\delta q$ equals viewing the unperturbed source from $\delta q^{-1}\hat N$: $\lvert h\rvert$ agrees to $2.5\times10^{-15}$ and the phase difference is constant. The wrong direction, $\delta q\hat N$, differs by 0.61, as it must.
- (c) Zero leeway reproduces t06's detector strain ($2.8\times10^{-15}$).

The whitening reproduces the release file's optimal SNR at this sample: 12.75 vs 12.65 (H1) and 14.74 vs 14.80 (L1).

**Limits.**
- One sample only; the line of sight and all other parameters are fixed.
- The widths are placeholders: a sweep for the frame, and Kumar et al.'s signal-frame widths for the coprecessing corrections [@Kumar2025].
- No calibration correction is applied.
- The narrow post-merger band is measured but not explained. A $0.2$ rad rotation changes the modes by 30–50% after merger, but the strain at this line of sight by only 9–28%, against 75–112% before merger.
