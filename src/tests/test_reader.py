"""Generalised posterior reader (t04 S2): GW231123's file reads as before (t02 must reproduce)."""
import os

import h5py
import numpy as np
import pytest

from merger_inclination.params import FIELDS, read_pe_sample, read_posterior

GW231123 = "data/t01-merger-inclination/posterior_samples.h5"
LABEL = "C00:NRSur7dq4"
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")


@pytest.mark.skipif(not os.path.exists(os.path.join(ROOT, GW231123)), reason="PE file absent")
def test_gw231123_unchanged():
    path = os.path.join(ROOT, GW231123)
    S = read_posterior(path, LABEL)
    with h5py.File(path, "r") as f:
        ps = f[LABEL]["posterior_samples"][()]
    for k in FIELDS:
        assert np.array_equal(S[k], np.asarray(ps[k], float)), k
    assert S["f_ref"] == 10.0  # t01/t02: f_ref of this label is 10 Hz
    ml = read_pe_sample(path, LABEL)
    i = ml["index"]
    assert all(ml[k] == S[k][i] for k in FIELDS) and ml["f_ref"] == S["f_ref"]


def test_mixed_label_takes_components_f_ref(tmp_path):
    """A label without f_ref inherits it from the other labels only if they agree."""
    path = tmp_path / "m.h5"
    dt = np.dtype([(k, float) for k in FIELDS])
    with h5py.File(path, "w") as f:
        for lab, fr in [("C01:A", 20.0), ("C01:B", 20.0), ("C01:Mixed", None)]:
            g = f.create_group(lab)
            g["posterior_samples"] = np.zeros(3, dt)
            if fr is not None:
                g["meta_data/meta_data/f_ref"] = [fr]
                g["config_file/config/reference-frequency"] = [b"20"]
    S = read_posterior(path, "C01:Mixed")
    assert S["f_ref"] == 20.0 and S["f_ref_source"] == "components:C01:A;C01:B"
    with h5py.File(path, "a") as f:  # control: components disagree -> refused
        del f["C01:B/meta_data/meta_data/f_ref"]
        del f["C01:B/config_file/config/reference-frequency"]
        f["C01:B/meta_data/meta_data/f_ref"] = [11.0]
    with pytest.raises(KeyError):
        read_posterior(path, "C01:Mixed")
