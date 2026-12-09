# H1 and L1 strain of GW231123 at fixed parameters, aligned in time and phase within each equal-prior-volume band of inclination at merger (one side of the merger plane)

**Question.** After removing the differences that a time shift and a phase shift can absorb, how much do the waveform shapes differ within a band of inclination at merger, and does that spread grow toward edge-on?

**What is plotted.** These are the same draws as S2 (`../S2/strain_bands_norm_neg_2026-11-27.png`). Each row is one band of $\lvert\cos\iota_Q(0)\rvert$, each $1/10$ of the sphere: $[0,0.2]$ (edge-on at merger, top) to $[0.8,1]$ (face-on, bottom). The band in $\iota_Q(0)-90^\circ$ is given in each panel. This figure shows one side only: $\iota_Q(0)<90^\circ$, the side of the max-likelihood line of sight. Each panel shows 60 lines of sight, uniform in $\cos\iota_Q(0)$ and in the azimuth about the merger axis; the colour is the azimuth (twilight, cyclic). Every draw is moved by one time shift and rotated by one constant phase, the same for both detectors. Both are chosen to maximise its network overlap with the band reference (black). The reference is the band's medoid: the draw with the largest summed overlap with the other 59. The green curve in the top row is the max-L line of sight ($\iota_Q(0)=88.7^\circ$), aligned the same way. Its mismatch to the reference is 0.110, larger than 53 of the 60 draws. The text at bottom left gives the median and 90th percentile, over the 60 draws, of the minimised mismatch to the reference.

**Overlap used.** The inner product uses white noise (no PSD). H1 and L1 strain are taken over $[-400,200]$ ms, with a Tukey(0.2) window, and the two detectors are summed. It is maximised over the time shift (resolution $1/(8\times8192)$ s) and over a phase rotation of the analytic signal. The mismatch is $1-$ (maximised overlap). The mismatches show the relative spread between bands. They are not the mismatches the LIGO noise would see. Control: one draw moved by 37.25 samples and 1.1 rad was recovered with overlap $1-10^{-14}$.

**Axes.** $x$: time from the reference's $t_{\rm c}$ (the max-L `geocent_time`), in ms. The dotted line marks 0. $y$: each aligned waveform divided by its own peak network strain before alignment.

**Fixed.** Every other parameter comes from the max-L sample of `C00:NRSur7dq4` (index 6096). The model is NRSur7dq4v2 with all modes.

**What to see.** Face-on (bottom), one time and phase shift make all draws nearly the same waveform: median mismatch 0.004. Toward edge-on, the inspiral cycles still align, but the amplitudes of the cycles near merger and the ringdown spread out. In the edge-on row, the post-merger part splits into two groups, one with a strong ringdown and one with a weak one. Median mismatch rises to 0.069 (medians from face-on to edge-on: 0.004, 0.015, 0.029, 0.032, 0.069). Numbers: `summary_2026-11-27.json`.

Script: `aligned_bands.py`.
