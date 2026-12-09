---
id: t08-population-surprise
title: How surprising is the most massive BBH being edge-on at merger, under the LVK population with selection
  effects
short_name: pop-surprise
type: task
status: done
depends_on:
- t02-posterior-inclination
- t04-gwtc-merger-incl
related:
- t05-other-wf-edge-on
privacy: public
summary: 'Done: under the GWTC-5 population (GW231123 included) with O4a+O4b selection, a detected binary at GW231123''s mass is at least as edge-on at merger with probability 0.067 (theta_Q; 90% over draws 0.045-0.093) or 0.064 (theta_plane; 0.043-0.090); selection suppresses edge-on at merger about threefold to fourfold; theta_node dropped 2026-12-02; strongly waveform-dependent (0.038 XPHM-ST to 0.59 XO4a).'
verification: unverified
---

# How surprising is the most massive BBH being edge-on at merger, under the LVK population with selection effects

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t08-population-surprise` |
|---|---|
| **short name** | `pop-surprise` |
| **status** | done |
| **privacy** | public |
| **verification** | unverified |
| **depends on** | `t02-posterior-inclination`, `t04-gwtc-merger-incl` |
| **related** | `t05-other-wf-edge-on` |
| **summary** | Done: under the GWTC-5 population (GW231123 included) with O4a+O4b selection, a detected binary at GW231123's mass is at least as edge-on at merger with probability 0.067 (theta_Q; 90% over draws 0.045-0.093) or 0.064 (theta_plane; 0.043-0.090); selection suppresses edge-on at merger about threefold to fourfold; theta_node dropped 2026-12-02; strongly waveform-dependent (0.038 XPHM-ST to 0.59 XO4a). |

<!-- /opsci:node-table -->

Last updated: 2026-12-02

<!-- The state of this task now, edited in place. At most 200 lines. A fresh agent given
AGENTS.md, the project context.md and this file must be able to take the correct next
action. Detail and history go in subcontext/ and log.md. -->

## Goal

$p_{\rm edge}=P_{\rm det}(\theta\le\theta_{\rm obs}\mid M\approx M_{\rm obs})$ and the edge-on/face-on odds, for $\theta_Q=\lvert\iota_Q(0)-90^\circ\rvert$ and the node-plane angle $\theta_{\rm plane}$ (t09; $\theta_{\rm node}$ dropped, see rulings), under the LVK population fit with GW231123 included, with selection from the LVK O4a+O4b found injections; GW231123's posterior reweighted to the population. Full spec: `plan.md`.

## Current state

User rulings 2026-12-02: no mass-rarity statistic and no leave-one-out; both $\theta$ definitions; NRSur7dq4 (v1) everywhere; run to completion without holds; IAS resources allowed. Later the same day: user ruling 2026-12-02 (after S3): $\theta_{\rm node}$ is dropped as a definition of edge-on, because it is the angle to one line inside the node plane ($\theta_{\rm node}\ge\theta_{\rm plane}$, isotropic law $1-\cos\theta$; t09 S3); results are reported for $\theta_Q$ and $\theta_{\rm plane}$. No rerun was needed: `S3/analysis.py` already computed $\theta_{\rm plane}$ in every run.

- S1 (MEASURED): the cumulative O1–O4b injection file has no `coa_phase` or `fref`; the O4a+O4b file (Zenodo 19500064) has both. Found (min FAR $<1\,{\rm yr}^{-1}$ over cWB-BBH, PyCBC, GstLAL, MBTA): 986829 of 2959534 recorded; 711541 with $M_{\rm src}\ge60\,M_\odot$, all IMRPhenomXPHM at $f_{\rm ref}=16$ Hz (`S1/select_injections.log`). Data: `data/t08-population-surprise/`.
- S1 literature: Tenorio & Gerosa 2026 (arXiv:2601.02467v2) read in full (`S1/sources.md`): they simulate mock catalogues with measurement error; they do not treat orientation or leave-one-out.
- Population: the GWTC-5 default BBH model file is in `popsummary_files.tar.gz` (25 GB, Zenodo 20292639, downloading to scratch). Meanwhile the GWTC-4 default model (same family; GW231123 included through its `C00:NRSur7dq4` samples) from `GWTC-4.0-aux.tar.gz` is used.
- Population model `src/population/model.py`, checked against the popsummary grids for 200 draws (`S3/check_model_gwtc4.json`): spins and redshift exact; $m_1$ above $30\,M_\odot$ within $4\times10^{-4}$. The mixture convention (BPL weight $\lambda_0$, low peak $\lambda_1$, high peak $1-\lambda_0-\lambda_1$, truncated peaks) was fitted to the grids, not read from code.
- Reweighting control against LVK's own reweighted GW231123 samples (`S3/check_reweight_gwtc4.json`): inconclusive. Ours moves $q$, $a_1$, $\cos t_1$, $z$ the same way as LVK's but does not match (KS $p<10^{-3}$); LVK's samples are not rows of the released NRSur posterior (nearest-neighbour distance in spins 0.004–0.24), so the two are not the same input.
- S2: $\theta$ for all 711541 found injections (run at IAS, Typhon and servers, `S2/ias_worker.sh`, `S2/typhon.sbatch`); NRSur refuses the heaviest ($M_{\rm det}\gtrsim800\,M_\odot$, $\omega_{\rm ref}>0.201$), which are outside GW231123's mass range. Variant with $\phi-35^\circ$ (the t05 XPHM offset) for the 142000 heaviest.
- S3 test (GWTC-4 population, 40 draws, 20 GW231123 samples each): $p_{\rm edge}=0.056$ ($\theta_Q$), $0.038$ ($\theta_{\rm node}$); control (random detected binary at the same mass) $0.51\pm0.01$; 126289 found injections in the mass window, failed weight 0.04%; kernel ESS $\ge2400$.

## Result (2026-12-02)

Done. `results/r-t08-population-surprise.md`; every variant, controls and limits in `S3/results.md`; plots `S3/theta_Q_plane_detected_vs_gw231123_gwtc5_2026-12-02.png`, `S3/edge_fraction_Q_plane_vs_mass_gwtc5_2026-12-02.png` (GWTC-4 versions beside them; the $\theta_{\rm node}$ versions are in `archive/t08-population-surprise/S3/`). Headline: $p_{\rm edge}=0.067$ ($\theta_Q$), $0.064$ ($\theta_{\rm plane}$), GWTC-5; GWTC-4 0.055, 0.053. Controls pass in every run ($0.500\pm0.002$). S2 run record `S2/run.md` (160.6 CPU-h at IAS).

## In flight

Nothing.

## Next step

None within the plan. Possible follow-ups: a mock-catalogue version with measurement error (Tenorio & Gerosa route); evolving injections with their own XPHM precession instead of NRSur.

## Open questions

None.

## Pointers

- Plan: `plan.md`. Node angles and GW231123 posterior angles: t09.
