# Whitened GW231123 data with the whitened NRSur7dq4 max-L waveform and its frame-leeway band

**Question.** Is the waveform band from the frame leeway large or small compared with the detector noise? An answer helps choose widths that the data could constrain.

**What is plotted.** Rows: frame leeway $\sigma_\omega=5^\circ$, $10^\circ$ (blue), and $10^\circ$ plus coprecessing corrections (green). Columns: H1, L1. Grey: whitened data. H1 is the LVK BayesWave glitch-subtracted frame (Zenodo record 17437902); L1 is GWOSC 4 kHz data. Both are resampled to 1024 Hz. Black: whitened NRSur max-L waveform. Light band: pointwise 5–95% over 200 leeway draws; dark band: 25–75%; thin lines: three single draws.

**Whitening.** This uses the LVK analysis settings: an 8 s segment from $-6$ to $+2$ s around the trigger, a Tukey window with 1 s roll-off, and the release-file PSDs, restricted to 20–448 Hz. It is normalised so that Gaussian noise has unit variance over the full band. In the band, white noise has rms $\sqrt{428/512}=0.91$. Controls (MEASURED): an off-source L1 stretch 100 s earlier whitens to rms 0.94; on-source H1 and L1 whiten to 0.93 and 0.94. The whitened max-L waveform has $\sqrt{\sum w^2}$ of 12.75 (H1) and 14.74 (L1), against the release file's optimal SNR of 12.65 and 14.80.

**Axes.** $x$: time from the max-L `geocent_time` $t_{\rm c}$, in ms. $y$: whitened strain in units of the noise standard deviation.

**Fixed.** All parameters other than the leeway are those of the maximum-likelihood sample of the LVK `C00:NRSur7dq4` posterior (index 6096; detector-frame total mass $299.7\,M_\odot$, so $1\,M=1.476$ ms; line of sight with $\iota_Q(0)=88.7^\circ$). Model NRSur7dq4v2, all modes up to $\ell=4$. No calibration correction is applied.

**Leeway model** (`leeway.py`). The NRSur inertial modes are rotated into the coprecessing frame, $h^{\rm cop}=D(q_{\rm copr}^{-1})h$, optionally corrected there, then rotated back with a perturbed frame $\delta q(t)\,q_{\rm copr}(t)$. $\delta q(t)$ is the rotation with rotation vector $\boldsymbol\omega(t)$, a natural cubic spline through nodes at $t/M=-600,-300,-150,-60,0,+40$ from the NRSur peak (in ms: $-886,-443,-221,-89,0,+59$), held constant outside. $\boldsymbol\omega=0$ at $-600\,M$; each component at the other five nodes is drawn from $\mathcal N(0,\sigma_\omega^2)$. The coprecessing correction multiplies the $(2,2)$, $(2,1)$ and $(3,3)$ modes by $(1+\delta A)e^{i\delta\phi}$ (the $-m$ modes by the conjugate phase), with $\delta A\sim\mathcal N(0,0.03^2)$ and $\delta\phi\sim\mathcal N(0,0.1^2)$ rad at all six nodes. These widths are placeholders: the frame widths are a sweep, the coprecessing widths are the signal-frame widths of Kumar et al. (arXiv:2502.17400), used only as a scale. 200 draws per row (seed 1).

**What to see.** Near merger, the band at $\sigma_\omega=5^\circ$ is already wider than the noise in places: the largest 5–95% half-width is 1.7 (H1) and 2.5 (L1) noise units. At $10^\circ$ it is 3.2 and 4.3. Averaged (rms) over $-300$ to $+80$ ms it is 0.41 and 0.62 at $5^\circ$, and 0.77 and 1.12 at $10^\circ$. So the data should constrain frame leeway of several degrees near merger. The residual (data minus max-L) has rms 0.95 (H1) and 0.96 (L1) in this window, against data rms 1.15 and 1.25.

Script: `band_plots.py`; numbers: `summary_2026-11-27.json`.
