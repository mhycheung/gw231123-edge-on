# B: prior work on the orientation methods (M1–M5)

`literature` agent report, 2026-12-02; saved by the main agent. Full texts in `lit_cache/<id>/<id>.txt`.

Methods checked: M1 inclination at merger $\iota_Q(t_{\rm peak})$ from evolved posterior samples, posterior vs prior;
M2 catalogue survey of orientation at merger; M3 mismatch-metric volume $\sqrt{\det g}$ per unit prior vs
inclination at merger; M4 selection-weighted probability of being as edge-on at merger; M5 edge-on angle from
the nodes of $h(\theta,\phi)$ on the sphere.

## M1: inclination at merger. Partly done (ingredients exist; observer angle at merger for real events not found)

- arXiv:2312.08588 (Zhu et al.), Sec. II, Eq. (1): $\theta=\cos^{-1}\big(\widehat{dJ/dt}(t_{\rm peak})\cdot\hat\chi_f\big)$,
  "the angle θ between the total angular momentum flux dJ/dt at tpeak and the final remnant spin χf … This angle
  shares similarities with the precession angles and optimal emission direction". NR simulations only; no line
  of sight, no event posteriors.
- arXiv:2512.05193, Eqs. (9), (15): ringdown tilt $\theta_f=\arccos(\chi_{fz}/\chi_f)$,
  $\tilde h=\sum h^{\rm (RD)}_{\ell mn}\,d^\ell_{m\mu}(\theta_f)\,Y_{\ell\mu}(\iota,0)$; for GW190521 "the tilt angle
  satisfies θf ≲ π/8 at 90% credible probability". A remnant angle for a real event, but $\iota$ is still
  measured from $\hat L$ in the inertial frame; no line-of-sight angle to the coprecessing axis at peak, no
  posterior-vs-prior comparison.
- arXiv:2309.14473 (Islam et al., NRSur7dq4 reanalysis of GWTC-3): "the line-of-sight to the detector is denoted
  by θJN (filling the role of the 'inclination angle')", at $f_{\rm ref}=20$ Hz.

## M2: catalogue survey at merger. Not found

- arXiv:2204.00968 (Vitale, Biscoveanu, Talbot): 69 GWTC-3 BBHs in $\theta_{JN}$; "the loss of SNR due to
  neglecting these effects is maximal when θJN = π/2 ("edge-on" orientation)". Population fit of $\theta_{JN}$,
  not an angle at merger.
- arXiv:2606.17752: 91 events in the handedness $V_{\rm GW}$, not an inclination.

## M3: metric volume vs inclination. Not found

INSPIRE queries ("Jeffreys" and "gravitational" in title/abstract; "inclination at merger" in abstracts): 0 hits.
Only general Occam / prior-volume work (arXiv:2211.07528) and prior dependence of spins (Williamson et al., PRD 96,
124041; not read).

## M4: selection on the angle at merger. Partly done for $\theta_{JN}$, $\cos\iota$; not found at merger

- arXiv:2606.17752, App. III: "pobs (VGW ) = pastro (VGW )×pdet (VGW )" … "an exact estimation of pdet (VGW )
  involves the injection a large ensemble of simulated signals" — injection-based selection on another precession
  observable.
- Schutz 2011 (arXiv:1102.5421) and arXiv:1410.5136 (inclination of detected binaries): found, not read; both
  treat $\cos\iota$ at $f_{\rm ref}$.

## M5: nodes of $h(\theta,\phi)$. Not found

- arXiv:1903.08166 (Bruno): "the Bargmann and Husimi functions possess exactly 2 (resp. 4) (non-necessarily
  distinct) zeros on the unit sphere, called Majorana stars" — zeros over the probe-wave direction of local
  polarization, not over the emission direction of a source.
- INSPIRE "multipole vectors" + "gravitational": one unrelated hit. Web searches found no work on zeros of
  $h_+-ih_\times$ over emission direction.

## Not accessed

Williamson et al. (PRD 96, 124041), Usman et al., Nissanke et al., Boyle / O'Shaughnessy / Schmidt frame papers.
Negative INSPIRE results hold only for the phrasings tried.
