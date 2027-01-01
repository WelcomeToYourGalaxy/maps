# -*- coding: utf-8 -*-
"""The gazetteer shared by towns.py and recent.py: finds a town by name, country and state, or nothing when several share the name."""
import collections as C, json, math, re, unicodedata
import pycountry
def key(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", " ", s); s = re.sub(r"[^a-z0-9]+", " ", s).strip(); s = re.sub(r"^(st|saint) ", "st ", s); s = re.sub(r"^mt ", "mount ", s); return re.sub(r"^ft ", "fort ", s)
CAP = {"01": "AB", "02": "BC", "03": "MB", "04": "NB", "05": "NL", "07": "NS", "08": "ON", "09": "PE", "10": "QC", "11": "SK", "12": "YT", "13": "NT", "14": "NU"}
G = C.defaultdict(list)          # (country, name) -> [(state, lat, lng)]
def put(c, n, s, la, lo):
    k = key(n)
    if len(k) > 2 and not any(s == t[0] and math.hypot(la - t[1], (lo - t[2]) * math.cos(math.radians(la))) < .27 for t in G[c, k]): G[c, k].append((s, la, lo))
SIZE = {}; LONG = C.defaultdict(dict)   # (country, first word) -> longer names and their population, so that Frankfurt is not taken for Frankfurt an der Oder
# "FARMINGTON, US" has no state and there are many Farmingtons, so its coordinates are a guess unless one of them holds most of the people.
PPL = C.defaultdict(list)
def load(cities, zips):
    for q in json.load(open(cities)):
        if q[2] in ("US", "CA"): PPL[q[2], key(q[0])].append(max(q[4], 500))
    for n, alt, c, s, p, la, lo in sorted(json.load(open(cities)), key=lambda q: -q[4]):
        s = CAP.get(s, s) if c == "CA" else s; put(c, n, s, la, lo)
        if alt and key(alt) != key(n): put(c, alt, s, la, lo)
    for n, s, c, la, lo in json.load(open(zips)):
        if la and lo: put("US" if c == "US" else "CA", n, s, float(la), float(lo))
    for n, alt, c, s, p, la, lo in json.load(open(cities)):
        k = key(n)
        if " " in k: LONG[c, k.split()[0]][k] = max(p, LONG[c, k.split()[0]].get(k, 0))
        SIZE[c, k] = max(p, SIZE.get((c, k), 0))
def one(c, n, s=""):
    if s == "NY" and key(n) == "new york": n = "New York City"
    if c not in ("US", "CA"):
        k = key(n)
        if k and any(l.startswith(k + " ") and p > 5 * SIZE.get((c, k), 0) for l, p in LONG.get((c, k.split()[0]), {}).items()): return None
    a = G.get((c, key(n)), [])
    if s and c in ("US", "CA"): a = [t for t in a if t[0] == s]
    if not a: return None
    # a large city has postal places far from its centre, so once the state is known the city itself is taken
    far = .9 if s and SIZE.get((c, key(n))) else .27
    if all(math.hypot(t[1] - a[0][1], (t[2] - a[0][2]) * math.cos(math.radians(a[0][1]))) < far for t in a): return a[0]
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
def guess(c, name):
    k = (c, key(name)); v = PPL.get(k, []); v = v + [500] * (len(G.get(k, [])) - len(v))
    return len(v) > 1 and max(v) < .8 * sum(v)
