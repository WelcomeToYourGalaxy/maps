#!/usr/bin/env python3
"""Where the not-alive foods can be found in the ground: known deposits from the USGS Mineral Resources Data
System (mrdata.usgs.gov/mrds, mrds-csv.zip, unpacked to mrds.csv).

    python3 make_minerals.py mrds.csv

A record counts for a food when one of its three commodity names, or a mineral named in its ore, matches:
  Rock salt            halite, salt (not sodium sulfate)
  Baking soda, natron  sodium carbonate, soda ash, trona, natron, nahcolite
  Slaked lime          limestone, high-calcium (slaked lime is made by burning limestone and wetting it)
  Edible clay          any clay or kaolin
Writes minerals.json: {food name: [[lon, lat], ...]} with coordinates to 3 decimals, duplicates dropped."""
import csv, json, os, re, sys, collections
TESTS = {"Rock salt": r"\b(halite|salt)\b(?! ?cake)", "Baking soda and natron": r"sodium carbonate|soda ash|\btrona\b|\bnatron\b|nahcolite",
         "Slaked lime (cal)": r"limestone|high calcium", "Edible clay": r"\bclay\b|kaolin"}
out = collections.defaultdict(set); land = collections.defaultdict(collections.Counter)
for r in csv.DictReader(open(sys.argv[1], encoding="utf8", errors="replace")):
    try:
        la, lo = float(r["latitude"]), float(r["longitude"])
    except ValueError:
        continue
    com = " | ".join(r[k] for k in ("commod1", "commod2", "commod3")).lower()
    ore = (r["ore"] or "").lower()
    for food, pat in TESTS.items():
        txt = com + " | " + (ore if food != "Slaked lime (cal)" else "")
        if re.search(pat, txt) and not (food == "Rock salt" and "sodium sulfate" in com and "halite" not in txt and "salt" not in com.replace("sodium sulfate", "")):
            out[food].add((round(lo, 3), round(la, 3))); land[food][r["country"]] += 1
res = {f: sorted(map(list, v)) for f, v in out.items()}
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "minerals.json"), "w"), separators=(",", ":"))
for f in res:
    print(f, len(res[f]), "places;", land[f].most_common(6))
