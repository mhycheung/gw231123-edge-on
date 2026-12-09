# GW231123: inclination at {\rm ref}$ and at merger for five waveform models (KDE)

**Question.** Does GW231123 look edge-on at merger for every waveform model, and how does that compare with the inclination at the reference frequency?

**What is plotted.** Smoothed version of `tasks/t05-other-wf-edge-on/S1/folded_density_models_2026-11-26.png`, same samples. Left: $\lvert\iota-90^\circ\rvert$ at $f_{\rm ref}$, as sampled in each released posterior. Right: $\lvert\iota_Q(t=0)-90^\circ\rvert$ at merger, from evolving each posterior sample with NRSur7dq4v2 (t02, t05). $x$: degrees (0 is edge-on). $y$: density per degree; the two panels have their own $y$ scales. Colours: NRSur7dq4 (black, t02 samples), IMRPhenomTPHM (blue), IMRPhenomXO4a (green), IMRPhenomXPHM-SpinTaylor (red), SEOBNRv5PHM (purple), 2000 samples each; gray dashed: the prior of the NRSur7dq4 analysis.

**Smoothing.** Kernel density estimate in $y=\sin\theta=\lvert\cos\iota\rvert$, in which an isotropic line of sight is uniform, reflected at $y=0$ and $y=1$ and mapped back with the Jacobian $\cos\theta$; Silverman bandwidth. A density that rails at $\theta=0$ keeps its height there, and every curve falls to 0 at $\theta=90^\circ$. Control (`kde_plots_2026-12-02.json`): isotropic samples give $\cos\theta$ to within 2.4 % below $85^\circ$; samples piled at 0 keep the ratio of density at $0^\circ$ to $3^\circ$ at 1.59 (true 1.65; 0.80 without reflection).

**What to see.** At merger, four of the five models put GW231123 within about $30^\circ$ of edge-on, IMRPhenomXPHM-SpinTaylor rails against $0^\circ$, and IMRPhenomXO4a is the exception.

Script: `kde_plots.py`.
