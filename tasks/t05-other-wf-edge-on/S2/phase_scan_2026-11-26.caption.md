# Overlap of each model with NRSur7dq4 as a function of an offset $\delta$ added to NRSur7dq4's `phase`

**Question.** Does the posterior `phase` of each waveform model mean the same as NRSur7dq4's? If it does, the overlap peaks at $\delta = 0$.

**What is plotted.** Each of the first four panels shows one waveform-model label of the GW231123 release, with 5 posterior samples per label: the maximum-likelihood sample and 4 drawn at random (seed 20261126) from the top 2% in $\ln L$. Colours mark the samples; the legend gives the posterior index. A solid line is the normalised overlap $O_t$ (real part, maximised over time shift only) of the complex strain $h = h_+ - i h_\times$ between the model at the sample's parameters and NRSur7dq4 (lalsimulation, data v1.0) at the same parameters with `phase` $\to$ `phase` $+ \delta$. A dotted line uses the project's own line of sight in place of lalsimulation's NRSur7dq4: gwsurrogate NRSur7dq4v2 modes summed along $N = n(\iota, \pi/2 - \phi - \delta)$. The fifth panel holds the controls, for the 5 IMRPhenomTPHM samples: NRSur7dq4 against itself (solid; must peak at $0$ with value 1) and NRSur7dq4 at `phase` $+\pi/3$ against the scan (dashed; must peak at $60^\circ$, vertical line).

**Axes.** x: $\delta$ in degrees, 72 steps of $5^\circ$. y: dimensionless overlap.

**Noise and band.** aLIGO zero-detuned high-power design PSD, $20 \le \lvert f \rvert \le 448$ Hz (both signs of $f$, because $h$ is complex). Sampling rate 2048 Hz, $f_{\rm ref} = 10$ Hz.

**What to see.** IMRPhenomTPHM peaks within $10^\circ$ of $0$. IMRPhenomXPHM-SpinTaylor peaks at $-25^\circ$ to $-45^\circ$ in all 5 samples. IMRPhenomXO4a and SEOBNRv5PHM peak away from $0$ at offsets that change from sample to sample, and their curves have two comparable maxima. The peak overlaps are only 0.67 to 0.97, so the models also differ from NRSur7dq4 in ways a phase offset cannot fix. Script: `phase_check.py`, `plot_scan.py`; data: `phase_check_results_2026-11-26.json`.
