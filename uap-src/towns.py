# -*- coding: utf-8 -*-
"""Places UFOSINT reports that came without coordinates, by the town their record names. Writes data/towns.json.
A report is placed only when the town can be told apart: the name occurs once in its country or in its state, or the record also names the state.
Two places of one name less than 30 km apart count as one. Anything ambiguous, or with only a country, stays off the map.
Tried on 20,892 reports that do have coordinates, 95 per cent landed within 30 km of them.
Run: python3 towns.py <ufosint/pieces> <cities.json> <zips.json> <countries-10m.geojson>
 cities.json  [name, other name, country, state code, population, lat, lng], from the npm package all-the-cities (GeoNames, 1,000 people or more)
 zips.json    [name, state, country, lat, lng], from the npm package zipcodes (US and Canadian postal places)"""
import collections as C, glob, gzip, json, math, os, re, sys, unicodedata
import pycountry
from shapely.geometry import shape, Point
from shapely.strtree import STRtree
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; A = sys.argv
from places import *
load(A[2], A[3])
def place(r):
    city, st, c = r.get("location_city"), r.get("location_state"), r.get("location_country") or r.get("location_country_iso2") or ""
    raw = str(r.get("location_raw_text") or ""); g = region(st)
    if ";" in raw or "=" in raw or re.search(r"\b(between|near|miles|off|over|from|route|highway)\b", raw.lower()): return None
    if city:
        if g and (not c or c == g[0]): t = one(g[0], city, g[1])
        elif c and len(c) == 2 and not (g and g[0] != c): t = one(c, city)
        else: t = None
        if t: return t
    p = [x.strip() for x in raw.split(",") if x.strip()]
    if len(p) >= 2:
        g = region(p[-1])
        if g and len(p) >= 3 and g[1] == "": h = region(p[-2]); g = h if h and h[0] == g[0] else g
        if g and (not c or c == g[0]): return one(g[0], p[0], g[1])
# Reports whose coordinates contradict their own text, such as "SANDOWN, US" set on the Isle of Wight. A report is moved to its town if that
# can be told apart, and otherwise marked as misplaced, so that rates.py can leave it out.
fs = json.load(open(A[4]))["features"]; geo = [shape(f["geometry"]).buffer(0) for f in fs]; tree = STRtree(geo)
def a2(f):
    k = pycountry.countries.get(numeric=f["id"]) if f.get("id") else None
    return k.alpha_2 if k else {"Kosovo": "XK", "N. Cyprus": "CY", "Somaliland": "SO"}.get(f["properties"]["name"], "")
ISO = [a2(f) for f in fs]; PART = {"PR": "US", "VI": "US", "GU": "US", "AS": "US", "MP": "US", "IM": "GB", "JE": "GB", "GG": "GB", "GI": "GB", "FK": "GB", "GL": "DK", "FO": "DK", "RE": "FR", "GP": "FR", "MQ": "FR", "NC": "FR", "PF": "FR", "GF": "FR", "HK": "CN", "MO": "CN", "AX": "FI"}
norm = lambda c: PART.get(c, c); memo = {}
def around(la, lo):
    """the countries within half a degree"""
    k = (round(la, 2), round(lo, 2))
    if k not in memo: memo[k] = {norm(ISO[i]) for i in tree.query(Point(lo, la).buffer(.5)) if geo[i].distance(Point(lo, la)) < .5}
    return memo[k]
def stated(r):
    """the countries a record's text can mean, and its state if it names one"""
    p = [x.strip() for x in str(r.get("location_raw_text") or "").split(",") if x.strip()]
    if len(p) < 2 or r.get("source_database") not in ("UPDB", "UFO-search", "Capella"): return set(), ""
    l = p[-1]; g = region(l); c = {norm(l)} if re.fullmatch("[A-Z]{2}", l) and pycountry.countries.get(alpha_2=l) else set()
    if r["source_database"] == "UPDB":                  # always ends with a country code
        g = region(p[-2]) if len(p) > 2 else None
        return c, g[1] if g and {g[0]} == c else ""
    if g: c.add(norm(g[0]))
    return c, g[1] if g else ""
km = lambda a, b, c, d: 111.2 * math.hypot(a - c, ((b - d + 180) % 360 - 180) * math.cos(math.radians(a)))
unsure = []; code = 0
T = C.defaultdict(list); n = 0; why = C.Counter(); moved = {}; lost = []; pairs = C.Counter()
for f in sorted(glob.glob(A[1] + "/*.json.gz")):
    for o in json.load(gzip.open(f)).values():
        r = o["properties"]; la, lo = r.get("lat", r.get("location_latitude")), r.get("lng", r.get("location_longitude"))
        if la is not None and lo is not None:
            c, st = stated(r)
            if not c: continue
            out = bool(around(la, lo)) and not (c & around(la, lo)); t = None
            if out:                                     # "KUNMING, CH": the country code is the mistake when only the other country has such a town
                k = key(r["location_raw_text"].split(",")[0])
                if re.search(r", ?(?!US$|GB$|UK$)[A-Z]{2}$", r["location_raw_text"].strip()) and any((x, k) in G for x in around(la, lo)) and not any((x, k) in G for x in c): code += 1; continue
            if out or st:
                q = dict(r); q["location_country"] = next(iter(c)) if len(c) == 1 else ""; q["location_state"] = st; q["location_city"] = ""
                p = [x.strip() for x in r["location_raw_text"].split(",")]
                t = (one(region(st)[0], p[0], st) if st else place(q) or (one(next(iter(c)), p[0]) if len(c) == 1 else None))
            if out: pairs["/".join(sorted(c)) + " set in " + "/".join(sorted(around(la, lo)))] += 1
            if t and (out or km(la, lo, t[1], t[2]) > 100): moved[r["id"]] = [round(t[1], 3), round(t[2], 3)]
            elif out: lost.append(r["id"])
            elif not st and r["source_database"] == "UPDB" and (c == {"US"} or c == {"CA"}) and guess(next(iter(c)), r["location_raw_text"].rsplit(",", 1)[0].split(",")[0]): unsure.append(r["id"])
            continue
        n += 1
        if not r.get("location_raw_text") and not r.get("location_city"): why["no place named"] += 1; continue
        if re.fullmatch(r"[A-Z]{2}", str(r.get("location_raw_text") or "").strip()): why["country only"] += 1; continue
        t = place(r)
        if not t: why["not told apart or not found"] += 1; continue
        T[round(t[1], 4), round(t[2], 4)].append(r["id"])
m = sum(map(len, T.values())); print("without position", n, "placed", m, "at", len(T), "towns", dict(why))
json.dump([[a, b, sorted(v)] for (a, b), v in sorted(T.items())], open(HERE + "data/towns.json", "w"), separators=(",", ":"))
print("coordinates contradict the text:", len(moved), "moved", len(lost), "left out", pairs.most_common(25))
print("country code wrong, place right", code)
print("one of several towns of that name", len(unsure))
json.dump({"moved": moved, "lost": sorted(lost), "unsure": sorted(unsure)}, open(HERE + "data/misplaced.json", "w"), separators=(",", ":"))
