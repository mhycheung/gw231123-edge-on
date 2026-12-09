"""S1: summary counts of the inventory. Run: python3 tasks/t04-gwtc-merger-incl/S1/s1_summary.py"""
import csv, collections, os
S1 = os.path.dirname(os.path.abspath(__file__))
d = list(csv.DictReader(open(os.path.join(S1, "inventory_2026-09-27.csv"))))
C = lambda k: collections.Counter(r[k] for r in d).most_common()
print("rows", len(d), "total bytes", sum(int(r["size_bytes"]) for r in d))
for k in ["catalog", "checksum_verified", "label_rule", "excluded_reason", "f_ref", "samples_layout", "approximant"]:
    print(k, C(k))
print("catalog x rule", collections.Counter((r["catalog"], r["label_rule"]) for r in d).most_common())
print("f_ref_source kind", collections.Counter(r["f_ref_source"].split(":")[0] if r["f_ref_source"].startswith("comp") else r["f_ref_source"].split(";")[0] for r in d).most_common())
print("several:", [(r["commonName"], r["note"]) for r in d if "several" in r["note"]])
ns = sorted(int(r["n_samples"]) for r in d)
print("n_samples min/median/max", ns[0], ns[len(ns)//2], ns[-1])
print("mixed w/o components note:", collections.Counter(r["note"].split(" (")[0].split("=")[0] for r in d if r["label_rule"] == "mixed").most_common())
for r in d:
    if "231123" in r["commonName"]: print(r)
