"""Generate SEOBNRv5PHM h_+, h_x with pyseobnr for parameter sets in a JSON file.

Run in an environment that has pyseobnr (the project environment does not). Called by
phase_check.py:  python -I seob_gen.py IN.json OUT.npz
The input JSON is a list of dicts with mass_1, mass_2 (detector frame, Msun), spin_1x ...
spin_2z, iota, phase, luminosity_distance (Mpc), f_ref, f_min, deltaT.
The parameter names passed to pyseobnr are those that lalsimulation.gwsignal's SEOBNRv5PHM
wrapper passes (gwsignal/models/pyseobnr_model.py), with f_ref = f22_ref and phi_ref = phase.
"""
import json
import sys

import numpy as np
from pyseobnr.generate_waveform import GenerateWaveform

inp, out = sys.argv[1], sys.argv[2]
with open(inp) as fh:
    plist = json.load(fh)
res = {}
for i, p in enumerate(plist):
    d = {"mass1": p["mass_1"], "mass2": p["mass_2"],
         "spin1x": p["spin_1x"], "spin1y": p["spin_1y"], "spin1z": p["spin_1z"],
         "spin2x": p["spin_2x"], "spin2y": p["spin_2y"], "spin2z": p["spin_2z"],
         "distance": p["luminosity_distance"], "inclination": p["iota"],
         "phi_ref": p["phase"], "f22_start": p["f_min"], "f_ref": p["f_ref"],
         "deltaT": p["deltaT"], "approximant": "SEOBNRv5PHM", "lmax_nyquist": 1}
    hp, hc = GenerateWaveform(d).generate_td_polarizations()
    res[f"hp{i}"] = np.asarray(hp.data.data)
    res[f"hc{i}"] = np.asarray(hc.data.data)
    res[f"epoch{i}"] = float(hp.epoch)
np.savez(out, **res)
print("wrote", out, len(plist))
