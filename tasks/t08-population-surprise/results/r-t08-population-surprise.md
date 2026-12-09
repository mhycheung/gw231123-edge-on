---
id: r-t08-population-surprise
title: 'Under the GWTC-5 population with O4 selection, a detected binary at GW231123''s mass is at least as edge-on at merger with probability 0.07 (quaternion axis) or 0.06 (node plane)'
type: result
kind: value
status: done
depends_on: [r-t09-node-edge-on, r-t02-near-edge-on-at-merger, r-t05-waveform-model-dependence]
uses: [GW231123PE2025, Varma2019, gwsurrogate, Tenorio2026exceptionality]
artifacts:
  - tasks/t08-population-surprise/S3/results.md
  - tasks/t08-population-surprise/S3/summary_gwtc5_2026-12-02.json
  - tasks/t08-population-surprise/S3/theta_Q_plane_detected_vs_gw231123_gwtc5_2026-12-02.png
  - tasks/t08-population-surprise/S3/edge_fraction_Q_plane_vs_mass_gwtc5_2026-12-02.png
code: [src/population/model.py, src/merger_inclination/nodes.py, src/merger_inclination/nodes_batch.py, tasks/t08-population-surprise/S1/select_injections.py, tasks/t08-population-surprise/S3/analysis.py, tasks/t08-population-surprise/S3/plots.py]
summary: 'GWTC-5 default BBH population (GW231123 included), O4a+O4b found injections (FAR < 1/yr) with theta from NRSur7dq4 v1, GW231123 NRSur posterior reweighted to the population: p_edge = 0.067 (90% over draws 0.045-0.093) for theta_Q and 0.064 (0.043-0.090) for theta_plane. Selection suppresses edge-on at merger about threefold at this mass (theta < 20 deg: 0.10 detected vs 0.34 isotropic, both angles). Strongly waveform-dependent on the observed side: 0.038 (XPHM-ST) to 0.59 (XO4a) for theta_Q. The node-line angle theta_node was dropped (2026-12-02).'
verification: unverified
evidence: tasks/t08-population-surprise/S3/provenance.yaml
---

# How surprising is GW231123's edge-on merger, given its mass and the selection?

![](../S3/theta_Q_plane_detected_vs_gw231123_gwtc5_2026-12-02.png)

![](../S3/edge_fraction_Q_plane_vs_mass_gwtc5_2026-12-02.png)

MEASURED by `S3/analysis.py` (command, every variant, controls and limits in `S3/results.md`; captions beside each plot).

- Headline (GWTC-5 population, NRSur7dq4 posterior reweighted to it): the probability that a detected binary at GW231123's mass ($M_{\rm src}\approx240\,M_\odot$) is at least as edge-on at merger as GW231123 is $p_{\rm edge}=0.067$ for $\theta_Q=\lvert\iota_Q(0)-90^\circ\rvert$ and 0.064 for $\theta_{\rm plane}$ (angle to the plane of the four nodes of $h$; t09). 90% ranges over the population hyperposterior: 0.045–0.093 and 0.043–0.090. GWTC-4: 0.055 and 0.053.
- The cause is selection. At this mass, detected binaries have $\theta_Q<20^\circ$ with probability 0.10, against 0.34 for an isotropic line of sight; the same for $\theta_{\rm plane}$. The suppression holds from 60 to $400\,M_\odot$ and weakens slowly with mass.
- Population reweighting makes GW231123 more edge-on (median $\theta_Q$ $9.8^\circ$, against $13.0^\circ$ under the PE prior). Without reweighting: 0.081 ($\theta_Q$) and 0.078 ($\theta_{\rm plane}$).
- The main uncertainty is the waveform model of GW231123's posterior: with XPHM-SpinTaylor $p_{\rm edge}(\theta_Q)=0.038$; TPHM 0.10; SEOBNRv5PHM 0.16; XO4a 0.59 ($\theta_{\rm plane}$: 0.034, 0.11, 0.15, 0.58).
- Control in every run: a random detected injection in GW231123's place gives $0.500\pm0.002$.
- Dropped: the first version also reported $\theta_{\rm node}$ (angle to the line through the two closest nodes; $p_{\rm edge}=0.040$). That angle measures closeness to one direction within the node plane, not edge-on (t09 S3), and was dropped by user ruling (2026-12-02). Its numbers remain in the summary files.
