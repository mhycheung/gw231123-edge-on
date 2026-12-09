---
id: r-t12-novelty
title: 'Novelty check (to 2026-12-02): the observation that GW231123 is edge-on at merger was stated qualitatively in Cheung et al. 2026; every quantitative result and method of t02–t10 was not found in the literature'
type: result
kind: statement
status: done
depends_on: []
uses: [Cheung:2026pky, LIGOScientific:2025rsn, Siegel:2025xgb, Bini:2026kwz, Zhu:2023fnf]
artifacts:
  - tasks/t12-novelty-lit-check/subcontext/A_gw231123.md
  - tasks/t12-novelty-lit-check/subcontext/B_orientation_methods.md
  - tasks/t12-novelty-lit-check/subcontext/C_waveform_error.md
code: []
summary: 'Edge-on at merger, the flexibility explanation and the detection-volume argument appear first, qualitatively, in App. C of Cheung et al. 2026 (arXiv:2607.21834, the user''s group); the waveform dependence of the inclination is known at f_ref only. Not found anywhere: the posterior-vs-prior numbers, the 171-event ranking, the metric-volume ratio, the population p, the node-plane angle, the perturbed-surrogate and frame-leeway robustness tests, and evolving other models'' samples with NRSur7dq4.'
verification: unverified
---

# Is the project's work new?

Search, 2026-12-02: all 377 INSPIRE records citing the discovery paper (titles and abstracts grepped for orientation
keywords), 85 arXiv results for `abs:GW231123`, and targeted INSPIRE, arXiv and web searches for each method. Read in
full where relevant (texts in `lit_cache/`). Details and verbatim quotes: `subcontext/A_gw231123.md`,
`B_orientation_methods.md`, `C_waveform_error.md`.

| project work | verdict | closest prior work |
|---|---|---|
| GW231123 edge-on at merger (t01, t02) | partly done, qualitative | [@Cheung:2026pky] App. C: "when fit by an unlensed model, its orientation is close to edgeon at the time of merger"; $\iota_{\rm merger}$ from the NRSur7dq4 quaternions, posterior "∼ π/2" (Fig. 12). No prior comparison, no numbers. [@Siegel:2025xgb] Sec. IV.D: the ringdown amplitudes might need "a viewing angle closer to the remnant's equator than its poles". |
| Ranked most edge-on at merger of 171 GWTC events (t04) | not found | catalogue orientation work uses $\theta_{JN}$ at $f_{\rm ref}$ (arXiv:2204.00968) |
| Metric volume per unit prior vs inclination at merger, $R_{\rm edge}=18$ (t03) | hypothesis stated, computation not found | [@Cheung:2026pky] App. C: "the waveform seems to have the flexibility to fit away components in the data"; prior-volume discussions elsewhere concern the distance prior only |
| Population probability $p\approx0.067$ (t08) | heuristic stated, computation not found | [@Cheung:2026pky] App. C: "face-on mergers would have a higher detection volume"; selection on $\cos\iota$ at $f_{\rm ref}$ is standard |
| Waveform dependence (t05) | done at $f_{\rm ref}$, not at merger | [@LIGOScientific:2025rsn], [@Bini:2026kwz] Sec. I: "XPHM supports an edge-on system … XO4a finds a nearly face-on system" |
| Node-plane angle (t09) | not found | Majorana stars of local polarization (arXiv:1903.08166) are a different object |
| Perturbed NRSur7dq4 fits (t10), frame leeway (t07) | ingredients exist, method not found | waveform-error marginalisation for aligned-spin models (arXiv:2503.23304, 2410.17168), splines (arXiv:2604.21859), pSEOBNRv5PHM (arXiv:2504.10130) |
| Angle at merger as a method (t01, t02) | partly done | [@Zhu:2023fnf] Eq. (1): angle between $dJ/dt$ at $t_{\rm peak}$ and $\chi_f$, NR only, no line of sight |

## Limits

- The first statement of the edge-on observation is the user's group's own paper, so novelty here means the
  quantitative work, not the observation.
- Google Scholar and ADS were not searched. A GW231123 paper that neither has GW231123 in its arXiv abstract nor cites
  the discovery paper would be missed.
- Several methods papers (Ashton & Khan model averaging, Pürrer & Haster, Varma et al. GPR remnant errors) were seen
  only as abstracts or snippets. They concern model mixing or remnant errors and would not change the t10 verdict;
  I have not verified this by reading them.
- "Not found" means not found by these searches.
