# C. Novelty check: waveform-systematics methods W1–W3 (2026-12-02)

Literature subagent report. The verdicts are limited by what could be read; see "Access limits" at the end.

## W1. Internal tweaks of NRSur7dq4 (an ensemble of perturbed fits, maximum-likelihood refits, $\sigma$ calibrated on NR)

Closest prior work:

1. **NRSur7dq4 / NRSur7dq4Remnant, arXiv:1905.09300** (`lit_cache/1905.09300/paper.tex`, grepped, lines 730–741). The remnant fits use GPR, which gives error estimates: "GPR naturally provides error estimates which can be useful in data analysis applications." The waveform surrogate itself does not: "GPR becomes impractical to use for the waveform surrogate as there are hundreds of fits that need to be evaluated". Lines 1080–1082: "These uncertainty estimates can be incorporated into data analysis applications to marginalize over systematic uncertainties."
   - Difference: the error estimates cover only the remnant fits. The waveform's internal fits are not perturbed and no ensemble is built.
2. **Mezzasoma et al., arXiv:2503.23304** (already in consulted.md). It treats the IMRPhenomD fit coefficients as a probability distribution constrained by NR and marginalises over them.
   - Difference: an aligned-spin phenomenological model, not a precessing surrogate's coprecessing-mode and dynamics fits.
3. **SEOBNRv4CE, arXiv:2410.17168** (already in consulted.md). A Gaussian process models the EOB–NR difference.
   - Difference: aligned spin, a different model family.
4. **Hoy, Akçay, Mac Uilliam & Thompson, arXiv:2409.19404.** Pages 1–6 read; the local full text (`lit_cache/2409.19404/`) was searched by grep.
   - Abstract (p. 1): "a mixture model is typically used where results obtained with different gravitational-wave models are combined with either equal weight, or based on their relative Bayesian evidence."
   - Eq. (6): $\Pi(\mathfrak{M}_i\mid\boldsymbol\lambda)=\mathcal{M}_i(\boldsymbol\lambda)^{-4}/\sum_j\mathcal{M}_j(\boldsymbol\lambda)^{-4}$.
   - It uses NRSur7dq4 as the NR proxy (§4.3). On p. 3 it reports that "NRSur7dq4 *is not guaranteed to be the most accurate model*, even within its calibration region".
   - "Ensemble" in this paper means only an ensemble of distinct models (local text, line 230: "When there is an ensemble of models, Bayesian model averaging"). A grep for "perturb" found no match.
   - Difference: it weights several distinct models and does not perturb any of them internally.
   - Relevance: independent support that NRSur7dq4's own error matters at high spin.
5. Gaussian-process precessing surrogate, arXiv:1903.09204 (search snippet only). It notes that the posterior predictive distribution "can be used to marginalise the likelihood ... over waveform uncertainty". It was not read.

**Verdict: partly done.** Fit-coefficient uncertainty has been marginalised before (2503.23304, 2410.17168), and GPR error bars exist for the NRSur7dq4 remnant fits (1905.09300). I found no work that perturbs the internal waveform fits of NRSur7dq4, or of any precessing surrogate, to build an ensemble and refit a real event. This is "not found" within the limits below.

## W2. Frame leeway (perturbing the precession frame and coprecessing modes, with widths set by NR–surrogate axis differences)

Closest prior work:

1. **Foo & Hamilton, arXiv:2408.02671.** Pages 1–5 read; the local text is in `lit_cache/2408.02671/`.
   - Abstract: "we investigate a source of bias stemming from the mismodelling of ringdown frequency in the co-precessing frame".
   - §II A, Eq. (3): $\omega^{\rm J}_{lm}=\omega^{\rm CP}_{lm}+m(1-\lvert\cos\beta_f\rvert)\dot\alpha$.
   - Difference: one specific known error in IMRPhenomXPHM, studied with Fisher matrices and injections. No random perturbation of the frame and no marginalisation.
2. **pSEOBNRv5PHM, arXiv:2504.10130** (already in consulted.md). It parametrises deviations, including in precession.
   - Difference: the deviations are parametrised tests of GR or of the model, not frame perturbations calibrated to NR.
3. **arXiv:2502.17400** (already in consulted.md). A parametric framework for marginalising waveform errors.
4. **Thomas et al., arXiv:2603.29307** (local text searched by grep; no match for "perturb"). It compares NR waveforms in the inertial and coprecessing frames with SEOBNRv5EHM, for eccentric systems. It does not perturb the frame.
   - Verdict on this paper: not relevant to the method.

