---
id: t11-group-meeting-slides
title: Slides for the CCA/Columbia/Princeton group meeting (3 December 2026)
short_name: gm-slides
type: task
status: done
depends_on:
- t03-mismatch-volume
- t04-gwtc-merger-incl
- t05-other-wf-edge-on
- t06-merger-incl-flexibility
- t08-population-surprise
- t10-sur-internal-tweaks
privacy: public
summary: 'Slide deck "Is GW231123 too edge-on?", in the format of the nbi-llm-slides deck; published as a GitHub Pages site. New slide versions of four plots (violin $s$ plot, $\sigma=0.2$ internals, $\theta_Q$ population panel, two crops).'
verification: unverified
---
# Slides for the CCA/Columbia/Princeton group meeting (3 December 2026)

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t11-group-meeting-slides` |
|---|---|
| **short name** | `gm-slides` |
| **status** | done |
| **privacy** | public |
| **verification** | unverified |
| **depends on** | `t03-mismatch-volume`, `t04-gwtc-merger-incl`, `t05-other-wf-edge-on`, `t06-merger-incl-flexibility`, `t08-population-surprise`, `t10-sur-internal-tweaks` |
| **summary** | Slide deck "Is GW231123 too edge-on?", in the format of the nbi-llm-slides deck; published as a GitHub Pages site. New slide versions of four plots (violin $s$ plot, $\sigma=0.2$ internals, $\theta_Q$ population panel, two crops). |

<!-- /opsci:node-table -->

Last updated: 2026-12-02

## Goal

A short deck of the project's results, in the same format and engine as the nbi-llm-slides deck.

## Current state

No plan (small task). Done 2026-12-02.

- Sources: `slides/` (engine `build.py`, `common/`, `vendor/` copied from nbi-llm-slides; parts `title`, `sphere`,
  `gw231123` adapted from it; new part `figs`). Order in `slides/deck.txt`. Build:
  `python3 tasks/t11-group-meeting-slides/slides/build.py --out data/t11-group-meeting-slides/_site`.
- Published: public repo `mhycheung/gw231123-edge-on-slides` (built site only, branch `main`, Pages from `/`),
  https://mhycheung.github.io/gw231123-edge-on-slides/presentation.html. To update: rebuild, copy `_site/` over
  a clone of that repo, commit, push.
- Changes to the nbi parts: sphere slide gains a first stage with the binary alone (4 stages: binary, rings,
  bars, sphere); the precessing slide opens on the sphere, with the O'Shaughnessy and Miller credits; the LVK
  paper slide is dropped.
- Slides, in order (revision 2, 2026-12-02): title; binary/rings/bars/sphere; precessing sphere; GW231123
  sphere with whitened traces and a "GW231123" label; "GW231123: Inclination at the merger" (S2 KDE of t05's
  samples); GWTC events (t04 S4 `hist`, left panel); "Waveform polarization" (S3: t05 S3 `hp_hc_maxL_models` run to 1 % of peak, so TPHM's late ringdown is shown);
  "Flexibility of edge-on precessing waveforms" twice: whitened bands (S2) then the violin $s$ plot (S1);
  "What about waveform systematics?" twice: $\sigma=0.2$ internals (S1), KDE of max-L $\iota_Q(t_{\rm peak})$
  (S2); "It is a little surprising, but not too surprising" with $p=0.067$ (0.012–0.20) and the KDE
  $\theta_Q$ population plot (S2).
- Rulings (2026-12-02): every histogram on the slides becomes a KDE that rails correctly at the boundary
  (KDE in $\lvert\cos\iota\rvert$, reflected at both ends, Jacobian back); prior in gray, labelled "prior".
- S3: `S3/lissajous_full.py`; TPHM's max-L $\lvert h\rvert$ is 24 % of peak at $+100$ ms, where t05's window ended (MEASURED); cause of its late decay not known.
- S2 (revision 2): `S2/kde_plots.py`, `S2/whitened_flex.py`; plots and captions in `S2/`.
- S1 plots and numbers: `S1/` (scripts `violin_s.py`, `internals_sigma02.py`, `population_theta_Q.py`, `crops.py`).
  MEASURED (`S1/theta_Q_p_range_gwtc5_2026-12-02.json`): $p_j$ over 400 draws $\times$ 50 samples: mean 0.067,
  median 0.043, 5–95% 0.012–0.20, min–max $\sim0$–$1.0$.

## Open questions

None.

## Pointers

None.
