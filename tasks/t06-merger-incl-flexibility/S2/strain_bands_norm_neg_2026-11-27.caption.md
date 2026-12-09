# Peak-normalised H1 and L1 strain of GW231123 at fixed parameters, in bands of equal prior volume in the inclination at merger (one side of the merger plane)

**Question.** Does the range of waveform shapes in the detectors depend on how edge-on the binary is at merger, when every band holds the same prior volume and only the viewing direction changes?

**What is plotted.** Each row is one band of $\lvert\cos\iota_Q(0)\rvert$: $[0,0.2]$ (edge-on at merger, top), $[0.2,0.4]$, $[0.4,0.6]$, $[0.6,0.8]$ and $[0.8,1]$ (face-on, bottom). Each band covers the same solid angle, $1/10$ of the sphere, so each holds the same prior probability under the isotropic PE prior. In degrees, the rows are $\iota_Q(0)-90^\circ\in$ $[-11.5,0]$, $[-23.6,-11.5]$, $[-36.9,-23.6]$, $[-53.1,-36.9]$, $[-90,-53.1]^\circ$. This figure shows one side only: $\iota_Q(0)<90^\circ$, the side of the max-likelihood line of sight ($\iota_Q(0)-90^\circ=-1.3^\circ$, black curve, top row). $\iota_Q(0)$ is the angle between the line of sight and the coprecessing-frame $z$ axis at $t=0$ (the NRSur7dq4 peak). The left column is H1 and the right column is L1. Each panel shows 60 waveforms, NRSur7dq4v2 with all modes. Within the band, the line of sight is uniform in $\cos\iota_Q(0)$ and uniform in the azimuth about the $t=0$ axis. The line colour is that azimuth on a cyclic map (twilight); its zero point is arbitrary. The azimuth plays the role of the coalescence phase.

**Axes.** $x$: $t-t_{\rm c}$ in ms, where $t_{\rm c}$ is the max-L `geocent_time` and the NRSur $t=0$. The detector time delays are included. The dotted line marks $t-t_{\rm c}=0$. $y$: each waveform divided by its own peak network strain $\max_t\sqrt{h_{\rm H1}^2+h_{\rm L1}^2}$, so that only shapes are compared. Edge-on waveforms are 2–4 times weaker before normalisation (S1).

**Fixed.** Every other parameter comes from the max-likelihood sample of `C00:NRSur7dq4` (index 6096): masses, spins at $f_{\rm ref}=10$ Hz, distance, right ascension, declination, $\psi$ and `geocent_time`. Neither noise nor whitening is applied.

**What to see.** Compare the spread of shapes across rows, and the same row between this figure and its other-side companion (`strain_bands_norm_neg_2026-11-27.png`, `strain_bands_norm_pos_2026-11-27.png`). For a precessing binary, the two sides are not mirror images.

Script: `signed_bands.py` (seed 0 for each side).
