# Inclination at merger of the max-L fits of tweaked NRSur7dq4 models (KDE)

Smoothed version of the left panel of `tasks/t10-sur-internal-tweaks/S2/iotaQ_maxL_2026-12-02.png`. $x$: $\iota_Q(t_{\rm peak})$ of the max-likelihood fit of GW231123 with each tweaked model, in degrees (90 is edge-on). $y$: density per degree. Colours: tweak width $\sigma=0.02$ (blue), 0.05 (green), 0.1 (orange), 0.2 (red), 40 models each. Dashed: untweaked NRSur7dq4.

**Smoothing.** KDE in $y=\cos\iota$, reflected at $\pm1$, mapped back with the Jacobian $\sin\iota$; Silverman bandwidth per $\sigma$. With 40 points, the narrow $\sigma=0.02$ curve shows two bumps that follow individual fits.

**What to see.** All 40 fits at $\sigma\le0.1$ stay within $30^\circ$ of edge-on, and 36 of 40 at $\sigma=0.2$.

Script: `kde_plots.py`.
