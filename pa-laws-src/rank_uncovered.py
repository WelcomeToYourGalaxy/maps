"""Rank countries with protected land but no threat rundown yet.

Protected area in km² = Protected Planet terrestrial coverage (latest year,
via Our World in Data, indicator er_lnd_ptld_zs) x land area measured from
country_outlines.json.gz. A country is covered if its ISO3 code is in
pa-laws/rundowns.json. Run from the repo root:

    pip install pycountry pyproj
    python3 pa-laws-src/rank_uncovered.py
"""
import csv, gzip, io, json, urllib.request
import pycountry
from pyproj import Geod

OWID = "https://ourworldindata.org/grapher/terrestrial-protected-areas.csv?v=1&csvType=full&useColumnShortNames=true"
rows = list(csv.DictReader(io.StringIO(urllib.request.urlopen(OWID).read().decode())))
year = max(r["year"] for r in rows)
pct = {r["code"]: float(r["er_lnd_ptld_zs"]) for r in rows
       if r["year"] == year and r["code"] and not r["code"].startswith(("OWID", "WB_"))}
covered = {e["iso3"] for e in json.load(open("pa-laws/rundowns.json"))["entries"] if e["iso3"]}
geod = Geod(ellps="WGS84")
out = []
for a2, rings in json.load(gzip.open("country_outlines.json.gz")).items():
    c = pycountry.countries.get(alpha_2=a2)
    if not c or c.alpha_3 not in pct or c.alpha_3 in covered:
        continue
    area = sum(abs(geod.polygon_area_perimeter([p[0] for p in r], [p[1] for p in r])[0]) for r in rings) / 1e6
    out.append((pct[c.alpha_3] / 100 * area, c.alpha_3, c.name))
out.sort(reverse=True)
print(f"Protected Planet year {year}; {len(covered)} ISO3 codes covered")
for i, (km2, a3, name) in enumerate(out, 1):
    print(f"{i:3} {a3} {name}: {km2:,.0f} km²")
missing = sorted(set(pct) - covered - {o[1] for o in out})
print("Uncovered with no outline in country_outlines (small states and territories):", ", ".join(missing))
