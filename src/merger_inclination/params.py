"""Read BBH parameters from a PESummary h5 file (with h5py) or a JSON file."""

import json

import h5py
import numpy as np

FIELDS = ["mass_1", "mass_2", "spin_1x", "spin_1y", "spin_1z", "spin_2x", "spin_2y",
          "spin_2z", "iota", "phase", "luminosity_distance"]


def _scalar(ds):
    v = ds[()]
    v = v[0] if np.ndim(v) else v
    return v.decode() if isinstance(v, bytes) else v


F_REF_PATHS = ["meta_data/meta_data/f_ref", "config_file/config/reference_frequency",
               "config_file/config/reference-frequency"]


def _analysis_labels(f):
    return [k for k in f.keys() if isinstance(f[k], h5py.Group) and "posterior_samples" in f[k]]


def _own_f_ref(g):
    """f_ref of one analysis group from its metadata, or None; all stored copies must agree."""
    vals = {p: float(_scalar(g[p])) for p in F_REF_PATHS if p in g}
    if not vals:
        return None, None
    assert len(set(vals.values())) == 1, vals
    return next(iter(vals.values())), ";".join(vals)


def find_f_ref(f, label):
    """(f_ref in Hz, where it was read) for `label` of the open file f (R04: never assumed).

    A combined label (e.g. 'C01:Mixed') stores no f_ref of its own; it then comes from the
    file's other analysis labels, which must all agree.
    """
    v, src = _own_f_ref(f[label])
    if v is not None:
        return v, src
    comp = {k: _own_f_ref(f[k])[0] for k in _analysis_labels(f) if k != label}
    comp = {k: x for k, x in comp.items() if x is not None}
    if not comp or len(set(comp.values())) != 1:
        raise KeyError(f"no unique f_ref for {label}: components {comp}")
    return next(iter(comp.values())), "components:" + ";".join(sorted(comp))


def read_posterior(path, label, fields=FIELDS):
    """Dict of posterior arrays for `fields` of `label`, plus 'f_ref' (Hz) and 'f_ref_source'.

    posterior_samples is a structured dataset (PESummary default) or a group of datasets.
    """
    with h5py.File(path, "r") as f:
        ps = f[label]["posterior_samples"]
        if isinstance(ps, h5py.Group):
            out = {k: np.asarray(ps[k][()], float) for k in fields}
        else:
            ps = ps[()]
            out = {k: np.asarray(ps[k], float) for k in fields}
        out["f_ref"], out["f_ref_source"] = find_f_ref(f, label)
    return out


def read_pe_sample(path, label, index=None):
    """Parameters of one sample of `label`; default the maximum-likelihood sample.

    f_ref and the approximant are read from the file (R04), never assumed.
    Returns a dict with the FIELDS, 'f_ref' (Hz), 'approximant', 'index', 'log_likelihood'.
    """
    with h5py.File(path, "r") as f:
        g = f[label]
        ps = g["posterior_samples"][()]
        if index is None:
            index = int(np.argmax(ps["log_likelihood"]))
        out = {k: float(ps[k][index]) for k in FIELDS}
        out["log_likelihood"] = float(ps["log_likelihood"][index])
        f_ref = float(_scalar(g["meta_data/meta_data/f_ref"]))
        f_ref_cfg = float(_scalar(g["config_file/config/reference_frequency"]))
        assert f_ref == f_ref_cfg, (f_ref, f_ref_cfg)
        out["f_ref"] = f_ref
        out["approximant"] = str(_scalar(g["approximant"]))
    out["index"] = index
    out["label"] = label
    out["source"] = str(path)
    return out


def read_json(path):
    with open(path) as fh:
        p = json.load(fh)
    missing = [k for k in FIELDS[:-1] + ["f_ref"] if k not in p]
    if missing:
        raise KeyError(f"missing parameters: {missing}")
    return p
