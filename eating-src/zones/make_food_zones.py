#!/usr/bin/env python3
"""Hardiness zone range for each plant on the page.

    python3 make_food_zones.py pfaf_genus.json [more pfaf json ...] EcoCrop_DB.csv

pfaf_*.json: Plants for a Future search results per genus, {genus: {"Latin name": {"habit", "hardiness"}}},
read from pfaf.org/user/DatabaseSearhResult.aspx?LatinName=<genus>. Its "Hardiness" column is a USDA zone
range such as "4-8"; "-" and "0-0" mean none given.
EcoCrop_DB.csv: FAO EcoCrop (github.com/OpenCLIM/ecocrop). Its KTMPR is the temperature that kills the plant
while at rest (winter); a plant with only that gets every zone whose coldest night stays above it.
Plants for a Future is used first; EcoCrop fills plants it has no range for.
Writes food_zones.json: {binomial: [lowest zone, highest zone, habit, kind]} where kind is "r" (a stated zone
range) or "k" (from the killing temperature; the highest zone is then 13)."""
import sys, json, csv, os, re, math
out = {}
pf = {}
for p in sys.argv[1:]:
    if p.endswith(".json"):
        for g, sp in json.load(open(p)).items():
            pf.update(sp)
for name, d in pf.items():
    m = re.match(r"^(\d{1,2})\s*-\s*(\d{1,2})$", d.get("hardiness", "").strip())
    b = " ".join(name.split()[:2])
    if m and int(m.group(1)) > 0 and b not in out:
        out[b] = [int(m.group(1)), int(m.group(2)), d.get("habit", ""), "r"]
eco = [p for p in sys.argv[1:] if p.endswith(".csv")]
if eco:
    for r in csv.DictReader(open(eco[0], encoding="latin-1")):
        b = " ".join(r["ScientificName"].split()[:2])
        if b in out:
            continue
        try:
            k = float(r["KTMPR"])
        except ValueError:
            continue
        F = k * 9 / 5 + 32
        z = max(1, min(13, math.floor((F + 60) / 10) + 1))
        out[b] = [z, 13, r.get("LISPA", ""), "k", k]
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "food_zones.json"), "w"), separators=(",", ":"), sort_keys=True)
print(len(out), "plants with a zone range;", sum(1 for v in out.values() if v[3] == "r"), "stated,", sum(1 for v in out.values() if v[3] == "k"), "from a killing temperature")