**Verdict: partly done.** Parametrised precession and coprecessing deviations exist, and so does generic error marginalisation. Smooth perturbations of the frame quaternion with widths calibrated to NR–NRSur7dq4 axis differences were not found.

## W3. Evolving several models' posteriors with NRSur7dq4 to compare a derived quantity

Closest prior work:

1. **LVK GW231123, arXiv:2507.08219** (`lit_cache/2507.08219/arxiv-2507.08219.txt`, lines 1156–1164): "We observe significant differences in the inferred luminosity distance and inclination angle of GW231123's source, depending on the model". It compares $\theta_{JN}$ across five models.
   - Difference: a grep found no evolution of samples with a common model.
2. **Bini et al., arXiv:2601.09678** (`lit_cache/2601.09678/arxiv-2601.09678.txt`, lines 100–104): "The time-domain models recover a small inclination angle ... XPHM supports an edge-on system at ∼0.9 Gpc, while XO4a finds a nearly face-on system".
   - Difference: the comparison is in $\theta_{JN}$ at the reference frequency. A grep for "evolv" found no re-evolution.
3. **Jan et al., arXiv:2512.20060.** A grep found only an inclination table entry (line 450). It does not re-evolve samples.
4. **NRSur7dq4 reanalysis of GWTC-3, arXiv:2309.14473** (`lit_cache/2309.14473/2309.14473.txt`, lines 46–49): "for more than 20% of events the NRSur7dq4 model recovers noticeably different measurements of black hole properties like the masses and spins, as well as extrinsic properties like the binary inclination and distance."
   - Difference: it re-runs inference with NRSur7dq4 and compares $\theta_{JN}$ with XPHM and SEOBNRv4PHM. A grep found no evolution of other models' samples.
5. **Spin-evolution tools** (search only).
   - pesummary `evolve_spins` evolves spins to the Schwarzschild ISCO with SpinTaylorT5 by default (https://pesummary.readthedocs.io/en/latest/_modules/pesummary/gw/conversions/evolve.html).
   - The `precession` package (arXiv:2304.04801) propagates posterior samples.
   - arXiv:2110.05507 back-propagates LVK samples.
   - Difference: these are post-Newtonian evolutions to ISCO or to infinity. They do not use NRSur7dq4 dynamics to merger, and they do not compute an inclination at merger.

**Verdict: partly done.** Cross-model comparisons of inclination exist, for GW231123 and for GWTC-3 with NRSur7dq4. Evolving samples is standard, but only in post-Newtonian form to ISCO. Using NRSur7dq4 as the common evolver to compare an inclination at merger across models was not found.

Other cached text: arXiv:2610.40077 (McMillin et al., RIT NR catalog with RIFT; grep, no match for "perturb"). It does not bear on W1–W3.

## Lines for citations/consulted.md (for the main agent to add)

- `2409.19404` Hoy, Akçay, Mac Uilliam, Thompson, "Incorporation of model accuracy in gravitational-wave Bayesian inference": NR-mismatch-weighted model mixing, Eq. (6). It reports that NRSur7dq4 is not always the most accurate model. Pages 1–6 read, the rest searched by grep.
- `2408.02671` Foo & Hamilton, "Systematic bias due to mismodelling precessing binary black hole ringdown": a coprecessing-frame ringdown-frequency error in XPHM, Eq. (3). Pages 1–5 read.
- `2309.14473` NRSur7dq4 reanalysis of 47 GWTC-3 events, comparing $\theta_{JN}$ with XPHM and SEOBNRv4PHM. Searched by grep only.

## Access limits

- **Partial reads:** 2409.19404 (pages 1–6) and 2408.02671 (pages 1–5) were read as rendered pages. Their remaining pages, and the full texts of 2603.29307, 2610.40077 and 2309.14473, were searched by grep only, not read cover to cover.
- **Not found or not checked:**
  - Pürrer & Haster: the search returned nothing.
  - Williams et al.; Doctor et al.; Johnson-McDaniel spin evolution.
  - The GPR details in Varma et al. 2018 (the supplement cited by 1905.09300).
  - 1903.09204.
  - 1910.09138 Ashton & Khan: search snippet only (an evidence-weighted mixture likelihood).
  - 2011.03571 (RIFT waveform marginalisation): search snippet only.
