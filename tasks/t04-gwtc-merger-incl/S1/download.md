---
status: done
---

# S1: download and inventory of the GWTC posterior files

Made 2026-09-27 by the S1 subagent (`med-effort`). Spec: `../plan.md`, "Subtask S1", plus the
main agent's addition on Mixed-label $f_{\rm ref}$ (below).

## Outputs

- `inventory_2026-09-27.csv`: one row per event (282 rows).
- Files: `data/t04-gwtc-merger-incl/pe/` (a link to scratch), 282 files, 79244083365 bytes
  (79.2 GB). Entry in `data/MANIFEST.yaml`.
- `api/`: the GWOSC and Zenodo API responses used (catalogue listings, per-event JSON,
  Zenodo record JSON), `download_plan.json`, `urls.txt`, `checksums.json` (md5 and sha256
  cache).

## Commands (run from the repo root)

```
# 1. catalogue listings
for c in GWTC-1-confident GWTC-2.1-confident GWTC-3-confident GWTC-4.0 GWTC-4.1 GWTC-5.0 GWTC; do
  curl -s --retry 5 -o tasks/t04-gwtc-merger-incl/S1/api/$c.json https://gwosc.org/eventapi/json/$c/; done
# 2. event list + per-event JSON
python3 tasks/t04-gwtc-merger-incl/S1/s1_eventlist.py
# 3. Zenodo record metadata (file list, md5)
for r in 6513631 5117703 8177023 5546663 20275769 20348005 20348006; do
  curl -sL --retry 5 -o tasks/t04-gwtc-merger-incl/S1/api/zenodo_$r.json https://zenodo.org/api/records/$r; done
# 4. one file per event
python3 tasks/t04-gwtc-merger-incl/S1/s1_plan.py
# 5. download: 8 parallel curl -C - --retry 5, up to 3 passes; skips complete files
bash tasks/t04-gwtc-merger-incl/S1/s1_download.sh > tasks/t04-gwtc-merger-incl/S1/download_2026-09-27.log
# 6. checksums + inventory (h5py only)
pixi run python tasks/t04-gwtc-merger-incl/S1/s1_inventory.py
# 7. summary counts
python3 tasks/t04-gwtc-merger-incl/S1/s1_summary.py
```

The download ran 14:26 to about 15:10 EDT; pass 1 fetched all 282 files, no failures
(log: `after pass 1: 0 missing`).

## Event list

GWOSC catalogue identifiers used: `GWTC-1-confident`, `GWTC-2.1-confident`,
`GWTC-3-confident`, `GWTC-4.1`, `GWTC-5.0`. Events with `mass_1_source` set: 11, 54, 35, 88,
104. Union by `commonName`: 282. Ten GWTC-1 events are also in GWTC-2.1 and take the GWTC-2.1
file; GW170817 is only in GWTC-1. `GWTC-4.0` (86 such events) is a subset of `GWTC-4.1` and
was not used. The cumulative `GWTC` listing gives the same 282 names (symmetric difference 0).

## File per event

- GWTC-2.1: record 6513631 (v2), `*_PEDataRelease_mixed_cosmo.h5`. For 8 events the GWOSC
  API also lists the v1 file (record 5117703, no cosmo/nocosmo split); v2 was taken. For 10
  events (the GWTC-1 events and GW190521) the API lists an old bucket URL or a
  `?download=1` URL of the same file name; the record 6513631 file was used.
- GWTC-3: record 8177023 (v2), `*_mixed_cosmo.h5`. The API also lists v1 (record 5546663);
  v2 was taken. Both records hold `mixed_nocosmo` files too; cosmo was chosen throughout.
- GWTC-4.1: record 20275769, `*-combined_PEDataRelease.hdf5` (one file per event).
- GWTC-5.0: records 20348005 (83 events) and 20348006 (21 events), `*-combined_PEDataRelease.hdf5`.
- GW170817: GWTC-1 release on the LIGO DCC (P1800370), `GW170817_GWTC-1.hdf5`; no checksum given.
- GW231123_135430: GWTC-4.1 file. Its `C00:NRSur7dq4` posterior has the same 18185 samples
  as t02's file from record 17437902 (sorted `iota`, `phase`, `spin_1x`, `mass_1`,
  `luminosity_distance` arrays identical; MEASURED, h5py comparison run on 2026-09-27).
  The file itself differs (other labels added).

Checksums: 281 files match Zenodo's md5; 1 (GW170817) none given. sha256 of every file is
in the inventory.

## Label and $f_{\rm ref}$ rules as implemented

- `label_rule`: `nrsur` = first label containing `NRSur7dq4`; `mixed` = first label (HDF5
  key order, which is alphabetical) containing `Mixed`; `first` = first analysis label in
  key order (`history`, `version` are not labels).
- $f_{\rm ref}$ is read from every one of these places present under the label:
  `meta_data/meta_data/f_ref`, `meta_data/other/f_ref`, `config_file/config/reference_frequency`,
  `config_file/config/reference-frequency` (a bytes string in GWTC-2.1 files; parsed as a number),
  `config_file/config/fref`, `meta_data/other/command_line_args/reference_frequency`,
  `meta_data/other/likelihood/waveform_arguments/reference_frequency`, and a per-sample
  `f_ref` column. `f_ref_source` lists the places found; all must agree.
