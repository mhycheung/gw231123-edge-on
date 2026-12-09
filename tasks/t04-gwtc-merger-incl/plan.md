---
id: t04-gwtc-merger-incl
title: Inclination at merger across the GWTC catalogue
short_name: gwtc-merger-incl
type: task
status: done
depends_on:
- t02-posterior-inclination
related:
- b03-gwtc5-cost
privacy: public
summary: 'Done. iota_Q at merger with NRSur7dq4v2 for 1000 posterior samples of each of 171 GWTC events (through GWTC-5.0) that the surrogate covers at its own f_ref (>= 95 %). GW231123 ranks 1st of 171 by median |iota_Q(0) - 90 deg| (12.7 deg; next 23.3) and by P(< 20 deg) (0.83; next 0.42). Posterior only.'
verification: unverified
autonomy: autonomous
hold_at: []
---

# Inclination at merger across the GWTC catalogue: <one line on what gets built or measured>

<!-- opsci:node-table: generated from the front matter by `opsci map build`; edit the front matter, not this table -->

| task | `t04-gwtc-merger-incl` |
|---|---|
| **short name** | `gwtc-merger-incl` |
| **status** | done |
| **privacy** | public |
| **verification** | unverified |
| **autonomy** | autonomous |
| **depends on** | `t02-posterior-inclination` |
| **related** | `b03-gwtc5-cost` |
| **summary** | Done. iota_Q at merger with NRSur7dq4v2 for 1000 posterior samples of each of 171 GWTC events (through GWTC-5.0) that the surrogate covers at its own f_ref (>= 95 %). GW231123 ranks 1st of 171 by median \|iota_Q(0) - 90 deg\| (12.7 deg; next 23.3) and by P(< 20 deg) (0.83; next 0.42). Posterior only. |

<!-- /opsci:node-table -->

## Goal

Apply the t02 calculation to every event in the cumulative GWTC (through GWTC-5.0) that NRSur7dq4v2 can evaluate from the event's own reference frequency, with 1000 posterior samples per event, and show where GW231123 sits. Deliver (1) smooth histograms of $|\iota_Q(0)-90^\circ|$ with all events overplotted and GW231123 in its own colour, once with each curve at unit area and once with each peak at 1; (2) a plot of $|\iota(f_{\rm ref})-90^\circ|$ against $|\iota_Q(0)-90^\circ|$ with one smoothed 90 % region per event, GW231123 highlighted; (3) a per-event table. Done when: every one of the 282 GWOSC events with posteriors is either evaluated or listed as excluded with the reason; each included event has $\ge 990$ of its 1000 samples evaluated; the plots, table and SU used are posted to the Feed.

## Design

**Events.** The 282 events with source-property posteriors on GWOSC (event API, catalogues GWTC-1-confident, GWTC-2.1-confident, GWTC-3-confident, GWTC-4.1, GWTC-5.0; union by `commonName`, newest catalogue's release for an event listed twice; counted 2026-09-27). All 282 posterior files are downloaded.

**Posterior per event.** The `C0x:NRSur7dq4` label if the file has one; otherwise the release's default combined label (`Mixed` in its name); otherwise the first analysis label. The label is recorded per event. $f_{\rm ref}$ is read from that label's metadata (R04), never assumed.

**Coverage.** NRSur7dq4 starts $4300\,M$ before the peak; [@Varma2019] (arXiv:1905.09300, Conclusion): "assuming a starting GW frequency of 20 Hz, the (2, 2) mode of the surrogate is valid for total masses $M\gtrsim66M_{\odot}$." A sample is *covered* if the surrogate can place its reference epoch at the event's $f_{\rm ref}$. S2 builds a cheap per-sample predictor of coverage (from $f_{\rm ref}M$ and the parameters the surrogate's start frequency depends on) and validates it against real surrogate calls. An event is included if $\ge 95\,\%$ of its posterior samples are covered; its 1000 samples are then drawn from the covered samples (seed fixed, without replacement if the event has $\ge1000$ covered samples). The covered fraction is recorded per event.

