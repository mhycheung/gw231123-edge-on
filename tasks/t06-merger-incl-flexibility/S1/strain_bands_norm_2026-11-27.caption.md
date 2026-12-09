# Peak-normalised H1 and L1 strain of GW231123 at fixed parameters, for lines of sight in bands of inclination at merger

**Question.** How much can the detector waveform change when only the viewing direction changes, and does that range depend on how edge-on the binary is at merger?

**What is plotted.** Each row is one band of $\lvert\iota_Q(0)-90^\circ\rvert$: $[0,10]^\circ$ (edge-on at merger, top), $[20,30]$, $[40,50]$, $[60,70]$ and $[80,90]^\circ$ (face-on, bottom). $\iota_Q(0)$ is the angle between the line of sight $\hat N$ and the coprecessing-frame $z$ axis at $t=0$ (the NRSur7dq4 peak). The left column is H1 and the right column is L1. Each panel shows 60 waveforms, NRSur7dq4v2 with all modes. $\hat N$ is drawn uniformly on the sphere within the band: uniform in $\lvert\cos\iota_Q(0)\rvert$ with a random sign, and uniform in the azimuth about the $t=0$ axis. This is the PE prior (isotropic in $\iota$ and phase) restricted to the band. The line colour is that azimuth on a cyclic map (twilight); its zero point is arbitrary. It plays the role of the coalescence phase. The black curve is the max-likelihood line of sight ($\iota_Q(0)=88.7^\circ$). It appears only in its own band.

**Axes.** $x$: $t-t_{\rm c}$ in ms, where $t_{\rm c}$ is the max-L `geocent_time` and the NRSur $t=0$. The detector time delays are included. The dotted line marks $t-t_{\rm c}=0$. $y$: each waveform divided by its own peak network strain $\max_t\sqrt{h_{\rm H1}^2+h_{\rm L1}^2}$, so that only the shape is compared.

**Fixed.** Every other parameter comes from the max-likelihood sample of `C00:NRSur7dq4` (index 6096, $\ln\mathcal L=218.15$): masses, spins at $f_{\rm ref}=10$ Hz, distance, right ascension, declination, $\psi$ and `geocent_time`. Neither noise nor whitening is applied.

**What to see.** Face-on (bottom), the azimuth mostly shifts the phase of one fixed waveform, at the largest amplitude. Edge-on (top), the same prior volume gives waveforms of different shapes. The amplitude modulation, the timing of the loudest cycle and the beating near merger all change, and the peak strain is 2–4 times lower. Medians of the peak $\lvert h\rvert$ over 60 draws, in $10^{-21}$: H1 0.76 (edge-on band) and 2.73 (face-on band); L1 0.99 and 3.39 (`summary_2026-11-27.json`).

Script: `flex_plots.py`; seed 0.
