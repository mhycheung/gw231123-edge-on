"""S1 step 4: verify checksums and write the per-event inventory of the posterior files.

Run from the repo root: pixi run python tasks/t04-gwtc-merger-incl/S1/s1_inventory.py [OUT.csv]
Inputs: S1/api/download_plan.json, S1/api/eventlist.json, data/t04-gwtc-merger-incl/pe/*.
Output: S1/inventory_2026-09-27.csv (default), S1/api/checksums.json (cache of md5/sha256).
h5py only (no pesummary). f_ref is read from the file (R04).
"""
import csv, hashlib, json, os, sys, concurrent.futures as cf
import h5py
import numpy as np

S1 = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(S1, "..", "..", ".."))
PE = os.path.join(ROOT, "data", "t04-gwtc-merger-incl", "pe")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(S1, "inventory_2026-09-27.csv")
plan = json.load(open(os.path.join(S1, "api", "download_plan.json")))

CART = ["spin_1x", "spin_1y", "spin_1z", "spin_2x", "spin_2y", "spin_2z"]
NONLABEL = {"history", "version"}
# places where f_ref may live, relative to <label>/, in order of preference
FREF_PATHS = ["meta_data/meta_data/f_ref", "meta_data/other/f_ref", "meta_data/meta_data/fref",
              "config_file/config/reference_frequency", "config_file/config/reference-frequency",
              "config_file/config/fref", "meta_data/other/command_line_args/reference_frequency",
              "meta_data/other/likelihood/waveform_arguments/reference_frequency"]


def hashes(path):
    cache_f = os.path.join(S1, "api", "checksums.json")
    st = os.stat(path)
    key = f"{os.path.basename(path)}:{st.st_size}:{int(st.st_mtime)}"
    cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
    if key in cache:
        return cache[key]
    m, s = hashlib.md5(), hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 24), b""):
            m.update(b); s.update(b)
    return {"key": key, "md5": m.hexdigest(), "sha256": s.hexdigest()}


def scalar(ds):
    if not isinstance(ds, h5py.Dataset):
        return None
    v = ds[()]
    v = np.asarray(v).ravel()
    v = v[0] if v.size else None
    if isinstance(v, bytes):
        v = v.decode()
    return v


