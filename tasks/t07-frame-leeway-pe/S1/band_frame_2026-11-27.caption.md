# GW231123 H1 and L1 strain at the NRSur7dq4 max-L parameters, with the band spanned by random smooth rotations of the precession frame

**Question.** How much does the detector waveform change if NRSur7dq4's precession frame is allowed to be wrong by a smooth rotation that grows toward merger, at four sizes of that rotation?

**What is plotted.** Rows: frame-leeway width $\sigma_\omega=2^\circ,5^\circ,10^\circ,20^\circ$ per rotation-vector component per node. Columns: H1, L1. Black: the unperturbed NRSur max-L strain. Light blue: the pointwise 5–95% range over 200 draws of the leeway; dark blue: 25–75%. Thin blue lines: three single draws.

**Axes.** $x$: time from the max-L `geocent_time` $t_{\rm c}$, in ms (dotted line at 0). $y$: detector strain in units of $10^{-21}$.

**Fixed.** All parameters other than the leeway are those of the maximum-likelihood sample of the LVK `C00:NRSur7dq4` posterior (index 6096; detector-frame total mass $299.7\,M_\odot$, so $1\,M=1.476$ ms; line of sight with $\iota_Q(0)=88.7^\circ$). Model NRSur7dq4v2, all modes up to $\ell=4$. No calibration correction is applied.

**Leeway model** (`leeway.py`). The NRSur inertial modes are rotated into the coprecessing frame, $h^{\rm cop}=D(q_{\rm copr}^{-1})h$, optionally corrected there, then rotated back with a perturbed frame $\delta q(t)\,q_{\rm copr}(t)$. $\delta q(t)$ is the rotation with rotation vector $\boldsymbol\omega(t)$, a natural cubic spline through nodes at $t/M=-600,-300,-150,-60,0,+40$ from the NRSur peak (in ms: $-886,-443,-221,-89,0,+59$), held constant outside. $\boldsymbol\omega=0$ at $-600\,M$; each component at the other five nodes is drawn from $\mathcal N(0,\sigma_\omega^2)$. The coprecessing correction multiplies the $(2,2)$, $(2,1)$ and $(3,3)$ modes by $(1+\delta A)e^{i\delta\phi}$ (the $-m$ modes by the conjugate phase), with $\delta A\sim\mathcal N(0,0.03^2)$ and $\delta\phi\sim\mathcal N(0,0.1^2)$ rad at all six nodes. These widths are placeholders: the frame widths are a sweep, the coprecessing widths are the signal-frame widths of Kumar et al. (arXiv:2502.17400), used only as a scale. 200 draws per row (seed 1).

**What to see.** The band is wide before merger and narrow after it. At the time of the largest $\lvert h\rvert$ in the window, the 5–95% half-width relative to the peak strain is 0.03, 0.08, 0.18, 0.38 (H1) and 0.04, 0.09, 0.21, 0.43 (L1) for the four widths. After about $+10$ ms the draws nearly coincide. This is not a missing perturbation: a check with $\lvert\boldsymbol\omega\rvert=0.2$ rad from $t=0$ on changes the modes by 30–50% after merger. It changes the H1/L1 strain by 75–112% at $-100$ to $-20$ ms but by only 9–28% at $+20$ to $+60$ ms. At this nearly edge-on line of sight, the pre-merger strain is much more sensitive to the frame than the ringdown is (MEASURED; the mechanism is not tested).

Script: `band_plots.py`; numbers: `summary_2026-11-27.json`; controls: `test_leeway.py`.
