---
id: r-t05-waveform-model-dependence
title: 'The edge-on-at-merger result depends on the waveform model of the posterior: median $\lvert\iota_Q(0)-90^\circ\rvert$ from $7.5^\circ$ to $53^\circ$'
type: result
kind: value
status: done
depends_on: [r-t02-near-edge-on-at-merger]
uses: [GW231123PE2025]
artifacts:
  - tasks/t05-other-wf-edge-on/S1/folded_bands_models_2026-11-26.png
  - tasks/t05-other-wf-edge-on/S1/summary_2026-11-26.json
  - tasks/t05-other-wf-edge-on/S2/phase_check.md
code: [src/merger_inclination/batch.py, tasks/t05-other-wf-edge-on/S1/aggregate.py, tasks/t05-other-wf-edge-on/S2/phase_check.py]
summary: 'Evolving 2000 posterior samples of each other waveform model with NRSur7dq4v2, the median $\lvert\iota_Q(0)-90^\circ\rvert$ is $7.5^\circ$ (XPHM-SpinTaylor), $21.4^\circ$ (TPHM), $26.8^\circ$ (SEOBNRv5PHM), $53.2^\circ$ (XO4a), against $12.6^\circ$ (NRSur7dq4) and $29.9^\circ$ (prior). The line of sight is checked to match the model''s own signal only for TPHM.'
verification: unverified
---

# The edge-on-at-merger result depends on the waveform model of the posterior

![](../S1/folded_bands_models_2026-11-26.png)

MEASURED from `S1/summary_2026-11-26.json` (`pixi run python
tasks/t05-other-wf-edge-on/S1/aggregate.py`; chunks computed on an IAS server with
`S1/array.sh`, code commit `77e0afd`). Degrees; median [5 %, 95 %].

| posterior | $n$ | $\lvert\iota-90^\circ\rvert$ at $f_{\rm ref}$ | $\lvert\iota_Q(0)-90^\circ\rvert$ | $P(<10^\circ)$ at $t=0$ | $P(<20^\circ)$ at $t=0$ |
|---|---|---|---|---|---|
| NRSur7dq4 (t02) | 18185 | 39.0 | 12.6 [3.0, 31.6] | 0.33 | 0.82 |
| IMRPhenomXPHM-SpinTaylor | 2000 | 20.1 | 7.5 [0.6, 19.0] | 0.65 | 0.96 |
| IMRPhenomTPHM | 2000 | 34.2 | 21.4 [11.5, 32.9] | 0.03 | 0.41 |
| SEOBNRv5PHM | 2000 | 39.2 | 26.8 [17.2, 38.9] | 0.004 | 0.11 |
| IMRPhenomXO4a | 2000 | 54.9 | 53.2 [29.4, 73.9] | 0.006 | 0.013 |
| prior (NRSur7dq4 run) | 5000 | 29.4 | 29.9 [2.8, 71.4] | 0.17 | 0.33 |

Limits. Every sample is evolved with NRSur7dq4v2, not with the model that produced it. The
line of sight $\hat N=n(\iota,\pi/2-\phi)$ reproduces the model's own signal for
IMRPhenomTPHM only (`S2/phase_check.md`, 5 samples per model); for the other three the
best-matching azimuth is offset and varies by sample, and the models match NRSur7dq4 at
equal parameters with overlap 0.67 to 0.97. Their rows are therefore not a measurement of
those models' inclination at merger. 7 % of the XO4a samples have mass ratio above 4.
