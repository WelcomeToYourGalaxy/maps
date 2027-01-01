# -*- coding: utf-8 -*-
"""Writes data/official.json, the outlines of the countries with official work now. Run: python3 official.py <countries-50m.geojson>
The outlines are Natural Earth, from the npm package world-atlas turned into GeoJSON, with islands under about 40 km2 left out."""
import json, os, sys
from shapely.geometry import shape, mapping
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; sys.path.insert(0, HERE)
import entries as X
NAME = {"United States": "United States of America"}; out = []
fs = {f["properties"]["name"]: f for f in json.load(open(sys.argv[1]))["features"]}
for c in sorted({q["c"] for q in X.E if q["t"] == "gov"}):
    g = shape(fs[NAME.get(c, c)]["geometry"]).buffer(0).simplify(.04); g = [p for p in getattr(g, "geoms", [g]) if p.area > .004]
    out.append([c, [[[[round(x, 2), round(y, 2)] for x, y in r.coords] for r in [p.exterior] + list(p.interiors)] for p in g]])
json.dump(out, open(HERE + "data/official.json", "w"), separators=(",", ":")); print([(c, len(g)) for c, g in out], os.path.getsize(HERE + "data/official.json"))
