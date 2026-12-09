---
id: t08-population-surprise
title: How surprising is the most massive BBH being edge-on at merger, under the LVK population with selection
  effects
short_name: pop-surprise
type: task
status: done
depends_on:
- t02-posterior-inclination
- t04-gwtc-merger-incl
related:
- t05-other-wf-edge-on
privacy: public
summary: 'Planned: probability that a detected BBH at GW231123''s mass is at least as edge-on at merger as GW231123, under the GWTC-5 population (GW231123 included) with selection from the LVK sensitivity injections.'
verification: unverified
autonomy: autonomous
hold_at: []
---

# How surprising is the most massive BBH being edge-on at merger, under the LVK population with selection effects: the probability that a detected binary at that mass is this edge-on at merger, from the LVK injections and population posterior

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t08-population-surprise` |
|---|---|
| **short name** | `pop-surprise` |
| **status** | done |
| **privacy** | public |
| **verification** | unverified |
| **autonomy** | autonomous |
| **depends on** | `t02-posterior-inclination`, `t04-gwtc-merger-incl` |
| **related** | `t05-other-wf-edge-on` |
| **summary** | Planned: probability that a detected BBH at GW231123's mass is at least as edge-on at merger as GW231123, under the GWTC-5 population (GW231123 included) with selection from the LVK sensitivity injections. |

<!-- /opsci:node-table -->

## Goal

Given the population inferred from GWTC-5 (GW231123 included) and given that a binary at GW231123's mass was detected, compute the probability that it is at least as edge-on at merger as GW231123, $p_{\rm edge}=P_{\rm det}(\theta\le\theta_{\rm obs}\mid M\approx M_{\rm obs})$ with $\theta\equiv\lvert\iota_Q(0)-90^\circ\rvert$. Selection effects come from the LVK sensitivity injections (found/missed per search, weighted by population over draw density). Report also the odds of this edge-on against equally face-on, $P_{\rm det}(\theta\le\theta_{\rm obs})/P_{\rm det}(\theta\ge90^\circ-\theta_{\rm obs})$, at the same mass. Done when $p_{\rm edge}$ and the odds exist with Monte Carlo and hyperposterior uncertainty, the controls below pass, and the result file states each number as MEASURED with its command. The rarity of the mass itself is out of scope (user ruling, 2026-12-02); so is leave-one-out. Every number is computed for two definitions of $\theta$: $\theta_Q$ from the coprecessing quaternions and $\theta_{\rm node}$ from the closest pair of nodes of $h$ on the sphere (t09; also $\theta_{\rm plane}$), user ruling 2026-12-02. Amended by user ruling 2026-12-02 (after S3): $\theta_{\rm node}$ is dropped as a definition of edge-on, because it is the angle to one line inside the node plane ($\theta_{\rm node}\ge\theta_{\rm plane}$, isotropic law $1-\cos\theta$; t09 S3); results are reported for $\theta_Q$ and $\theta_{\rm plane}$.

## Design

**What GW231123 shows (observed side).** $\theta_{\rm obs}$ and $M_{\rm obs}$ (source-frame total mass) come from the `C00:NRSur7dq4` posterior, with $\theta_Q$ and $\theta_{\rm node}$ for all 18185 samples from t09 (NRSur7dq4 v1). Following Tenorio & Gerosa 2026 (arXiv:2601.02467: for an exceptional event, the posterior under the PE prior overstates how extreme it is once measurement errors are comparable to the population width), the samples are reweighted from the PE prior to the population, $w_i\propto p_{\rm pop}(\lambda_i\mid\Lambda)/\pi_{\rm PE}(\lambda_i)$, per hyperposterior draw $\Lambda$. The literature reader confirms the paper's exact prescription in S1, and the plan follows it where it differs. Orientation is isotropic in both priors, so the reweighting acts through masses, spins and redshift; spins change $\theta$ strongly through precession.

**Injection set (S1 finding, 2026-12-02).** The cumulative O1–O4b mixture file (Zenodo 19500052) has no orbital phase and no $f_{\rm ref}$, so $\theta$ cannot be computed for it. The O4a+O4b file (Zenodo 19500064, `samples-rpo4ab-...-clipped.hdf`) records `coa_phase`, `fref`, `approximant` and per-search FARs. The selection is therefore that of O4a+O4b, the runs in which GW231123 (O4a) was found; the population model is still the GWTC-5 fit.

**What the population predicts (expected side).** For each $\Lambda$, the detected distribution $p_{\rm det}(M,\theta\mid\Lambda)$ is the set of found injections (FAR $<1\,{\rm yr}^{-1}$ in any search, the population paper's threshold) weighted by $p_{\rm pop}/p_{\rm draw}$. $\theta$ is computed for each found injection from its own masses, spin vectors, $f_{\rm ref}$, inclination and orbital phase with NRSur7dq4 (v1, the model of the GW231123 NRSur PE; user ruling 2026-12-02) by `merger_inclination.nodes_batch` (t09), about 1–4 CPU-s per sample. The selection preference for face-on at $f_{\rm ref}$, and whatever it implies at merger, thus come from the actual search pipelines, not from a $(1+\cos^2\iota)$ SNR approximation.

**Statistic.** $p_{\rm edge}=\big\langle\int P_{\rm det}(\theta\le\theta_{\rm obs}\mid M,\Lambda)\,p(M,\theta_{\rm obs}\mid d,\Lambda)\,dM\,d\theta_{\rm obs}\big\rangle_\Lambda$: the conditional probability at fixed $M$ is estimated from found injections with a kernel in $M$, and averaged over the reweighted GW231123 samples (pairs $M,\theta_{\rm obs}$) and over $\Lambda$. Reported as a mean and as a distribution over $\Lambda$ (median, 90%). Alongside: $P_{\rm det}(\theta\le\theta_{\rm obs}\mid M)$ as a function of $M$ (does high mass itself favour edge-on at merger?), the same for all detected BBHs, and for the undetected population (no selection; isotropic control).

**Spins (secondary).** At fixed mass the population spins set how much $\theta$ can differ from the inclination at $f_{\rm ref}$. A secondary number conditions also on $\chi_p$ near GW231123's reweighted $\chi_p$, by a kernel on the found injections, if the effective sample size allows it.

Rejected alternatives: analytic SNR selection (ruled out by the user; ignores precession and the search pipelines); leave-one-out and the maximum-mass order statistic (out of scope, user ruling 2026-12-02); simulated PE for synthetic events (thousands of NRSur PE runs).

## Constraints

- $\theta$ uses NRSur7dq4 (v1) and the $\iota_Q$ convention of t01/t02/t04; line of sight $N=n(\iota,\pi/2-\phi)$. Injections outside NRSur coverage ($q>6.01$, or $f_{\rm ref}$ below the surrogate start) are counted and reported; coverage must be $\ge99\%$ of weight for $M_{\rm src}\ge100\,M_\odot$.
- Masses in source frame, cosmology as in the LVK release. Data in `data/t08-population-surprise/`, listed in `data/MANIFEST.yaml`.
- Compute from `config/site.local.yaml`. Environment: the project pixi environment, plus `gwpopulation` (or the release's model code) to evaluate $p_{\rm pop}$.
- Rules: none named yet.

## Delegation

S2's NRSur evaluations run as a SLURM array on anvil (IAS servers if the queue is slow), driven by the main agent. The literature reading in S1 goes to `literature`. Everything else is hands-on (sequential).

## Subtask S1: data and conventions — main + `literature` — ~2 h (±2×)

- Output directory: tasks/t08-population-surprise/S1/
- Delivers: `S1/data.md` (files, checksums, schemas), `S1/sources.md` (what each cited paper says, verbatim with section).
- Steps: download the GWTC-5 cumulative sensitivity-injection file (from the GWOSC GWTC-5.0 page; its GWTC-4 analogue is Zenodo 16740128) and the GWTC-5 population hyperposterior for the default mass and spin model and one alternative spin model. Record per injection the fields for masses, redshift, Cartesian spins, $f_{\rm ref}$, inclination, orbital phase, draw density, per-search FAR, and the injected waveform model. Record the PE prior of the NRSur posterior. Count found injections within the 90% interval of GW231123's reweighted $M$. Literature reader: Tenorio & Gerosa 2026 (arXiv:2601.02467) in full: the prescription for an exceptional event's observed value and what they do for GW231123; Essick et al. 2025 (arXiv:2508.10638) for the injection definitions and the effective-sample-size criterion.
- Fatal if: the injection file lacks the orbital phase or $f_{\rm ref}$ (then $\theta$ is not determined; options: draw the phase uniformly, or use the inclination at $f_{\rm ref}$ only), the injections are not precessing, or fewer than ~200 found injections lie in GW231123's mass interval.

## Subtask S2: $\theta$ for found injections — `med-effort` — ~10 CPU-h, 2 h wall (±2×)

- Output directory: tasks/t08-population-surprise/S2/; arrays in `data/t08-population-surprise/S2/`.
- Delivers: $\theta$ and $\lvert\iota-90^\circ\rvert$ at $f_{\rm ref}$ for every found injection with $M_{\rm src}\ge60\,M_\odot$, with a coverage flag; `S2/run.md`.
- Steps: test on 20 injections (timing; $\iota_Q(t_{\rm ref})$ equals the file's inclination to $10^{-3}$ rad), then the array.
- Control: weighted found injections must prefer face-on at $f_{\rm ref}$, $P_{\rm det}(\lvert\iota-90^\circ\rvert<20^\circ)<\sin20^\circ=0.34$, while all injections together give $0.34$ within MC error. Otherwise the found flag or the weights are wrong.
- Fatal if: coverage below the bar in Constraints.

## Subtask S3: statistic — main — ~0.5 day (±2×)

- Output directory: tasks/t08-population-surprise/S3/
- Delivers: $p_{\rm edge}$ and the edge-on/face-on odds (default model); $P_{\rm det}(\theta\le\theta_{\rm obs}\mid M)$ against $M$; the distribution of $\theta$ for detected binaries at GW231123's mass against GW231123's reweighted $\theta$; plots with captions; `results/r-t08-population-surprise.md` with provenance.
- Steps: population weights for the injections and for GW231123's samples; the statistic with bootstrap Monte Carlo errors; the kernel width in $M$ varied by $\times2$ and $\times\tfrac12$.
- Controls: (a) effective sample size of the injection weights in the mass kernel, per $\Lambda$ (report the fraction of $\Lambda$ below 100); (b) a mock GW231123 with its $\theta$ samples replaced by a face-on draw must give $p_{\rm edge}\ge0.3$; (c) the undetected population at the same mass gives $P(\theta\le\theta_{\rm obs})$ equal to the isotropic, selection-free value within MC error.

## Subtask S4: systematics — main — ~0.5 day (±2×)

- Output directory: tasks/t08-population-surprise/S4/
- Delivers: $p_{\rm edge}$ for the alternative spin model; with GW231123's other waveform posteriors (from t09, NRSur7dq4 v1) as the observed side; with the PE-prior (not reweighted) posterior; with a fixed threshold $\theta\le20^\circ$; and the secondary $\chi_p$-conditioned number.

## Escalate only if fatal

The plan assumes the injections carry enough to reconstruct the orientation at merger (phase, $f_{\rm ref}$, precessing spins) and enough found injections near GW231123's mass. If not, stop at S1 with options.

## Budget

S1 2 h, S2 ~10 CPU-h, S3 0.5 day, S4 0.5 day; ceiling 50 CPU-h and 5 GB in `data/`.
