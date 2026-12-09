"""t04 S2 step 3: coverage and sample selection over every event in the S1 inventory.

pixi run python tasks/t04-gwtc-merger-incl/S2/select_samples.py INVENTORY.csv DATE
Writes data/t04-gwtc-merger-incl/selection_<DATE>.npz (flat per-sample arrays event, pe,
label, index for the events to compute; GW231123's draw separately, from t02, R07) and
tasks/t04-gwtc-merger-incl/S2/selection_<DATE>.csv (one row per event).
"""
import csv
import sys
import zlib

import numpy as np

from merger_inclination.coverage import covered, extrapolated
from merger_inclination.params import read_posterior

N_DRAW = 1000        # samples per event (plan.md)
MIN_COVERED = 0.95   # event included if this fraction of its samples is covered (plan.md)
GW231123 = "GW231123_135430"
GW231123_PE = ("data/t01-merger-inclination/posterior_samples.h5", "C00:NRSur7dq4")  # t02's input
PE_DIR = "data/t04-gwtc-merger-incl/pe"

inv, date = sys.argv[1], sys.argv[2]
rows, flat = [], {"event": [], "pe": [], "label": [], "index": []}
gw_index = None
for e in csv.DictReader(open(inv)):
    name = e["commonName"]
    row = {"event": name, "catalog": e["catalog"], "label": e["chosen_label"], "pe_path": "",
           "f_ref": "", "f_ref_source": "", "n_samples": "", "M_det_median": "",
           "covered_frac": "", "extrapolated_frac": "", "n_drawn": 0, "included": False,
           "reason": e.get("excluded_reason", "")}
    if row["reason"]:
        rows.append(row)
        continue
    pe, label = (GW231123_PE if name == GW231123 else (f"{PE_DIR}/{e['file']}", e["chosen_label"]))
    row["label"], row["pe_path"] = label, pe
    try:
        S = read_posterior(pe, label)
    except Exception as err:  # noqa: BLE001  recorded per event
        row["reason"] = f"read failed: {type(err).__name__}: {err}"[:200]
        rows.append(row)
        continue
    ok = covered(S)[0]
    ext = extrapolated(S)
    n = len(ok)
    row.update(f_ref=S["f_ref"], f_ref_source=S["f_ref_source"], n_samples=n,
               M_det_median=float(np.median(S["mass_1"] + S["mass_2"])),
               covered_frac=ok.mean(), extrapolated_frac=(ext[ok].mean() if ok.any() else ""))
    if ok.mean() < MIN_COVERED:
        row["reason"] = f"covered fraction {ok.mean():.3f} < {MIN_COVERED}"
        rows.append(row)
        continue
    cov = np.flatnonzero(ok)
    rng = np.random.default_rng(zlib.crc32(name.encode()))  # fixed seed per event
    idx = np.sort(rng.choice(cov, N_DRAW, replace=len(cov) < N_DRAW))
    row.update(n_drawn=len(idx), included=True)
    if name == GW231123:
        gw_index = idx  # rows of t02's post_2026-09-25.npz ('index' = posterior row)
    else:
        flat["event"] += [name] * len(idx)
        flat["pe"] += [pe] * len(idx)
        flat["label"] += [label] * len(idx)
        flat["index"] += list(idx)
    rows.append(row)
    print(name, row["covered_frac"], row["included"], flush=True)

np.savez(f"data/t04-gwtc-merger-incl/selection_{date}.npz",
         event=np.array(flat["event"]), pe=np.array(flat["pe"]), label=np.array(flat["label"]),
         index=np.array(flat["index"], int),
         gw231123_index=np.array([] if gw_index is None else gw_index, int))
with open(f"tasks/t04-gwtc-merger-incl/S2/selection_{date}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print("events", len(rows), "included", sum(r["included"] for r in rows),
      "samples to compute", len(flat["index"]))
