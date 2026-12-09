---
id: r-t04-gwtc-merger-rank
title: 'Among 171 GWTC events that NRSur7dq4 covers, GW231123 is the closest to edge-on at merger'
type: result
kind: figure
status: done
depends_on: [r-t02-near-edge-on-at-merger, r-t01-nrsur-extrapolation, r-t01-peak-ambiguity]
uses: [GWTC21PE, GWTC3PE, GWTC4PE, GWTC5PE, GW231123PE2025, Varma2019, gwsurrogate]
artifacts:
  - tasks/t04-gwtc-merger-incl/S4/hist_2026-09-27.png
  - tasks/t04-gwtc-merger-incl/S4/contours_2026-09-27.png
  - tasks/t04-gwtc-merger-incl/S4/events_2026-09-27.csv
  - tasks/t04-gwtc-merger-incl/S4/summary_2026-09-27.json
  - data/t04-gwtc-merger-incl/samples_2026-09-27.npz
code: [src/merger_inclination/coverage.py, src/merger_inclination/gwtc.py, src/merger_inclination/params.py, tasks/t04-gwtc-merger-incl/S2/select_samples.py, tasks/t04-gwtc-merger-incl/S4/aggregate.py]
summary: 'Over 171 events (1000 posterior samples each, all events of GWTC through 5.0 with $\ge95\,\%$ of samples inside NRSur7dq4v2 at their own $f_{\rm ref}$), GW231123 ranks 1st by median $|\iota_Q(0)-90^\circ|$ ($12.7^\circ$; next $23.3^\circ$) and by $P(|\iota_Q(0)-90^\circ|<20^\circ)$ (0.83; next 0.42, median 0.09). The runners-up were already near edge-on at $f_{\rm ref}$; GW231123 moves toward edge-on between $f_{\rm ref}$ and merger with probability 0.995 (other events: median 0.46, max 0.80). Posterior only, no prior control.'
verification: unverified
evidence: tasks/t04-gwtc-merger-incl/S4/provenance.yaml
---

# Among 171 GWTC events that NRSur7dq4 covers, GW231123 is the closest to edge-on at merger

![](../S4/hist_2026-09-27.png)

![](../S4/contours_2026-09-27.png)

MEASURED by `pixi run python tasks/t04-gwtc-merger-incl/S4/aggregate.py` (`S4/summary_2026-09-27.json`, `S4/events_2026-09-27.csv`). Numbers, method and limits: `S4/results.md`. Captions beside each plot.

Method: for each event, 1000 posterior samples are drawn from the samples NRSur7dq4v2 can start at the event's own $f_{\rm ref}$. Each sample's parameters at $f_{\rm ref}$ go through the surrogate, and $\iota_Q$ is computed at the peak of the total mode amplitude, as in t02. The coverage check repeats gwsurrogate's own refusal conditions and was validated on 500 samples near the cut (`S2/test_run.md`). GW231123's samples are rows of t02's results.

Limits (detail in `S4/results.md`): posterior only, with no prior control per event. The event set is restricted to heavy or high-$f_{\rm ref}$ events. 67 of the other events use IMRPhenomXPHM/SEOBNRv4PHM posteriors, and whether their `phase` convention matches the LAL frame assumed here is not tested. 95 % of GW231123's samples are outside NRSur7dq4's training range.
