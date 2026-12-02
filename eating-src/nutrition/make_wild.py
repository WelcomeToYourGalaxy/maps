#!/usr/bin/env python3
"""Where each plant lives without humans needed, worldwide.

    python3 make_wild.py /path/to/raw_sources

Reads Kew's World Checklist of Vascular Plants (raw/wcvp/wcvp_names.csv and
wcvp_distribution.csv, from http://sftp.kew.org/pub/data-repositories/WCVP/wcvp.zip) and the
botanical-area table (raw/wcvp/tblLevel4.txt, from github.com/tdwg/wgsrpd). Writes, next to this script:

    wild_names.tsv.gz   every species name, current or old, and the row of wild_dist it points to
    wild_dist.tsv.gz    for each species: areas where it is native | areas where it was introduced and lives wild
    areas.json          the 369 botanical areas: name, continent, and the countries each one covers

Every plant species in the checklist is kept, not only those on the page, so a plant added to the
page later is covered without running this again. Places where a species is extinct or doubtful are left out.
"""
import csv, gzip, json, os, sys, collections
csv.field_size_limit(10 ** 9)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(sys.argv[1], "wcvp")

nat, intro, areas = collections.defaultdict(set), collections.defaultdict(set), {}
with open(os.path.join(RAW, "wcvp_distribution.csv"), encoding="utf8") as f:
    for r in csv.DictReader(f, delimiter="|", quoting=csv.QUOTE_NONE):
        a = r["area_code_l3"]
        if not a or r["extinct"] == "1" or r["location_doubtful"] == "1":
            continue
        areas.setdefault(a.upper(), [r["area"], r["continent"].title()])
        (intro if r["introduced"] == "1" else nat)[r["plant_name_id"]].add(a.upper())
ids, names = {}, {}
with open(os.path.join(RAW, "wcvp_names.csv"), encoding="utf8") as f:
    for r in csv.DictReader(f, delimiter="|", quoting=csv.QUOTE_NONE):
        if r["taxon_rank"] != "Species" or not r["genus"] or not r["species"]:
            continue
        acc = r["accepted_plant_name_id"] or r["plant_name_id"]
        if acc not in nat and acc not in intro:
            continue
        name = r["genus"] + " " + r["species"]
        # A current name wins over an old name spelt the same way.
        if name in names and r["taxon_status"] != "Accepted":
            continue
        names[name] = ids.setdefault(acc, len(ids))
with gzip.open(os.path.join(HERE, "wild_names.tsv.gz"), "wt", encoding="utf8", compresslevel=9) as f:
    for n in sorted(names):
        f.write(f"{n}\t{names[n]}\n")
with gzip.open(os.path.join(HERE, "wild_dist.tsv.gz"), "wt", encoding="utf8", compresslevel=9) as f:
    for acc, i in sorted(ids.items(), key=lambda x: x[1]):
        f.write(f"{i}\t{','.join(sorted(nat.get(acc, ())))}\t{','.join(sorted(intro.get(acc, ())))}\n")
iso = collections.defaultdict(set)
p4 = os.path.join(RAW, "tblLevel4.txt")
if os.path.exists(p4):
    for r in csv.DictReader(open(p4, encoding="latin-1"), delimiter="*"):
        if r.get("L4 ISOcode") and r.get("L3 code"):
            iso[r["L3 code"].upper()].add(r["L4 ISOcode"].upper())
json.dump({k: v + [sorted(iso.get(k, ()))] for k, v in sorted(areas.items())}, open(os.path.join(HERE, "areas.json"), "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print(len(names), "names,", len(ids), "species,", len(areas), "areas,", sum(1 for k in areas if iso.get(k)), "areas with countries")
