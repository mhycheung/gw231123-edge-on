# Edge-on angle at merger: detected binaries at GW231123's mass against GW231123

**Question.** Is GW231123 more edge-on at merger than a detected binary of its mass would usually be?

**What is plotted.** The left panel of t08's `theta_Q_plane_detected_vs_gw231123_gwtc5_2026-12-02.png`, without the PE-prior curve. $x$: $\theta_Q=\lvert\iota_Q(0)-90^\circ\rvert$ in degrees (0 is edge-on at merger). $y$: probability per degree. Blue: found O4a+O4b injections, weighted to the GWTC-5 default population and to GW231123's mass (kernel in $\ln M$, width 0.05), averaged over 400 hyperparameter draws. Dotted gray: an isotropic line of sight without selection ($\propto\cos\theta_Q$). Black: GW231123's `C00:NRSur7dq4` posterior, reweighted to the population (400 draws $\times$ 50 samples).

**What to see.** Selection pushes detected binaries away from edge-on (blue below the dotted line at small $\theta_Q$); GW231123 sits at small $\theta_Q$. From the same draws (`theta_Q_p_range_gwtc5_2026-12-02.json`): the probability that a detected binary at this mass is at least as edge-on is 0.067 (mean); over all 20000 (hyperparameter draw, GW231123 sample) pairs taken separately, the 5–95% range is 0.012–0.20.

Script: `population_theta_Q.py`; input `tasks/t08-population-surprise/S3/draws_gwtc5_2026-12-02.npz`.