**Per sample.** `merger_inclination.batch.sample_inclination` as in t02 (dt $=0.1\,M$, $f_{\rm low}=0$, $N=n(\iota,\pi/2-\phi)$), $\iota_Q$ only ($\iota_E$ switched off). $t=0$ is the surrogate's time origin, the peak of the total amplitude, as in t02. Stored: $\iota_Q(0)$, the input $\iota$ (the inclination at $f_{\rm ref}$), $\iota_Q(t_{\rm ref})$, $t_{\rm ref}$, flags. Samples with $q>6$ (in $m_1/m_2$) or $|\chi_i|>0.8$ are evaluated and flagged (extrapolation); the per-event flagged fraction is recorded.

**GW231123.** Its 1000 samples are drawn from the t02 results (`data/t02-posterior-inclination/post_2026-09-25.npz`, same label `C00:NRSur7dq4`) and not recomputed (R07).

**Plots.**
1. Histograms: for each event a KDE of $|\iota_Q(0)-90^\circ|$ on $[0,90]^\circ$ with reflection at both ends; other events thin grey lines, GW231123 a thick coloured line. Two panels: each curve at unit area; each curve's peak at 1.
2. 2D: for each event the 90 % highest-density region of a 2D KDE of $(|\iota(f_{\rm ref})-90^\circ|,\ |\iota_Q(0)-90^\circ|)$ on $[0,90]^2$ (reflection at the edges), as a contour line; other events thin grey, GW231123 thick coloured; the diagonal (no change) dashed.

**Rejected alternatives.**
- Bridging light events by PN spin evolution: new, unvalidated code; deferred until the covered set is analysed (user, 2026-09-27).
- One model for the whole inspiral (e.g. SEOBNRv5PHM dynamics) for all events: changes the model behind $\iota_Q$ relative to t02.
- A prior control per event: not requested (user, 2026-09-27); the plots show the posterior only, so they say how edge-on each event is at merger, not whether that is more than its prior predicts.
- Keeping events with any covered samples: light events would be represented by their heaviest tail only.
- Pooling all events into one 2D region: loses the per-event picture (user chose per-event contours).

## Constraints

- Conventions as in t01/t02 (`src/merger_inclination/__init__.py`): LAL source frame at $f_{\rm ref}$, geometric units with the detector-frame total mass, degrees in plots (R01).
- Environment: the pixi project at the repo root.
- Storage: posterior files go under the `scratch` directory of `config/site.local.yaml`, in `gw231123-edge-on/t04-gwtc-merger-incl/pe/`, linked as `data/t04-gwtc-merger-incl/pe`; file names, sizes, source URLs and checksums in `data/MANIFEST.yaml`. Everything else under `data/t04-gwtc-merger-incl/`.
- Compute: the full run is one SLURM job array (account and partition from `config/site.local.yaml`, one CPU and 2 GB per array task, R06); only S2's tests run in the main agent's allocation. No SU ceiling (user, 2026-09-27): report the SU used.
- Shared code: generalise `src/merger_inclination/params.py` to other releases' layouts without changing its output for GW231123's file (t02 must reproduce). No other task runs; work on `main`.
- Plots: `publication-plots` conventions; GW231123 in C3, other events grey; captions beside each plot (AGENTS.md §2).
- Rules: R01, R02, R04, R05, R06, R07.

## Delegation

S1 (download and inventory) is dispatched to `med-effort` and runs in parallel with the main agent's code work in S2 (steps 1–2). All else is the main agent's.

## Subtask S1: download and inventory — med-effort — ~1.5 h wall (±2×)

- Output directory: tasks/t04-gwtc-merger-incl/S1/
- Delivers: the 282 posterior files under the scratch path above; `S1/inventory_2026-MM-DD.csv` with, per event: `commonName`, catalogue, URL, file size, sha256, labels present, chosen label (rule above), $f_{\rm ref}$ of that label, number of samples, whether `phase`, Cartesian spins at $f_{\rm ref}$ and `iota` are present; `S1/download.md` (commands, total size, failures).
- Steps: find each event's posterior file from the GWOSC event API and the catalogue's Zenodo record; download with resumable retries; verify checksums against Zenodo's where given. Record events whose chosen label lacks a required field (they are excluded, with the reason).
- Fatal if: scratch space is insufficient for the total; more than 10 files cannot be downloaded after retries.

