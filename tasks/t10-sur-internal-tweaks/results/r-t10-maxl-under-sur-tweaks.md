---
id: r-t10-maxl-under-sur-tweaks
title: 'The maximum-likelihood fit of GW231123 stays edge-on at merger under smooth tweaks of NRSur7dq4''s internal fits as large as its errors against NR'
type: result
kind: value
status: done
depends_on: [r-t01-nrsur-extrapolation]
uses: [GW231123PE2025, GWOSC_GW231123, Varma2019, gwsurrogate, lalsuite, SXSCatalog2025, sxs]
artifacts: [tasks/t10-sur-internal-tweaks/S2/iotaQ_maxL_2026-12-02.png, tasks/t10-sur-internal-tweaks/S2/maxL_whitened_2026-12-02.png, tasks/t10-sur-internal-tweaks/S2/summary_2026-12-02.json, tasks/t10-sur-internal-tweaks/S1/tweaked_internals_zoom_2026-12-02.png, tasks/t10-sur-internal-tweaks/S1/tweaked_strain_2026-12-02.png, tasks/t10-sur-internal-tweaks/S1/summary_2026-12-02.json, tasks/t10-sur-internal-tweaks/S3/calibration_2026-12-02.png, tasks/t10-sur-internal-tweaks/S3/calibration_2026-12-02.json]
code: [tasks/t10-sur-internal-tweaks/S1/tweaked_sur.py, tasks/t10-sur-internal-tweaks/S1/like.py, tasks/t10-sur-internal-tweaks/S1/plot_tweaks.py, tasks/t10-sur-internal-tweaks/S2/run_ml.py, tasks/t10-sur-internal-tweaks/S2/analyse.py, tasks/t10-sur-internal-tweaks/S3/calibrate.py]
summary: 'With NRSur7dq4''s fits evaluated at displaced (q, spin) points per group (Gaussian-process width sigma, high-spin regime only), the max-L fit of GW231123 has iota_Q(t_peak) within 30 deg of edge-on for 40/40 tweaked models at sigma = 0.02, 0.05 and 0.1 (5-95%: 88-93, 88-94, 82-95 deg), and 36/40 at sigma = 0.2. Against seven high-spin SXS runs, NRSur7dq4''s errors match sigma about 0.1 in the precession axis and 0.02-0.05 in the coprecessing (2,2) phase and amplitude. A face-on injection is recovered face-on (16-31 deg) by all 10 tweaked models.'
verification: unverified
---

# The max-L fit of GW231123 stays edge-on at merger under smooth tweaks of NRSur7dq4's internal fits

**Statement.** Replace NRSur7dq4 [@Varma2019] by tweaked versions of itself. In each, every group of internal fits is evaluated at
a displaced point $x+w\,\boldsymbol\delta_g(t)$ of $x=(\ln q,\boldsymbol\chi_A,\boldsymbol\chi_B)$. The displacement $\boldsymbol\delta_g(t)$ is a
Gaussian process: width $\sigma$, correlation length $200\,M$, independent per group. The weight $w=1$ above spin 0.8 and $w=0$ below 0.6.
Draws that break monotonic $\omega(t)$ or the single peak of $\lvert h_{22}\rvert$ are rejected. Then GW231123's max-L waveform stays
edge-on at merger for every width up to the size of NRSur7dq4's errors against NR there. All numbers are MEASURED:
`S2/analyse.py` → `S2/summary_2026-12-02.json`, `S3/calibrate.py` → `S3/calibration_2026-12-02.json`.

| $\sigma$ | accepted draws | mismatch at fixed params (median) | max-L $\iota_Q(t_{\rm peak})$ 5–50–95% [deg] | fraction $>30^\circ$ off edge-on | median $\Delta\ln\mathcal L$ vs untweaked |
|---|---|---|---|---|---|
| 0 | | | 88.9 (best of 4 starts) | | 0 ($\ln\mathcal L=223.4$) |
| 0.02 | 100% | 0.003 | 88.4, 90.8, 92.7 | 0/40 | +0.2 |
| 0.05 | 100% | 0.016 | 87.8, 90.2, 93.5 | 0/40 | +0.2 |
| 0.1 | 95% | 0.051 | 82.1, 89.7, 95.0 | 0/40 | −0.6 |
| 0.2 | 48% | 0.13 | 17.1, 87.1, 98.6 | 4/40 | −1.7 |

Size of NRSur7dq4's errors in this regime (S3; seven SXS runs with spins of about 0.95 [@SXSCatalog2025], medians):
$\lvert\Delta\beta_0\rvert$ 3.5° (tweaks: 2.0° at $\sigma=0.05$, 3.9° at 0.1); coprecessing (2,2) phase 0.11 rad (0.09 at 0.02, 0.25 at 0.05);
amplitude 0.019 (0.013 at 0.02, 0.034 at 0.05). So $\sigma\approx0.05$–0.1 matches NR, and $\sigma=0.2$ exceeds NRSur7dq4's errors on all three.

![max-L iota_Q](../S2/iotaQ_maxL_2026-12-02.png)

**Controls (MEASURED).**
- Zero tweak reproduces NRSur7dq4 bit for bit; a binary with spins 0.3 is untouched at $\sigma=0.1$, while the max-L binary changes.
- Our $\ln\mathcal L$ at the release max-L sample is 219.84 against the release's 218.15 (the release sampled calibration).
- Face-on injection (untweaked NRSur7dq4, $\iota_Q(t_{\rm peak})=25^\circ$, network SNR 21, zero noise): recovered at $25.0^\circ$ untweaked
  and at 16–31° by all 10 tweaked models at $\sigma=0.1$, including fits started from the edge-on max-L sample. The tweaks do not push
  a face-on signal edge-on.

**Limits.**
- Max-L only, not a posterior; local optimizer with 4–5 starts per model. Untweaked fits from two starts reach equal $\ln\mathcal L$ at
  88.9° and 92.2°, so differences of a few degrees are not resolved. At $\sigma=0.2$ several starts end far below the best, and the
  off-edge-on fits all come from the face-on start, so the $\sigma=0.2$ fraction is uncertain.
- The tweak family is one choice: displaced fit inputs, constant in parameter space apart from $w$. It does not include errors that no
  nearby binary's fit would show.
- No calibration model. The NR comparison matches parameters at a gauge-dependent orbital frequency.
