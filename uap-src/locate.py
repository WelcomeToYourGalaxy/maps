# -*- coding: utf-8 -*-
"""Works out where each UFOSINT report happened. Replaces towns.py.
UFOSINT's positions come from matching a bare place name, or from UFOCAT's own coordinates, and both contain mistakes: Apex, North Carolina lies in the
middle of Greenland because its latitude and longitude are swapped, and "Colorado" lies in a Brazilian town of that name.
For each report this finds the town it names, in this order:
 1. NUFORC reports are joined by number to NUFORC's own index, which gives the state and country UFOSINT lost.
 2. Other reports that name no state are compared with every report of the same day from a town of the same name whose state is known.
 3. What remains is weighed by how many NUFORC reports and people each town of that name has. A town with 90 per cent or more is taken.
    Below that the report is marked as uncertain and keeps the candidates with their shares, which rates.py uses.
Coordinates that disagree with the town or the state are mended when swapping them or changing a sign puts them right, and otherwise replaced by the town.
Nothing that names only a country or state is given a position.
Writes data/located.json (4 MB, read by rates.py and not kept in git), data/places.json with the counts, and, for the culprits-tiles-more repo, ufosint/corrections.json.
Run: python3 locate.py <ufosint/pieces> <nuforc-results.json> <cities500.json> <zips.json> <countries-10m.geojson> <release> <corrections.json>
 cities500.json  GeoNames places of 500 people or more with their other names, from the Python package geonamescache
 zips.json       [name, state, country, lat, lng], from the npm package zipcodes"""
import bisect, collections as C, glob, gzip, json, math, os, re, sys
import numpy as np
from scipy.spatial import cKDTree
from shapely.geometry import shape, Point
from shapely.strtree import STRtree
import pycountry
from regions import region, key, M, SEA
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; SURE = .9; RATE = 4.2e-4      # NUFORC reports for each American
km = lambda a, b, c, d: 111.2 * math.hypot(a - c, ((b - d + 180) % 360 - 180) * math.cos(math.radians((a + c) / 2)))
ADM = {"CA": {"01": "AB", "02": "BC", "03": "MB", "04": "NB", "05": "NL", "07": "NS", "08": "ON", "09": "PE", "10": "QC", "11": "SK", "12": "YT", "13": "NT", "14": "NU"}, "AU": {"01": "ACT", "02": "NSW", "03": "NT", "04": "QLD", "05": "SA", "06": "TAS", "07": "VIC", "08": "WA"}}
G = C.defaultdict(list); ALT = C.defaultdict(list); near = C.defaultdict(list)          # (country, name) -> [state, lat, lng, people]
def load(cities, zips):
    for q in json.load(open(cities)).values():
        c, la, lo, p = q["countrycode"], q["latitude"], q["longitude"], q["population"]; s = q["admin1code"] if c == "US" else ADM.get(c, {}).get(q["admin1code"], ""); k = key(q["name"])
        G[c, k].append([s, la, lo, p]); near[c, s].append((la, lo))
        for a in q["alternatenames"]:
            a = key(a) if a.isascii() or len(a) < 40 else ""
            if len(a) > 3 and a != k: ALT[c, a].append([s, la, lo, p])
    for n, s, c, la, lo in json.load(open(zips)):
        if la and lo:
            c = "US" if c == "US" else "CA"; la, lo = float(la), float(lo); near[c, s].append((la, lo)); g = G[c, key(n)]
            if not any(t[0] == s and km(t[1], t[2], la, lo) < (60 if t[3] > 50000 else 30) for t in g): g.append([s, la, lo, 300])
    for m in (G, ALT):                                         # two entries of one name within 30 km are one place
        for k, v in m.items():
            v.sort(key=lambda t: -t[3]); o = []
            for t in v:
                if not any(t[0] == u[0] and km(t[1], t[2], u[1], u[2]) < 30 for u in o): o.append(t)
            m[k] = o
TREE = {}
def by_state(c, s, la, lo):
    """km from the nearest known town of that state"""
    if (c, s) not in TREE: TREE[c, s] = cKDTree(np.array(near[c, s])) if near.get((c, s)) else None
    if TREE[c, s] is None: return 0
    d, i = TREE[c, s].query((la, lo), k=min(8, len(near[c, s]))); return min(km(la, lo, *near[c, s][j]) for j in np.atleast_1d(i))
