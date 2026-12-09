# Edge-on at merger: detected binaries at GW231123's mass against GW231123 (GWTC5 population)

**Question.** Given the population and that a binary of GW231123's mass was detected, how edge-on at merger would it usually be, and where does GW231123 sit?

**What is plotted.** Probability per degree against two angles at $t=0$ (peak of the total amplitude of NRSur7dq4 v1), in degrees, $0^\circ$ = edge-on: left $\theta_Q=\lvert\iota_Q(0)-90^\circ\rvert$ (quaternion axis), right $\theta_{\rm plane}$ (angle between the line of sight and the best-fit plane through the origin and the four zeros of $h$ on the sphere; t09).

**Lines.**
- Blue: detected BBHs at GW231123's mass, predicted by the GWTC-5.0 default BBH population (BROKEN POWER LAW + 2 PEAKS, iid Gaussian spin magnitudes, iid isotropic + Gaussian tilts, power-law redshift; Zenodo 20292639; 8200 hyperparameter draws, 259 events including GW231123), with selection from the LVK O4a+O4b sensitivity injections (Zenodo 19500064; found = FAR $<1\,{\rm yr}^{-1}$ in any of cWB-BBH, GstLAL, MBTA, PyCBC). Each found injection is weighted by population density over draw density and by a Gaussian kernel of width 0.05 in $\ln M_{\rm src}$ around GW231123's population-informed mass samples; averaged over 400 hyperparameter draws and 50 GW231123 samples per draw. $\theta$ of each injection is computed from its own masses, spins at $f_{\rm ref}=16$ Hz, inclination and `coa_phase` with NRSur7dq4 (v1). 139289 found injections lie in the mass window.
- Grey dotted: isotropic line of sight with no selection ($\cos\theta$ in both panels).
- Black solid: GW231123's $\theta$ under the population (posterior samples of `C00:NRSur7dq4` reweighted by population density over PE prior, one set per hyperparameter draw). Black dashed: the same samples under the PE prior (t09).

**What to see.** Selection pushes detected binaries away from edge-on at merger: at GW231123's mass the detected distribution of $\theta_Q$ peaks near $40^\circ$–$70^\circ$, and only 10% have $\theta_Q<20^\circ$ (isotropic: 34%). GW231123 sits in the low tail: the probability that a detected binary at its mass is at least as edge-on is 0.067 for $\theta_Q$ and 0.064 for $\theta_{\rm plane}$ (MEASURED, `S3/summary_gwtc5_2026-12-02.json`). Population reweighting moves GW231123 further toward edge-on (median $\theta_Q$ 9.8$^\circ$, against $13.0^\circ$ under the PE prior).


This plot replaces `theta_detected_vs_gw231123_gwtc5_2026-12-02.png`, which showed the node-line angle $\theta_{\rm node}$ instead of $\theta_{\rm plane}$; $\theta_{\rm node}$ was dropped (2026-12-02) because it measures closeness to one direction within the node plane, not edge-on.
