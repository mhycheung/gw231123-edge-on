---
id: t05-other-wf-edge-on
title: Edge-on-ness at merger for the other waveform-model posteriors
short_name: other-wf-edge-on
type: task
status: done
depends_on:
- t02-posterior-inclination
privacy: public
summary: 'Done: evolved with NRSur7dq4v2, the median $\lvert\iota_Q(0)-90^\circ
vert$ is 7.5 (XPHM-ST), 21.4 (TPHM), 26.8 (SEOBNRv5PHM), 53.2 deg (XO4a) vs 12.6 (NRSur) and 29.9 (prior); line of sight verified only for TPHM. results/r-t05-waveform-model-dependence.md'
verification: unverified
---

# Edge-on-ness at merger for the other waveform-model posteriors

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t05-other-wf-edge-on` |
|---|---|
| **short name** | `other-wf-edge-on` |
| **status** | done |
| **privacy** | public |
| **verification** | unverified |
| **depends on** | `t02-posterior-inclination` |
| **summary** | Done: evolved with NRSur7dq4v2, the median $\lvert\iota_Q(0)-90^\circ vert$ is 7.5 (XPHM-ST), 21.4 (TPHM), 26.8 (SEOBNRv5PHM), 53.2 deg (XO4a) vs 12.6 (NRSur) and 29.9 (prior); line of sight verified only for TPHM. results/r-t05-waveform-model-dependence.md |

<!-- /opsci:node-table -->

Last updated: 2026-11-26

<!-- The state of this task now, edited in place. At most 200 lines. A fresh agent given
AGENTS.md, the project context.md and this file must be able to take the correct next
action. Detail and history go in subcontext/ and log.md. -->

## Goal

The t02 "edge-on-ness" plot, $\lvert\iota_Q(t)-90^\circ\rvert$ against $t/M$, for the other
waveform-model posteriors of GW231123, beside the `C00:NRSur7dq4` posterior and the prior.

## Design (no plan; small task)

- Labels `C00:IMRPhenomTPHM`, `C00:IMRPhenomXO4a`, `C00:IMRPhenomXPHM-SpinTaylor`,
  `C00:SEOBNRv5PHM` of the t01 release file. `C00:Mixed` left out: it is a combination of
  the other runs (not checked which).
- A random subset of 2000 posterior samples per label (seed 0, `--n-sub` in
  `merger_inclination.batch`), enough for the median and 68 % bands.
- Each sample is evolved with NRSur7dq4v2 as in t02: the curves show the other models'
  posteriors at $f_{\rm ref}=10$ Hz, evolved with NRSur dynamics, not the models' own.
- Line of sight $\hat N=n(\iota,\pi/2-\phi)$ assumes the LAL meaning of `phase` in each
  model; S2 tests that.
- NRSur and prior curves reuse t02 (all 18185 and 5000 samples).

## Current state

Done 2026-11-26. S1: 80 chunks, 0 failures of 8000 samples, run on an IAS server (16 workers)
instead of anvil array 22429204 (held, then cancelled); chunks copied to
`data/t05-other-wf-edge-on/chunks/`, logs in `ias_logs/`. Plot
`S1/folded_bands_models_2026-11-26.png`, numbers `S1/summary_2026-11-26.json`, result
`results/r-t05-waveform-model-dependence.md`. S2 phase check `S2/phase_check.md`: the line of
sight matches the model's own signal for IMRPhenomTPHM only.

- S3 (2026-11-26, on request): density plot of $\lvert\iota-90^\circ\rvert$ at $f_{\rm ref}$ and $t=0$
  per model (`S1/folded_density_models_2026-11-26.png`); $h_+$ vs $h_\times$ of each model's
  max-L sample with its own model (`S3/hp_hc_maxL_models_2026-11-26.png`, `S3/lissajous.py`;
  SEOBNRv5PHM through an external pyseobnr environment, `SEOB_*` variables as in S2).

## In flight

Nothing.

## Next step

None in this task. Possible follow-up: evaluate each model's own precession (its
coprecessing frame) instead of NRSur evolution, at least for SEOBNRv5PHM and XPHM-SpinTaylor.

## Open questions

- Owner: how to treat models whose line of sight does not match NRSur (S2).

## Pointers

t02 `S3/aggregate.py` (the original folded plot); t04 caveat on the `phase` convention.