# ---- the words of a place
DIR = r"(?:N|S|E|W|NE|NW|SE|SW|NORTH|SOUTH|EAST|WEST|NORTHEAST|NORTHWEST|SOUTHEAST|SOUTHWEST|[NS][NS][EW]|[EW][NS][EW])"
TAIL = re.compile(r"[\s,]+(?:" + DIR + r"\s?\d*\.?\d*\s?(?:MI|M|NM|KM|K|MILES)?|AREA|AFB|AFS|AB|NAS|RAF|TWP|TOWNSHIP|VILLAGE|SUBURB|SUBURBS|AIRPORT|APT|DOWNTOWN|CITY LIMITS|REGION|OUTSKIRTS|RURAL|[A-Z]{2})$")
def names(s):
    """the town names to try, best first, and how far from the town the report says it was (km)"""
    s = str(s or "")
    if re.search("[─-╿]", s):                                  # "BEL├ëM" is "Belém" read in the wrong alphabet
        try: s = s.encode("cp437").decode("utf8")
        except UnicodeError: pass
    s = re.sub(r"\s+", " ", re.sub(r"\([^)]*$", " ", s.upper().replace("_X000D_", ""))).strip(" .,;"); far = 0
    if not s or re.search(r"UNDISCLOSED|UNKNOWN|UNSPECIFIED|MISSING|LOCATION|LOCALITY| TO/FROM | GOING \[TO\] |\bBETWEEN\b|\bCOUNTY\b|\bCO$|VARIOUS|IN FLIGHT|\bOCEAN\b|^(" + DIR + r"|CENTRAL|COAST|EASTERN PART)$", s): return [], 0
    m = re.match(r"^(?:ABOUT |APPROX\.? )?(\d+\.?\d*)\s?(MILES|MILE|MI|KM|M|NM)\b\.?\s*(?:" + DIR + r"\b)?\s*(?:/|OF|FROM)?\s*(.+)$", s)
    if m: far = float(m[1]) * (1 if m[2] == "KM" else 1.6); s = m[3]
    s = re.sub(r"^(?:NEAR|JUST|OUTSIDE|OFF|OVER|ABOVE|" + DIR + r"(?= OF | / |/))\s*(?:OF|/)?\s*", "", s); m = re.search(DIR + r"\s?(\d+\.?\d*)\s?(MI|M|NM|KM)?$", s)
    if m and m[1]: far = max(far, float(m[1]) * (1 if m[2] == "KM" else 1.6))
    o = []
    for p in [s] + s.split("=") + s.split("/") + s.split(",")[:1] + s.split(";")[:1] + s.split(" IN ")[1:] + s.split(" NEAR ")[1:]:
        for _ in range(3):
            p = p.strip(" .,;?"); o.append(key(p)); o += [key("SAN " + p[2:]), key("SANTA " + p[2:]), key("SANTO " + p[2:])] if re.match(r"S\.(?![A-Z]\.)", p) else []; q = TAIL.sub("", p); p2 = q if q != p else p
            if p2 == p: break
            p = p2
    return [k for k in dict.fromkeys(o) if len(k) > 2], far
def split(r):
    """a record -> (place words, [(country, state)])"""
    s, raw, city, st, c2 = r["source_database"], str(r.get("location_raw_text") or "").replace("_x000D_", "").strip(), r.get("location_city"), r.get("location_state"), r.get("location_country") or r.get("location_country_iso2")
    p = [x.strip() for x in raw.split(",") if x.strip()]
    if s == "UPDB":
        if not p: return "", set()
        g = region(p[-1], "UPDB") if re.fullmatch("[A-Z]{2}", p[-1]) else region(p[-1]); n = p[:-1] if g else p; c = next(iter(g), ("", ""))[0]
        # NUFORC writes "TORONTO (CANADA)", and a state can stand before the country code
        if len(n) > 1: h = {x for x in region(n[-1]) if x[0] == c and x[1]}; g, n = (h, n[:-1]) if h else (g, n)
        if g and st: h = {x for x in region(st) if x[0] == c and x[1]}; g = h or g
        return ", ".join(n[:1]), g
    if s == "UFOCAT": return city or raw, region(st, "UFOCAT") or ({(c2, "")} if not st and c2 and len(c2) == 2 else set())
    if s == "Capella":
        if re.search(r"\(([A-Z]{2})\)$", raw) and c2 in ("Italy", "IT"): return re.sub(r"\s*\([A-Z]{2}\)$", "", raw), {("IT", "")}
        g = region(st) | set(); c = region(c2) if c2 else set()
        if c: g = {x for x in g if x[0] in {y[0] for y in c}} or c
        return (city or (p[0] if len(p) > 1 else "")), g
    if len(p) == 2 and not region(p[1], s) and region(p[0]) and not any(x[1] for x in region(p[0])): p = p[::-1]    # "FRANCE, Wissembourg"
    n = p; g = set()                                           # UFO-search: "TOWN, STATE" or "Town, Province, CAN"
    while len(n) > 1:
        h = region(n[-1], "UFO-search")
        if not h: break
        g = ({x for x in h if x[0] in {y[0] for y in g}} or g) if g else h; n = n[:-1]
        if any(x[1] for x in g): break
    if len(n) == 1 and len(p) == 1:
        h = region(n[0])
        if h: return "", h
        if " " in raw and not g:                              # "LONDON UK"
            w = raw.rsplit(" ", 1); h = region(w[1], "UFO-search")
            if h and len(w[1]) > 1: return w[0], h
    return n[0] if n else "", g
