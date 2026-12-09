# SXS numerical relativity against NRSur7dq4 at the same parameters, for four strongly precessing simulations

**Question.** Where does NRSur7dq4 differ from numerical relativity for strongly precessing, high-spin binaries like GW231123, in the precession frame and in the coprecessing modes? The size of the differences is a direct scale for the widths of the waveform-error (leeway) model.

**What is plotted.** Columns: SXS:BBH:4048 ($q=1$, $\chi_{\rm eff}=0$, the nearest run to GW231123), 4044 ($\chi_{\rm eff}=+0.47$), 4051 ($-0.47$) and 4285 ($q=2$). Rows, top to bottom: $\beta_0$ [deg], $\lvert d\hat z/dt\rvert$ [rad/$M$], $\lvert h^{\rm cop}_{22}\rvert\,r/M$, $\lvert h^{\rm cop}_{21}\rvert/\lvert h^{\rm cop}_{22}\rvert$, $\lvert h^{\rm cop}_{33}\rvert/\lvert h^{\rm cop}_{22}\rvert$, and $\omega_{22}$ [rad/$M$]. These are defined in `nr_features_2026-11-27.caption.md`. Black: SXS NR. Red dashed: NRSur7dq4 at the same parameters. $x$: time from the peak of the total mode norm, in $M$ (dotted line at 0).

**How NRSur is matched to NR.** NRSur7dq4 cannot start as early as the SXS reference time: it needs orbital frequency $\ge0.0161$, and the SXS reference is at 0.0118. So the spins are read from the SXS horizon data where the coordinate orbital frequency $\lvert\mathbf r\times\dot{\mathbf r}\rvert/r^2$ reaches 0.02. They are expressed in NRSur's coorbital frame there ($z$ along $\mathbf r\times\dot{\mathbf r}$, $x$ from the lighter to the heavier hole). The coordinate frequency depends on the gauge, so the match is approximate, and the differences shown include a matching error of unknown size. All curves are aligned at their own peak. Every diagnostic is unchanged by a constant rotation (control in `test_features.py`), so no alignment in rotation is needed. All seven runs have spins of about 0.95, outside NRSur's training range ($\chi\le0.8$).

**What to see.**
- NRSur follows the slow motion of the axis, the coprecessing amplitudes and $\omega_{22}$ closely.
- NRSur misses the nutation of the axis. NR's axis speed oscillates between about 0 and twice its mean; NRSur's is smooth.
- MEASURED over $[-600,0]\,M$, for all seven runs:
  - largest $\lvert\Delta\beta_0\rvert$: 0.8–5.5° (three of the runs are 3–4°);
  - largest relative $\lvert h^{\rm cop}_{22}\rvert$ difference: 0.7–6%;
  - largest $h^{\rm cop}_{22}$ phase difference, after removing a constant: 0.03–0.56 rad.
- In NR, $\omega_{22}$ never decreases (except during 3% of the window for SXS:BBH:4055). NRSur at the same parameters has small decreases during 4–21% of the window.

Script: `nr_features.py`; numbers: `summary_2026-11-27.json` (`nr`).
