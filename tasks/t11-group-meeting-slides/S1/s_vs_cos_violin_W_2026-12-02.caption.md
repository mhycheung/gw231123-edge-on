# Mismatch-metric volume per unit prior probability against inclination at merger, as violins

**Question.** Is there more waveform-space volume per unit prior probability near edge-on at merger, and how wide is the spread? This is t03's figure 1 (`tasks/t03-mismatch-volume/S3/fig1_s_vs_cos_W_2026-09-25.png`) with the full distributions shown.

**What is plotted.** The 8000 window-prior points of t03 (`data/t03-mismatch-volume/win_2026-09-25.npz`, all finite). $x$: $\lvert\cos\iota_Q(0)\rvert$, six equal bins (0 is edge-on at merger, 1 face-on). $y$: $\log_{10} s$, the mismatch-metric volume per unit prior probability. In each bin, three overlapping violins at the bin centre, one per $\chi_p$ group (blue $0\le\chi_p<0.4$, orange $0.4\le\chi_p<0.7$, green $0.7\le\chi_p\le1$); each violin is a kernel density estimate of $\log_{10}s$ for those points. Dots: the median of each violin, joined by a line per group.

**What to see.** The median rises toward edge-on in every $\chi_p$ group, by about 2 dex from the face-on to the edge-on bin, and the distributions widen toward edge-on, with long upper tails.

Script: `violin_s.py`. Counts per violin: `s_vs_cos_violin_W_2026-12-02.json`.
