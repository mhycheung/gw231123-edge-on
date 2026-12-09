"""S1 step 1: build the t04 event list from the GWOSC event API and fetch each event's detail JSON.

Run from the repo root: python3 tasks/t04-gwtc-merger-incl/S1/s1_eventlist.py
Inputs: tasks/t04-gwtc-merger-incl/S1/api/<catalog>.json (catalogue listings, fetched with
  curl -s --retry 5 -o api/<catalog>.json https://gwosc.org/eventapi/json/<catalog>/).
Output: api/events/<commonName>.json (event detail), api/eventlist.json.
"""
import json, os, subprocess, concurrent.futures as cf

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "api")
# newest last: a later catalogue overrides an earlier one for the same commonName
CATS = ["GWTC-1-confident", "GWTC-2.1-confident", "GWTC-3-confident", "GWTC-4.1", "GWTC-5.0"]

events = {}
for c in CATS:
    ev = json.load(open(os.path.join(D, c + ".json")))["events"]
    for v in ev.values():
        if v["mass_1_source"] is None:
            continue
        events[v["commonName"]] = {"catalog": c, "jsonurl": v["jsonurl"], "version": v["version"]}
print("events:", len(events))


def fetch(name):
    out = os.path.join(D, "events", name + ".json")
    if not os.path.exists(out) or os.path.getsize(out) == 0:
        subprocess.run(["curl", "-sL", "--retry", "5", "-o", out, events[name]["jsonurl"]], check=True)
    json.load(open(out))
    return name


with cf.ThreadPoolExecutor(8) as ex:
    list(ex.map(fetch, sorted(events)))
json.dump(events, open(os.path.join(D, "eventlist.json"), "w"), indent=1, sort_keys=True)
