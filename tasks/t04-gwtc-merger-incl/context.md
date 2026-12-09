---
id: t04-gwtc-merger-incl
title: Inclination at merger across the GWTC catalogue
short_name: gwtc-merger-incl
type: task
status: done
depends_on:
- t02-posterior-inclination
related:
- b03-gwtc5-cost
privacy: public
summary: 'Done. iota_Q at merger with NRSur7dq4v2 for 1000 posterior samples of each of 171 GWTC events (through GWTC-5.0) that the surrogate covers at its own f_ref (>= 95 %). GW231123 ranks 1st of 171 by median |iota_Q(0) - 90 deg| (12.7 deg; next 23.3) and by P(< 20 deg) (0.83; next 0.42). Posterior only.'
verification: unverified
---

# Inclination at merger across the GWTC catalogue

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t04-gwtc-merger-incl` |
|---|---|
| **short name** | `gwtc-merger-incl` |
| **status** | done |
| **privacy** | public |
| **verification** | unverified |
| **depends on** | `t02-posterior-inclination` |
| **related** | `b03-gwtc5-cost` |
| **summary** | Done. iota_Q at merger with NRSur7dq4v2 for 1000 posterior samples of each of 171 GWTC events (through GWTC-5.0) that the surrogate covers at its own f_ref (>= 95 %). GW231123 ranks 1st of 171 by median \|iota_Q(0) - 90 deg\| (12.7 deg; next 23.3) and by P(< 20 deg) (0.83; next 0.42). Posterior only. |

<!-- /opsci:node-table -->

Last updated: 2026-09-27

<!-- The state of this task now, edited in place. At most 200 lines. A fresh agent given
AGENTS.md, the project context.md and this file must be able to take the correct next
action. Detail and history go in subcontext/ and log.md. -->

## Goal

$\iota_Q$ at merger for 1000 posterior samples of every GWTC event (through GWTC-5.0) that NRSur7dq4v2 covers at its own $f_{\rm ref}$, and where GW231123 sits among them. Full spec: `plan.md`.

## Current state

Plan approved by the user 2026-09-27; execution started. Output dirs created; `data/t04-gwtc-merger-incl/pe` links to the scratch `pe/` directory. Design decisions (user, 2026-09-27): covered events only (>= 95 % of samples); NRSur7dq4 label where present, else the default; no prior control; $\iota_Q$ only; extrapolated samples kept and flagged; all 282 files downloaded to scratch; no SU ceiling; autonomous. Origin: an estimate of the cost (GWOSC: 282 events with posteriors; 175 with median detector-frame $M\ge66\,M_\odot$; ~270 CPU-h at 5.59 CPU-s per sample from t02).

## S2 progress (2026-09-27)

- Code: `src/merger_inclination/params.py` gains `read_posterior` and `find_f_ref` (a combined `Mixed` label has no f_ref; it takes the component labels' value when they agree; GWTC-2.1 files checked). `coverage.py`: exact predictor that repeats gwsurrogate's own refusals (hard limits q <= 6.01 and |chi| <= 1; omega_ref <= 0.201; omega_ref = pi f_ref M >= omega_0 from the dynamics fit at node 0); 6.6 us per sample. `batch.sample_inclination(..., emission=False)` computes iota_Q only. `gwtc.py`: chunk runner over a flat selection file. Tests: `src/tests/test_reader.py` (pass).
- Scripts, not yet run: `S2/select_samples.py INVENTORY DATE`, `S2/validate_coverage.py SELECTION.csv DATE`.
- MEASURED (test in `data/t04-gwtc-merger-incl/test/gw231123/`): 20 GW231123 samples give the same iota_Q(0) as t02 (max diff 0.0 deg; gate a) and max |iota_Q(t_ref) - iota| = 6.0e-4 rad (gate b), with 0.19 s per sample for iota_Q only (t02's 5.59 s included iota_E).
- Deviation from the plan: gwsurrogate refuses q > 6.01, so samples with q > 6 count as uncovered, not flagged. The extrapolation flag is the surrogate's soft limit (q > 4.01 or |chi_i| > 0.801).
- Caveat (not tested): Mixed labels combine IMRPhenomXPHM and SEOBNRv4PHM samples, and the line of sight N = n(iota, pi/2 - phase) assumes the LAL-frame meaning of `phase` for each of them.

## Result (2026-09-27)

Done. `r-t04-gwtc-merger-rank` (`results/`); numbers and limits in `S4/results.md`; plots `S4/hist_2026-09-27.png`, `S4/contours_2026-09-27.png`; per-event table `S4/events_2026-09-27.csv`.

- S1: 282 files (`S1/download.md`). S2: 171 events included, gate passed (`S2/test_run.md`). S3: array 20931461, 170000 samples, 0 failed, 32.8 CPU-h charged (`S3/run.md`).
- GW231123 ranks 1st of 171 by median $|\iota_Q(0)-90^\circ|$ ($12.7^\circ$; next $23.3^\circ$) and by $P(<20^\circ)$ (0.83; next 0.42; median of the others 0.09). The runners-up were already near edge-on at $f_{\rm ref}$. GW231123 moves toward edge-on between $f_{\rm ref}$ and merger with probability 0.995 (others: median 0.46, max 0.80).
- Deviations from the plan: samples with $q>6.01$ are refused by gwsurrogate and count as uncovered (the plan said flag them); the extrapolation flag uses the soft limits $q>4.01$ or $|\chi_i|>0.801$. Three events are excluded because their files hold conflicting $f_{\rm ref}$ values.
- Untested caveat: Mixed and IMRPhenomXPHM posteriors assume the LAL-frame meaning of `phase` in $N=n(\iota,\pi/2-\phi)$.

## In flight

Nothing.

## Next step

None within the plan. Waiting on the user: whether `r-t04-gwtc-merger-rank` is a milestone; whether to add a prior control per event, or to check the `phase` convention of the non-NRSur posteriors.

## Open questions

None.

## Pointers

- Plan: `plan.md`. t02 code and data: `tasks/t02-posterior-inclination/context.md`.
