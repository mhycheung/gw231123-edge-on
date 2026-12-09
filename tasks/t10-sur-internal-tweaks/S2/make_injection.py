"""t10 S2 control: a face-on-at-merger injection. Release max-L sample, line of sight moved so that
iota_Q at the peak is 25 deg, distance set so the network optimal SNR equals that of the max-L sample
(distance-maximised) on the real data. Writes S2/injection_faceon.json."""
import json
import sys
import warnings

import numpy as np

sys.path.insert(0, "tasks/t10-sur-internal-tweaks/S1")
from like import Like, read_sample, iota_Q_peak, evaluate, DT_M, D_REF  # noqa: E402

warnings.filterwarnings("ignore", message="Spin magnitude")
L = Like()
p = read_sample()
wf = evaluate(p, model="NRSur7dq4", dt=DT_M)
ll, dL = L.logL_max_distance(p, wf)
snr_target = np.sqrt(2 * ll)
best = None
for io in np.linspace(0.01, np.pi - 0.01, 90):
    for ph in np.linspace(0, 2 * np.pi, 120, endpoint=False):
        q = dict(p, iota=io, phase=ph)
        iq, _ = iota_Q_peak(wf, q)
        if best is None or abs(iq - 25) < abs(best[0] - 25):
            best = (iq, io, ph)
q = dict(p, iota=best[1], phase=best[2], luminosity_distance=D_REF)
_, hh, _ = L.logL_parts(q, wf)
q["luminosity_distance"] = D_REF * np.sqrt(hh) / snr_target
q = {k: (float(v) if isinstance(v, (float, np.floating)) else v) for k, v in q.items()}
json.dump({"p": q, "iota_Q_peak": best[0], "snr": float(snr_target)}, open(
    "tasks/t10-sur-internal-tweaks/S2/injection_faceon.json", "w"), indent=1)
print(best, snr_target, q["luminosity_distance"])
