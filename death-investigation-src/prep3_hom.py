# -*- coding: utf-8 -*-
"""Takes the by-area homicide files of homicide.html (homicide_maps_upload/*.json) and writes one GeoJSON
of the finest level each country has: name, latest value, year, unit, and the band the homicide map gives it."""
import json, glob, os, sys
SRC = sys.argv[1]; OUT = sys.argv[2]
feats = []; meta = {}; nlev = 0
E2 = {"AT": "AUT", "BE": "BEL", "BG": "BGR", "CH": "CHE", "CZ": "CZE", "DE": "DEU", "DK": "DNK", "EE": "EST", "ES": "ESP", "FI": "FIN", "FR": "FRA", "HR": "HRV", "HU": "HUN", "IE": "IRL", "IT": "ITA", "LT": "LTU", "LV": "LVA", "MK": "MKD", "MT": "MLT", "NL": "NLD", "NO": "NOR", "PL": "POL", "PT": "PRT", "SE": "SWE", "SI": "SVN", "SK": "SVK", "TR": "TUR", "UK": "GBR", "XK": "XKX"}
HAVE = {os.path.basename(f)[:-5] for f in glob.glob(SRC + "/*.json")}; OWN2 = {k for k, v in E2.items() if v in HAVE}
for fn in sorted(glob.glob(SRC + "/*.json")):
    d = json.load(open(fn, encoding="utf-8"))
    if "levels" not in d or not d["levels"]: continue
    lv = [L for L in d["levels"] if any(a.get("s") for a in L.get("areas") or [])]
    if not lv: continue
    L = max(lv, key=lambda L: len(L["areas"])); nlev += 1
    key = d["key"]; br = L.get("breaks") or []
    src = list((d.get("sources") or {}).values())
    meta[key] = {"c": d["country"], "l": L["level"], "m": L["measure"], "u": L["unit"], "br": br, "src": [[s.get("name", ""), s.get("url", "")] for s in src[:3]]}
    for a in L["areas"]:
        if not a.get("s") or a.get("v") is None: continue
        if key.startswith("EUR") and a.get("par") in OWN2: continue   # the country has its own, finer file
        v = a["v"]; b = 0
        while b < len(br) and isinstance(br[b], (int, float)) and v >= br[b]: b += 1
        polys = [[[[p[1], p[0]] for p in ring] for ring in poly] for poly in a["s"]]
        feats.append({"type": "Feature", "properties": {"k": key, "n": a["n"], "v": v, "y": str(a.get("y", "")), "b": b}, "geometry": {"type": "MultiPolygon", "coordinates": polys}})
json.dump({"type": "FeatureCollection", "features": feats}, open(OUT + "/hom_raw.geojson", "w"), ensure_ascii=False)
json.dump(meta, open(OUT + "/hom_meta.json", "w"), ensure_ascii=False)
print(nlev, "countries", len(feats), "areas", os.path.getsize(OUT + "/hom_raw.geojson"))
print({k: (v["br"], v["u"]) for k, v in list(meta.items())[:4]})