IDX = {}; SAME = C.defaultdict(set); SEEN = C.defaultdict(C.Counter)                    # NUFORC by number; (day, name) -> states; name -> reports in each state
def ids(s): return re.sub(r"^S0*", "", str(s or ""))
def nuforc(path):
    for x in json.load(open(path)):
        c = {y for y in region(x["country"]) if not y[1]} or ({("GB", "")} if key(x["country"] or "") == "united kingdom" else set()); st = {y for y in region(x["state"]) if y[1] and y[0] in {z[0] for z in c}}; g = st or c
        n = re.sub(r"\(.*?\)", " ", x["city"] or ""); IDX[x["id"]] = (n, g)
        k = names(n)[0][:1]
        if st and k:
            SEEN[k[0]][next(iter(st))] += 1; m = re.match(r"(\d\d)/(\d\d)/(\d{4})", x["occurredAt"] or "")
            if m: SAME[m[3] + "-" + m[1] + "-" + m[2], k[0]].add((next(iter(st)), "n" + x["id"]))
def find(n, g, day="", me="", strong=40):
    """the towns a name can mean, [[share, lat, lng, state]], most likely first"""
    ks, far = names(n)
    for src in (G, ALT):
        for k in ks:
            t = []
            for c, s in sorted(g):
                for q in src.get((c, k), []):
                    if s and q[0] != s: continue
                    t.append([c, q])
            if t:
                top = {}; w = []
                for c, q in t:                                 # in the US the reports NUFORC has from each state's town say more than its population
                    f = top.get((c, q[0])) is None; top[c, q[0]] = 1; v = q[3] * RATE * .25 + .05 + (SEEN[k][c, q[0]] if f and c in ("US", "CA") else 0) if c in ("US", "CA") else q[3] + 200
                    if day: v *= 1 + strong * any(a == (c, q[0]) and i != me for a, i in SAME.get((day, k), ()))
                    w.append(v)
                z = sum(w); return sorted(([v / z, q[1], q[2], c, q[0]] for v, (c, q) in zip(w, t)), reverse=True)[:6], far
    return [], far
# ---- countries
def countries(path):
    global geo, tree, ISO
    fs = json.load(open(path))["features"]; geo = [shape(f["geometry"]).buffer(0) for f in fs]; tree = STRtree(geo)
    def a2(f):
        k = pycountry.countries.get(numeric=f["id"]) if f.get("id") else None
        return k.alpha_2 if k else {"Kosovo": "XK", "N. Cyprus": "CY", "Somaliland": "SO"}.get(f["properties"]["name"], "")
    ISO = [a2(f) for f in fs]
PART = {"PR": "US", "VI": "US", "GU": "US", "AS": "US", "MP": "US", "IM": "GB", "JE": "GB", "GG": "GB", "GI": "GB", "FK": "GB", "GL": "DK", "FO": "DK", "RE": "FR", "GP": "FR", "MQ": "FR", "NC": "FR", "PF": "FR", "GF": "FR", "HK": "CN", "MO": "CN", "AX": "FI", "TW": "CN", "ME": "RS", "XK": "RS"}
norm = lambda c: PART.get(c, c); memo = {}
def dist(c, la, lo):
    """degrees from that country, up to 2"""
    k = (round(la, 2), round(lo, 2))
    if k not in memo: p = Point(k[1], k[0]); d = {}; [d.__setitem__(ISO[i], min(d.get(ISO[i], 9), geo[i].distance(p))) for i in tree.query(p.buffer(2))]; memo[k] = d
    d = memo[k]; return d.get(c, min([v for x, v in d.items() if norm(x) == norm(c)], default=9) if c not in ("GL", "TW") else 9)
