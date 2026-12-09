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
summary: 'Planned: NRSur7dq4 plus smooth leeway in the precession frame and coprecessing modes; S1 plots the max-L waveform with the error band this leeway gives.'
verification: unverified
autonomy: checkpoints
hold_at:
- S2
---

# Edge-on at merger under waveform-systematics leeway in the precession frame and coprecessing modes: a waveform-error band, then PE with it

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t07-frame-leeway-pe` |
|---|---|
| **short name** | `frame-leeway-pe` |
| **status** | active |
| **privacy** | public |
| **verification** | unverified |
| **autonomy** | checkpoints |
| **hold at** | `S2` |
| **related** | `t06-merger-incl-flexibility`, `t01-merger-inclination` |
| **summary** | Planned: NRSur7dq4 plus smooth leeway in the precession frame and coprecessing modes; S1 plots the max-L waveform with the error band this leeway gives. |

<!-- /opsci:node-table -->

## Goal

Test whether "edge-on at merger" ($\iota_Q(0)\approx90^\circ$, $\iota_Q$ the angle between the line of sight $\hat N$ and the
coprecessing axis) survives when NRSur7dq4 is allowed to be wrong in a controlled way. The assumption kept: the signal is a
non-precessing-like coprecessing waveform in a time-dependent rotating frame,
$$ h_{\ell m}(t)=\sum_{m'}D^{\ell}_{mm'}\big(R(t)\big)\,h^{\rm cop}_{\ell m'}(t). $$
The leeway: smooth perturbations of $R(t)$ and of $h^{\rm cop}$. NRSur7dq4 is the base model; no comparison across models.

Done for S1 (the first deliverable): plots of the H1 and L1 waveform at the NRSur max-L sample with the pointwise band spanned by
draws of the leeway model, at four frame-leeway widths and one coprecessing-leeway width, with the whitened data overlaid, and the
induced spread of $\iota_Q(0)$; all controls in S1 pass. Done for the task: S3 reports the posterior on $\iota_Q(0)$ under the leeway,
against its prior under the same model, and the face-on injection control passes (falsifiable: the edge-on conclusion fails if the
posterior on $\lvert\iota_Q(0)-90^\circ\rvert$ is not narrower than its prior, or if the face-on injection is recovered edge-on).

## Design

Background (from earlier work in this project). t06 found that at the max-L intrinsics, after alignment in time and phase, the median
white-noise mismatch between lines of sight within an equal-prior-volume band of $\lvert\cos\iota_Q(0)\rvert$ rises from 0.004
face-on to 0.07–0.12 edge-on, with the differences largest near merger and in the ringdown. A literature survey (2026-11-27) found
no published method that perturbs the precession frame or the coprecessing modes to absorb waveform error; the nearest is the
signal-frame amplitude and phase spline error of Kumar, Melching and Ohme (arXiv:2502.17400, 2604.21859), with Gaussian widths
$\sigma\approx0.03$ (amplitude) and $\approx0.1$ rad (phase), the same for every event. Their amplitude term is degenerate with distance.

Model. From NRSur7dq4 (`src/merger_inclination/waveform.py`: inertial modes $h_{\ell m}$ and the coprecessing quaternion `q_copr`):
$h^{\rm cop}=D(R^{-1})\,h$ (exact; a rotation is invertible). The leeway model is
$$ h^{\rm lw}_{\ell m}(t)=\sum_{m'}D^{\ell}_{mm'}\big(\delta R(t)\,R(t)\big)\,\big[1+\delta A_{\ell\lvert m'\rvert}(t)\big]e^{i\delta\phi_{\ell\lvert m'\rvert}(t)}\,h^{\rm cop}_{\ell m'}(t). $$
- Frame: $\delta R(t)=\exp(\boldsymbol\omega(t)\cdot\mathbf J)$, $\boldsymbol\omega$ a rotation vector (3 components) on cubic splines through
  nodes at $t/M\in\{-600,-300,-150,-60,0,+40\}$ from the NRSur peak; $\boldsymbol\omega=0$ at $-600\,M$ (pinned; a constant
  rotation is a change of line of sight, so the leeway is its growth toward merger). Before $-600\,M$, $\delta R=1$; after $+40\,M$,
  constant. Prior per free node component $\mathcal N(0,\sigma_\omega^2)$, $\sigma_\omega\in\{2^\circ,5^\circ,10^\circ,20^\circ\}$.
- Coprecessing: $\delta A$, $\delta\phi$ splines on the same nodes for groups $(2,2)$, $(2,1)$, $(3,3)$ (each $\pm m'$ pair gets the same
  correction, applied as $h^{\rm cop}_{\ell,-m'}\to$ the conjugate-symmetric counterpart so that a non-precessing input stays
  non-precessing); all six nodes free, $\delta A\sim\mathcal N(0,0.03^2)$, $\delta\phi\sim\mathcal N(0,0.1^2)$ rad (Kumar et al.'s
  widths, used as a scale only). Other modes unperturbed. No overall amplitude term beyond the splines' node values (inference,
  untested: a constant amplitude shift trades against $d_L$).
- $\iota_Q(0)$ under the leeway is the angle between $\delta R(0)R(0)\hat z$ and $\hat N$.

Rejected, one line each: Euler-angle perturbations $\delta\alpha,\delta\beta,\delta\gamma$ (singular at $\beta=0$); signal-frame splines
(Kumar et al.; cannot separate frame from coprecessing error); widths from NRSur-vs-SXS errors (no SXS coverage near GW231123 checked;
revisit after S1); unpinned frame (mixes the leeway with line-of-sight changes in the plots).

## Constraints

- Environment: `pixi run python`; code that becomes shared moves to `src/` on a branch. `bilby` is not in the environment (checked
  2026-11-27); S2 adds it with `pixi add`.
- Units: NRSur times in $M$ (detector-frame total mass), $t=0$ at the NRSur peak; plot times in ms from `geocent_time`.
- PE sample: `data/t01-merger-inclination/posterior_samples.h5`, label `C00:NRSur7dq4`; max-L sample via
  `merger_inclination.params.read_pe_sample`. Detector projection as in `tasks/t06-merger-incl-flexibility/S1/flex_plots.py`
  (`detector_strain`).
- Data: L1 `data/t07-frame-leeway-pe/gwosc/L-L1_GWOSC_O4a_4KHZ_R1-1384779776-4096.hdf5`; H1 the LVK glitch-subtracted frame
  `data/t07-frame-leeway-pe/lvk_h1_subtracted/H1_HOFT_C00_BAYESWAVE_S00-1384782888.gwf` (channel
  `H1:GDS-CALIB_STRAIN_CLEAN_BAYESWAVE_S00`, Zenodo 17437902; the GWOSC H1 file is unsubtracted and is not used except as a control).
  PSDs from the release file (`psds/H1`, `psds/L1`). LVK settings: 8 s, 2 s after the trigger, 1024 Hz, 20–448 Hz, $f_{\rm ref}=10$ Hz.
- Every plot gets a caption file (AGENTS.md §2). Plots dated `2026-11-27` or the run date.

## Delegation

All hands-on by the main agent: S1–S3 are sequential. S3's injection runs may be dispatched in parallel (`med-effort`).

## Subtask S1: leeway model and waveform error band — main agent — ~3 h agent, <1 CPU-h (±2×)

- Output directory: tasks/t07-frame-leeway-pe/S1/
- Delivers: `leeway.py` (the model above, function `leeway_modes(wf, omega_nodes, dA_nodes, dphi_nodes)`), `band_plots.py`,
  `band_frame_2026-11-27.png` (rows: $\sigma_\omega=2,5,10,20^\circ$; columns: H1, L1; detector strain, window $-150$ to $+60$ ms,
  NRSur max-L curve in black, 5–95% and 25–75% pointwise bands of 200 draws, three single draws thin), `band_copr_2026-11-27.png`
  (same with coprecessing leeway only, and with both at $\sigma_\omega=5^\circ$), `band_whitened_2026-11-27.png` (whitened with the
  release PSD, 20–448 Hz, data overlaid, $\sigma_\omega=5^\circ$ and $10^\circ$), `iotaQ_spread_2026-11-27.png` (histogram of
  $\iota_Q(0)$ over the draws for each $\sigma_\omega$, max-L value marked), captions, `summary_2026-11-27.json` (band widths at peak,
  whitened band rms vs noise rms 1, $\iota_Q(0)$ quantiles).
- Steps: build `leeway.py`; run the controls; make the plots; record numbers in `tasks/t07-frame-leeway-pe/context.md`.
- Controls (in `S1/test_leeway.py`, all must pass): (a) zero leeway reproduces the NRSur inertial modes to relative $10^{-8}$;
  (b) a constant $\delta R$ (all nodes equal, unpinned for the test) gives the strain of the unperturbed modes seen from
  $\delta R^{-1}\hat N$ (relative $10^{-6}$), and the same test with $D$ replaced by its complex conjugate must fail (convention check);
  (c) zero leeway reproduces t06's max-L detector strain; (d) the whitened max-L waveform at the max-L line of sight overlays the
  whitened data with the same phase by eye, and the GWOSC (unsubtracted) H1 shows the glitch at $-2$ to $-1$ s that the LVK frame does not.
- Fatal if: control (a) or (b) cannot be met (the factorisation or the D-matrix convention is wrong in a way not fixable in S1).

## Subtask S1b: qualitative features of precessing NR waveforms, and whether the leeway keeps them — main agent — ~3 h agent, <2 CPU-h (±2×)

Added 2026-11-27 after S1. Ruling 1 (2026-11-27): before widths are chosen, check whether the leeway should keep features
that real precessing waveforms have (for example a smooth or monotonic precession angle), by looking at highly precessing NR
simulations first and then testing the S1 draws against what they show.

- Output directory: tasks/t07-frame-leeway-pe/S1b/; SXS downloads go to the `sxs` package cache (site setting, not tracked).
- Simulations: from the SXS catalog (`sxs` package), about 6 with the largest in-plane spin $\chi_p$ at mass ratio $q\le 2.5$ and at
  least $1000\,M$ before the peak, plus the one nearest to the GW231123 max-L intrinsics; highest resolution, extrapolation $N=2$.
- Diagnostics, computed from the $\ell=2$ inertial modes by one algorithm for NR, NRSur and the leeway draws alike (so a frame
  definition does not differ between them): the coprecessing axis $\hat z(t)$ as the principal eigenvector of
  $\langle L_{(a}L_{b)}\rangle$ [@OShaughnessy2011; @Boyle2011]; the minimal-rotation frame built by step-wise shortest rotations
  (no Euler-angle singularity); then, relative to the final axis $\hat z_f=\hat z(+40\,M)$: opening angle $\beta(t)$, precession
  phase $\alpha(t)$, axis speed $\lvert d\hat z/dt\rvert$; and in the coprecessing frame $\lvert h_{22}\rvert$, $\lvert h_{21}\rvert$,
  $\lvert h_{33}\rvert$ and the frequency $\omega_{22}=-d\arg h_{22}/dt$.
  As run (2026-11-27): the frame is sxs's `to_coprecessing_frame` (all modes); the reference axis is $\hat z(0)$, not $\hat z(+40\,M)$,
  and the window ends at $+15\,M$, because after about $+15\,M$ the eigenvector axis of NR swings by up to $70^\circ$ by $+30\,M$
  and flips (MEASURED, SXS:BBH:4048 and 4285); $\alpha$ was dropped (ill-defined near $\beta_0=0$). NRSur is also evaluated at
  each NR run's parameters, read from the horizons where the coordinate orbital frequency is $0.02$ (NRSur cannot start at the
  SXS reference time).
- Delivers: `nr_features_<date>.png` (rows: diagnostics; one line per simulation, time from the peak in $M$), `leeway_features_<date>.png`
  (same diagnostics for the NRSur max-L waveform and its S1 draws at each $\sigma_\omega$), a table of which NR features hold in every
  simulation (monotonic $\alpha$, $\beta$ trend, single peak of $\lvert d\hat z/dt\rvert$, monotonic $\omega_{22}$) and the fraction of
  leeway draws that break each, captions, `summary_<date>.json`. The features are defined after the NR plot, not before.
- Controls: (a) for NRSur, $\hat z(t)$ from the eigenvector agrees with NRSur's own `q_copr` axis to $<1^\circ$ over $[-600,+40]\,M$;
  (b) a constant rotation of an NR waveform leaves $\beta$-relative-to-$\hat z_f$, $\lvert d\hat z/dt\rvert$, the coprecessing amplitudes
  and $\omega_{22}$ unchanged ($<10^{-6}$ relative), while a rotation that grows in time changes them (must fail).
- Fatal if: control (a) fails by more than a few degrees, so the diagnostic does not see the frame NRSur uses.
- Outcome of the controls (2026-11-27, MEASURED): (a) holds to $0.32^\circ$ up to the peak and fails after it: NRSur's `q_copr` is
  frozen from about $+15\,M$ while the eigenvector axis of its modes keeps moving ($27^\circ$ apart at $+20$–$40\,M$; $\ell=2$-only and
  all-mode axes agree to $1.2^\circ$). Not fatal for S1b, whose window ends at $+15\,M$. (b) passes (`S1b/test_features.py`).

## Subtask S1c: NRSur7dq4's internal quantities near the max-L point — main agent — ~1 h agent, <0.1 CPU-h

Added 2026-11-30 at the user's request: plots that show what NRSur7dq4 evaluates internally, for intuition about the frame
and coprecessing pieces the leeway acts on. No result file; illustrative plots only.

- Output directory: tasks/t07-frame-leeway-pe/S1c/. Model NRSur7dq4v2, by the user's choice (2026-11-30); NRSur7dq4, the model of the
  `C00:NRSur7dq4` release analysis, was run first and its plots are kept for comparison. File names carry the model.
- Samples: the max-L sample of `C00:NRSur7dq4` and the next four by log-likelihood, at the release $f_{\rm ref}$.
- Method: call gwsurrogate's dynamics and coorbital surrogates directly, as `PrecessingSurrogate.__call__` does, and keep
  the intermediate arrays.
- Delivers: (1) the ODE state $y(t)=(\hat q,\varphi,\vec\chi_A^{\rm copr},\vec\chi_B^{\rm copr})$ on the dynamics nodes; (2) the nine
  fitted derivatives $\omega$, $\Omega^{\rm coorb}_{x,y}$, $\dot{\vec\chi}^{\rm coorb}_{A,B}$ at the nodes; (3) the coorbital modes and their
  datapieces, with the inertial, coprecessing and coorbital $h_{22}$ side by side. Captions beside each plot.
- Control: the inertial modes rebuilt from these pieces equal gwsurrogate's own output to $<10^{-10}$ relative.

## Subtask S2: likelihood reproduction — main agent — ~3 h agent, ~1 CPU-h (±2×)  [hold before S2: the user chooses widths from S1]

- Output directory: tasks/t07-frame-leeway-pe/S2/
- Delivers: a likelihood (bilby `GravitationalWaveTransient` with a custom time-domain source model, or own code) on the data above.
- Gate: at 5 posterior samples (with their `recalib_*` values) the log-likelihood matches the release file's `log_likelihood` to
  within 0.1 (to be fixed when first run). Control that must fail: the same with the GWOSC unsubtracted H1.
- Fatal if: the mismatch exceeds 1 and is not traced to a stated convention within two rounds.

## Subtask S3: pilot PE with frame leeway — main agent — ~30 CPU-h per run (±2×)

- Intrinsics held at the max-L sample; sample sky, $\hat N$, $\psi$, $t_c$, phase, frame leeway ($\sigma_\omega$ from the user's choice
  after S1); $d_L$ marginalised. Runs: data; prior only; face-on and edge-on injections (t06 lines of sight) in Gaussian noise.
- Detailed in this plan after the hold.

## Escalate only if fatal

- The factorisation fails control (b): stop and report.
- S1's band at $\sigma_\omega=2^\circ$ is already as wide as the edge-on/face-on difference of t06: the leeway scale is set by the
  user before S2, not by the plan.

## Budget

S1 under 1 CPU-h; S2 about 1 CPU-h; S3 about 4 runs of 30 CPU-h. Ceiling 200 CPU-h before asking.
