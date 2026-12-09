# How large are NRSur7dq4's errors near GW231123, and which tweak width matches them?

**Question.** NRSur7dq4 [@Varma2019] is trained on NR simulations with spins up to 0.8. GW231123's max-L spins are 0.96 and 0.99,
in a regime with few simulations. How far is NRSur7dq4 from NR there, and which width $\sigma$ of task t10's tweaks gives
differences of the same size?

**Data.** Seven SXS simulations [@SXSCatalog2025] with spins of about 0.95, mostly in the orbital plane, $q\approx1$–2.5 (the set of
t07 S1b, `tasks/t07-frame-leeway-pe/S1b/nr_sims_2026-11-27.json`). NRSur7dq4 is evaluated at each run's parameters, read from the horizons
at coordinate orbital frequency 0.02. That frequency is gauge dependent, so the matching is approximate and the NR–NRSur differences
may be overestimated. For the tweaks: 20 realizations per $\sigma$ per simulation (140 per $\sigma$), each compared with untweaked
NRSur7dq4 at the same parameters (no rejection step applied here).

**Panels.** Three diagnostics, computed in the sxs coprecessing frame over $[-600,0]\,M$ from the peak (t07 S1b's definitions):
left, the largest difference in $\beta_0$, the angle (deg) of the coprecessing axis from its direction at the peak; middle, the
largest difference in the coprecessing (2,2) phase after removing its mean (rad); right, the largest relative difference in the
coprecessing (2,2) amplitude. Logarithmic vertical axes. Violins: distribution of tweaked-vs-NRSur7dq4 differences per $\sigma$, with
bars at the minimum, median and maximum. Black dots: NR vs NRSur7dq4, one per simulation; grey band: their range.

**What to see.** Medians, tweaks at $\sigma=0.02, 0.05, 0.1, 0.2$ against NR (MEASURED, `S3/calibration_2026-12-02.json`):
$\lvert\Delta\beta_0\rvert$ 0.8°, 2.0°, 3.9°, 8.3° vs NR 3.5° (0.8–5.5°); $\lvert\Delta\phi_{22}\rvert$ 0.09, 0.25, 0.51, 1.1 rad vs NR 0.11 (0.06–0.55);
$\lvert\Delta A_{22}/A_{22}\rvert$ 0.013, 0.034, 0.068, 0.14 vs NR 0.019 (0.011–0.045). NRSur7dq4's error in the precession axis matches
$\sigma\approx0.1$; its phase and amplitude errors match $\sigma\approx0.02$–0.05. So $\sigma=0.05$–0.1 is the NR-calibrated range, and
$\sigma=0.2$ is larger than NRSur7dq4's errors on all three diagnostics.
