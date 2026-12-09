# H1 and L1 strain of the GW231123 max-L sample under tweaks of NRSur7dq4's internal fits, parameters held fixed

**Question.** How much do the tweaked NRSur7dq4 models of task t10 change the detector waveform, before any refit?

**Panels.** Rows: tweak width $\sigma=0.02$, 0.05, 0.1, 0.2 (see `tweaked_internals_zoom_2026-12-02.caption.md` for the tweak).
Columns: LIGO Hanford (H1) and Livingston (L1). Vertical axis: detector strain in units of $10^{-21}$, not whitened, no window.
Horizontal axis: time in ms from the geocentre coalescence time $t_c$ of the release maximum-likelihood sample (C00:NRSur7dq4).
Black: untweaked NRSur7dq4. Shaded band: pointwise 5–95% range over the 40 accepted tweak realizations. Thin coloured lines: three
single realizations. Every source parameter (masses, spins at 10 Hz, line of sight, sky position, polarization, distance, $t_c$) is
fixed at the max-L sample.

**What to see.** Most of the change is a time and phase shift that grows with $\sigma$, which a refit of $t_c$, phase and masses can
largely absorb; S2 refits every tweaked model. The network mismatch between tweaked and untweaked waveforms, maximised over a common
time shift and an overall phase (release PSDs, 20–448 Hz), has median 0.003, 0.016, 0.051 and 0.13 at the four widths
(5–95%: 0.001–0.009, 0.005–0.052, 0.017–0.14, 0.066–0.29). MEASURED: `S1/summary_2026-12-02.json`.
