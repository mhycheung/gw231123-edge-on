---
id: r-t09-node-edge-on
title: 'The plane of the four nodes of the strain at merger recovers the coprecessing frame; by it GW231123 (NRSur7dq4) is within 20 deg of edge-on with probability 0.82 against 0.33 a priori'
type: result
kind: figure
status: done
depends_on: [r-t02-near-edge-on-at-merger, r-t05-waveform-model-dependence]
uses: [GW231123PE2025, Varma2019, gwsurrogate]
artifacts:
  - tasks/t09-node-inclination/S2/theta_Q_plane_models_2026-12-02.png
  - tasks/t09-node-inclination/S2/summary_2026-12-02.json
  - tasks/t09-node-inclination/S3/theta_node_vs_Q_2026-12-02.png
code: [src/merger_inclination/nodes.py, src/merger_inclination/nodes_batch.py, tasks/t09-node-inclination/S1/make_inputs.py, tasks/t09-node-inclination/S1/array.sh, tasks/t09-node-inclination/S2/aggregate.py, tasks/t09-node-inclination/S3/scatter.py]
summary: 'At $t=0$ the strain $h=h_+-ih_\times$ of NRSur7dq4 (v1) has exactly four zeros on the sphere in all 95852 GW231123 posterior and prior samples. The normal of the best-fit plane through them agrees with the quaternion axis to $\lvert\hat n\cdot\hat z_{\rm copr}\rvert>0.99$, and $\theta_{\rm plane}$ (angle between the line of sight and that plane) equals $\theta_Q=\lvert\iota_Q(0)-90^\circ\rvert$ to a median $0.5^\circ$. NRSur7dq4 posterior: median $\theta_{\rm plane}=12.5^\circ$, $P(\theta_{\rm plane}<20^\circ)=0.82$ (prior 0.33); $\theta_Q$: $13.1^\circ$, 0.80. Other models: 0.01–0.97. The closest-node-line angle $\theta_{\rm node}$ was dropped as a definition of edge-on (2026-12-02).'
verification: unverified
---

# Nodes of the strain at merger: a second definition of edge-on

![](../S2/theta_Q_plane_models_2026-12-02.png)

MEASURED by `pixi run python tasks/t09-node-inclination/S2/aggregate.py data/t09-node-inclination/chunks tasks/t09-node-inclination/S2 2026-12-02` (`S2/summary_2026-12-02.json`), on the chunks of `S1/array.sh` run at IAS (960 chunks, 0 failed samples).

| posterior | median $\theta_Q$ | $P(\theta_Q<20^\circ)$ | median $\theta_{\rm plane}$ | $P(\theta_{\rm plane}<20^\circ)$ |
|---|---|---|---|---|
| NRSur7dq4 | $13.1^\circ$ | 0.80 | $12.5^\circ$ | 0.82 |
| IMRPhenomTPHM | $21.9^\circ$ | 0.39 | $23.1^\circ$ | 0.33 |
| IMRPhenomXO4a | $53.2^\circ$ | 0.012 | $52.6^\circ$ | 0.014 |
| IMRPhenomXPHM-SpinTaylor | $7.7^\circ$ | 0.96 | $7.0^\circ$ | 0.97 |
| SEOBNRv5PHM | $27.5^\circ$ | 0.11 | $25.8^\circ$ | 0.15 |
| NRSur7dq4 prior | $30.0^\circ$ | 0.33 | $29.9^\circ$ | 0.33 |

Method: `src/merger_inclination/nodes.py` finds the zeros of $h(t=0,\hat n)=\sum_{\ell m}h_{\ell m}(0)\,{}_{-2}Y_{\ell m}(\hat n)$ as local minima of $\lvert h\rvert^2$ on 20000 Fibonacci points, refined by Nelder–Mead, kept if $\lvert h\rvert/\max\lvert h\rvert<10^{-4}$ (they reach $\sim10^{-15}$). The plane normal $\hat m$ is the eigenvector with the smallest eigenvalue of $\sum_k\hat n_k\hat n_k^{\sf T}$ over the four nodes (the plane through the origin that minimises $\sum_k(\hat n_k\cdot\hat m)^2$), and $\theta_{\rm plane}=\arcsin\lvert\hat m\cdot\hat N\rvert$. Controls in the same run: $\lvert\iota_Q(t_{\rm ref})-\iota\rvert\le0.094^\circ$ in every set; the prior reproduces the isotropic law $P(\theta<20^\circ)=\sin20^\circ=0.342$ ($\theta_Q$: 0.332, $\theta_{\rm plane}$: 0.334).

Sample by sample (`S3/theta_node_vs_Q_2026-12-02.png`, `S3/scatter_stats_2026-12-02.json`): $\theta_{\rm plane}$ against $\theta_Q$ has correlation 0.998 and median absolute difference $0.5^\circ$ in both the prior and the NRSur posterior. The difference comes from the nodes lying slightly off one plane (higher modes and $(2,\pm1)$).

$\theta_Q$ here uses NRSur7dq4 (v1), the model of the GW231123 NRSur PE; t02 used v2 and found median $12.6^\circ$, $P(<20^\circ)=0.82$.

**Dropped: $\theta_{\rm node}$.** The first version of this result used $\theta_{\rm node}$, the angle between $\hat N$ and the line through the two closest nodes. That line lies in the node plane, so $\theta_{\rm node}\ge\theta_{\rm plane}$ and it also depends on the azimuth of $\hat N$ within the plane; its isotropic law is $1-\cos\theta$ ($P(<20^\circ)=0.06$), not $\sin\theta$. It measures closeness to one direction, not edge-on, and was dropped by user ruling (2026-12-02). Its numbers stay in `S2/summary_2026-12-02.json` (NRSur posterior: median $20.3^\circ$, $P(<20^\circ)=0.49$).

Limits: for XPHM-SpinTaylor, XO4a and SEOBNRv5PHM, $\hat N=n(\iota,\pi/2-\phi)$ does not reproduce the model's own signal in NRSur (t05 S2); $\theta_Q$ and $\theta_{\rm plane}$ do not depend on the azimuth of $\hat N$ about the frame axis, but those rows still evolve the other models' parameters with NRSur. 95% of the NRSur samples are outside the surrogate's training range (t04). Only $t=0$ is evaluated.
