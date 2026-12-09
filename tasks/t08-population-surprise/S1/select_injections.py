"""Found O4a+O4b injections (min FAR over searches < 1/yr) with source-frame total mass
>= M_MIN, written as a flat parameter file for merger_inclination.nodes_batch, plus a table of
everything S3 needs (draw densities, masses, spins, z, inclination, approximant).

pixi run python tasks/t08-population-surprise/S1/select_injections.py INJ_FILE OUT_DIR
"""
import sys
import h5py
import numpy as np

FAR_THR = 1.0   # per year, the GWTC population threshold
M_MIN = 60.0    # Msun, source-frame total mass

inj, out = sys.argv[1:3]
with h5py.File(inj, "r") as f:
    attrs = {k: (v.decode() if isinstance(v, bytes) else v) for k, v in f.attrs.items()}
    ev = f["events"]
    names = ev.dtype.names
    get = lambda k: ev[k][()]
    searches = [s.decode() if isinstance(s, bytes) else s for s in np.atleast_1d(attrs["searches"])]
    far = np.min([get(f"{s}_far") for s in searches], axis=0)
    m1s, m2s = get("mass1_source"), get("mass2_source")
    found = far < FAR_THR
    Msrc = m1s + m2s
    sel = found & (Msrc >= M_MIN)
    print("attrs:", {k: attrs[k] for k in attrs if k != "searches"}, "searches:", searches)
    print(f"recorded {len(far)}, found {found.sum()}, found with M_src >= {M_MIN}: {sel.sum()}")
    keep = ["mass1_source", "mass2_source", "mass1_detector", "mass2_detector", "z",
            "spin1x", "spin1y", "spin1z", "spin2x", "spin2y", "spin2z",
            "spin1_magnitude", "spin1_polar_angle", "spin2_magnitude", "spin2_polar_angle",
            "chi_eff", "chi_p", "inclination", "coa_phase", "fref", "luminosity_distance",
            "snr_net"] + [k for k in names if k.startswith("lnpdraw")]
    T = {k: get(k) for k in keep if k in names}
    missing = [k for k in keep if k not in names]
    print("missing fields:", missing)
    appr = get("approximant")
    T["approximant"] = np.array([a.decode() if isinstance(a, bytes) else str(a) for a in appr])
T["far_min"] = far
T["found"] = found
u, c = np.unique(T["approximant"][sel], return_counts=True)
print("approximants among selected:", dict(zip(u, c)))
u, c = np.unique(T["fref"][sel], return_counts=True)
print("fref among selected:", dict(zip(u, c)))
np.savez(f"{out}/injections_table.npz", total_generated=attrs.get("total_generated"),
         **T)
# nodes_batch input: LAL convention, detector-frame masses (mass_1 >= mass_2)
m1d, m2d = T["mass1_detector"][sel], T["mass2_detector"][sel]
assert np.all(m1d >= m2d)
np.savez(f"{out}/found_M60.npz", index=np.where(sel)[0],
         mass_1=m1d, mass_2=m2d,
         spin_1x=T["spin1x"][sel], spin_1y=T["spin1y"][sel], spin_1z=T["spin1z"][sel],
         spin_2x=T["spin2x"][sel], spin_2y=T["spin2y"][sel], spin_2z=T["spin2z"][sel],
         iota=T["inclination"][sel], phase=T["coa_phase"][sel],
         luminosity_distance=T["luminosity_distance"][sel], f_ref=T["fref"][sel])
print("wrote", out)
