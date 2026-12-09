---
status: done
---

# t04 S2: selection, coverage validation and test run (2026-09-27)

All numbers MEASURED; commands below, run from the repo root with `pixi run`.

## Selection

`python tasks/t04-gwtc-merger-incl/S2/select_samples.py tasks/t04-gwtc-merger-incl/S1/inventory_2026-09-27.csv 2026-09-27`
(log `select_2026-09-27.log`; table `selection_2026-09-27.csv`; samples `data/t04-gwtc-merger-incl/selection_2026-09-27.npz`).

- 282 events: **171 included** (covered fraction $\ge0.95$), 107 excluded by coverage (82 with covered fraction 0), 4 excluded in S1 (f_ref ambiguous or fields missing).
- Included labels: 104 NRSur7dq4, 61 Mixed, 6 IMRPhenomXPHM-SpinTaylor. Smallest included median detector-frame $M$: $55.6\,M_\odot$.
- 170000 samples to compute (170 events $\times$ 1000); GW231123's 1000 draws are rows of t02's `post_2026-09-25.npz` (R07), stored as `gw231123_index`.
- Mean extrapolated fraction (soft limits $q>4.01$ or $|\chi_i|>0.801$) over included events: 0.31.
- Heavy events excluded by coverage have $q>6.01$ tails (e.g. GW200208_222617: 38.5 % of samples) or a low $f_{\rm ref}$ (GW190426_190642, 3 Hz).

## Gate

| gate | result |
|---|---|
| (a) 20 GW231123 samples reproduce t02's $\iota_Q(0)$ to $10^{-6}$ deg | max difference 0.0 deg (`data/t04-gwtc-merger-incl/test/gw231123/`) |
| (b) $\lvert\iota_Q(t_{\rm ref})-\iota\rvert<10^{-3}$ rad | max $6.0\times10^{-4}$ (GW231123), $2.6\times10^{-4}$ (5 events) |
| (c) predictor agrees with surrogate on $\ge99\%$ of 500 samples near the cut; never covered-but-refused; control refused | 500/500 agree, 16 events, 250 per side; 0 covered-but-refused; closest covered sample $\omega_{\rm ref}/\omega_0=1.000004$; control GW151226 (5 samples) predicted uncovered and refused (`coverage_validation_2026-09-27.csv`) |
| (d) failures $<1\%$ | 0 of 120 |
| (e) cost per sample | 0.20 s (5 events, M from 56 to 290 $M_\odot$), 0.19 s (GW231123) |

5-event test: GW231108_125142 (Mixed, $M$ 56), GW241101_220523 (NRSur, 82), GW231213_111417 (NRSur, 103), GW250118_023225 (NRSur, 140), GW230704_212616 (Mixed, 290, $f_{\rm ref}=9$ Hz); 20 samples each (`data/t04-gwtc-merger-incl/test/5events/`).

## Chunking and predicted cost

4000 samples per chunk (~14 min at 0.2 s), 43 chunks; predicted $170000\times0.2\,{\rm s}\approx9.5$ CPU-h (ESTIMATED from (e)), against the plan's 270 CPU-h, which assumed t02's cost with $\iota_E$.
