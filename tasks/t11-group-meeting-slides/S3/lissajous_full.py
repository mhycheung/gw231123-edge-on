"""t11 S3: t05 S3's h_+ vs h_x figure with the whole merger-ringdown: from -150 ms before the peak of |h| until
|h| stays below END_FRAC of its peak (the t05 window stopped at +100 ms, before IMRPhenomTPHM's ringdown).

SEOBNRv5PHM: pyseobnr is not in the project environment, so the polarisations t05 S3 generated for the same
sample are read from its cache, data/t05-other-wf-edge-on/S2/seob_{in.json,out.npz}, after checking that the
cached input is this sample with the same parameters.

Run from the repo root: pixi run python tasks/t11-group-meeting-slides/S3/lissajous_full.py
"""
import json
import sys

import numpy as np

sys.path.insert(0, "tasks/t05-other-wf-edge-on/S3")
import lissajous as L  # noqa: E402

END_FRAC = 0.01
L.OUT = "tasks/t11-group-meeting-slides/S3"
L.DATE = "2026-12-02"
L.WINDOW_MS = (-150.0, 5000.0)
_pol = L.polarizations


def polarizations(label, p, wf_args):
    t_ms, hp, hc = _pol(label, p, wf_args)
    a = np.hypot(hp, hc)
    above = np.nonzero(a >= END_FRAC * a.max())[0]
    k = above[-1] + 1
    print(f"{label}: plotted to t - t_peak = {t_ms[k - 1]:.1f} ms", flush=True)
    return t_ms[:k], hp[:k], hc[:k]


SEOB = "data/t05-other-wf-edge-on/S2/seob_"


def seob_cached(samples):
    cin = json.load(open(SEOB + "in.json"))
    assert len(cin) == len(samples) == 1
    for k, v in samples[0].items():
        if isinstance(v, (int, float)) and k in cin[0]:
            assert np.isclose(cin[0][k], v, rtol=1e-12, atol=0), (k, cin[0][k], v)
    assert np.isclose(cin[0]["deltaT"], 1 / L.FS), cin[0]["deltaT"]
    d = np.load(SEOB + "out.npz")
    return [(d["hp0"], d["hc0"], float(d["epoch0"]))], ""


L.pc.seob_waveforms = seob_cached
L.polarizations = polarizations
L.main()
