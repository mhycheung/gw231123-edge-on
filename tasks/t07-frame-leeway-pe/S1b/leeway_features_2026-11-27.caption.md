# The S1 leeway draws of the GW231123 max-L waveform in the precession-frame and coprecessing diagnostics, against NR

**Question.** Does the S1 leeway model (smooth random rotations of the precession frame, and coprecessing amplitude and phase corrections) produce waveforms with the features that numerical-relativity waveforms have? Is its spread comparable to NR–NRSur differences?

**What is plotted.** Columns: frame leeway $\sigma_\omega=5^\circ$, frame leeway $\sigma_\omega=10^\circ$, and the coprecessing correction alone ($\delta A\sim\mathcal N(0,0.03^2)$, $\delta\phi\sim\mathcal N(0,0.1^2)$ rad). The model is in `S1/leeway.py`: spline nodes at $t/M=-600,-300,-150,-60,0,+40$, with the frame rotation pinned to zero at $-600\,M$. Rows, top to bottom: $\beta_0$ [deg], $\lvert d\hat z/dt\rvert$ [rad/$M$], $\lvert h^{\rm cop}_{22}\rvert\,r/M$, and $\omega_{22}$ [rad/$M$]; they are defined in `nr_features_2026-11-27.caption.md`. Black: NRSur7dq4 at the GW231123 max-L sample, without leeway. Thin blue: 20 of 100 leeway draws (seed 2). Orange: SXS:BBH:4048, the nearest NR run. Its parameters are close to the max-L sample but not equal, so it shows the kind of curve NR gives, not the curve expected here. $x$: time from the peak, in $M$.

**What to see.**
- At $-600\,M$ the axis speed of every frame-leeway draw jumps. The spline fixes the rotation there at zero but not its rate of change. NR has no such jump.
- At $\sigma_\omega=5^\circ$ and $10^\circ$, the draws move the axis by up to 18° and 34° from the unperturbed path (95th percentile of the largest $\lvert\Delta\beta_0\rvert$). They also add swings on 100–200 $M$ timescales. NR's $\beta_0$ changes slowly, with only small nutation wiggles.
- Frame leeway leaves $\lvert h^{\rm cop}_{22}\rvert$ unchanged ($<10^{-14}$). It moves $\omega_{22}$ only through rotation about the axis. It adds no nutation.
- MEASURED over $[-600,0]\,M$, median (5–95%) of the largest $\lvert\Delta\beta_0\rvert$:

  | case | largest $\lvert\Delta\beta_0\rvert$ |
  |---|---|
  | $\sigma_\omega=2^\circ$ | 4.5° (2.5–7.8°) |
  | $\sigma_\omega=5^\circ$ | 10° (4.9–18°) |
  | $\sigma_\omega=10^\circ$ | 19° (9.9–34°) |
  | NR against NRSur at seven high-spin runs | 0.8–5.5° |

- The coprecessing correction changes $\lvert h^{\rm cop}_{22}\rvert$ by up to 2.4–9% (median 5.7%), against 0.7–6% for NR–NRSur.
- The phase changes (5–95%) against NR–NRSur's 0.03–0.56 rad:

  | case | $h_{22}$ phase change |
  |---|---|
  | coprecessing correction | 0.08–0.32 rad |
  | $\sigma_\omega=2^\circ$ | 0.05–0.20 rad |
  | $\sigma_\omega=5^\circ$ | 0.13–0.47 rad |

Script: `leeway_features.py`; numbers: `summary_2026-11-27.json` (`leeway`, `base`, `nr`).
