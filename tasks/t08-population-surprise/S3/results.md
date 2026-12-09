---
status: done
---

# t08 S3–S4: how likely is a detected binary at GW231123's mass to be as edge-on at merger?

All numbers MEASURED by `pixi run python tasks/t08-population-surprise/S3/analysis.py POPSUMMARY TAG tasks/t08-population-surprise/S3 2026-12-02 --n-draw 400 --n-obs 50 [options]` (outputs `S3/summary_<TAG>_2026-12-02.json`, `S3/draws_<TAG>_2026-12-02.npz`; logs `S3/runs/`). POPSUMMARY is the GWTC-5.0 default BBH file `data/t08-population-surprise/pop/popsummary_files/gwtc5_updated_default_mmax_..._popsummary_result.h5` (headline) or the GWTC-4.0 file `data/t08-population-surprise/pop/o4a_dr/BBHMassSpinRedshift_BrokenPowerLawTwoPeaks_GaussianComponentSpins_PowerLawRedshift.h5`.

## The statistic

For each of 400 hyperparameter draws $\Lambda$ and 50 GW231123 samples $j$ drawn from its population-informed posterior (`C00:NRSur7dq4` samples weighted by $p_{\rm pop}(\lambda_j\mid\Lambda)/\pi_{\rm PE}(\lambda_j)$):

$$p_j=\frac{\sum_i W_i K_{ij}\,\mathbb 1[\theta_i\le\theta_j]}{\sum_i W_i K_{ij}},\qquad W_i=w^{\rm mix}_i\frac{p_{\rm pop}(\lambda_i\mid\Lambda)}{p_{\rm draw}(\lambda_i)},\qquad K_{ij}=e^{-(\ln M_i-\ln M_j)^2/2(0.05)^2},$$

over found O4a+O4b injections $i$. $p_{\rm edge}$ is the mean of $p_j$: the posterior probability that a detected binary at GW231123's mass is at least as edge-on at merger as GW231123. The odds compare $\theta_i\le\theta_j$ with $\theta_i\ge90^\circ-\theta_j$ (as edge-on against as face-on).

## Results

| population | observed side | $p_{\rm edge}$, $\theta_Q$ (90% over draws) | $p_{\rm edge}$, $\theta_{\rm plane}$ (90% over draws) |
|---|---|---|---|
| **GWTC-5** | **NRSur7dq4, reweighted** | **0.067 (0.045–0.093)** | **0.064 (0.043–0.090)** |
| GWTC-5 | NRSur7dq4, PE prior | 0.081 (0.063–0.11) | 0.078 (0.060–0.10) |
| GWTC-5 | fixed $\theta\le20^\circ$ | 0.10 (0.094–0.11) | 0.10 (0.094–0.11) |
| GWTC-5 | NRSur7dq4, injections at phase $-35^\circ$ | 0.067 (0.045–0.093) | 0.065 (0.043–0.090) |
| GWTC-5 | IMRPhenomXPHM-SpinTaylor, reweighted | 0.038 (0.031–0.045) | 0.034 (0.028–0.040) |
| GWTC-5 | IMRPhenomTPHM, reweighted | 0.10 (0.089–0.12) | 0.11 (0.095–0.13) |
| GWTC-5 | SEOBNRv5PHM, reweighted | 0.16 (0.14–0.18) | 0.15 (0.13–0.17) |
| GWTC-5 | IMRPhenomXO4a, reweighted | 0.59 (0.54–0.64) | 0.58 (0.53–0.63) |
| GWTC-4 | NRSur7dq4, reweighted | 0.055 (0.034–0.082) | 0.053 (0.033–0.079) |
| GWTC-4 | NRSur7dq4, PE prior | 0.075 (0.054–0.10) | 0.072 (0.052–0.099) |
| GWTC-4 | fixed $\theta\le20^\circ$ | 0.095 (0.082–0.11) | 0.095 (0.082–0.11) |
| GWTC-4 | NRSur7dq4, phase $-35^\circ$ | 0.055 (0.034–0.083) | 0.054 (0.033–0.079) |

Monte Carlo errors on $p_{\rm edge}$: $\le0.0007$. Over GWTC-5 draws and GW231123 samples jointly, $p_j$ spans 0.012–0.20 ($\theta_Q$) and 0.012–0.19 ($\theta_{\rm plane}$) (5–95%), because GW231123's own $\theta$ is uncertain.

