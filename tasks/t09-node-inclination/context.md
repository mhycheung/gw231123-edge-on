---
id: t09-node-inclination
title: Edge-on angle at merger from the nodes of the strain on the sphere
short_name: node-incl
type: task
status: done
depends_on:
- t02-posterior-inclination
- t05-other-wf-edge-on
related:
- t08-population-surprise
privacy: public
summary: 'Done: the four nodes of h at merger lie on a plane whose normal is the quaternion axis (|n.z|>0.99); theta_plane (angle from the line of sight to that plane) equals theta_Q to a median 0.5 deg; NRSur7dq4 posterior P(theta_plane<20 deg)=0.82 vs prior 0.33; other models 0.01-0.97. The closest-node-line angle theta_node was dropped (2026-12-02).'
verification: unverified
---

# Edge-on angle at merger from the nodes of the strain on the sphere

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t09-node-inclination` |
|---|---|
| **short name** | `node-incl` |
| **status** | done |
| **privacy** | public |
| **verification** | unverified |
| **depends on** | `t02-posterior-inclination`, `t05-other-wf-edge-on` |
| **related** | `t08-population-surprise` |
| **summary** | Done: the four nodes of h at merger lie on a plane whose normal is the quaternion axis (\|n.z\|>0.99); theta_plane (angle from the line of sight to that plane) equals theta_Q to a median 0.5 deg; NRSur7dq4 posterior P(theta_plane<20 deg)=0.82 vs prior 0.33; other models 0.01-0.97. The closest-node-line angle theta_node was dropped (2026-12-02). |

<!-- /opsci:node-table -->

Last updated: 2026-12-02

<!-- The state of this task now, edited in place. At most 200 lines. A fresh agent given
AGENTS.md, the project context.md and this file must be able to take the correct next
action. Detail and history go in subcontext/ and log.md. -->

## Goal

A second definition of edge-on at merger that does not use the coprecessing quaternions, from the nodes (zeros) of $h=h_+-ih_\times$ on the sphere at $t=0$, and its distribution over every GW231123 posterior. Used also by t08.

## Design (no plan; small task; user request 2026-12-02)

- Nodes: zeros of $h(t,\hat n)$ at $t=0$ (peak of the total amplitude), found as grid local minima of $\lvert h\rvert^2$ on 20000 Fibonacci points refined by Nelder–Mead; kept if $\lvert h\rvert/\max\lvert h\rvert<10^{-4}$. Code `src/merger_inclination/nodes.py`.
- $\theta_{\rm plane}$ (the headline): angle between $\hat N$ and the best-fit plane through the origin and all nodes, comparable to $\theta_Q=\lvert\iota_Q(0)-90^\circ\rvert$. $\theta_{\rm node}$, the angle between $\hat N$ and the line through the two closest nodes, was the first definition; user ruling 2026-12-02 (after S3): $\theta_{\rm node}$ is dropped as a definition of edge-on, because it is the angle to one line inside the node plane ($\theta_{\rm node}\ge\theta_{\rm plane}$, isotropic law $1-\cos\theta$; t09 S3); results are reported for $\theta_Q$ and $\theta_{\rm plane}$. It is still computed and stored.
- Waveform: NRSur7dq4 (v1), the model of the GW231123 NRSur PE (user ruling 2026-12-02; t02, t04, t05 used v2). Line of sight $\hat N=n(\iota,\pi/2-\phi)$; t05 S2 found this matches the model's own signal only for IMRPhenomTPHM.
- Sets: all posterior samples of `C00:NRSur7dq4` (18185), `C00:IMRPhenomTPHM` (18298), `C00:IMRPhenomXO4a` (16656), `C00:IMRPhenomXPHM-SpinTaylor` (19774), `C00:SEOBNRv5PHM` (17939), and 5000 NRSur prior samples. Runner `merger_inclination.nodes_batch`; inputs `S1/make_inputs.py`; array `S1/array.sh`.

## Current state

- MEASURED (test on samples 6096, 0, 1, 2 of `C00:NRSur7dq4`, $t=-20,0,+10\,M$): four nodes every time, $\lvert h\rvert/\max\lvert h\rvert\sim10^{-15}$ at the nodes; plane normal agrees with $\hat z_{\rm copr}$ to $\lvert\hat n\cdot\hat z\rvert\ge0.997$; RMS distance of the nodes from the plane 0.005–0.14. $\theta_{\rm plane}$ follows $\theta_Q$ within a few degrees; $\theta_{\rm node}$ also depends on the azimuth of $\hat N$ in the plane (max-L sample: $\theta_Q=0.5^\circ$, $\theta_{\rm node}=62.2^\circ$).
- Smoke test (5 samples each of XO4a and the prior): 0 failures, $\lvert\iota_Q(t_{\rm ref})-\iota\rvert\le0.01^\circ$, about 4 s per sample.

- S1 run: 960 chunks at IAS (proteus, nereid, neso, 4 Typhon nodes; anvil array 22519840 cancelled as duplicate), 0 failed samples, about 0.5 s per sample. Chunks in `data/t09-node-inclination/chunks/`.
- S2: `S2/theta_Q_plane_models_2026-12-02.png` (caption beside it; the version with $\theta_{\rm node}$ is in `archive/t09-node-inclination/S2/`), numbers `S2/summary_2026-12-02.json`, result `results/r-t09-node-edge-on.md`.

- S3 (check of the definitions): `S3/theta_node_vs_Q_2026-12-02.png`. MEASURED: $\theta_{\rm plane}=\theta_Q$ to median $0.5^\circ$ (corr 0.998); $\theta_{\rm node}\ge\theta_Q$ up to node non-coplanarity (0.6–0.8% of samples below by $>1^\circ$), since it is an angle to a line, not a plane. Prior CDFs follow $\sin\theta$ and $1-\cos\theta$. The prior difference follows from the definitions.

## In flight

Nothing.

## Next step

None in this task. t08 uses $\theta_Q$ and $\theta_{\rm plane}$ for the population comparison.

## Open questions

None.

## Pointers

t08 uses the same runner for the injections.
