# Project context: Is GW231123 edge-on at merger?

Last updated: 2026-12-02

<!-- The state of the project now, edited in place by the main agent. At most 200 lines.
Test for every edit: could a fresh agent, given only AGENTS.md and this file, take the
correct next action without asking anything? History goes in log/, not here. -->

## Goal

<!-- Two lines. -->

## Tasks

| id | status | what | pointer |
|---|---|---|---|
| t12-novelty-lit-check | done | Novelty check: edge-on at merger, flexibility and detection-volume arguments stated qualitatively first in Cheung et al. 2026 App. C; every quantitative result and method of t02–t10 not found elsewhere | `tasks/t12-novelty-lit-check/context.md` |
| t11-group-meeting-slides | done | Group-meeting deck (3 December 2026), nbi-llm-slides format, published on GitHub Pages (`gw231123-edge-on-slides`) | `tasks/t11-group-meeting-slides/context.md` |
| t09-node-inclination | done | Edge-on angle from the four nodes of $h$ on the sphere at merger. Node plane = quaternion frame; $\theta_{\rm plane}=\theta_Q$ to $0.5^\circ$; NRSur7dq4 posterior $P(\theta_{\rm plane}<20^\circ)=0.82$ vs prior 0.33. Node-line angle $\theta_{\rm node}$ dropped (ruling 2026-12-02) | `tasks/t09-node-inclination/context.md` |
| t10-sur-internal-tweaks | done | Smooth tweaks of NRSur7dq4's internal fits in the high-spin regime, then max-L refits of GW231123: max-L $\iota_Q(t_{\rm peak})$ within $30^\circ$ of edge-on for 40/40 models at $\sigma\le0.1$, 36/40 at 0.2; NRSur7dq4's NR errors match $\sigma\approx0.05$–0.1 | `tasks/t10-sur-internal-tweaks/context.md` |
| t08-population-surprise | done | Detected binary at GW231123's mass at least as edge-on at merger: $p=0.067$ ($\theta_Q$), $0.064$ ($\theta_{\rm plane}$), GWTC-5 population, O4 injections; selection suppresses edge-on about threefold to fourfold; waveform-dependent (0.038–0.59) | `tasks/t08-population-surprise/context.md` |
| t07-frame-leeway-pe | active | NRSur7dq4 plus smooth leeway in the precession frame and coprecessing modes: does edge-on at merger survive? S1 done: frame leeway of $5^\circ$ gives a band up to 1.7–2.5 noise units near merger. S1b done: NR–NRSur axis differences (0.8–5.5°) match $\sigma_\omega\approx1$–$2^\circ$ | `tasks/t07-frame-leeway-pe/context.md` |
| t06-merger-incl-flexibility | active | H1/L1 strain at the NRSur max-L parameters, line of sight drawn uniformly in bands of $\lvert\iota_Q(0)-90^\circ\rvert$: shape varies widely edge-on, mostly a phase shift face-on (plots, S1) | `tasks/t06-merger-incl-flexibility/context.md` |
| t05-other-wf-edge-on | done | Other waveform-model posteriors evolved with NRSur7dq4v2: median $\lvert\iota_Q(0)-90^\circ\rvert$ 7.5 (XPHM-ST) to 53 deg (XO4a), vs 12.6 NRSur; line of sight checked only for TPHM | `tasks/t05-other-wf-edge-on/context.md` |
| t04-gwtc-merger-incl | done | $\iota_Q$ at merger over 171 GWTC events covered by NRSur7dq4 (1000 samples each). GW231123 ranks 1st by median $\lvert\iota_Q(0)-90^\circ\rvert$ (12.7 deg; next 23.3) and by $P(<20^\circ)$ (0.83; next 0.42); posterior only | `tasks/t04-gwtc-merger-incl/context.md` |
| t03-mismatch-volume | done | Mismatch-metric volume per unit prior probability vs $\iota_Q(0)$. Edge-on at merger: ratio of medians $R_{\rm edge}=18$ (16–20), not rising with $\chi_p$, though median $s$ rises with $\chi_p$ (milestone figure); tracks weak network signal; posterior samples 1.13 | `tasks/t03-mismatch-volume/context.md` |
| t02-posterior-inclination | done | iota_Q(t), iota_E(t) over the NRSur posterior and prior. Posterior median \|iota_Q - 90\| 39 deg at f_ref, 12.6 deg at t = 0; P(within 20 deg of edge-on at t = 0) 0.82 vs prior 0.33 | `tasks/t02-posterior-inclination/context.md` |
| t01-merger-inclination | done | Orbital inclination at peak strain from NRSur7dq4v2, applied to GW231123. ML sample: iota 64 deg at f_ref, iota_Q 82-90 deg at the near-equal strain peaks | `tasks/t01-merger-inclination/context.md` |

## In flight


t06: S1–S3 plots made; waiting on the user's reading.
t07: S1 and S1b done; hold before S2 (the user chooses leeway widths and shape).

## Next step

t07: hold before S2; the user chooses the leeway widths and shape from the S1 and S1b plots.

## Waiting on the user

- t01: report iota at a single t*, or the iota_Q range over the three near-equal peaks of
  |h| (82-90 deg)? Asked on Slack 2026-09-25. See `tasks/t01-merger-inclination/context.md`.
- t02: main band plot as |iota - 90 deg| or iota as planned? Asked on Slack 2026-09-25.
- t03: review two deviations from the S1 gate wording (`tasks/t03-mismatch-volume/S1/controls.md`); deviation 2 closed in S3.
- t03: headline statistic (ratio of medians, chosen, vs the plan's ratio of means), whether to add the distance-weighted score, and `milestone` for `r-t03-edge-on-metric-volume` (the user made the $s$ vs $|\cos\iota_Q(t_{\rm peak})|$ figure a milestone instead, 2026-09-25). See `tasks/t03-mismatch-volume/context.md`, "Open questions". Posted to the Feed 2026-09-25.

## Open questions

- t04: milestone for `r-t04-gwtc-merger-rank`? Add a prior control per event, or check the `phase` convention of non-NRSur posteriors? See `tasks/t04-gwtc-merger-incl/context.md`.

## Rules in force

<!-- Rule ids from rules/README.md that apply to current work, e.g. "R01, R03". -->
