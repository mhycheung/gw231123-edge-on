# Fraction of detected BBHs as edge-on at merger as GW231123, against mass (GWTC5 population)

**Question.** Does selection disfavour edge-on at merger for every mass, and does high mass change that?

**What is plotted.** For detected BBHs of source-frame total mass $M_{\rm src}$ (horizontal axis, $M_\odot$, log scale, 20 bins from 60 to $400\,M_\odot$ with at least 200 found injections), the fraction with $\theta_Q$ at most GW231123's population-informed median (9.8$^\circ$, blue) and with $\theta_{\rm plane}$ at most its median (9.5$^\circ$, red). Lines: median over 50 hyperparameter draws of the GWTC-5.0 default BBH population (BROKEN POWER LAW + 2 PEAKS, iid Gaussian spin magnitudes, iid isotropic + Gaussian tilts, power-law redshift; Zenodo 20292639; 8200 hyperparameter draws, 259 events including GW231123); bands: 5–95% over those draws. Detected = found O4a+O4b injections (Zenodo 19500064), weighted by population over draw density; $\theta$ from NRSur7dq4 (v1) at $t=0$. Dotted horizontal lines: the same fractions for an isotropic line of sight with no selection ($\sin\theta$ for both). Grey band: 5–95% of GW231123's population-informed $M_{\rm src}$.

**What to see.** At every mass the detected fraction is 3–7 times below the isotropic value: selection favours lines of sight that are face-on at merger. The fraction rises slowly with mass (for $\theta_Q$ from about 0.025 at $60\,M_\odot$ to about 0.04–0.05 at GW231123's mass), so high mass makes edge-on at merger somewhat less rare among detections but does not remove the suppression. Bins above about $300\,M_\odot$ have few injections.


The two curves nearly coincide because $\theta_{\rm plane}$ equals $\theta_Q$ to a median $0.5^\circ$ sample by sample (t09 S3). This plot replaces `edge_fraction_vs_mass_gwtc5_2026-12-02.png`, which showed the dropped node-line angle $\theta_{\rm node}$ (2026-12-02).