Population-informed GW231123 (GWTC-5): $M_{\rm src}=240$ ($203$–$259$) $M_\odot$; $\theta_Q=9.8^\circ$ ($2.6^\circ$–$30.9^\circ$), against $13.0^\circ$ under the PE prior; $\theta_{\rm plane}=9.5^\circ$ ($2.9^\circ$–$30.5^\circ$).

Odds (as edge-on : as face-on), GWTC-5, NRSur7dq4: median 1.1 for $\theta_Q$, 1.1 for $\theta_{\rm plane}$. For an isotropic line of sight without selection at $\theta_Q=9.8^\circ$ the odds would be $\sin9.8^\circ/(1-\cos9.8^\circ)=11.6$; selection lowers them by about a factor of 10.

Selection at GW231123's mass (fixed-threshold rows): a detected binary has $\theta_Q<20^\circ$ with probability 0.10, against $\sin20^\circ=0.34$ isotropic; the same for $\theta_{\rm plane}<20^\circ$. Across $60$–$400\,M_\odot$ the fraction rises slowly with mass (`edge_fraction_Q_plane_vs_mass_*.png`).

## Controls (inside every run)

- Replacing GW231123's $\theta_j$ by $\theta$ of a random detected injection drawn with the same kernel weights gives $p_{\rm edge}=0.498$–$0.502\pm0.002$ in every run (must be 0.5).
- Effective sample size of the kernel-weighted injections: $\ge2446$ for every $(\Lambda,j)$ (GWTC-5); of GW231123's reweighted samples: $\ge983$ per draw (GWTC-5), $\ge340$ (GWTC-4).
- Coverage: 139289 found injections in the window; 120 failed in NRSur, carrying a median 0.03% (max 0.22%) of the population weight.
- Population model `src/population/model.py` against the popsummary grids, 200 draws (`S3/check_model_gwtc5.json`, `S3/check_model_gwtc4.json`): spin magnitudes and tilts exact ($<3\times10^{-7}$), redshift exact, $m_1$ within $2\times10^{-4}$ (GWTC-5) above $30\,M_\odot$. Below $10\,M_\odot$ errors up to 16–19% inside the smoothing taper, irrelevant here.

## Limits

- **Waveform model of the observed side.** The answer depends on which GW231123 posterior is used: NRSur7dq4 and XPHM-SpinTaylor are edge-on by $\theta_Q$ ($p_{\rm edge}=0.067$, 0.038); TPHM and SEOBNRv5PHM less so (0.10, 0.16); XO4a not at all (0.59). For the non-NRSur posteriors the line of sight convention is unverified (t05 S2); $\theta_Q$ and $\theta_{\rm plane}$ do not depend on the azimuth of the line of sight about the frame axis.
- **Injection waveform.** The injections were made with IMRPhenomXPHM (precession version not recorded in the file); $\theta$ is computed by evolving their parameters with NRSur7dq4. A $-35^\circ$ phase offset changes nothing beyond Monte Carlo error. Differences in the spin evolution between XPHM and NRSur are not tested.
- **Population model** written from the LVK model names and validated against the release's grids, not run from LVK code; the mixture-weight convention was inferred from the grids.
- **Reweighting check against LVK** (`S3/check_reweight_gwtc4.json`): inconclusive. LVK's reweighted GW231123 samples are not rows of the released NRSur posterior, so the two are not the same input.
- **Selection is O4a+O4b only**, the runs in which GW231123 was found; the population fit uses O1–O4b.
- The statistic compares true values: GW231123's population-informed posterior against the detected population's true $\theta$. Tenorio & Gerosa 2026 instead simulate measured values with mock measurement errors; that route is not done here.


## Dropped: $\theta_{\rm node}$

The first version of this table also gave $p_{\rm edge}$ for $\theta_{\rm node}$, the angle between the line of sight and the line through the two closest nodes of $h$ (GWTC-5 headline 0.040, 0.026–0.058). That angle is bounded below by $\theta_{\rm plane}$ and depends on the azimuth of the line of sight within the node plane (t09 S3); it does not measure edge-on, and was dropped by user ruling (2026-12-02). Its values stay in the `summary_*.json` and `draws_*.npz` files under `theta_node0`.