- Mixed labels carry no $f_{\rm ref}$ (main agent's addition): it is read from the Mixed
  label's components. The components are the labels named in
  `<Mixed>/meta_data/meta_data/combined` when those are labels of the file (43 events,
  GWTC-4.1/5.0); otherwise (87 events, GWTC-2.1/3, where `combined` holds run names such as
  `ProdF4, ProdF5`) every other non-Mixed analysis label. Column `mixed_components`.
- Excluded if: md5 mismatch, $f_{\rm ref}$ not found or not unique, or the chosen label lacks
  `phase`, `spin_1x`..`spin_2z`, or `iota`.

## Summary (MEASURED, `python3 tasks/t04-gwtc-merger-incl/S1/s1_summary.py`)

| catalogue | events | excluded |
|---|---|---|
| GWTC-1-confident | 1 | 1 |
| GWTC-2.1-confident | 54 | 0 |
| GWTC-3-confident | 35 | 2 |
| GWTC-4.1 | 88 | 0 |
| GWTC-5.0 | 104 | 1 |
| total | 282 | 4 |

| label_rule | events | by catalogue |
|---|---|---|
| nrsur | 105 | GWTC-4.1 45, GWTC-5.0 60 |
| mixed | 130 | GWTC-2.1 53, GWTC-3 35, GWTC-4.1 41, GWTC-5.0 1 |
| first | 47 | GWTC-5.0 43, GWTC-4.1 2, GWTC-2.1 1, GWTC-1 1 |

The 43 GWTC-5.0 `first` events have labels `C00:IMRPhenomXPHM-SpinTaylor;C00:IMRPhenomXPNR;C00:SEOBNRv5PHM`
(no NRSur7dq4, no Mixed), so the chosen label is `C00:IMRPhenomXPHM-SpinTaylor`. The other
`first` events: GW170817, GW190425 (`C01:IMRPhenomPv2_NRTidal:HighSpin`), GW230518_125908
(NSBH labels; chosen `C00:IMRPhenomNSBH:LowSpin`), GW231113_150041 (`C00:IMRPhenomXPHM-SpinTaylor`).

Excluded (4):

| event | chosen label | reason |
|---|---|---|
| GW170817 | `IMRPhenomPv2NRT_highSpin_posterior` | GWTC-1 format (not PESummary): no $f_{\rm ref}$, no `phase`, no Cartesian spins, no `iota` (columns `costheta_jn`, `spin1`, `spin2`, masses, tides, sky, distance) |
| GW191219_163120 | `C01:Mixed` | Mixed components disagree on $f_{\rm ref}$: several components have `meta_data/meta_data/f_ref` = `config_file/.../reference-frequency` = 10 Hz but `meta_data/other/likelihood/waveform_arguments/reference_frequency` = 20 Hz |
| GW200308_173609 | `C01:Mixed` | Mixed components disagree: `C01:IMRPhenomXPHM` 20 Hz, `C01:SEOBNRv4PHM` 3 Hz |
| GW241201_055758 | `C00:NRSur7dq4` | $f_{\rm ref}$ ambiguous: `meta_data/meta_data/f_ref` = 13 Hz, the three config/command-line/likelihood entries = 18 Hz |

No event was excluded for missing `phase`, Cartesian spins or `iota` except GW170817; every
PESummary chosen label has all of them. Every Mixed label has all fields, and in each Mixed
file its component labels have them too (column `other_labels_with_all_fields`; checked for all 130 Mixed rows).

$f_{\rm ref}$ of the 278 included events (Hz: count): 3: 1, 5: 2, 6: 1, 9: 3, 10: 23, 11: 4,
12: 1, 13: 3, 14: 2, 15: 2, 16: 5, 17: 2, 18: 1, 19: 7, 20: 214, 20.13: 1, 20.88: 1,
20.93: 1, 21.28: 1, 21.48: 1, 22.18: 1, 28.38: 1. GW231123_135430: 10 Hz (from four places).

$f_{\rm ref}$ source for the included events: the chosen label's own metadata 150, Mixed
components 128.

Samples: every chosen label stores `posterior_samples` as a structured array. Sample
counts: min 69 (GW200322_091133, `C01:Mixed`), median 16523, max 133905. Two more Mixed
labels have fewer than 2000 samples: GW200129_065458 (1993) and GW200308_173609 (1073).

## Odd things, for the main agent

1. Three excluded events (GW191219_163120, GW200308_173609, GW241201_055758) are excluded
   because $f_{\rm ref}$ is not unique. The spec says "if the two places disagree, record
   both"; I also set `excluded_reason`, since no single $f_{\rm ref}$ can be read. Whether to
   rescue any of them (e.g. by choosing a component label) is the main agent's decision.
2. Files with more than one Mixed label: 29 GWTC-4.1 files have `C00:Mixed` and
   `C00:Mixed+XO4a`; in 14 of them (no NRSur7dq4 label) `C00:Mixed` was chosen; GW230529_181500 has
   `C00:Mixed:HighSpin` and `C00:Mixed:LowSpinSecondary`; GW191219_163120 and GW200115_042309
   have `C01:Mixed`, `C01:Mixed:NSBH:HighSpin`, `C01:Mixed:NSBH:LowSpin`. The first in key order
   was chosen; see the `note` column.
3. Mixed labels have an empty `approximant` group; the `approximant` column is empty for
   them (130 rows).
4. GW200322_091133's Mixed label has 69 samples, fewer than the 1000 draws S2 plans per event.
