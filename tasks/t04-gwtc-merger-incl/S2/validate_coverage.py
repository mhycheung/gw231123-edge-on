"""t04 S2 step 2: validate coverage.covered() against real surrogate calls (gate (c)).

pixi run python tasks/t04-gwtc-merger-incl/S2/validate_coverage.py SELECTION.csv DATE
Takes the samples nearest the cut (|log(omega_ref/omega_0)| smallest), 250 predicted covered
and 250 predicted uncovered, at most 25 per event and side, from at least 10 events; plus a
control: 5 samples of a light event (median detector-frame M < 40 Msun), which must be
predicted uncovered and refused. Each sample is passed to waveform.evaluate at its f_ref.
Writes tasks/t04-gwtc-merger-incl/S2/coverage_validation_<DATE>.csv.
"""
import csv
import sys
import warnings
from multiprocessing import Pool

import numpy as np

from merger_inclination.coverage import covered
from merger_inclination.params import FIELDS, read_posterior
from merger_inclination.waveform import evaluate

PER_SIDE, PER_EVENT = 250, 25
sel_csv, date = sys.argv[1], sys.argv[2]


def call(p):
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            evaluate(p)
        return True, ""
    except Exception as err:  # noqa: BLE001
        return False, str(err)[:120]


if __name__ == "__main__":
    ev = [r for r in csv.DictReader(open(sel_csv)) if r["covered_frac"] not in ("", None)]
    # events ordered by closeness of their covered fraction to the 0.95 cut
    ev.sort(key=lambda r: abs(float(r["covered_frac"]) - 0.95))
    pools = {True: [], False: []}
    used = []
    light = next(r for r in ev if float(r["M_det_median"]) < 40)
    for r in ev:
        if len(used) >= 10 and all(len(pools[s]) >= PER_SIDE for s in pools):
            break
        S = read_posterior(r["pe_path"], r["label"])
        ok, om, om0 = covered(S)
        d = np.abs(np.log(om / om0))
        took = False
        for side in (True, False):
            cand = np.flatnonzero((ok == side) & np.isfinite(d))
            cand = cand[np.argsort(d[cand])][:PER_EVENT]
            for i in cand:
                p = {k: float(S[k][i]) for k in FIELDS}
                p["f_ref"] = S["f_ref"]
                pools[side].append((d[i], r["event"], int(i), side, om[i] / om0[i], p))
            took |= len(cand) > 0
        used += [r["event"]] if took else []
    pick = []
    for side in (True, False):
        pick += sorted(pools[side], key=lambda x: x[0])[:PER_SIDE]
    S = read_posterior(light["pe_path"], light["label"])
    ok, om, om0 = covered(S)
    for i in range(5):
        p = {k: float(S[k][i]) for k in FIELDS}
        p["f_ref"] = S["f_ref"]
        pick.append((np.nan, "CONTROL:" + light["event"], i, bool(ok[i]), om[i] / om0[i], p))
    with Pool(8) as pool:
        res = pool.map(call, [x[5] for x in pick])
    with open(f"tasks/t04-gwtc-merger-incl/S2/coverage_validation_{date}.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["event", "index", "predicted_covered", "omega_ref_over_omega0",
                    "surrogate_ok", "error"])
        for x, (okc, err) in zip(pick, res):
            w.writerow([x[1], x[2], x[3], f"{x[4]:.6f}", okc, err])
    main = [(x, r) for x, r in zip(pick, res) if not x[1].startswith("CONTROL")]
    agree = np.mean([x[3] == r[0] for x, r in main])
    false_cov = sum(x[3] and not r[0] for x, r in main)
    ctrl = [(x[3], r[0]) for x, r in zip(pick, res) if x[1].startswith("CONTROL")]
    print(f"events {len(set(x[1] for x, _ in main))}; samples {len(main)} "
          f"(predicted covered {sum(x[3] for x, _ in main)}); agreement {agree:.4f}; "
          f"predicted covered but refused {false_cov}; control (predicted, ok) {ctrl}")
