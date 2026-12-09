---
status: done
---

# t05 S2: does `phase` mean the same in each model as in NRSur7dq4?

**Outcome.** The conventions agree for IMRPhenomTPHM and do not agree for the other three models.
- **IMRPhenomTPHM:** $\delta_{\rm best}$ lies within $10^\circ$ of 0 in 5 of 5 samples, and $O_t(0)$ is within 0.005 of the maximum.
- **IMRPhenomXPHM-SpinTaylor:** a systematic offset, $\delta_{\rm best} = -25^\circ$ to $-45^\circ$ in 5 of 5 samples. $O_t$ rises from 0.62–0.79 at $\delta = 0$ to 0.67–0.90 at the best offset.
- **IMRPhenomXO4a:** $\delta_{\rm best} = -10^\circ$ to $-135^\circ$, $-70^\circ$ to $-85^\circ$ in 3 of 5 samples.
- **SEOBNRv5PHM:** $\delta_{\rm best}$ lies between $+70^\circ$ and $-100^\circ$ ($= 260^\circ$) and is never near 0. $O_t$ is 0.62–0.78 at $\delta = 0$ and 0.88–0.93 at the best offset.

For XO4a and SEOBNRv5PHM the offset varies from sample to sample, and the overlap curve has two maxima of similar height about $150^\circ$–$190^\circ$ apart. So no single per-model azimuth rotation is supported. The best overlaps are only 0.67–0.97: the models differ from NRSur7dq4 by more than a phase convention, so $\delta_{\rm best}$ is the best compromise and not a pure convention offset.

What this means for t05 (inference, not tested here): for XPHM-SpinTaylor, XO4a and SEOBNRv5PHM, placing $N = n(\iota, \pi/2 - \phi)$ with the model's own $\phi$ does not give the line of sight that best reproduces that model's signal in NRSur7dq4. A per-sample re-fit of $\phi$ (and perhaps more) would be needed. I do not know whether the cause is a phase-convention difference, a different definition of the reference epoch at $f_{\rm ref}$ (which would rotate the in-plane spins too), or plain model disagreement for these high-spin, precessing samples.

## Method

