# Spread in the inclination at merger $\iota_Q(0)$ produced by frame leeway alone, at the GW231123 max-L parameters

**Question.** Before any data are used, how far does each frame-leeway width move $\iota_Q(0)$, the angle between the line of sight and the perturbed coprecessing axis at the NRSur peak?

**What is plotted.** Histograms (2° bins) of $\iota_Q(0)$ over 200 leeway draws for $\sigma_\omega=2^\circ$ (blue), $5^\circ$ (orange), $10^\circ$ (green) and $20^\circ$ (red). Black line: the unperturbed max-L value, $88.7^\circ$. Dotted grey line: $90^\circ$.

**Axes.** $x$: $\iota_Q(0)$ in degrees. $y$: number of draws per bin, out of 200.

**Fixed.** All parameters other than the leeway are those of the maximum-likelihood sample of the LVK `C00:NRSur7dq4` posterior (index 6096; detector-frame total mass $299.7\,M_\odot$, so $1\,M=1.476$ ms; line of sight with $\iota_Q(0)=88.7^\circ$). Model NRSur7dq4v2, all modes up to $\ell=4$. No calibration correction is applied.

**Leeway model** (`leeway.py`). The NRSur inertial modes are rotated into the coprecessing frame, $h^{\rm cop}=D(q_{\rm copr}^{-1})h$, optionally corrected there, then rotated back with a perturbed frame $\delta q(t)\,q_{\rm copr}(t)$. $\delta q(t)$ is the rotation with rotation vector $\boldsymbol\omega(t)$, a natural cubic spline through nodes at $t/M=-600,-300,-150,-60,0,+40$ from the NRSur peak (in ms: $-886,-443,-221,-89,0,+59$), held constant outside. $\boldsymbol\omega=0$ at $-600\,M$; each component at the other five nodes is drawn from $\mathcal N(0,\sigma_\omega^2)$. The coprecessing correction multiplies the $(2,2)$, $(2,1)$ and $(3,3)$ modes by $(1+\delta A)e^{i\delta\phi}$ (the $-m$ modes by the conjugate phase), with $\delta A\sim\mathcal N(0,0.03^2)$ and $\delta\phi\sim\mathcal N(0,0.1^2)$ rad at all six nodes. These widths are placeholders: the frame widths are a sweep, the coprecessing widths are the signal-frame widths of Kumar et al. (arXiv:2502.17400), used only as a scale. 200 draws per row (seed 1). The line of sight is held fixed, so only $\delta q(0)$ moves $\iota_Q(0)$.

**What to see.** The 5–95% ranges of $\iota_Q(0)$ are $85.3$–$92.0^\circ$, $79.8$–$97.2^\circ$, $73.6$–$105.6^\circ$ and $60.9$–$121.7^\circ$. The median shifts from the max-L value are $1.2^\circ$, $3.5^\circ$, $6.9^\circ$ and $12.4^\circ$. Up to $\sigma_\omega=10^\circ$, every draw stays within about $20^\circ$ of edge-on at the 5–95% level. These are prior spreads around one waveform, not posteriors.

Script: `band_plots.py`; numbers: `summary_2026-11-27.json`.
