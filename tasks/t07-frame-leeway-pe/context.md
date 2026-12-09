---
id: t07-frame-leeway-pe
title: Edge-on at merger under waveform-systematics leeway in the precession frame and coprecessing modes
short_name: frame-leeway-pe
type: task
status: active
related:
- t06-merger-incl-flexibility
- t01-merger-inclination
privacy: public
summary: 'S1 and S1b done. S1: frame leeway of 5 deg per node gives a strain band up to 1.7-2.5 noise units near merger. S1b: against seven high-spin SXS runs, NRSur differs by 0.8-5.5 deg in the precession axis, about what sigma_omega=1-2 deg gives; the frame leeway lacks NR nutation, adds 100-200 M swings and has a jump in axis speed at its -600 M pin. Hold before S2 for the widths and shape of the leeway.'
verification: unverified
---

# Edge-on at merger under waveform-systematics leeway in the precession frame and coprecessing modes

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t07-frame-leeway-pe` |
|---|---|
| **short name** | `frame-leeway-pe` |
| **status** | active |
| **privacy** | public |
| **verification** | unverified |
| **related** | `t06-merger-incl-flexibility`, `t01-merger-inclination` |
| **summary** | S1 and S1b done. S1: frame leeway of 5 deg per node gives a strain band up to 1.7-2.5 noise units near merger. S1b: against seven high-spin SXS runs, NRSur differs by 0.8-5.5 deg in the precession axis, about what sigma_omega=1-2 deg gives; the frame leeway lacks NR nutation, adds 100-200 M swings and has a jump in axis speed at its -600 M pin. Hold before S2 for the widths and shape of the leeway. |

<!-- /opsci:node-table -->

Last updated: 2026-11-30 (S1c)

<!-- The state of this task now, edited in place. At most 200 lines. A fresh agent given
AGENTS.md, the project context.md and this file must be able to take the correct next
action. Detail and history go in subcontext/ and log.md. -->

## Goal

Test whether $\iota_Q(0)\approx90^\circ$ survives smooth leeway in NRSur7dq4's precession frame $R(t)$ and coprecessing modes $h^{\rm cop}$.
First deliverable (S1): the max-L H1/L1 waveform with the error band that this leeway spans, and the spread it induces in $\iota_Q(0)$.

## Current state

S1 done 2026-11-27 (result `r-t07-leeway-band`). Code `S1/leeway.py` (model), `S1/test_leeway.py` (controls (a)–(c), all pass),
`S1/band_plots.py` (about 10 min on 16 cores). Plots `S1/band_frame_2026-11-27.png`, `S1/band_copr_2026-11-27.png`,
`S1/band_whitened_2026-11-27.png`, `S1/iotaQ_spread_2026-11-27.png`, with captions; numbers in `S1/summary_2026-11-27.json`.
Main numbers (MEASURED, 200 draws):
- frame leeway $\sigma_\omega=2,5,10,20^\circ$: 5–95% strain half-width at peak 0.03–0.04, 0.07–0.09, 0.18–0.21, 0.38–0.43 of the peak;
  median $\lvert\Delta\iota_Q(0)\rvert$ 1.2, 3.5, 6.9, 12.4 deg;
- whitened, the largest half-width near merger is 1.7–2.5 noise units at $5^\circ$ and 3.2–4.3 at $10^\circ$, so the data should
  constrain a few degrees of frame leeway near merger;
- coprecessing corrections ($\sigma_A=0.03$, $\sigma_\phi=0.1$ rad) give a band of about 0.04 of the peak and do not move $\iota_Q(0)$;
- the band is narrow after merger: a $0.2$ rad rotation changes the strain at this line of sight by 75–112% before merger and by
  9–28% after (the modes change by 30–50% after merger). Measured, mechanism not tested.

Control (d) of the plan only partly holds. In the whitened 20–448 Hz band, the H1 window at $-2$ to $-1$ s has rms 0.915 in the
LVK-subtracted data and 0.926 in the unsubtracted GWOSC data. So the glitch is barely visible in the analysis band; it is
large only below about 20 Hz (inference from the raw 15–350 Hz difference, not tested separately). The whitened max-L waveform
lines up with the data, and the whitening reproduces the release optimal SNR (12.75 vs 12.65 H1, 14.74 vs 14.80 L1).

Data inputs (MEASURED 2026-11-27): `data/t07-frame-leeway-pe/` holds GWOSC H1 and L1 4 kHz files (the GWOSC H1 is the
unsubtracted `H1_HOFT_C00_AR` frame) and the LVK glitch-subtracted H1 frame (Zenodo 17437902, $\pm10$ s). PSDs, calibration
envelopes and LVK settings are in the release file. `bilby` is not in the pixi environment.

S1b done 2026-11-27 (result `r-t07-nr-features`; ruling 1 in plan.md: check the leeway against NR features before choosing
widths). Code `S1b/features.py` (diagnostics through `sxs` `to_coprecessing_frame`), `S1b/nr_features.py`, `S1b/leeway_features.py`
(about 2 min on 8 cores), `S1b/test_features.py` (control (b), PASS). Plots `S1b/nr_features_2026-11-27.png`,
`S1b/nr_vs_nrsur_2026-11-27.png`, `S1b/leeway_features_2026-11-27.png`. Main findings (MEASURED, over $[-600,0]\,M$):
- NR (seven SXS runs, spins about 0.95 in-plane): the axis moves slowly, with nutation at about twice the orbital frequency;
  $\omega_{22}$ is monotonic; $\lvert h^{\rm cop}_{22}\rvert$ has one peak.
- NRSur at the NR parameters misses the nutation. It differs by 0.8–5.5° in $\beta_0$ (the axis angle from its merger direction),
  by 0.7–6% in $\lvert h_{22}\rvert$ and by 0.03–0.56 rad in phase.
- Leeway draws: median largest $\lvert\Delta\beta_0\rvert$ is 4.5°, 10° and 19° at $\sigma_\omega=2,5,10^\circ$. The draws add 100–200 $M$
  swings of the axis. The axis speed jumps at the $-600\,M$ pin (the spline fixes $\boldsymbol\omega$ there but not $\dot{\boldsymbol\omega}$).
- NRSur's `q_copr` is frozen after about $+15\,M$, while the axis of its modes moves by up to 27° by $+40\,M$. $\iota_Q(0)$ is unaffected (0.3° at the
  peak); the S1 leeway acts on this frozen frame after merger.

S1c done 2026-11-30 (illustrative, no result): `S1c/internals.py [model]` calls the dynamics and coorbital surrogates directly
for the max-L sample and four neighbours. Plots `S1c/{state_y,fitted_derivs,coorbital_modes}_<model>_2026-11-30.png` for NRSur7dq4v2
(the user's choice) and NRSur7dq4. MEASURED: the 10 Hz reference epoch is at $-195\,M$; 230 output dynamics nodes (the paper
says 238). In v2 the fitted $\Omega^{\rm coorb}_{x,y}$ are $<6\times10^{-10}$ after $+16.7\,M$ and the spin derivatives $<3\times10^{-15}$
after $+48.3\,M$ (all five samples), so its frame freezes there; NRSur7dq4's does not. v2's coorbital datapieces have separate
inspiral and ringdown surrogates, blended over $[-9.0,+9.3]\,M$.

## In flight

Nothing.

## Next step

Hold before S2 (plan): the user chooses the leeway widths and shape for S2/S3 from S1 and S1b. Options raised by S1b (inference):
$\sigma_\omega\approx1$–$2^\circ$, matching NR–NRSur; a clamped spline start (zero rate at $-600\,M$); restricting $\boldsymbol\omega$ to
rotations perpendicular to $\hat z$, since rotation about $\hat z$ duplicates the coprecessing phase correction. Then S2, the
likelihood reproduction.

## Open questions

- S1 and S1b evaluated NRSur7dq4v2 (the default of `evaluate`), although their text says NRSur7dq4, and the release analysis
  used NRSur7dq4 (found in S1c, 2026-11-30). The user prefers v2 for S1c; whether S1/S1b text should be corrected or the runs
  repeated with NRSur7dq4 is not decided.

- Does NRSur miss the nutation only outside its training range ($\chi>0.8$)? Not tested: no NR run with $\chi\le0.8$ was compared.
- Leeway widths are placeholders until the user chooses after S1/S1b: frame $\sigma_\omega\in\{2,5,10,20\}^\circ$ per node, pinned at $-600\,M$;
  coprecessing $\sigma_A=0.03$, $\sigma_\phi=0.1$ rad.

## Pointers

- Plan: plan.md — the authority for this task; read the current subtask section.
