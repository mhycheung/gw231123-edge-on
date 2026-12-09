---
id: t10-sur-internal-tweaks
title: 'Edge-on at merger under smooth tweaks of NRSur7dq4''s internal fits: maximum-likelihood waveforms
  of perturbed surrogates'
short_name: sur-internal-tweaks
type: task
status: active
related:
- t07-frame-leeway-pe
- t01-merger-inclination
privacy: public
summary: 'Planned: tweak NRSur7dq4''s internal fits smoothly in the high-spin regime, refit GW231123 by maximum likelihood with each tweaked model, and test whether iota_Q at merger stays near 90 deg.'
verification: unverified
autonomy: autonomous
hold_at: []
---

# Edge-on at merger under smooth tweaks of NRSur7dq4's internal fits: maximum-likelihood waveforms of perturbed surrogates

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t10-sur-internal-tweaks` |
|---|---|
| **short name** | `sur-internal-tweaks` |
| **status** | active |
| **privacy** | public |
| **verification** | unverified |
| **autonomy** | autonomous |
| **related** | `t07-frame-leeway-pe`, `t01-merger-inclination` |
| **summary** | Planned: tweak NRSur7dq4's internal fits smoothly in the high-spin regime, refit GW231123 by maximum likelihood with each tweaked model, and test whether iota_Q at merger stays near 90 deg. |

<!-- /opsci:node-table -->

## Goal

Test whether the maximum-likelihood (max-L) waveform for GW231123 stays edge-on at merger
($\iota_Q(t_{\rm peak})$ near $90^\circ$) when NRSur7dq4 [@Varma2019] is replaced by smoothly tweaked
versions of itself whose fits differ in the high-spin, strongly precessing regime where it has few NR simulations.
Done: for at least three tweak widths $\sigma$, the distribution of $\iota_Q(t_{\rm peak})$ of the max-L
fits over $\ge 30$ tweak realizations each, against the untweaked max-L fit; plots of tweaked internal
fits and tweaked waveforms; a face-on injection control recovered face-on. Falsifiable: edge-on at
merger is not robust at width $\sigma$ if more than a third of the max-L fits have
$\lvert\iota_Q(t_{\rm peak})-90^\circ\rvert>30^\circ$. Bonus (S3): the width $\sigma$ at which the
tweaked models differ from NRSur7dq4 as much as NR simulations near GW231123 do.

## Design

**Tweak.** NRSur7dq4 evaluates parameter-space fits $f_k(x)$ at fixed times, $x=(q,\boldsymbol\chi_A,\boldsymbol\chi_B)$
with spins in the coorbital frame at that time: in the dynamics surrogate the orbital frequency $\omega$,
the precession rate $\Omega^{\rm coorb}_{x,y}$ and the spin derivatives $\dot{\boldsymbol\chi}_{A,B}$ at each of 233 nodes;
in the coorbital surrogate the empirical-node values of each mode datapiece. A tweak realization
evaluates each group $g$ of fits at a displaced point,
$$ f_k(x)\;\to\;f_k\big(x+w(x)\,\boldsymbol\delta_g(t)\big),\qquad q\to q\,e^{w\delta_{g,0}},\quad \boldsymbol\chi\to\boldsymbol\chi+w\,\boldsymbol\delta_{g,1..6}, $$
with $\boldsymbol\delta_g(t)$ a 7-component Gaussian process in time (squared exponential, correlation length
$500\,M$, standard deviation $\sigma$ per component), independent between groups, and $w(x)$ a smooth step
in $\max(\lvert\boldsymbol\chi_A\rvert,\lvert\boldsymbol\chi_B\rvert)$ from 0 at 0.6 to 1 at 0.8 (NRSur7dq4 is trained to 0.8;
the GW231123 max-L sample has spins 0.96 and 0.99). Groups: dynamics $\omega$, $\Omega^{\rm coorb}$, $\dot\chi_A$, $\dot\chi_B$;
coorbital one group per $(\ell,\lvert m\rvert)$, $\ell\le4$. Why this form: at each time each tweaked fit is
NRSur7dq4's own fit for a nearby binary, so it keeps the shape of the original (a monotonic $\omega(t)$
stays monotonic, $\lvert h_{22}\rvert$ keeps one peak) and changes only quantitatively; because the groups get
different displacements, the tweaked waveform is not an NRSur7dq4 waveform of any one binary, so a shift
of the source parameters cannot absorb it. Code: `S1/tweaked_sur.py` (patches the loaded surrogate's
methods; zero tweak reproduces NRSur7dq4 exactly).

**Max-L fit.** Whittle likelihood with the release settings (8 s, 1024 Hz, 20–448 Hz, Tukey 1 s, release
PSDs, LVK glitch-subtracted H1), no calibration model, distance maximised analytically. 14 parameters
(total mass, mass ratio, two spin vectors at $f_{\rm ref}=10$ Hz, $\iota$, $\phi$, $\psi$, ra, dec, $t_c$),
adaptive Nelder–Mead restarted from its optimum. Several starts per model: the three highest-likelihood
release samples and the highest-likelihood release sample with $\lvert\iota_Q(0)-90^\circ\rvert>40^\circ$. The
reported max-L is the best over starts. Code `S1/like.py`.

Rejected: spline nodes on the fitted quantities (the user ruled out tweaks that can add features);
random perturbation of fit coefficients (no coefficient uncertainties stored; uncorrelated between time
nodes, so not smooth in time); a full posterior per tweak (cost; the question is where the best fit lies).

## Constraints

- `pixi run python` from the repo root. Model NRSur7dq4 (the release model; user's choice 2026-12-02), not v2.
- Times in $M$, $t=0$ at NRSur's peak; $t_{\rm peak}$ of a tweaked waveform is the peak of $\sum\lvert h_{\ell m}\rvert^2$.
- Compute: anvil SLURM (site config) and IAS Typhon within `ias-anvil-bridge` RULES (no monopoly).
- Large outputs in `data/t10-sur-internal-tweaks/`; every plot with a caption file.

## Delegation

Hands-on by the main agent; S2's optimisations run as batch array jobs.

## Subtask S1: tweak model, controls, plots of tweaked fits and waveforms — main — ~2 h, <1 CPU-h

- Output: tasks/t10-sur-internal-tweaks/S1/
- Delivers: `tweaked_sur.py`, `like.py`, `plot_tweaks.py`; plots of tweaked internal fits
  ($\omega$, $\lvert\Omega^{\rm coorb}\rvert$, polar angle $\beta$ of the coprecessing axis, spin components,
  $\lvert h^{\rm coorb}_{22}\rvert$, $\lvert h^{\rm coorb}_{21}\rvert$, $\omega_{22}$) and of H1/L1 strain at the max-L parameters, for
  $\sigma\in\{0.02,0.05,0.1\}$; feature table (fraction of draws with monotonic $\omega$, single peak of $\lvert h_{22}\rvert$);
  mismatch of tweaked vs original waveform.
- Controls: zero tweak reproduces NRSur7dq4 bit for bit; with $w\equiv0$ (low-spin binary, spins 0.3) any
  $\sigma$ reproduces NRSur7dq4; our log-likelihood at the release max-L sample within 3 of the release value.
- Fatal if: the controls fail.

## Subtask S2: max-L fits of the tweaked models — main + batch — ~3 h, ~100 CPU-h (±2×)

- Output: tasks/t10-sur-internal-tweaks/S2/, data in data/t10-sur-internal-tweaks/S2/
- Untweaked control from every start; 40 realizations at each $\sigma\in\{0.02,0.05,0.1\}$ (and $0.2$ if
  compute allows); one JSON per (σ, seed, start).
- Face-on control: zero-noise injection of untweaked NRSur7dq4 at the max-L intrinsics with the line of sight
  at $\iota_Q(0)\approx25^\circ$ and the same network SNR, fitted with 10 tweak realizations at the largest $\sigma$;
  must be recovered with $\lvert\iota_Q-90^\circ\rvert>45^\circ$.
- Delivers: histogram of max-L $\iota_Q(t_{\rm peak})$ per $\sigma$, max-L $\ln\mathcal L$ per $\sigma$, max-L strain overlays, result file.

## Subtask S3 (bonus): how large are NRSur7dq4's errors near GW231123? — main — ~2 h, <5 CPU-h

- Compare NRSur7dq4 with the high-spin precessing SXS runs of t07 S1b (`tasks/t07-frame-leeway-pe/S1b/nr_sims_2026-11-27.json`):
  mismatch over the last $\sim 1000\,M$ and the S1 diagnostics; compare with the same quantities between tweaked and
  untweaked NRSur7dq4 at the same parameters for each $\sigma$. Report the $\sigma$ that matches NR.

## Escalate only if fatal

The untweaked fits from different starts disagree on $\iota_Q$ by tens of degrees (optimizer unreliable): then
report and switch to more starts before reading tweak results.

## Budget

S1 2 h, S2 ~100 CPU-h, S3 ~5 CPU-h. Ceiling 400 CPU-h.
