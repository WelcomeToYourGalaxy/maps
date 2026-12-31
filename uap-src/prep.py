# -*- coding: utf-8 -*-
"""Counts for the sightings layer: data/ufosint_counts.json.
The circles themselves are vector tiles in the culprits-tiles-more repo (tiles/ufo_sightings*.pmtiles), made there by
scripts/ufosint.py from UFOSINT's public database. This script reads the full records that repo keeps in ufosint/pieces/,
gives each mapped entry a country from its coordinates, and counts separate places and days, because one report can be
listed by several catalogues.
Run:  python3 prep.py <folder with ufosint/pieces/*.json.gz> <boundaries.geojson from the culprits repo>   (needs shapely)"""
import collections as C, glob, gzip, json, os, sys
from shapely.geometry import shape, Point
from shapely.strtree import STRtree
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
fs = json.load(open(sys.argv[2]))["features"]
geo = [shape(f["geometry"]).buffer(0) for f in fs]; iso = [f["properties"]["iso3"] for f in fs]; tree = STRtree(geo); cache = {}
def where(lat, lng):
    if (lat, lng) in cache: return cache[(lat, lng)]
    p = Point(lng, lat); r = next((iso[i] for i in tree.query(p) if geo[i].contains(p)), "")
    if not r:
        i = tree.nearest(p)
        if geo[i].distance(p) < 0.25: r = iso[i]      # just off a simplified coastline
    cache[(lat, lng)] = r; return r
GOV = {"BLUEBOOK", "UKTNA", "CANADAGOV", "BRAZILGOV"}
raw = C.Counter(); pd = C.defaultdict(set); yr = C.Counter(); ypd = C.defaultdict(set); alls = set(); gov = C.Counter(); n = mapped = 0
for f in sorted(glob.glob(sys.argv[1] + "/*.json.gz")):
    for o in json.load(gzip.open(f)).values():
        r = o["properties"]; n += 1; d = str(r.get("date_event") or "")[:10]
        if r.get("upstream_source") in GOV: gov[r["upstream_source"]] += 1
        if d[:4].isdigit(): yr[d[:4]] += 1
        lat, lng = r.get("lat", r.get("location_latitude")), r.get("lng", r.get("location_longitude"))
        if lat is None or lng is None: continue
        mapped += 1; i = where(lat, lng); raw[i] += 1
        if len(d) == 10: k = (d, round(lat, 1), round(lng, 1)); alls.add(k); pd[i].add(k); ypd[d[:4]].add(k)
un = raw.pop("", 0)
json.dump({"release": "v0.17.0", "entries": n, "mapped": mapped, "placedays": len(alls), "raw": raw, "unassigned": un, "placedays_by_country": {k: len(v) for k, v in pd.items() if k},
           "entries_by_year": dict(sorted(yr.items())), "placedays_by_year": {k: len(ypd[k]) for k in sorted(ypd)}, "government_files": gov}, open(HERE + "data/ufosint_counts.json", "w"), separators=(",", ":"))