- **Samples.** For each label: the maximum-likelihood sample plus 4 drawn at random (numpy `default_rng(20261126)`) from the top 2% in `log_likelihood`.
- **Spins and inclination.** Recomputed from $(\theta_{JN}, \phi_{JL}, \theta_1, \theta_2, \phi_{12}, a_1, a_2, m_1, m_2, f_{\rm ref}, \phi)$ with `SimInspiralTransformPrecessingNewInitialConditions`, as bilby does. The result equals the stored `iota`, `spin_*` exactly: max abs difference 0 for all 20 samples (MEASURED). The same values go to every model. $f_{\rm ref} = 10$ Hz is read from the file.
- **Models.** `SimInspiralChooseTDWaveform` (lalsimulation 6.2.0, the version the release used), with $f_{\rm min} = 10$ Hz (the PE runs' waveform start frequency).
  - IMRPhenomTPHM and IMRPhenomXO4a: default settings (the config's `waveform_arguments_dict` is `{}`).
  - IMRPhenomXPHM: with the label's config arguments `PhenomXHMReleaseVersion=122022`, `PhenomXPFinalSpinMod=2`, `PhenomXPrecVersion=320` (SpinTaylor).
  - SEOBNRv5PHM: pyseobnr 0.3.6 `GenerateWaveform(...).generate_td_polarizations()`, with the keys that lalsimulation's gwsignal wrapper passes (`phi_ref` = phase, `f22_start` = 10, `f_ref` = 10, `lmax_nyquist` = 1). The PE run's own pyseobnr version is not recorded in the file I read, so it may differ. pyseobnr is not in the project environment. It ran in a separate environment through `seob_gen.py`, whose paths are given by `SEOB_*` environment variables.
- **Reference.** lalsimulation `NRSur7dq4` (data v1.0, the model of the C00:NRSur7dq4 release), $f_{\rm min} = 0$ (full surrogate), `phase` $+ \delta$ for 72 values of $\delta$ in $[0, 2\pi)$.
- **Our convention.** The same scan with the project code: `waveform.evaluate` with NRSur7dq4v2 (gwsurrogate), and modes summed along $(\iota, \pi/2 - \phi - \delta)$. Its result is the column $\delta^{\rm v2}_{\rm best}$.
- **Overlap.** Complex strain $h = h_+ - i h_\times$, a $0.5$ s cosine taper at the start, sampled at 2048 Hz. The noise is the aLIGO zero-detuned high-power PSD over $20 \le \lvert f \rvert \le 448$ Hz, both signs of $f$. The time shift is maximised on a grid up-sampled 8 times.
  - $O_t$ = max over time shift of $\mathrm{Re}\langle a, b\rangle / \sqrt{\langle a,a\rangle\langle b,b\rangle}$ (time only, as specified).
  - $O_{t\psi}$ = the same with $\lvert\cdot\rvert$, i.e. also maximised over a constant phase (a polarisation-angle rotation). $O_{t\psi}$ is close to degenerate with $\delta$ when the $(2,\pm2)$ modes dominate. Its $\delta_{\rm best}$ is therefore poorly determined, and the $O_t$ column is the one to use.

## Results (MEASURED)

Command, from the repo root (log in `data/t05-other-wf-edge-on/S2/phase_check_2026-11-26_run2.log`):

    SEOB_PYTHON=<python with pyseobnr> SEOB_LD_LIBRARY_PATH=<GSL 2.4 lib> SEOB_LD_PRELOAD=<GSL 2.4 libgslcblas.so.0> \
      pixi run python tasks/t05-other-wf-edge-on/S2/phase_check.py

Angles are in degrees, wrapped to $(-180, 180]$. The grid step is $5^\circ$.

| label | index | $\ln L$ | $\delta_{\rm best}$ | $O_t(0)$ | $O_t(\delta_{\rm best})$ | $\delta_{\rm best}$ for $O_{t\psi}$ | $O_{t\psi}(0)$ | $O_{t\psi}(\delta_{\rm best})$ | $\delta^{\rm v2}_{\rm best}$ | ctrl self | ctrl $\pi/3$ | ctrl v2 $\pi/3$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IMRPhenomTPHM | 6916 | 218.8 | -5 | 0.851 | 0.851 | 0 | 0.852 | 0.852 | -25 | 0, 1.0000 | 60 | 65, 0.985 |
| IMRPhenomTPHM | 6886 | 217.6 | -10 | 0.858 | 0.863 | -10 | 0.859 | 0.863 | -15 | 0, 1.0000 | 60 | 60, 0.991 |
| IMRPhenomTPHM | 18290 | 218.0 | -10 | 0.865 | 0.866 | -5 | 0.865 | 0.866 | -20 | 0, 1.0000 | 60 | 65, 0.990 |
| IMRPhenomTPHM | 18295 | 218.2 | 5 | 0.832 | 0.833 | 10 | 0.832 | 0.833 | -20 | 0, 1.0000 | 60 | 65, 0.984 |
| IMRPhenomTPHM | 12864 | 217.0 | 0 | 0.905 | 0.905 | 0 | 0.905 | 0.905 | -10 | 0, 1.0000 | 60 | 65, 0.994 |
| IMRPhenomXO4a | 5481 | 218.6 | -135 | 0.765 | 0.870 | -70 | 0.869 | 0.892 | -140 | 0, 1.0000 | 60 | 65, 0.995 |
| IMRPhenomXO4a | 5461 | 217.5 | -70 | 0.782 | 0.852 | -150 | 0.805 | 0.877 | -75 | 0, 1.0000 | 60 | 65, 0.992 |
| IMRPhenomXO4a | 10290 | 217.8 | -10 | 0.894 | 0.897 | -60 | 0.894 | 0.912 | -10 | 0, 1.0000 | 60 | 65, 0.996 |
| IMRPhenomXO4a | 16650 | 218.0 | -85 | 0.844 | 0.968 | -85 | 0.921 | 0.968 | -75 | 0, 1.0000 | 60 | 55, 0.995 |
| IMRPhenomXO4a | 10208 | 216.8 | -70 | 0.862 | 0.950 | -85 | 0.884 | 0.954 | -65 | 0, 1.0000 | 60 | 60, 0.996 |
| IMRPhenomXPHM-SpinTaylor | 6743 | 210.7 | -40 | 0.792 | 0.902 | -40 | 0.807 | 0.908 | -40 | 0, 1.0000 | 60 | 50, 0.995 |
| IMRPhenomXPHM-SpinTaylor | 13814 | 209.5 | -45 | 0.637 | 0.697 | 75 | 0.845 | 0.900 | -40 | 0, 1.0000 | 60 | 60, 0.996 |
| IMRPhenomXPHM-SpinTaylor | 13832 | 209.9 | -45 | 0.622 | 0.671 | 80 | 0.839 | 0.912 | -40 | 0, 1.0000 | 60 | 60, 0.996 |
| IMRPhenomXPHM-SpinTaylor | 6736 | 210.4 | -25 | 0.790 | 0.883 | 40 | 0.863 | 0.892 | -30 | 0, 1.0000 | 60 | 65, 0.997 |
| IMRPhenomXPHM-SpinTaylor | 19686 | 208.8 | -25 | 0.793 | 0.893 | 60 | 0.857 | 0.935 | -25 | 0, 1.0000 | 60 | 60, 0.997 |
| SEOBNRv5PHM | 5840 | 216.7 | 70 | 0.779 | 0.884 | 160 | 0.836 | 0.917 | 60 | 0, 1.0000 | 60 | 75, 0.996 |
| SEOBNRv5PHM | 5814 | 215.7 | 120 | 0.619 | 0.924 | 160 | 0.823 | 0.931 | 120 | 0, 1.0000 | 60 | 60, 0.996 |
| SEOBNRv5PHM | 5832 | 216.1 | 155 | 0.719 | 0.889 | 145 | 0.807 | 0.898 | 160 | 0, 1.0000 | 60 | 60, 0.999 |
| SEOBNRv5PHM | 17934 | 216.4 | -100 | 0.773 | 0.902 | 165 | 0.831 | 0.933 | -115 | 0, 1.0000 | 60 | 80, 0.993 |
| SEOBNRv5PHM | 17825 | 215.1 | 140 | 0.704 | 0.928 | 135 | 0.827 | 0.929 | 130 | 0, 1.0000 | 60 | 65, 0.994 |

Second maxima of the $O_t(\delta)$ curves (MEASURED, from `phase_check_results_2026-11-26.json`):
- **XO4a:** 0.79–0.86, at $145^\circ$–$180^\circ$ from the best.
- **SEOBNRv5PHM:** 0.82–0.90, at $160^\circ$–$195^\circ$ from the best. For sample 17934 the two maxima are 0.897 and 0.902, so its $\delta_{\rm best}$ is effectively undecided between $65^\circ$ and $-100^\circ$.

Plot: `phase_scan_2026-11-26.png` (caption beside it).

## Controls

- **NRSur7dq4 against itself.** $\delta_{\rm best} = 0$ and $O = 1.0000$ in all 20 samples. This control is weak: the target is the scan's own $\delta = 0$ entry. It tests only the bookkeeping of the scan and the overlap.
- **NRSur7dq4 at phase $+\pi/3$.** $\delta_{\rm best} = 60^\circ$ in all 20 samples, with no $\pi$ ambiguity. It is weak for the same reason.
- **Project code (v2) at azimuth $\pi/2 - \phi - \pi/3$ against the lalsimulation NRSur7dq4 scan.** This is the independent control: different code, a different surrogate version, and our line-of-sight convention. It gives $\delta_{\rm best} = 50^\circ$–$80^\circ$ (median $65^\circ$; 9 of 20 at $65^\circ$, 7 at $60^\circ$), with $O_t = 0.984$–$0.999$. So lal `phiRef` and our azimuth $\pi/2 - \phi$ agree in sign and origin. Comparing two NRSur versions (v1 against v2) shifts $\delta_{\rm best}$ by up to $\pm 20^\circ$. That is the resolution of this method when the models are not identical. Offsets smaller than about $20^\circ$ (TPHM; the v2 column's $-10^\circ$ to $-25^\circ$ for TPHM) are therefore not resolved as convention differences.

## Not verified / caveats

- 5 samples per model, all near maximum likelihood. Offsets elsewhere in the posterior are not measured.
- With overlaps of 0.67–0.97 at best, $\delta_{\rm best}$ mixes a convention difference with model disagreement. This check cannot separate them.
- No scan over the in-plane spin orientation or $f_{\rm ref}$ epoch, which a different reference-epoch convention would require.
- The SEOBNRv5PHM run used pyseobnr 0.3.6 with lalsimulation 6.2.1 in the external environment. The PE run's pyseobnr version is not recorded in the file I read.
- The first run (`phase_check_2026-11-26.log`) failed SEOBNRv5PHM generation because of a relative-path bug in the subprocess call. The bug was fixed and everything was rerun. The other 15 samples' lines are identical in both logs.
