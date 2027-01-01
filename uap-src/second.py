# -*- coding: utf-8 -*-
"""Run after locate.py. Another try at the reports locate.py left undrawn or marked as uncertain. Nothing here is guessed: a report is placed only when its own words lead to one place.
In this order, and every answer has to lie in the country or state the report gives:
 1 the same case in another catalogue (UFOSINT's list of likely copies), when the day and the place name are the same and that catalogue has coordinates
 2 the same place name in the same country or state in another report that came with its own coordinates
 3 air bases and airports by name (OurAirports, public domain)
 4 GeoNames in full, 9.5 million names: towns, then hills, lakes, islands, parks and bases, then other spellings, then names one letter off. The last only where the report gives a state
 5 the ranch in Utah that one catalogue is about. It is a well-known address and the catalogue writes only "Homestead 2" or "East Gate"
Deserts, seas, counties, and lakes and islands too large to have one position stay undrawn.
Run: python3 second.py <ufosint/pieces> <nuforc-results.json> <cities500.json> <zips.json> <countries-10m.geojson> <corrections.json> <geonames.sqlite> <airports.csv>
 geonames.sqlite  GeoNames, CC BY 4.0, from github.com/albert-decatur/geonames2sqlite
 airports.csv     github.com/davidmegginson/ourairports-data"""
import collections as C, csv, glob, gzip, json, os, re, sqlite3, sys
from multiprocessing import Pool
import locate as L
from locate import km, names, HERE
from regions import key
AB = [(r"\bAFB\b", "air force base"), (r"\bAFS\b", "air force station"), (r"\bNAS\b", "naval air station"), (r"\bMTNS?\b|\bMTS\b", "mountains"), (r"\bMT\b\.?", "mount"), (r"\bLK\b", "lake"), (r"\bFT\b\.?", "fort"), (r"\bST\b\.?", "saint"), (r"\bHTS\b", "heights"), (r"\bTWP\b", "township"), (r"\bSPGS\b", "springs"), (r"\bARPT\b", "airport"), (r"\bI(?:S|SL)?\b\.?$", "island"), (r"\bAB\b", "air base"), (r"\bAAF\b", "army airfield"), (r"\bINTL\b", "international")]
MIL = re.compile(r"\b(AFB|AFS|NAS|AAF|AAB|ANGB|AIR FORCE|NAVAL AIR|AIR BASE|ARMY AIR|AIRBASE|ARPT|AIRPORT|AIRFIELD|RAF|MCAS|AIRPARK)\b")
BASE = re.compile(r"\b(afb|afs|nas|aaf|aab|angb|air force base|air force station|naval air station|air national guard base|air reserve base|joint air reserve base|air base|army air ?field|airbase|air field|airfield|marine corps air station|mcas|raf|arpt|airport|airpark|international|intl|municipal|regional|base|field|station)\b")
FEAT = re.compile(r"\b(lake|air|naval|mount|mountain|mountains|island|bay|dam|fort|base|airport|river|point|cape|reservoir|park|pass|canyon|valley|hill|beach|observatory|camp|harbor|harbour|butte|peak|isla|lago|lac|ile|isle)\b")
LARGE = {"lake superior", "lake michigan", "lake huron", "lake erie", "lake ontario", "great salt lake", "lake winnipeg", "lake champlain", "lake ladoga", "lake baikal", "lake victoria", "vancouver island", "long island", "puget sound", "chesapeake bay", "green bay", "san francisco bay", "hudson bay", "prince edward island", "cape breton", "cape breton island", "death valley", "everglades", "yellowstone national park", "yellowstone", "padre island", "sacramento valley", "san joaquin valley", "imperial valley", "hudson valley", "san luis valley", "san fernando valley", "rocky mountains", "kodiak island", "cape cod", "delaware bay", "tampa bay", "ohio river", "mississippi river", "missouri river", "spitsbergen", "svalbard", "lake maracaibo", "bornholm island", "po valley", "pennines", "glacier national park", "st lawrence island", "lapland", "lappland", "pacific", "atlantic", "mediterranean", "caribbean", "scandinavia", "yucatan", "iwo jima island", "columbia river"}
NOT = re.compile(r"\b(DESERT|COUNTY|PROVINCE|STATE|SEA|OCEAN|GULF|STRAIT|CHANNEL|MOUNTAINS|ISLANDS|PENINSULA|INTERSTATE|TURNPIKE|HIGHWAY|HWY|RANGE|PART|COAST|BASIN|RIVER|DISTRICT|PREFECTURE|COMUNE|NONE|NEVER|HOME|HOUSE|FARM|RURAL|USS|SHIP|AIRCRAFT|FLIGHT)\b|;|\?|^(?:I|US|RT|ROUTE|HIGHWAY)[ -]?\d")
OKS = {"AIRB", "AIRF", "AIRP", "AIRH", "AIRQ", "MILB", "INSM", "NVB", "RSTN", "OBS", "ASTR", "DAM", "MN", "LTHSE", "SPA", "HSTS", "RUIN", "UNIV", "STDM", "ZOO", "MNMT", "CSTL", "PS", "PSN", "RSRT", "FT"}
OKL = {"MILB", "PRK", "LCTY", "RES", "RESF", "AREA", "NVB", "MNA"}
OKT = {"ISL", "MT", "PK", "HLL", "CAPE", "PASS", "PT", "VAL", "ISLET", "BCH", "BUTE", "MESA", "CNYN", "ATOL", "PLAT", "RDGE", "CLF", "VLC", "SPUR", "HDLD", "ROCK", "RK", "HMCK"}
OKH = {"LK", "BAY", "RSV", "COVE", "HBR", "INLT", "LGN", "POND", "PND", "SD", "FJD", "FLLS", "SPNG", "LKS", "RSVT", "LKN"}
RANCH = (40.2585, -109.8886)
def cand(n):
    n = re.sub(r"\.(?=[A-Z]{2})", " ", n.upper()); n = re.sub(r"\((?:NEAR|CANADA|RURAL|REMOTE|.{0,4}OF)\)|^(?:LE|STR:|CIRCA) (?=[A-Z]{4})|\bSEVERAL\b|\bRURAL\b|^NEAR ", "", n).strip()
    ks, far = names(n); o = list(ks); m = n
    for a, b in AB: m = re.sub(a, b.upper(), m)
    if m != n: o += names(m)[0]
    if MIL.search(n): o = [k for k in o if BASE.search(k)]          # "LARSON AFB" is not the village of Larson
    return [k for k in dict.fromkeys(o) if len(k) > 2], far