def fits(g, la, lo):
    """whether a point agrees with any of the stated regions"""
    return any(by_state(c, s, la, lo) < 70 if s and near.get((c, s)) else dist(c, la, lo) < (1.2 if s else .6) for c, s in g)
if __name__ == "__main__":
    A = sys.argv; load(A[3], A[4]); nuforc(A[2]); countries(A[5])
    R = [o["properties"] for f in sorted(glob.glob(A[1] + "/*.json.gz")) for o in json.load(gzip.open(f)).values()]; print(len(R), "records")
    W = {}; EVERY = C.defaultdict(list)
    for (c, k), v in G.items(): EVERY[k] += [(q[1], q[2]) for q in v]
    for r in R:
        j = IDX.get(ids(r.get("origin_record_id"))) if r["source_database"] == "UPDB" and r.get("upstream_source") == "NUFORC" else None
        W[r["id"]] = j if j and j[1] else split(r)
        n, g = W[r["id"]]; d = str(r.get("date_event") or "")[:10]
        if not j and len(g) == 1 and len(d) == 10 and next(iter(g))[1]:
            for k in names(n)[0]: SAME[d, k].add((next(iter(g)), r["id"]))
    O = {"at": {}, "off": [], "unsure": {}, "area": []}; why = C.Counter(); by = C.Counter()
    for r in R:
        i, src = r["id"], r["source_database"]; n, g = W[i]; d = str(r.get("date_event") or "")[:10]; la, lo = r.get("lat", r.get("location_latitude")), r.get("lng", r.get("location_longitude"))
        has = la is not None and lo is not None; own = has and not r.get("location_geocode_src"); w = ""
        if str(r.get("source_record_id")).startswith("NukeExplosions") or r.get("source_ref") == "Nuclear": why["nuclear test, not a sighting"] += 1; O["off"].append(i); continue
        t, far = find(n, g, d if len(d) == 10 else "", i, 200 if r.get("upstream_source") in ("BLUEBOOK", "NICAP", "UFODNA") else 40) if g and n else ([], 0)
        if src == "UPDB" and has and g and not t and n:        # "KUNMING, CH": the code is wrong when the town exists only where UFOSINT put it
            k = names(n)[0][:1]
            if k and not fits(g, la, lo) and any(km(la, lo, q[1], q[2]) < 30 for c in {x for x in ISO if dist(x, la, lo) < .5} for q in G.get((c, k[0]), [])): why["kept: country code wrong"] += 1; continue
        sure = bool(t) and t[0][0] >= SURE
        if own:
            tol = 80 + far
            turn = [(lo, la), (la, -lo), (-la, lo), (-la, -lo), (-lo, la), (lo, -la), (-lo, -la)]; turn = [q for q in turn if abs(q[0]) <= 90]
            if t:
                if min(km(la, lo, q[1], q[2]) for q in t) <= tol: why["kept: agrees with the town"] += 1; continue
                q = next((q for q in turn if any(km(*q, u[1], u[2]) <= tol for u in t)), None)
                if q: O["at"][i] = q; why["mended: latitude and longitude swapped or a sign lost"] += 1; continue
                if fits(g, la, lo) and not sure: why["kept: inside the region"] += 1; continue
                if sure and fits(g, la, lo):               # a neighbourhood or a second name can be meant, so the region's own point is overruled only when it shares a latitude or longitude with the town, or the state has one such town
                    u = t[0]; plain = re.fullmatch(r"[A-Z .'-]+", n.upper().strip()) and not re.search(r"TWP|TOWNSHIP", n.upper()) and (u[3], names(n)[0][0]) in G
                    if not (plain and (abs(la - u[1]) < .25 or abs(lo - u[2]) < .25 or u[4] and u[0] > .98)): why["kept: inside the region"] += 1; continue
                if sure: O["at"][i] = t[0][1:3]; why["moved to the town it names"] += 1; continue
                O["off"].append(i); why["off: contradicts its own region"] += 1; continue
            flat = all(abs(v * 2 - round(v * 2)) < .001 for v in (la, lo)); alone = bool(n) and key(n) in M or bool(re.match(r"(CENTRAL|NORTHERN|SOUTHERN|EASTERN|WESTERN) ", n or "")) and key(n.split(" ", 1)[1]) in M
            if g and (alone or not n and flat): O["off"].append(i); why["off: the middle of a country or state, no town named"] += 1; continue
            if not g and n:                                    # HAMPTON LAKES at 74.71 N, 39.89 W is Hampton Lakes, New Jersey, turned round
                ks = [k for k in names(n)[0] if k in EVERY]; u = [q for k in ks for q in EVERY[k]]
                if u and min(km(la, lo, *q) for q in u) > 80:
                    q = next((q for q in turn if any(km(*q, *v) < 40 for v in u)), None)
                    if q: O["at"][i] = q; why["mended: latitude and longitude swapped or a sign lost"] += 1; continue
            if not g and dist("GL", la, lo) < .1 and by_state("GL", "", la, lo) > 200 and min(by_state("US", st, -lo, -la) for st in {x for c, x in near if c == "US"}) < 40: O["at"][i] = (-lo, -la); why["mended: latitude and longitude swapped or a sign lost"] += 1; continue
            if not g or fits(g, la, lo): why["kept: inside the region" if g else "kept: no region stated"] += 1; (O["area"].append(i) if g and not n else None); continue
            q = next((q for q in turn if fits(g, *q)), None)
            if q and min(dist(c, *q) if not s else by_state(c, s, *q) / 111 for c, s in g) < .6: O["at"][i] = q; why["mended: latitude and longitude swapped or a sign lost"] += 1; continue
            O["off"].append(i); why["off: contradicts its own region"] += 1; continue
        if t and far > 50: t = []; n = ""
        if sure and t:
            if has and km(la, lo, t[0][1], t[0][2]) < 15: why["kept: agrees with the town"] += 1; continue
            O["at"][i] = t[0][1:3]; why["moved to the town it names" if has else "placed for the first time"] += 1; by["%s %s" % (src, r.get("upstream_source"))] += 1; continue
        if t:
            O["unsure"][i] = [[round(q[0], 3), round(q[1], 3), round(q[2], 3)] for q in t]; why["uncertain: several towns of that name" + ("" if t[0][0] >= .5 else ", none likely")] += 1; continue
        if has:
            if n and (not g or fits(g, la, lo)): why["kept: inside the region" if g else "kept: no region stated"] += 1; continue
            O["off"].append(i); why["off: names only a country or state" if not n else "off: contradicts its own region"] += 1; continue
        why["no position: " + ("no town named" if not n else "town not found")] += 1
    for k, v in why.most_common(): print("%8d %s" % (v, k))
    O["at"] = {k: [round(v[0], 3), round(v[1], 3)] for k, v in O["at"].items()}
    json.dump(O, open(A[8] if len(A) > 8 else HERE + "data/located.json", "w"), separators=(",", ":"))
    f = {"release": A[6], "about": "Made by uap-src/locate.py in the maps repo, which explains each step. moved: id to latitude and longitude, for reports whose position contradicted their own text and for reports that had none. unsure: several towns share the name; id to the likeliest one, or to nothing when none has half the weight. off: not drawn, because the position contradicts the text and no better one was found, or only a country is named, or the record is a nuclear test. The records in ufosint/pieces are as UFOSINT published them.",
         "moved": O["at"], "unsure": {k: v[0][1:] if v[0][0] >= .5 else [] for k, v in O["unsure"].items()}, "off": sorted(O["off"])}
    out = set(O["off"]); good = lambda p: p and p[0] is not None and p[1] is not None and abs(p[0]) <= 90 and abs(p[1]) <= 180
    drawn = sum(bool(good(f["unsure"].get(r["id"]) if r["id"] in O["unsure"] else O["at"].get(r["id"]) or (r.get("lat", r.get("location_latitude")), r.get("lng", r.get("location_longitude"))))) for r in R if r["id"] not in out)
    amb = sum(len(v) > 0 for v in f["unsure"].values())
    json.dump({"drawn": drawn, "first": why["placed for the first time"], "moved": why["moved to the town it names"], "turned": sum(v for k, v in why.items() if k.startswith("mended")), "ring": amb, "nolikely": len(f["unsure"]) - amb, "off": len(O["off"]), "nuclear": why["nuclear test, not a sighting"], "nuforc": sum(r["source_database"] == "UPDB" and r.get("upstream_source") == "NUFORC" and ids(r.get("origin_record_id")) in IDX for r in R)}, open(HERE + "data/places.json", "w"))
    json.dump(f, open(A[7], "w"), separators=(",", ":")); print({k: len(v) for k, v in O.items()}, os.path.getsize(A[7]))
