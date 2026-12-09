"""S1 step 2: choose one posterior file per event and write the download plan.

Run from the repo root: python3 tasks/t04-gwtc-merger-incl/S1/s1_plan.py
Inputs: S1/api/eventlist.json, S1/api/events/*.json (GWOSC event API), S1/api/zenodo_<rec>.json
  (fetched with curl -sL https://zenodo.org/api/records/<rec>).
Rule: take the PE data_url(s) from the event's GWOSC entry. Where the release has a newer
Zenodo version (GWTC-2.1 v2 = 6513631, GWTC-3 v2 = 8177023) use that version's file for the
event, and among cosmo/nocosmo take the *_mixed_cosmo file.
Output: S1/api/download_plan.json (commonName -> catalog, url, file, zenodo md5 or None).
"""
import json, os, re

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "api")
el = json.load(open(os.path.join(D, "eventlist.json")))
PREFERRED = {"GWTC-2.1-confident": "6513631", "GWTC-3-confident": "8177023"}
zen = {}
for f in os.listdir(D):
    m = re.match(r"zenodo_(\d+)\.json", f)
    if m:
        for x in json.load(open(os.path.join(D, f)))["files"]:
            zen.setdefault(x["key"], []).append((m.group(1), x))

plan, notes = {}, []
for n, e in sorted(el.items()):
    ev = list(json.load(open(os.path.join(D, "events", n + ".json")))["events"].values())[0]
    urls = sorted({p["data_url"] for p in ev["parameters"].values() if p["pipeline_type"] == "pe" and p["data_url"]})
    bases = {u.split("/files/")[-1].replace("/content", "") if "/files/" in u else u.rsplit("/", 1)[-1]: u for u in urls}
    cat = e["catalog"]
    if cat in PREFERRED:
        rec = PREFERRED[cat]
        # event id inside file name: take it from any API file name
        tag = re.search(r"(GW\d{6}_\d{6})", " ".join(bases)).group(1)
        cands = [(r, x) for k, lst in zen.items() for (r, x) in lst
                 if r == rec and tag in k and k.endswith("_mixed_cosmo.h5")]
        assert len(cands) == 1, (n, cands)
        r, x = cands[0]
        if x["key"] not in bases:
            notes.append(f"{n}: API lists {sorted(bases)}; using {x['key']} from record {rec}")
        plan[n] = dict(catalog=cat, url=x["links"]["self"], file=x["key"], md5=x["checksum"].split(":")[1], record=rec)
    else:
        assert len(bases) == 1, (n, bases)
        k, u = next(iter(bases.items()))
        z = [(r, x) for (r, x) in zen.get(k, [])]
        if z:
            r, x = z[0]
            plan[n] = dict(catalog=cat, url=x["links"]["self"], file=k, md5=x["checksum"].split(":")[1], record=r)
        else:
            plan[n] = dict(catalog=cat, url=u, file=k, md5=None, record=None)
            notes.append(f"{n}: no Zenodo checksum; url {u}")
json.dump(plan, open(os.path.join(D, "download_plan.json"), "w"), indent=1, sort_keys=True)
files = [p["file"] for p in plan.values()]
assert len(set(files)) == len(files), "duplicate files"
print(len(plan), "events;", sum(p["md5"] is not None for p in plan.values()), "with md5")
tot = sum(x["size"] for p in plan.values() if p["record"] for (r, x) in zen[p["file"]] if r == p["record"])
print("total bytes (Zenodo-listed):", tot)
print("\n".join(notes))
