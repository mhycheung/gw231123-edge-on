---
id: t10-sur-internal-tweaks
title: 'Edge-on at merger under smooth tweaks of NRSur7dq4''s internal fits: maximum-likelihood waveforms
  of perturbed surrogates'
short_name: sur-internal-tweaks
type: task
status: done
related:
- t07-frame-leeway-pe
- t01-merger-inclination
privacy: public
summary: 'Done: under smooth tweaks of NRSur7dq4''s internal fits (high-spin regime), the max-L fit of GW231123 stays within 30 deg of edge-on at merger for 40/40 models at sigma 0.02, 0.05, 0.1 and 36/40 at 0.2; NRSur7dq4''s errors against high-spin NR match sigma 0.05-0.1; face-on injection recovered face-on.'
verification: unverified
---

# Edge-on at merger under smooth tweaks of NRSur7dq4's internal fits: maximum-likelihood waveforms of perturbed surrogates

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t10-sur-internal-tweaks` |
|---|---|
| **short name** | `sur-internal-tweaks` |
| **status** | done |
| **privacy** | public |
| **verification** | unverified |
| **related** | `t07-frame-leeway-pe`, `t01-merger-inclination` |
| **summary** | Done: under smooth tweaks of NRSur7dq4's internal fits (high-spin regime), the max-L fit of GW231123 stays within 30 deg of edge-on at merger for 40/40 models at sigma 0.02, 0.05, 0.1 and 36/40 at 0.2; NRSur7dq4's errors against high-spin NR match sigma 0.05-0.1; face-on injection recovered face-on. |

<!-- /opsci:node-table -->

Last updated: 2026-12-02

<!-- The state of this task now, edited in place. At most 200 lines. A fresh agent given
AGENTS.md, the project context.md and this file must be able to take the correct next
action. Detail and history go in subcontext/ and log.md. -->

## Goal

Does the max-L fit of GW231123 stay edge-on at merger ($\iota_Q(t_{\rm peak})\approx90^\circ$) when NRSur7dq4 is replaced by smoothly
tweaked versions of itself in the high-spin regime? Plan: `plan.md`.

## Current state

S1 done 2026-12-02. Code `S1/tweaked_sur.py` (tweak: each fit group evaluated at $x+w\,\boldsymbol\delta_g(t)$; GP in $t$, correlation
$200\,M$, on from $-1500$ to $-1000\,M$; $w$ smooth step 0.6→0.8 in max spin), `S1/like.py` (likelihood, Nelder–Mead max-L),
`S1/plot_tweaks.py`. Plots `S1/tweaked_internals_{zoom,full}_2026-12-02.png`, `S1/tweaked_strain_2026-12-02.png`; numbers
`S1/summary_2026-12-02.json`. MEASURED:
- controls pass: zero tweak bit-exact; spins 0.3 untouched at $\sigma=0.1$; our $\ln\mathcal L$ at the release max-L sample 219.84 vs release 218.15
  (release sampled calibration; we use none).
- accepted draws (keep monotonic fitted $\omega$ on $[-1000,0]\,M$ and one peak of $\lvert h^{\rm coorb}_{22}\rvert$ on $[-1000,20]\,M$): 100, 100, 95, 48% at
  $\sigma=0.02,0.05,0.1,0.2$.
- mismatch tweaked vs untweaked at fixed max-L parameters (network, max over time and phase): median 0.003, 0.016, 0.051, 0.13.
- untweaked NRSur7dq4 itself has non-monotonic fitted $\omega$ before $-2800\,M$ for 15 of 30 random posterior samples (why the
  tweak is off before $-1000\,M$; the 10 Hz reference epoch is at $-195\,M$).
- one untweaked max-L run from the release max-L sample: $\ln\mathcal L$ 221.0 → 223.4, $\iota_Q(t_{\rm peak})=88.9^\circ$, 9800 calls, 630 s.

S2 done 2026-12-02 (result `r-t10-maxl-under-sur-tweaks`): 1005 max-L fits (666 first runs in `data/t10-sur-internal-tweaks/S2/out/`,
339 reruns of poor starts with a $t_c$-phase pre-alignment in `out_v2/`; IAS Typhon and anvil). `S2/analyse.py` → `S2/summary_2026-12-02.json`,
plots `S2/iotaQ_maxL_2026-12-02.png`, `S2/maxL_whitened_2026-12-02.png`. MEASURED: max-L $\iota_Q(t_{\rm peak})$ 5–95% 88–93°, 88–94°, 82–95° at
$\sigma=0.02,0.05,0.1$ (0/40 beyond $30^\circ$); at $\sigma=0.2$ 4/40 beyond $30^\circ$ (1.3°, 3.1°, 17.8°, 55.6°), the optimizer less reliable there.
Face-on injection control passes (10/10 at 16–31°).

S3 done 2026-12-02: `S3/calibrate.py`, `S3/plot_calibration.py` → `S3/calibration_2026-12-02.{json,png}`. NR vs NRSur7dq4 medians
(seven SXS runs, spins ~0.95): $\lvert\Delta\beta_0\rvert$ 3.5°, $\Delta\phi_{22}$ 0.11 rad, $\Delta A_{22}/A_{22}$ 0.019; tweaks match at $\sigma\approx0.1$ (axis) and
0.02–0.05 (phase, amplitude).

## In flight

Nothing.

## Next step

Report to the user. Possible extensions (not planned): more starts at $\sigma=0.2$; posterior rather than max-L under the tweaks.

## Open questions

None.

## Pointers

- Plan: plan.md — the authority for this task; read the current subtask section.
