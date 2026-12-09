# Edge-on angle at merger: detected binaries at GW231123's mass against GW231123 (KDE)

Smoothed version of `../S1/theta_Q_detected_vs_gw231123_gwtc5_2026-12-02.png` (see its caption for the data). $x$: $\theta_Q=\lvert\iota_Q(0)-90^\circ\rvert$ in degrees. $y$: probability per degree. Blue: detected binaries at GW231123's mass (GWTC-5 population, O4 injections); only a $1^\circ$ histogram averaged over 400 hyperparameter draws is stored, so its KDE treats the bin centres as samples weighted by the histogram. Dotted gray: isotropic line of sight without selection, $\cos\theta_Q$ (exact). Black: GW231123's population-informed posterior, 20000 samples.

**Smoothing.** Kernel density estimate in $y=\sin\theta=\lvert\cos\iota\rvert$, in which an isotropic line of sight is uniform, reflected at $y=0$ and $y=1$ and mapped back with the Jacobian $\cos\theta$; Silverman bandwidth. A density that rails at $\theta=0$ keeps its height there, and every curve falls to 0 at $\theta=90^\circ$. Control (`kde_plots_2026-12-02.json`): isotropic samples give $\cos\theta$ to within 2.4 % below $85^\circ$; samples piled at 0 keep the ratio of density at $0^\circ$ to $3^\circ$ at 1.59 (true 1.65; 0.80 without reflection).

Script: `kde_plots.py`.