def fnum(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def label_fref(g, ps, names):
    """f_ref of one label from every known place; returns (value or '', source string)."""
    found = []
    for p in FREF_PATHS:
        if p in g and isinstance(g[p], h5py.Dataset):
            found.append((p, fnum(scalar(g[p]))))
    if "f_ref" in names:
        u = np.unique(ps["f_ref"][()])
        found.append(("posterior_samples[f_ref]", float(u[0]) if len(u) == 1 else None))
    vals = sorted({v for _, v in found if v is not None})
    if not found:
        return "", "not found"
    if len(vals) == 1 and all(v is not None for _, v in found):
        return vals[0], ";".join(p for p, _ in found)
    return "", "DISAGREE: " + ";".join(f"{p}={v}" for p, v in found)


def inspect(path):
    r = {}
    with h5py.File(path, "r") as f:
        top = list(f.keys())
        pesummary = all(isinstance(f[k], h5py.Group) for k in top) and "version" in top
        if not pesummary:
            r["labels"] = ";".join(top)
            r["format"] = "non-PESummary"
            # non-PESummary (GWTC-1): take the first *_posterior dataset
            post = [k for k in top if k.endswith("_posterior")] or top
            lab = post[0]
            ps = f[lab]
            names = ps.dtype.names or ()
            r.update(chosen_label=lab, label_rule="first", n_samples=ps.shape[0], samples_layout="structured array",
                     f_ref="", f_ref_source="not found", approximant=lab.split("_")[0])
        else:
            labels = [k for k in top if k not in NONLABEL]
            r["labels"] = ";".join(labels)
            r["format"] = "PESummary"
            nr = [l for l in labels if "NRSur7dq4" in l]
            mx = [l for l in labels if "Mixed" in l or "mixed" in l]
            if nr:
                lab, rule = nr[0], "nrsur"
                if len(nr) > 1:
                    r["note"] = "several NRSur7dq4 labels: " + ";".join(nr)
            elif mx:
                lab, rule = mx[0], "mixed"
            else:
                lab, rule = labels[0], "first"
            g = f[lab]
            ps = g["posterior_samples"]
            if isinstance(ps, h5py.Dataset):
                names, n, layout = ps.dtype.names or (), ps.shape[0], "structured array"
            else:
                names = tuple(ps.keys())
                n = ps[names[0]].shape[0] if names else 0
                layout = "group of datasets"
            fref, src = label_fref(g, ps, names)
            # Mixed components: the labels named in <mixed>/meta_data/meta_data/combined if they are
            # labels of this file; otherwise every other non-Mixed analysis label.
            comps = [l for l in labels if l != lab and "Mixed" not in l and "mixed" not in l]
            notes = []
            if rule == "mixed":
                if len(mx) > 1:
                    notes.append("several Mixed labels: " + ";".join(mx))
                if "meta_data/meta_data/combined" in g:
                    comb = str(scalar(g["meta_data/meta_data/combined"]))
                    named = [c.strip() for c in comb.split(",")]
                    if all(c in labels for c in named):
                        comps = named
                        notes.append("components from meta_data combined")
                    else:
                        notes.append("meta_data combined=" + comb + " (not labels; all other labels listed)")
                else:
                    notes.append("no meta_data combined; all other labels listed")
                r["mixed_components"] = ";".join(comps)
                r["note"] = "; ".join(notes + ([r["note"]] if "note" in r else []))
            if src == "not found" and rule == "mixed":
                per = {}
                for l in comps:
                    q = f[l]["posterior_samples"]
                    nm = q.dtype.names if isinstance(q, h5py.Dataset) else tuple(q.keys())
                    per[l] = label_fref(f[l], q, nm)
                vals = {v for v, _ in per.values()}
                if len(vals) == 1 and "" not in vals:
                    fref, src = vals.pop(), "components:" + ";".join(comps)
                else:
                    fref, src = "", "COMPONENTS_DISAGREE: " + ";".join(f"{l}={v}" for l, (v, _) in per.items())
            appr = ""
            for a in ("approximant", "meta_data/meta_data/approximant"):
                if a in g and scalar(g[a]) is not None:
                    appr = str(scalar(g[a])); break
            r.update(chosen_label=lab, label_rule=rule, n_samples=n, samples_layout=layout,
                     f_ref=fref, f_ref_source=src, approximant=appr)
            # for Mixed labels lacking fields: which other labels have them?
            if rule == "mixed":
                have = []
                for l in labels:
                    if l == lab: continue
                    q = f[l]["posterior_samples"]
                    nm = q.dtype.names if isinstance(q, h5py.Dataset) else tuple(q.keys())
                    if all(c in nm for c in ["phase", "iota"] + CART):
                        have.append(l)
                r["other_labels_with_all_fields"] = ";".join(have)
        r["has_phase"] = "phase" in names
        r["has_cartesian_spins"] = all(c in names for c in CART)
        r["has_iota"] = "iota" in names
    return r


def row(name):
    p = plan[name]
    path = os.path.join(PE, p["file"])
    base = dict(commonName=name, catalog=p["catalog"], url=p["url"], file=p["file"])
    if not os.path.exists(path):
        base.update(excluded_reason="file not downloaded")
        return base, None
    h = hashes(path)
    base.update(size_bytes=os.path.getsize(path), sha256=h["sha256"],
                checksum_verified=("none-given" if not p["md5"] else ("yes" if h["md5"] == p["md5"] else "no")))
    try:
        base.update(inspect(path))
    except Exception as e:  # recorded, not hidden
        base.update(excluded_reason=f"unreadable: {type(e).__name__}: {e}")
        return base, h
    reasons = []
    if base["checksum_verified"] == "no": reasons.append("md5 mismatch")
    if base.get("f_ref", "") == "":
        fs = base["f_ref_source"]
        reasons.append("Mixed components disagree on f_ref (" + fs.split(": ", 1)[1] + ")" if fs.startswith("COMPONENTS_DISAGREE")
                       else "f_ref not found" if fs == "not found" else "f_ref ambiguous (" + fs + ")")
    if not base["has_phase"]: reasons.append("no phase")
    if not base["has_cartesian_spins"]: reasons.append("no Cartesian spins")
    if not base["has_iota"]: reasons.append("no iota")
    base["excluded_reason"] = ";".join(reasons)
    return base, h


COLS = ["commonName", "catalog", "url", "file", "size_bytes", "sha256", "checksum_verified", "format", "labels",
        "chosen_label", "label_rule", "f_ref", "f_ref_source", "n_samples", "samples_layout", "has_phase",
        "has_cartesian_spins", "has_iota", "approximant", "excluded_reason", "mixed_components", "other_labels_with_all_fields", "note"]

if __name__ == "__main__":
    with cf.ProcessPoolExecutor(8) as ex:
        res = list(ex.map(row, sorted(plan)))
    cache_f = os.path.join(S1, "api", "checksums.json")
    cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
    for _, h in res:
        if h: cache[h["key"]] = h
    json.dump(cache, open(cache_f, "w"), indent=0)
    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, COLS)
        w.writeheader()
        for r, _ in res:
            w.writerow({k: r.get(k, "") for k in COLS})
    print("wrote", OUT, len(res), "rows")
