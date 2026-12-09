# Whitened H1 and L1 strain at GW231123's max-L parameters, in equal-prior-volume bands of inclination at merger

**Question.** How much can the whitened waveform change, beyond a time and phase shift, when only the line of sight changes, and does that grow toward edge-on at merger?

**What is plotted.** The draws of t06 S2/S3: 60 lines of sight per band, uniform in $\cos\iota_Q(0)$ and in the azimuth about the merger axis, on the max-L side ($\iota_Q(0)<90^\circ$); all other parameters at the `C00:NRSur7dq4` max-L sample, NRSur7dq4v2. Columns: five bands of $\lvert\cos\iota_Q(0)\rvert$ of equal width (each $1/10$ of the sphere), from face-on (left, $\lvert\iota_Q(0)-90^\circ\rvert\in[53^\circ,90^\circ]$) to edge-on (right, $[0^\circ,12^\circ]$). Rows: H1, L1. Each strain is whitened with the release PSD of `C00:NRSur7dq4` (20–448 Hz), aligned to the band's medoid (black) by one time shift and one phase that maximise the network overlap of the whitened strains, and divided by its own peak network whitened amplitude. Thin lines coloured by azimuth (twilight, cyclic). $x$: time from the max-L $t_{\rm c}$ in ms; dotted line at 0.

**What to see.** Face-on, all draws are the same whitened waveform after alignment (median mismatch to the medoid 0.004); toward edge-on the cycles around merger and the ringdown spread out (median mismatch 0.020, 0.040, 0.082, 0.071 from the second band to the edge-on band; PSD-weighted). Peak network whitened amplitudes at the max-L distance fall from 16.7 (face-on band, median) to 4.6 (edge-on band) noise standard deviations. Numbers: `whitened_bands_aligned_neg_2026-12-02.json`.

Script: `whitened_flex.py`.
