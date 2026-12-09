---
id: r-t07-nr-features
title: 'Strongly precessing NR waveforms have a slowly moving precession axis with nutation and a monotonic coprecessing frequency; NRSur differs from them by up to $0.8$–$5.5^\circ$ in the axis, and the S1 frame leeway at $\sigma_\omega\ge5^\circ$ moves the axis more than that'
type: result
kind: value
status: done
depends_on: [r-t07-leeway-band]
uses: [SXSCatalog2025, sxs, OShaughnessy2011, Boyle2011, Varma2019, gwsurrogate, GW231123PE2025]
artifacts: [tasks/t07-frame-leeway-pe/S1b/nr_features_2026-11-27.png, tasks/t07-frame-leeway-pe/S1b/nr_vs_nrsur_2026-11-27.png, tasks/t07-frame-leeway-pe/S1b/leeway_features_2026-11-27.png, tasks/t07-frame-leeway-pe/S1b/summary_2026-11-27.json]
code: [tasks/t07-frame-leeway-pe/S1b/features.py, tasks/t07-frame-leeway-pe/S1b/nr_features.py, tasks/t07-frame-leeway-pe/S1b/leeway_features.py, tasks/t07-frame-leeway-pe/S1b/test_features.py]
summary: 'Seven SXS runs with spins ~0.95 in-plane: the coprecessing axis moves slowly (tens of degrees over hundreds of M) with nutation at about twice the orbital frequency; omega22 rises monotonically. NRSur at the same parameters misses the nutation and differs by 0.8-5.5 deg in the axis angle from its merger direction, 0.7-6% in |h22|, 0.03-0.56 rad in phase over [-600,0] M. The S1 frame leeway gives 4.5 deg (median) at sigma_omega=2 deg and 10 deg at 5 deg, adds 100-200 M swings, and has a jump in axis speed at the -600 M pin.'
verification: unverified
---

# Qualitative features of strongly precessing NR waveforms, NR–NRSur differences, and the S1 leeway draws

**Statement.** All numbers are MEASURED (`pixi run python tasks/t07-frame-leeway-pe/S1b/nr_features.py`, then `leeway_features.py`; numbers in `S1b/summary_2026-11-27.json`). They hold over $[-600,0]\,M$ from the peak, with the coprecessing frame computed by `sxs` [@sxs; @OShaughnessy2011; @Boyle2011] for every waveform.

1. Features common to the seven SXS runs [@SXSCatalog2025]: SXS:BBH:4048, 4044, 4051, 4046, 4055, 4019 and 4285, with $q\le2$ and both spins about 0.95, mostly in-plane.
   - The coprecessing axis moves slowly: tens of degrees over hundreds of $M$, with no sudden turns before the last $\sim50\,M$.
   - Its angular speed oscillates at about twice the orbital frequency (nutation), with an amplitude about equal to its mean.
   - $\omega_{22}$ never decreases; the one exception is SXS:BBH:4055, where it decreases during 3% of the window.
   - $\lvert h^{\rm cop}_{22}\rvert$ has a single peak near $t=0$.
2. NRSur7dq4 at the NR parameters (approximate match, see the caption of `nr_vs_nrsur_2026-11-27.png`):
   - It reproduces the slow axis motion, the amplitudes and $\omega_{22}$, but not the nutation.
   - Largest differences:

     | quantity | NR–NRSur difference |
     |---|---|
     | $\lvert\Delta\beta_0\rvert$ | 0.8–5.5° |
     | $\lvert h^{\rm cop}_{22}\rvert$ | 0.7–6% |
     | $h_{22}$ phase | 0.03–0.56 rad |

   - $\omega_{22}$ decreases briefly during 4–21% of the window; at the GW231123 max-L sample this is 8%.
3. S1 leeway draws at the GW231123 max-L sample (100 per case). Largest $\lvert\Delta\beta_0\rvert$ from the unperturbed waveform, median (5–95%):

   | case | largest $\lvert\Delta\beta_0\rvert$ |
   |---|---|
   | $\sigma_\omega=2^\circ$ | $4.5^\circ$ ($2.5$–$7.8^\circ$) |
   | $\sigma_\omega=5^\circ$ | $10^\circ$ ($4.9$–$18^\circ$) |
   | $\sigma_\omega=10^\circ$ | $19^\circ$ ($9.9$–$34^\circ$) |
   | $\sigma_\omega=20^\circ$ | $40^\circ$ ($17$–$77^\circ$) |

   - The frame draws add axis swings on 100–200 $M$ timescales.
   - At the $-600\,M$ pin, the axis speed jumps.
   - They leave $\lvert h^{\rm cop}_{22}\rvert$ unchanged.
   - The coprecessing correction ($0.03$, $0.1$ rad) changes $\lvert h^{\rm cop}_{22}\rvert$ by a median 5.7% (2.4–9%) and the phase by 0.08–0.32 rad.

**Reading (inference, not tested).** If NR–NRSur differences at high spin set the scale, then:
- $\sigma_\omega\approx1$–$2^\circ$ matches them in $\beta_0$, and $5^\circ$ is about twice too large;
- the coprecessing widths of Kumar et al. [@Kumar2025] are about the right size.

The comparison uses seven runs that are not at the GW231123 parameters. The matching error inflates the NR–NRSur numbers by an unknown amount.

**Controls.**
- (a) Up to the peak, the eigenvector axis agrees with NRSur's `q_copr` to $0.32^\circ$. After $+15\,M$, NRSur's `q_copr` is frozen while the axis of its modes moves by up to $27^\circ$. This does not affect $\iota_Q(0)$.
- (b) A constant rotation leaves every diagnostic unchanged to $2\times10^{-10}$, and a rotation growing in time changes $\beta_0$ (`S1b/test_features.py`, PASS).

**Limits.**
- Seven NR runs, none at the GW231123 parameters.
- All runs have spins above NRSur's training range.
- Post-merger behaviour (after $+15\,M$) is not covered, because the eigenvector frame is not usable there.
- The precession phase about the total angular momentum was not examined: $\alpha$ about the late axis was ill-defined near $\beta_0=0$.
