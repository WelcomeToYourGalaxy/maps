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
def key(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", " ", s); s = re.sub(r"[^a-z0-9]+", " ", s).strip(); s = re.sub(r"^(st|saint) ", "st ", s); s = re.sub(r"^mt ", "mount ", s); return re.sub(r"^ft ", "fort ", s)
CAP = {"01": "AB", "02": "BC", "03": "MB", "04": "NB", "05": "NL", "07": "NS", "08": "ON", "09": "PE", "10": "QC", "11": "SK", "12": "YT", "13": "NT", "14": "NU"}
G = C.defaultdict(list)          # (country, name) -> [(state, lat, lng)]
def put(c, n, s, la, lo):
    k = key(n)
    if len(k) > 2 and not any(s == t[0] and math.hypot(la - t[1], (lo - t[2]) * math.cos(math.radians(la))) < .27 for t in G[c, k]): G[c, k].append((s, la, lo))
for n, alt, c, s, p, la, lo in sorted(json.load(open(A[2])), key=lambda q: -q[4]):
    s = CAP.get(s, s) if c == "CA" else s; put(c, n, s, la, lo)
    if alt and key(alt) != key(n): put(c, alt, s, la, lo)
for n, s, c, la, lo in json.load(open(A[3])):
    if la and lo: put("US" if c == "US" else "CA", n, s, float(la), float(lo))
SIZE = {}; LONG = C.defaultdict(dict)   # (country, first word) -> longer names and their population, so that Frankfurt is not taken for Frankfurt an der Oder
for n, alt, c, s, p, la, lo in json.load(open(A[2])):
    k = key(n)
    if " " in k: LONG[c, k.split()[0]][k] = max(p, LONG[c, k.split()[0]].get(k, 0))
    SIZE[c, k] = max(p, SIZE.get((c, k), 0))
def one(c, n, s=""):
    if c not in ("US", "CA"):
        k = key(n)
        if k and any(l.startswith(k + " ") and p > 5 * SIZE.get((c, k), 0) for l, p in LONG.get((c, k.split()[0]), {}).items()): return None
    a = G.get((c, key(n)), [])
    if s and c in ("US", "CA"): a = [t for t in a if t[0] == s]
    if not a: return None
    if all(math.hypot(t[1] - a[0][1], (t[2] - a[0][2]) * math.cos(math.radians(a[0][1]))) < .27 for t in a): return a[0]
US = {s.name.lower(): s.code[3:] for s in pycountry.subdivisions.get(country_code="US")}; CA = {key(s.name): s.code[3:] for s in pycountry.subdivisions.get(country_code="CA")}
CC = {key(c.name): c.alpha_2 for c in pycountry.countries}; CC.update({"uk": "GB", "england": "GB", "scotland": "GB", "wales": "GB", "usa": "US", "russia": "RU", "south korea": "KR", "iran": "IR", "venezuela": "VE", "bolivia": "BO", "czech republic": "CZ", "turkey": "TR", "vietnam": "VN", "taiwan": "TW"})
A3 = {c.alpha_3: c.alpha_2 for c in pycountry.countries}; A3.update({"GER": "DE", "POR": "PT", "NET": "NL", "SWI": "CH", "DEN": "DK", "CHI": "CL", "URU": "UY", "RSA": "ZA", "IRE": "IE", "GRE": "GR", "PAR": "PY"})
def region(s):
    """state or country words in a record -> (country, state)"""
    s = str(s or "").strip(); k = key(s)
    if not k: return None
    if s in US.values(): return "US", s
    if s in CA.values(): return "CA", s
    if k in US: return "US", US[k]
    if k in CA: return "CA", CA[k]
    if k in CC: return CC[k], ""
    if s in A3: return A3[s], ""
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
# "FARMINGTON, US" has no state and there are many Farmingtons, so its coordinates are a guess unless one of them holds most of the people.
PPL = C.defaultdict(list)
for q in json.load(open(A[2])):
    if q[2] in ("US", "CA"): PPL[q[2], key(q[0])].append(max(q[4], 500))
def guess(c, name):
    k = (c, key(name)); v = PPL.get(k, []); v = v + [500] * (len(G.get(k, [])) - len(v))
    return len(v) > 1 and max(v) < .8 * sum(v)
unsure = []
T = C.defaultdict(list); n = 0; why = C.Counter(); moved = {}; lost = []; pairs = C.Counter()
for f in sorted(glob.glob(A[1] + "/*.json.gz")):
    for o in json.load(gzip.open(f)).values():
        r = o["properties"]; la, lo = r.get("lat", r.get("location_latitude")), r.get("lng", r.get("location_longitude"))
        if la is not None and lo is not None:
            c, st = stated(r)
            if not c: continue
            out = bool(around(la, lo)) and not (c & around(la, lo)); t = None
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
print("one of several towns of that name", len(unsure))
json.dump({"moved": moved, "lost": sorted(lost), "unsure": sorted(unsure)}, open(HERE + "data/misplaced.json", "w"), separators=(",", ":"))