def dels(k): return {k} | {k[:i] + k[i + 1:] for i in range(len(k))} if len(k) >= 6 else {k}
def scan(a):
    lo, hi = a; W, D, DB = WK; out = []; fz = []
    for name, alt, la, ln, fc, co, cc, a1, a2, pop in sqlite3.connect("file:" + DB + "?mode=ro", uri=True).execute("select name,alternatenames,latitude,longitude,featureclass,featurecode,countrycode,admin1code,admin2code,population from allCountries where geonameid>=? and geonameid<?", (lo, hi)):
        if fc == "A" and co in ("ADM1", "ADM2", "PCLI", "PCLD"):
            for x in {key(name)} | ({key(x) for x in (alt or "").split(",") if len(x) < 40} if co[:3] == "ADM" else set()):
                x = re.sub(r"^(county|departement (de la|de l|du|des|de|d)|provincia di|province of|provincia de|departamento de|county of) ", "", x)
                if x in W: out.append((x, 9, cc))
            continue
        if not (fc == "P" and co != "PPLCH" or fc == "S" and co in OKS or fc == "L" and co in OKL or fc == "T" and co in OKT or fc == "H" and co in OKH): continue
        k = key(name); row = (cc, a1, a2, la, ln, fc, co, pop or 0)
        if k in W: out.append((k, 0) + row)
        s = set()
        for x in (alt or "").split(","):
            if 2 < len(x) < 40:
                x = key(x)
                if x != k and x in W and x not in s: s.add(x); out.append((x, 1) + row)
        if fc == "P" and len(k) >= 5:
            for d in dels(k):
                if d in D: fz += [(w, k) + row for w in D[d] if w != k]
    return out, fz
def inside(q, g, prov):
    cc, a1, a2 = q[:3]
    if cc == "IT" and prov: return ("IT", "") in g and a2 == prov
    return any((L.norm(c) == L.norm(cc)) and (not s or s == (a1 if cc == "US" else L.ADM.get(cc, {}).get(a1, ""))) for c, s in g)
def group(rows, us):
    """places within 25 km of each other are one; the share says how much of the weight the largest has"""
    o = []
    for q in sorted(rows, key=lambda q: -q[7]):
        w = (q[7] * 4.2e-4 * .25 + .15 if us else q[7] + 300) if q[5] == "P" else (.1 if us else 200)
        u = next((u for u in o if km(u[1], u[2], q[3], q[4]) < 25), None)
        if u: u[0] += w
        else: o.append([w, q[3], q[4]])
    z = sum(u[0] for u in o) or 1; return sorted(([u[0] / z] + u[1:] for u in o), reverse=True)
