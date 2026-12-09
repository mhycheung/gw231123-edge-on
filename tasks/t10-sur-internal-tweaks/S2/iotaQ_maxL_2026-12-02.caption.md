# Where the maximum-likelihood fit of GW231123 lies in $\iota_Q(t_{\rm peak})$ when NRSur7dq4's internal fits are tweaked

**Question.** NRSur7dq4 [@Varma2019] puts GW231123's max-L waveform edge-on at merger. Does that hold when the model is
replaced by smoothly tweaked versions of itself, in the high-spin regime where it has few NR simulations?

**What was done.** Four tweak widths $\sigma$ (0.02, 0.05, 0.1, 0.2), 40 accepted tweak realizations each (tweak defined in
`tasks/t10-sur-internal-tweaks/S1/tweaked_internals_zoom_2026-12-02.caption.md`). For each tweaked model, the GW231123 H1/L1 data
(LVK glitch-subtracted H1, GWOSC L1; release PSDs, 8 s, 20–448 Hz) were fitted by maximum likelihood over 14 parameters, with the
distance maximised analytically and no calibration model. Nelder–Mead was run from four release samples: the two of highest
likelihood, the 50th, and the best sample with $\lvert\iota_Q(0)-90^\circ\rvert>40^\circ$. Fits whose start had $\ln\mathcal L<150$ were
rerun after a pre-alignment in $t_c$ and phase, as one more start. The point per model is the best fit over its starts.
$\iota_Q(t_{\rm peak})$ is the angle between the line of sight and the tweaked model's coprecessing axis at the peak of
$\sum\lvert h_{\ell m}\rvert^2$. In total, 1005 fits.

**Panels.** Left: histogram (5° bins) of $\iota_Q(t_{\rm peak})$ of the max-L fits, one colour per $\sigma$. Right: max
$\ln\mathcal L$ (log-likelihood ratio against noise) of each fit against its $\iota_Q(t_{\rm peak})$. Dashed vertical line:
untweaked NRSur7dq4 max-L fit ($88.9^\circ$, $\ln\mathcal L=223.4$; dotted horizontal line). Grey band: within $20^\circ$ of edge-on.

**What to see.** MEASURED (`S2/summary_2026-12-02.json`). For $\sigma=0.02$, 0.05 and 0.1, every max-L fit lies within $30^\circ$ of
edge-on, and all but one ($\sigma=0.1$) within $20^\circ$. Their 5–95% ranges are 88–93°, 88–94° and 82–95°. At $\sigma=0.2$, which is larger than NRSur7dq4's errors against NR (S3), 4 of 40 fits lie more than $30^\circ$ from edge-on, at
$\iota_Q=1.3^\circ$, $3.1^\circ$, $17.8^\circ$ and $55.6^\circ$, with $\ln\mathcal L$ 219.3, 223.2, 219.7 and 221.7. The median for the $\sigma=0.2$
fits within $20^\circ$ of edge-on is 221.9. At this width the optimizer is less reliable: several starts ended below
$\ln\mathcal L=212$, and every fit more than $30^\circ$ off edge-on came from the face-on start, so more starts could move some fits
either way. The tweaked fits are no worse than the untweaked
one: the median $\Delta\ln\mathcal L$ is +0.2, +0.2, −0.6 and −1.7 for the four widths. Optimizer resolution: untweaked fits from two
starts reach the same $\ln\mathcal L$ (223.38, 223.34) at $88.9^\circ$ and $92.2^\circ$, so differences of a few degrees are not resolved.
