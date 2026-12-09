"""Flat parameter files for merger_inclination.nodes_batch: every posterior sample of each
GW231123 waveform-model label, and the stored prior samples of C00:NRSur7dq4.
pixi run python tasks/t09-node-inclination/S1/make_inputs.py PE_FILE OUT_DIR"""
import sys
import numpy as np
from merger_inclination.batch import read_samples
from merger_inclination.params import FIELDS

LABELS = ["C00:NRSur7dq4", "C00:IMRPhenomTPHM", "C00:IMRPhenomXO4a",
          "C00:IMRPhenomXPHM-SpinTaylor", "C00:SEOBNRv5PHM"]
pe, out = sys.argv[1:3]
sets = [(l, "post") for l in LABELS] + [("C00:NRSur7dq4", "prior")]
for label, which in sets:
    S = read_samples(pe, label, which)
    n = len(S["iota"])
    arr = {k: np.asarray(S[k], float) for k in FIELDS}
    arr["f_ref"] = np.full(n, float(S["f_ref"]))
    name = f"{out}/{which}_{label.split(':')[1]}.npz"
    np.savez(name, label=label, **arr)
    print(name, n, "f_ref", S["f_ref"])