def gazetteer(ks, g, prov, state):
    us = any(c == "US" for c, s in g)
    for tier in (0, 1, 2):
        for k in ks:
            if k in LARGE: return None
            feat = bool(FEAT.search(k))
            if tier < 2: rows = [q[1:] for q in E.get(k, []) if q[0] == tier]
            elif len(k) < 6 or feat or not state: continue
            else: rows = list(F.get(k, []))
            rows = [q for q in rows if (q[5] == "P" or feat or tier == 0 and q[6] in ("MILB", "AIRB")) and inside(q, g, prov)]
            if not rows: continue
            if any(q[5] == "P" for q in rows) and not feat: rows = [q for q in rows if q[5] == "P" or q[6] in ("MILB", "AIRB")]
            o = group(rows, us); return (("the full GeoNames list", "another spelling or name", "one letter off")[tier], o[0][1:3]) if o[0][0] >= .9 else None
def one(ps, tol=25):
    """the middle one of the points, when nine in ten lie together"""
    if not ps: return None
    b = max(ps, key=lambda p: sum(km(*p, *q) < tol for q in ps)); return b if sum(km(*b, *q) < tol for q in ps) >= .9 * len(ps) else None
if __name__ == "__main__":
    A = sys.argv; L.load(A[3], A[4]); L.nuforc(A[2]); L.countries(A[5]); fix = json.load(open(A[6])); off = set(fix["off"]); un = {int(k): v for k, v in fix["unsure"].items()}; mv = {int(k): v for k, v in fix["moved"].items()}
    R = {}; 
    for f in sorted(glob.glob(A[1] + "/*.json.gz")):
        for o in json.load(gzip.open(f)).values(): R[o["properties"]["id"]] = o["properties"]
    S = {}; OWN = C.defaultdict(list); P = {}
    for i, r in R.items():
        j = L.IDX.get(L.ids(r.get("origin_record_id"))) if r["source_database"] == "UPDB" and r.get("upstream_source") == "NUFORC" else None
        S[i] = n, g = j if j and j[1] else L.split(r)
        la, lo = r.get("lat", r.get("location_latitude")), r.get("lng", r.get("location_longitude"))
        if i in off or i in un or i in mv or la is None or lo is None or r.get("location_geocode_src") or not n or not g: continue
        P[i] = (la, lo)
        for c, s in g: OWN[key(n), c, s].append((la, lo))
    nuke = lambda r: str(r.get("source_record_id")).startswith("NukeExplosions") or r.get("source_ref") == "Nuclear"
    T = [i for i, r in R.items() if not nuke(r) and (i in off or i in un or i not in mv and r.get("lat", r.get("location_latitude")) is None)]
    W = set(); [W.update(cand(S[i][0])[0]) for i in T if S[i][0]]; D = C.defaultdict(list)
    for w in W:
        if 6 <= len(w) <= 30: [D[d].append(w) for d in dels(w)]
    WK = (W, D, A[7]); E = C.defaultdict(list); F = C.defaultdict(set); AREA = set()
    with Pool(4) as p:
        for o, f in p.map(scan, [(i, i + 200000) for i in range(0, 9600000, 200000)], chunksize=1):
            [E[r[0]].append(r[1:]) if r[1] < 9 else AREA.add((r[0], r[2])) for r in o]; [F[r[0]].add(r[2:]) for r in f]
    AIR = C.defaultdict(list)
    for a in csv.DictReader(open(A[8])):
        for x in [a["name"]] + a["keywords"].split(","):
            k = key(x); b = BASE.sub(" ", k); b = re.sub(r"\s+", " ", b).strip(); q = (a["iso_country"], a["iso_region"][3:], float(a["latitude_deg"]), float(a["longitude_deg"]), bool(re.search(r"air force|naval|army|guard|air base|\braf\b|\bafb\b", key(a["name"] + " " + a["keywords"]))))
            if len(b) > 3 and a["type"] != "heliport": AIR[b].append(q)
    why = C.Counter(); got = {}; kind = {}; ex = C.defaultdict(list); left = C.Counter()
    def place(i):
        r = R[i]; n, g = S[i]; up = str(n).upper(); raw = str(r.get("location_raw_text") or "").upper()
        if r.get("upstream_source") == "SKINWALKER" and (not g or any(c == "US" and s in ("", "UT") for c, s in g)) and re.search(r"RANCH|HOMESTEAD|HOME STEAD|GATE|DOG.?RUN|TRAILER|BIGELOW|\bHS ?[123]\b|PASTURE|CORRAL|MESA|FIELD", raw): return "the ranch in Utah", RANCH
        if re.search(r"(BIGELOW|UTAH|SKINWALKER|SHERMAN|GORMAN) RANCH", raw) and (not g or any(c == "US" and s in ("", "UT") for c, s in g)): return "the ranch in Utah", RANCH
        if not n: return None
        ks, far = cand(n)
        if not ks or key(n) in LARGE or len(key(n)) < 4 or far > 50 or NOT.search(up): return None
        if any(k in L.M or (k, c) in AREA and not any(q[0] == 0 and q[6] == "P" and q[1] == c and q[8] >= 5000 for q in E.get(k, [])) for k in ks for c, s in g): return None     # VAR or DERBYSHIRE is a county, not a place
        k0 = key(n); tw = [int(x) for x in re.findall(r"\d+", str(r.get("possible_duplicates (UFOSINT ids)") or ""))]
        q = [P[t] for t in tw if t in P and key(S[t][0]) == k0]
        if q and max(km(*a, *b) for a in q for b in q) < 40 and (not g or L.fits(g, *q[0])): return "the same case in another catalogue", q[0]
        if i in un: return None                                       # several towns share the name: only a copy can settle it
        if not g: return None
        st = {x for x in g if x[1]}; us = any(c == "US" for c, s in g)
        gs = [g] + ([{("CA", "")}] if g == {("CN", "")} and r.get("upstream_source") in ("BLUEBOOK", "NICAP") or g == {("US", "CA")} else [])     # "CA" and "CN" are also written for Canada
        for g2 in gs:
            if g2 != g: st = set()
            if g2 == g and (st or not us):
                q = one([p for c, s in g2 for p in OWN.get((k0, c, s), [])])
                if q and L.fits(g2, *q): return "another report from the same place", q
            if MIL.search(up):
                b = re.sub(r"\s+", " ", BASE.sub(" ", key(up))).strip(); q = [x for x in AIR.get(b, []) if any(L.norm(c) == L.norm(x[0]) and (not s or x[1] == s or c != "US") for c, s in g2)]; q = [x for x in q if x[4]] or q
                if not re.search(r"ARPT|AIRPORT|AIRFIELD|AIRPARK", up): q = [x for x in q if x[4]]
                q = one([x[2:4] for x in q])
                if q: return "an air base or airport", q
            prov = (re.search(r"\(([A-Z]{2})\)$", raw) or [0, ""])[1]
            q = gazetteer(ks, g2, prov, bool(st) or bool(prov))
            if q and (g2 == g or q[0] == "the full GeoNames list"): return q
            if g2 == g and any(x in E or any(y for c, s in g2 for y in L.G.get((c, x), [])) for x in ks[:1]) and (q := [1 for c, s in g2 for x in ks if any(inside(y[1:], g2, prov) for y in E.get(x, []))]): return None   # the name is known here and only unclear
        return None
    for i in T:
        v = place(i); was = "uncertain" if i in un else "off" if i in off else "no position"
        if v: got[i] = [round(v[1][0], 3), round(v[1][1], 3)]; kind[i] = v[0]; why[was, v[0]] += 1; ex[v[0]].append((S[i][0], sorted(S[i][1])[:1], got[i]))
        else: why[was, "left"] += 1; left["no town named" if not S[i][0] else "town named, not found or unclear"] += was != "uncertain"
    for k, v in sorted(why.items()): print("%7d %s, %s" % (v, *k))
    print(len(got), dict(left))
    for i, v in got.items(): fix["moved"][str(i)] = v; fix["unsure"].pop(str(i), None)
    fix["off"] = sorted(off - set(got)); fix["about"] = fix["about"].split(" Then uap-src/second.py")[0] + " Then uap-src/second.py placed %d more from other catalogues, the full GeoNames list and OurAirports." % len(got)
    json.dump(fix, open(A[6], "w"), separators=(",", ":"))
    loc = json.load(open(HERE + "data/located.json"))                 # what rates.py reads
    for i, v in got.items(): loc["at"][str(i)] = v; loc["unsure"].pop(str(i), None)
    loc["off"] = fix["off"]; json.dump(loc, open(HERE + "data/located.json", "w"), separators=(",", ":"))
    c = json.load(open(HERE + "data/places.json")); ring = sum(len(v) > 0 for v in fix["unsure"].values())
    c.update(drawn=c["drawn"] + len(got) - (c["ring"] - ring), ring=ring, nolikely=len(fix["unsure"]) - ring, off=len(fix["off"]), second=len(got), why=C.Counter(kind.values()), unnamed=left["no town named"], unclear=left["town named, not found or unclear"]); json.dump(c, open(HERE + "data/places.json", "w"))
