---
id: t06-merger-incl-flexibility
title: Waveform flexibility vs inclination at merger, at the GW231123 max-L parameters
short_name: incl-flex
type: task
status: active
depends_on:
- t01-merger-inclination
privacy: public
summary: 'S1 done: at the NRSur max-L parameters, lines of sight drawn uniformly within bands of $\lvert\iota_Q(0)-90^\circ\rvert$ give waveforms whose shape varies widely edge-on and mostly by a phase shift face-on; edge-on peak strain is 2-4 times lower. Plots only, no result yet.'
verification: unverified
---

# Waveform flexibility vs inclination at merger, at the GW231123 max-L parameters

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t06-merger-incl-flexibility` |
|---|---|
| **short name** | `incl-flex` |
| **status** | active |
| **privacy** | public |
| **verification** | unverified |
| **depends on** | `t01-merger-inclination` |
| **summary** | S1 done: at the NRSur max-L parameters, lines of sight drawn uniformly within bands of $\lvert\iota_Q(0)-90^\circ\rvert$ give waveforms whose shape varies widely edge-on and mostly by a phase shift face-on; edge-on peak strain is 2-4 times lower. Plots only, no result yet. |

<!-- /opsci:node-table -->

Last updated: 2026-11-27

<!-- The state of this task now, edited in place. At most 200 lines. A fresh agent given
AGENTS.md, the project context.md and this file must be able to take the correct next
action. Detail and history go in subcontext/ and log.md. -->

## Goal

Show how much the H1 and L1 waveform can change when only the line of sight changes (fixed GW231123 NRSur max-L parameters), in bands of inclination at merger $\lvert\iota_Q(0)-90^\circ\rvert$ of equal width, each sampled uniformly in prior volume. A first look before the robustness study discussed with the user (frame and coprecessing-waveform leeway, below).

## Current state

No plan (small task). S1 done 2026-11-27: `S1/flex_plots.py`, plots `S1/strain_bands_2026-11-27.png` (strain) and
`S1/strain_bands_norm_2026-11-27.png` (peak-normalised), numbers `S1/summary_2026-11-27.json`. 5 bands of 10 deg, 60
lines of sight each, seed 0; $\psi$, sky, distance and $t_c$ fixed at the max-L values.

- MEASURED (summary json): median peak $\lvert h\rvert$ ($10^{-21}$) H1 0.76, 1.37, 1.91, 2.42, 2.73 from edge-on to face-on band; L1 0.99 ... 3.39.
- Seen in the plots, not quantified: face-on, the azimuth about the merger axis acts as a phase shift; edge-on, the shape
  (amplitude modulation, loudest cycle, beating near merger) changes.
- Continuity check (`S1/neighbour_check.py`, MEASURED): H1 overlap (no PSD, no time or phase maximisation) of the max-L
  strain with lines of sight 2, 5, 10, 20 deg away: 0.99-1.00, 0.95-0.98, 0.70-0.90, 0.12-0.68.

S2 done 2026-11-27 (user's request: normalise amplitudes; equal prior volume per band; one sign of
$\iota_Q(0)-90^\circ$ per figure): `S2/signed_bands.py`, `S2/strain_bands_norm_neg_2026-11-27.png` ($\iota_Q(0)<90^\circ$,
the max-L side) and `..._pos_...` ($\iota_Q(0)>90^\circ$). Bands: equal-width bins of $\lvert\cos\iota_Q(0)\rvert$, edges 0, 0.2, ..., 1,
each 1/10 of the sphere. S1's 10-deg bands had unequal prior volume ($\sin b-\sin a$: 17 % edge-on vs 1.5 % face-on).
Seen in the plots, not quantified: the two sides differ in every band; the max-L strain has longer early cycles than the
other draws in its band.

S3 done 2026-11-27 (user's request: align in time and phase): `S3/aligned_bands.py`, `S3/strain_bands_aligned_{neg,pos}_2026-11-27.png`,
`S3/summary_2026-11-27.json`. Each S2 draw is aligned to its band's medoid by maximising a white-noise network overlap
(H1+L1, $[-400,200]$ ms, Tukey 0.2) over one time shift and one phase. MEASURED median mismatch to the medoid, face-on to
edge-on band: neg side 0.004, 0.015, 0.029, 0.032, 0.069; pos side 0.004, 0.024, 0.065, 0.118, 0.097. Max-L line of
sight: mismatch 0.110 to its band's medoid (above 53 of 60 draws). Control: known shift (37.25 samples, 1.1 rad) found,
overlap $1-10^{-14}$. Not PSD-weighted. Seen in the plots: edge-on, the post-merger part splits into two groups (strong vs weak ringdown).

Idea that motivated this (not yet a task): test whether edge-on at merger survives wide error bars on the precession frame
angles $\alpha,\beta,\gamma(t)$ and smooth corrections to the coprecessing modes, in a new PE on strain.

## In flight

Nothing.

## Next step

S1-S3 done. Optional follow-ups: PSD-weighted mismatch per band; quantify the edge-on post-merger split. The systematics-included PE idea moved to a separate brainstorm.

## Open questions

None.

## Pointers

None.