## Subtask S2: reader, coverage, selection, test — main agent — ~3 h (±2×)

- Output directory: tasks/t04-gwtc-merger-incl/S2/
- Delivers: generalised reader in `src/merger_inclination/params.py`; `src/merger_inclination/coverage.py`; a selection script writing `data/t04-gwtc-merger-incl/selection_2026-MM-DD.npz` (event, sample indices) and `S2/selection_2026-MM-DD.csv` (per event: covered fraction, included or excluded with reason, extrapolation fraction); `S2/array.sh`; tests in `src/tests/`; `S2/test_run.md`.
- Steps: (1) reader: reads every file in the inventory; GW231123's ML sample gives the same dict as before. (2) coverage predictor; validated on 500 samples from at least 10 events chosen near the cut (half each side by prediction) by calling the surrogate. (3) selection over all events. (4) test run: 20 samples each from 5 included events spanning the mass range, plus 20 GW231123 samples, in the main agent's allocation.
- Gate: (a) the 20 GW231123 samples reproduce t02's $\iota_Q(0)$ to $10^{-6}$ deg; (b) $|\iota_Q(t_{\rm ref})-\iota|<10^{-3}$ rad for every test sample; (c) the coverage predictor agrees with the surrogate call on $\ge 99\,\%$ of the 500 validation samples, and never predicts covered for a sample the surrogate refuses (control that must fail: a sample of a light event with median $M<40\,M_\odot$ at its own $f_{\rm ref}$ is predicted uncovered and refused); (d) test failures $<1\,\%$; (e) the cost per sample is recorded and sets the chunk size (~15 min per array task) and the predicted SU.
- Fatal if: the gate cannot pass after two debugging rounds.

## Subtask S3: full run — main agent — ~2–8 h wall (±2×), $\le 270$ CPU-h

- Output directory: data/t04-gwtc-merger-incl/chunks/; SLURM logs in data/t04-gwtc-merger-incl/slurm/.
- Delivers: all chunks; `S3/run.md` (submit command, job id, times, failures, resubmissions, CPU-h from `sacct`).
- Steps: submit one array over all chunks (split into several arrays if the site's `MaxArraySize` requires it); record job ids and the check command in the task context; wait with a background waker. Resubmit missing chunks once.
- Fatal if: failures $>1\,\%$ of samples with a common cause.

## Subtask S4: aggregate, plots, report — main agent — ~2 h (±2×)

- Output directory: tasks/t04-gwtc-merger-incl/S4/
- Delivers: `data/t04-gwtc-merger-incl/samples_2026-MM-DD.npz`; `S4/events_2026-MM-DD.csv` (per event: label, $f_{\rm ref}$, $M$ median, samples evaluated, medians and 90 % intervals of $|\iota(f_{\rm ref})-90^\circ|$ and $|\iota_Q(0)-90^\circ|$, $P(|\iota_Q(0)-90^\circ|<20^\circ)$, extrapolation fraction); GW231123's rank among included events by median $|\iota_Q(0)-90^\circ|$ and by $P(<20^\circ)$; the two plots (PDF + PNG, captions); `S4/results.md`; `S4/provenance.yaml`; a result file in `results/`.
- Steps: aggregate, compute, plot; post the plots and summary to the Feed as `result` with `--mention`.

## Escalate only if fatal

- Fewer than 10 events pass the 95 % coverage cut: the catalogue comparison is not meaningful; report the selection table and stop.
- Most releases lack `phase` or Cartesian spins at $f_{\rm ref}$ for the chosen label, so $N$ cannot be built: report which, and stop.

## Budget

S1 ~1.5 h wall, 30–90 GB scratch (ESTIMATED, a few hundred MB per file; not checked). S2 ~3 h. S3 $\le175$ events $\times1000\times5.6$ s $\approx 270$ CPU-h (ESTIMATED from t02's MEASURED 5.59 s per sample), queue wait extra. S4 ~2 h. No SU ceiling; SU used is reported.
