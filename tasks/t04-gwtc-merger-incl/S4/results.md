---
status: done
---

# t04 S4: results (2026-09-27)

All numbers MEASURED by `pixi run python tasks/t04-gwtc-merger-incl/S4/aggregate.py` (summary `S4/summary_2026-09-27.json`, table `S4/events_2026-09-27.csv`) unless labelled.

## Coverage and completeness

- 282 GWOSC events with posteriors; 171 included (covered fraction $\ge0.95$), 107 excluded by coverage, 4 excluded for missing fields or an ambiguous $f_{\rm ref}$ (`S2/selection_2026-09-27.csv` lists every event with its reason).
- 170000 samples computed plus GW231123's 1000 from t02; 0 failures; every included event has 1000 evaluated samples (goal: $\ge990$).
- Compute: 32.8 CPU-h as charged (S3/run.md).

## Where GW231123 sits

$x=|\iota(f_{\rm ref})-90^\circ|$, $y=|\iota_Q(0)-90^\circ|$, degrees.

| | GW231123 | other 170 events |
|---|---|---|
| median $y$ | 12.7 (90 %: 3.0–32.1) | median of medians 51.0; range 23.3–73.0 |
| $P(y<20^\circ)$ | 0.834 | median 0.087; max 0.421; 3 events above 0.3 |
| median $x$ | 39.1 | median of medians 48.9 |
| $P(x<20^\circ)$ | 0.034 | max 0.411 |

GW231123 ranks **1st of 171** by median $y$ and by $P(y<20^\circ)$ (no tie). Next by median $y$: GW230814_230901 (23.3, $P=0.42$), GW190519_153544 (26.5, 0.37), GW191109_010717 (27.3, 0.39), GW241125_010116 (30.7, 0.30). The two runners-up are also the two events most likely to be near edge-on at $f_{\rm ref}$ ($P(x<20^\circ)=0.41$ and 0.38). GW231123 goes from $P(x<20^\circ)=0.03$ at $f_{\rm ref}$ to 0.83 at merger. The probability that the orbit is closer to edge-on at merger than at $f_{\rm ref}$, $P(y<x)$, is 0.995 for GW231123. For the other events the median is 0.46 and the largest is 0.80 (GW230919_215712); computed from `data/t04-gwtc-merger-incl/samples_2026-09-27.npz` as `mean(y < x)` over each event's 1000 samples.

Of the other 170 events, 57 have median $y$ below median $x$.

GW231123's values agree with t02 on the full 18185-sample posterior (median $y$ $12.6^\circ$, $P=0.82$); these 1000 are a subsample of the same rows.

## Limits

- Posterior only; no prior control per event (user's choice, plan.md). The ranking shows how near edge-on each event is at merger. It does not show how much the data moved each event away from its prior.
- Selection effect: only events with $\ge95\,\%$ of samples inside the surrogate's range are included. These are heavier or higher-$f_{\rm ref}$ events; the lightest included has median detector-frame $M=55.6\,M_\odot$.
- Mixed waveforms: 67 of the 170 other events use non-NRSur posteriors (Mixed IMRPhenomXPHM/SEOBNRv4PHM, or IMRPhenomXPHM-SpinTaylor), pushed through NRSur7dq4. The line of sight $N=n(\iota,\pi/2-\phi)$ assumes the LAL-frame meaning of `phase` for each of these models. This is not tested.
- Extrapolation: 95 % of GW231123's samples are outside NRSur7dq4's training range ($q>4.01$ or $|\chi_i|>0.801$), as known from t01; the median over other events is 28 %.
- $t=0$ is the peak of the total mode amplitude, as in t02 (t01's peak-ambiguity result applies).
