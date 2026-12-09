---
status: done
---

# Sources for t08 S1: Tenorio & Gerosa 2026 [@Tenorio2026exceptionality]

arXiv:2601.02467v2 (1 Aug 2026), "Exceptionality of exceptional gravitational-wave events"; PRD 114, 023058,
doi:10.1103/ptvx-bkfb. Read in full (5 pages) from `lit_cache/2601.02467/2601.02467v2.pdf`.
Sections: I Introduction, II Exceptional events and measurement errors, III GW231123, IV GW241011/GW241110, V Discussion.

## Summary
1. They prescribe no population-informed reweighting and no p-value. Their method is a forward simulation: draw true values from the detected population, add measurement errors, take the catalog extreme, and compare it with its true value.
2. They have two numbered equations: Eq. (1), the definition of the extreme, and Eq. (2), a toy population. There is no reweighting equation.
3. GW231123: the measurement-error inflation of $M_\mathrm{tot}$ is "rather mild"; a true $M_\mathrm{tot}<170\,M_\odot$ is supported by "less than 5%" of catalogs with $N_\mathrm{obs}=150$.
4. The paper does not mention inclination, orientation or any extrinsic parameter.
5. Their remedy is to add measurement error to the simulated side. Comparing a true-value (population-informed) posterior with a true-value detected distribution is not what they do, and they neither endorse nor reject it explicitly (inference below).

## 1. What they prescribe
- Sec. I: "exceptional events are so because their *inferred* parameters are exceptional compared to a population". Under the PE prior $\mathcal I_\mathrm{ag}$, "an event is deemed 'exceptional' relative to a population, yet the 'exceptionality' itself ignores the population. Such statements of exceptionality are therefore ill posed because the information required demands a different set of assumptions, $\mathcal I_\mathrm{pop}$ (through e.g. population-informed priors [6, 7])." Population-informed priors are named only; they are not used.
- Sec. II, Eq. (1): "an exceptional event, marked with $\star$, is defined as that which extremizes the summary statistic", $\hat\theta^\star=\max_j\hat\theta^j$ or $\min_j\hat\theta^j$. True values are "a draw from a detected astrophysical population $\theta\sim p(\theta|\mathrm{det},\{d\})$".
- Sec. III: errors come from "the population-agnostic ($\mathcal I_\mathrm{ag}$) posterior distribution on $M_\mathrm{tot}$ for all 153 binary BH events in GWTC-4.0", standardized; each simulated event takes "one of the 153 standardized posterior distributions selected at random with equal probability".
- Whether GW231123 is in the population fit or in the 153 error shapes: not stated. Inference: the 153 GWTC-4.0 BBHs include GW231123, and the "default binary BH population of GWTC-4.0 [8]" was fitted with it. Leave-one-out is not discussed.

## 2. Equations and selection
- Sec. I: $p(\theta|d,\mathcal I)\propto p(d|\theta,\mathcal I)\,p(\theta|\mathcal I)$ (unnumbered).
- Eq. (2): toy $p(\theta|\mathrm{det},\{d\})=e^{-\theta}$ for $\theta\ge0$, with "measurement errors that are Gaussian with a standard deviation $\sigma$"; "We generate 1000 realizations of a catalog with $N_\mathrm{obs}=100$ and collect the highest mean $\hat\theta^\star$".
- Statistic: the distribution of $(\hat\theta^\star-\theta^\star)/\sigma$ (Fig. 1), $(\hat M^\star_\mathrm{tot}-M^\star_\mathrm{tot})/\delta M_\mathrm{tot}$ with $\delta M_\mathrm{tot}=40\,M_\odot$ (Fig. 4), and the fraction of catalogs beyond a threshold.
- Selection, Sec. III: "imposing a detectability threshold corresponding to a network signal-to-noise (SNR) ratio of 8. We verified our results are not affected by this specific choice. The SNR is computed using the power-spectral density and response of the detectors in the event's observing run, which is sampled proportionally to the duration of the O1–O4 observing runs".
- On reweighting, Sec. III: "This procedure is appropriate because shifts due to population reweighing are found to be typically contained within the posterior width (see, e.g., Fig. 2 of Ref. [9] as well as Refs. [7, 10])."

## 3. GW231123
- Sec. I: "$M_\mathrm{tot}=238^{+28}_{-49}\,M_\odot$ (90% credibility)". Sec. III: "For a catalog size comparable to GWTC-4.0 ($N_\mathrm{obs}=153$), the resulting distribution peaks at about the total mass of GW231123."
- Sec. III: "the summary statistic $\hat M^\star_\mathrm{tot}$ is more likely to overestimate than underestimate ... The effect in this case is overall rather mild because mass measurement errors are smaller than the size of the targeted population." On Mandel's claim (below $170\,M_\odot$, "a shift of about $78\,M_\odot=1.95\,\delta M_\mathrm{tot}$"): "We find that less than 5% of our simulated catalogs with $N_\mathrm{obs}=150$ support this conclusion."
- Sec. V: "the 90% credible interval reported under $\mathcal I_\mathrm{ag}$ [2] is still likely to contain the true mass". Only $M_\mathrm{tot}$ is analysed.

## 4. Extrinsic parameters and orientation
- Not discussed. The only orientation-dependent element is the SNR-8 cut computed with detector "response" (Sec. III). Inference: their detected population therefore carries an orientation selection, but they never examine it.

## 5. Caveats for our plan
- Sec. V: "measurement errors drive apparent exceptional events only when their magnitude is comparable to the span of the population"; "we stress this caveat is important whenever measurement errors are comparable in size to the width of the underlying source population."
- Their comparison is measured-vs-measured: the observed extreme $\hat\theta^\star$ is compared with simulated measured values (true draws plus error). They never compare a population-informed true-value posterior with the detected true distribution.
- Inference: our plan (reweighted posterior of $\theta$ vs true $\theta$ among found injections, weight $p_\mathrm{pop}/p_\mathrm{draw}$) is the $\mathcal I_\mathrm{pop}$ route they name in Sec. I. It is consistent with their framework provided the result is read as a posterior over the true $\theta$ (for instance a posterior probability that $\theta$ lies beyond a threshold), not as a point estimate set against the detected distribution. Comparing a point summary of a broad posterior with true values would bring back the error they describe. Adding measurement error to the injection side is the alternative they use; they do not argue it is required for population-informed posteriors.
- Inference: their bias comes from taking a maximum over the catalog. We select GW231123 by mass, not by $\theta$, so the extreme-selection acts on the conditioning variable. Its effect on $\theta$ would only enter through correlations between the measured mass and $\theta$.
- Including GW231123 in the population fit: no guidance in the paper.
