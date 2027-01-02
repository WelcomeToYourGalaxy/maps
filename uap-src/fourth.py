# -*- coding: utf-8 -*-
"""Run after third.py. Places reports whose place words the earlier rounds could not read.
 1 SITES: bases, islands and ranches that turn up again and again and can mean only one place. Positions are from GeoNames, and the program stops if the two differ by more than 15 km
 2 Two towns in one field ("SUECA Y SOLLANA"), placed at the first when all the parts are known and lie within 30 km of each other
 3 Italian and Iberian short forms ("PIEVE S. STEFANO") and a hamlet named with its town ("PILZONE D'ISEO"). Most Italian records give the province, and the town must lie in it
 4 Letters lost in copying ("DONAUW1RTH", "GOI├üS")
 5 One letter wrong in the name of a town of 15,000 people or more, outside the US, when no other town there fits and no smaller place has the name as written
Launch lists and nuclear tests that some catalogues hold are not sightings and stay off the map.
Run: python3 fourth.py <the eight arguments of second.py> <ufo_data/bin folder> [dry]"""
import collections as C, glob, gzip, json, random, re, sqlite3, sys
import locate as L, third as T3
from locate import km, HERE
from regions import key, region
# name pattern, GeoNames name, country, rough position, countries the record may give ("" is none)
SITES = [(r"GOOSE (BAY|AFB).*|GOOSE BAY AFB.*", "Canadian Forces Base Goose Bay", "CA", 53.3, -60.4, "CA US CN -"), (r"IWO JIMA( ISLAND)?", "Iwo Jima", "JP", 24.78, 141.32, "JP AS US -"), (r"NOUASSEUR.*", "Nouaseur", "MA", 33.37, -7.58, "MA AF -"),
 (r"ANDERS[EO]N AFB.*", "USAF Andersen Air Force Base", "GU", 13.58, 144.93, "GU US AS -"), (r"MISAWA( AFB| AB)?", "Misawa", "JP", 40.68, 141.37, "JP AS -"), (r"ASHIYA( AFB| AB)", "Ashiya", "JP", 33.89, 130.66, "JP AS -"), (r"CHITOSE( AFB| AB)?", "Chitose", "JP", 42.82, 141.65, "JP AS -"),
 (r"PEPPERRELL( AFB)?", "St. John's", "CA", 47.58, -52.69, "CA CN US -"), (r"KIMPO( AFB| AB| AIRPORT)?", "Gimpo International Airport", "KR", 37.56, 126.80, "KR KP AS -"), (r"OSAN( AFB| AB)", "Songtan", "KR", 37.09, 127.03, "KR KP AS -"),
 (r"WHEELUS( AFB| AB)?", "Mitiga", "LY", 32.89, 13.28, "LY AF -"), (r"CLARK( AFB| AB)", "Clark Air Base", "PH", 15.18, 120.56, "PH AS -"), (r"HICKAM( AFB| FIELD)?", "Hickam Air Force Base", "US", 21.33, -157.95, "US -"), (r"BITBURG( AFB| AB)?", "Bitburg", "DE", 49.97, 6.53, "DE -"),
 (r"(EDWARDS|MUROC)( AFB| AAF| DRY LAKE)", "Edwards Air Force Base", "US", 34.9, -117.9, "US -"), (r"HOLLOMAN( AFB)?", "Holloman Air Force Base", "US", 32.85, -106.1, "US -"), (r"LORING AFB", "Loring AFB", "US", 46.95, -67.89, "US -"), (r"WRIGHT-PATTERSON AFB.*", "Wright-Patterson Air Force Base", "US", 39.82, -84.05, "US -"),
 (r"HARMON (FIELD|AFB)", "Stephenville", "CA", 48.55, -58.57, "CA -"), (r"(GROOM LAKE|AREA 51)", "Groom Lake", "US", 37.28, -115.8, "US -"), (r"PAPOOSE (DRY )?LAKE", "Papoose Lake", "US", 37.1, -115.83, "US -"), (r"(THE )?PENTAGON", "Pentagon", "US", 38.87, -77.06, "US -"), (r"(THE )?WHITE HOUSE", "White House", "US", 38.9, -77.04, "US -"),
 (r"JOHNSTON (ISLAND|ATOLL|IS\.?)", "Johnston Island", "UM", 16.73, -169.53, "UM US -"), (r"WAKE( ISLAND| IS\.?)", "Wake Island", "UM", 19.28, 166.64, "UM US -"), (r"MIDWAY (ISLAND|ATOLL|IS\.?)", "Midway Islands", "UM", 28.2, -177.37, "UM US -"), (r"SIMIUTAK", "Simiutaq", "GL", 60.69, -46.59, "GL DK -"),
 (r"(29|TWENTY-NINE) PALMS", "Twentynine Palms", "US", 34.14, -116.05, "US -"), (r"INDIAN (PT|POINT) NUCLEAR.*", "Buchanan", "US", 41.26, -73.94, "US"), (r"OAK RIDGE( NUC\. FAC)?", "Oak Ridge", "US", 36.01, -84.27, "US"), (r"HANFORD (AEC PLANT|NUC\. FAC)", "Hanford Site", "US", 46.55, -119.49, "US"), (r"NORTH ISLAND NAS", "Naval Air Station North Island", "US", 32.7, -117.21, "US"),
 (r"SOO LOCKS", "Sault Ste. Marie", "US", 46.5, -84.35, "US"), (r"CHINA LAKE", "China Lake", "US", 35.65, -117.66, "US"), (r"FARM CREEK", "Randlett", "US", 40.2585, -109.8886, "US"), (r"BOTTLE HOLLOW", "Bottle Hollow Reservoir", "US", 40.29, -109.87, "US"), (r"COVA DA IRIA.*", "Cova da Iria", "PT", 39.63, -8.67, "PT -"), (r"GARABANDAL", "Hosteria Garabandal", "ES", 43.2, -4.42, "ES -"),
 (r"(SCOPWICK )?RAF DIGBY", "Digby", "GB", 53.08, -0.43, "GB -"), (r"RAF LOSSIMOUTH", "Lossiemouth", "GB", 57.72, -3.29, "GB -"), (r"FIDDLERS FERRY", "Widnes", "GB", 53.36, -2.73, "GB"), (r"RAAF AMBERLEY", "Amberley", "AU", -27.63, 152.71, "AU -"), (r"WESTALL( SCHOOL)?", "Clayton South", "AU", -37.94, 145.13, "AU"), (r"(MOUNT|MT) DIABLO", "Mount Diablo", "US", 37.88, -121.91, "US"),
 (r"TUSCON", "Tucson", "US", 32.22, -110.93, "US -"), (r"KANSAS CITY MISSOURI", "Kansas City", "US", 39.1, -94.58, "US"), (r"(W\.?|WEST) SACRAMENTO", "West Sacramento", "US", 38.58, -121.53, "US"), (r"100 MILE HOUSE", "100 Mile House", "CA", 51.64, -121.3, "CA -"), (r"(NEW YORK CITY|NYC)", "New York City", "US", 40.71, -74.01, "US -"), (r"ADELAIDE[., ]+SOUTH AUSTRALIA", "Adelaide", "AU", -34.93, 138.6, "AU"),
 (r"CANNETO DI CARONIA", "Canneto", "IT", 38.02, 14.47, "IT"), (r"MAZARA", "Mazara del Vallo", "IT", 37.65, 12.59, "IT"), (r"BARCELLONA P\.?\s?G\.?", "Barcellona Pozzo di Gotto", "IT", 38.15, 15.21, "IT"), (r"S\.\s?M\.\s?CAPUA VETERE", "Santa Maria Capua Vetere", "IT", 41.08, 14.25, "IT"), (r"REGGIO CALABRO", "Reggio di Calabria", "IT", 38.11, 15.65, "IT"),
 (r"PUERTO (DE )?VALLARTO", "Puerto Vallarta", "MX", 20.62, -105.23, "MX"), (r"SAO PAULO|S1O PAULO", "São Paulo", "BR", -23.55, -46.64, "BR"), (r"JERSEY( ISLAND|, CHANNEL ISLANDS)?", "Jersey", "JE", 49.22, -2.13, "GB JE"), (r"GUERNSEY( ISLAND|, CHANNEL ISLANDS)?", "Guernsey", "GG", 49.46, -2.58, "GB GG -"), (r"MALTA", "Malta", "MT", 35.92, 14.43, "MT -"), (r"BERMUDA( ISLANDS?)?", "Bermuda", "BM", 32.3, -64.78, "BM GB -")]
AREA = re.compile(r"\b(PROVINC\w*|REGION\w*|MARE|MAR|GOLFO|STRETTO|COSTA|COAST|CANALE|SEA|OCEAN|OCN|DESERT|COUNTY|STATE|COMTE|DEPARTEMENT|LICENSE|LAND|VALLE\w*|VALLEY|PARTE?|ESTADO|RIVER|RIO|BETWEEN|ENTRE|TRA|FRA|FROM|TO|FLIGHT|VOLO|ROTTA|CMS|PSEUDONYM|SIERRA|AUTOSTRADA|AUTOPISTA|HIGHWAY|INTERSTATE|GOLF|ALPI|ALPS|LAGO|LAKE|ISOLE|COSTAS|NORTHERN|SOUTHERN|WESTERN|EASTERN|CENTRAL)\b|\d{2}")
FILL = re.compile(r"^(?:(?:TARDA|ORA|SERA|MATTINA|NOTTE|CIELO|ZONA|PRESSI|VICINO|NEAR|CERCA|DI|DE|CIEL|CIELI|PERIFERIA|IMBRUNIRE|TRAMONTO|ALBA)\s+)+(?=\w{4})")
def words(n):
    n = str(n)
    if re.search("[─-╿]", n):
        try: n = n.encode("cp437").decode("utf8")
        except UnicodeError: pass
    return re.sub(r"\s+", " ", n.upper().replace("_X000D_", "")).strip(" .,;")
def sure(s, g):
    """the one town these words mean in these countries, or None"""
    if len(key(s)) < 3: return None
    c, far = L.find(s, g)
    return (c[0][1], c[0][2]) if c and c[0][0] >= L.SURE and not far else None
def saints(s, g):
    if not re.search(r"\bS\.\s?(?=\w{3})", s): return []
    return [re.sub(r"\bS\.\s?(?=\w{3})", w, s) for w in (("SAN ", "SANTA ", "SANTO ", "SANT'") if {"IT", "ES"} & {c for c, _ in g} else ("SAO ", "SANTA ", "SANTO "))]
REAL = {"badbury", "babington", "bledbury", "malavali", "bamrauli", "la creu", "wirtenberg", "newbarn", "sanford", "raleigh", "stomberg"}        # read by eye: as likely another place as a slip
BIG = C.defaultdict(list); ONE = {}
def near1(a, b):
    """one letter changed, missing or extra, or two swapped"""
    if abs(len(a) - len(b)) > 1 or a == b: return False
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    return a[i + 1:] == b[i + 1:] or a[i:] == b[i + 1:] or a[i + 1:] == b[i:] or a[i:i + 2] == b[i:i + 2][::-1] and a[i + 2:] == b[i + 2:]
ITP = C.defaultdict(dict); NEAR = C.defaultdict(list); WANT = set()
def italy(s, prov):
    """the town of that province which the words name, the last one if there are several close together"""
    if re.search(r"\b(PROV\w*|LINEA|TRA|GOLFO|CANALE|STRETTO|ROTTA|MARE|ZONE|PAESI|VOLO|CMS)\b", s): return None
    w = key(re.sub(r"\bS\.\s?(?=\w{3})", "S ", s)).split(); q = []; i = 0; P = ITP[prov]
    while i < len(w):
        for j in range(len(w), i, -1):
            x = w[i:j]; t = [" ".join(x)] + ([" ".join(y if u == "s" else u for u in x) for y in ("san", "santa", "santo", "sant")] if "s" in x else [])
            h = next((P[k] for k in t if k in P and (len(x) == len(w) or "s" not in x and len(x) > 1 or len(k) > 3 and P[k][2] >= 3000)), None)
            if h: q.append(h); i = j; break
        else: i += 1
    return q[-1][:2] if q and all(km(*q[-1][:2], *x[:2]) < 25 for x in q) else None
def place(n, g, prov=""):
    s = words(n); cs = {c for c, _ in g}
    for p, _, _, la, lo, ok in SITES:
        if re.fullmatch(p, s) and not re.search(r"\d\s?(M|MI|KM|NM)\b", s) and (cs & set(ok.split()) or not cs and "-" in ok.split()): return (la, lo), "a known site"
    if prov:
        for t in saints(s, g) if not re.match(r"[. ]*S\.", s) else []:
            if (p := sure(t, g)): return p, "a short form written out"
        return italy(s, prov), "an Italian town in the province given"
    if not g or AREA.search(s): return None, ""
    for t in saints(s, g):
        if (p := sure(t, g)): return p, "a short form written out"
    t = FILL.sub("", s)
    if t != s and (p := sure(t, g)): return p, "the words before the town left out"
    if not cs & {"US", "CA"} and re.search(r"[A-Z]1|1[A-Z]", s) and len(s) > 5:
        r = re.compile("^" + key(s).replace("1", "[a-z]{0,2}") + "$"); q = [v[0] for (c, k), v in L.G.items() if c in cs and r.match(k)]
        if len(q) == 1 and s not in ("CURA1AO", "QUER1TARO"): return tuple(q[0][1:3]), "a letter lost in copying"
    u = [x.strip(" .,;") for x in re.split(r"\s*[;/=,]\s*|\s+-\s+|-| Y | ET | AND | & | E (?=\w{4})", s)]; u = [x for x in u if x]
    if len(u) > 1 and all(len(x) > 3 for x in u):
        q = [next((p for y in [x] + saints(x, g) if (p := sure(y, g))), None) for x in u]
        if all(q) and all(km(*q[0], *x) < 30 for x in q): return q[0], "all the towns named lie together"
    if not cs & {"US", "CA", "AU"}:
        m = re.match(r"^(.{4,}?) (?:DI |D')(.{4,})$" if cs == {"IT"} else r"^(CIUDAD|CIDADE|PUERTO|PORTO|PLAYA|PRAIA) DE (.{4,})$", s)
        if m and not L.find(s, g)[0] and (p := sure(m[2], g)): return p, "a hamlet placed at its town"
        k = key(s)
        if len(k) >= 7 and k not in REAL and not re.search(r"\d", s):
            for c in cs:
                if (c, k) not in ONE: ONE[c, k] = [v for x, v in BIG[c] if x[0] == k[0] and near1(k, x)]
                if len(ONE[c, k]) == 1:
                    WANT.add(k); p = tuple(ONE[c, k][0][1:3]); return (None, "") if any(cc == c or km(*p, la, lo) < 300 for cc, la, lo in NEAR[k]) else (p, "one letter wrong")
    return None, ""
if __name__ == "__main__":
    A = sys.argv; dry = "dry" in A; random.seed(7); L.load(A[3], A[4]); L.nuforc(A[2]); L.countries(A[5]); fix = json.load(open(A[6])); off = set(fix["off"]); un = {int(k) for k in fix["unsure"]}; mv = {int(k) for k in fix["moved"]}
    for (c, k), v in L.G.items():
        if v[0][3] >= 15000: BIG[c].append((k, v[0]))
    db = sqlite3.connect("file:" + A[7] + "?mode=ro", uri=True)
    for p, n, c, la, lo, ok in SITES:
        q = db.execute("select name, latitude, longitude from allCountries where latitude between ? and ? and longitude between ? and ? and countrycode=? and (name=? or alternatenames like ?)", (la - .3, la + .3, lo - .4, lo + .4, c, n, "%" + n + "%")).fetchall()
        d = min((km(la, lo, x[1], x[2]) for x in q), default=999)
        if d > 15: print("CHECK", n, c, round(d))
    for n, a, la, lo, cc, a2, pop in db.execute("select name, asciiname, latitude, longitude, countrycode, admin2code, population from allCountries where countrycode='IT' and featureclass='P'"):
        for x in (key(n), key(a)):
            if (pop or 0) > 0 and (pop or 0) >= ITP[a2].get(x, (0, 0, 0))[2]: ITP[a2][x] = (la, lo, pop or 0)
    R = {o["properties"]["id"]: o["properties"] for f in sorted(glob.glob(A[1] + "/*.json.gz")) for o in json.load(gzip.open(f)).values()}
    nuke = lambda r: str(r.get("source_record_id")).startswith("NukeExplosions") or r.get("source_ref") == "Nuclear"
    at = lambda r: r.get("lat", r.get("location_latitude"))
    T = [i for i, r in R.items() if not nuke(r) and i not in un and (i in off or i not in mv and at(r) is None)]
    X = {}
    for f in sorted(glob.glob(A[9] + "/*.json")):
        try: d = json.load(open(f, encoding="utf-8-sig"))
        except ValueError: continue
        for v in d.values() if isinstance(d, dict) else []:
            for x in v if isinstance(v, list) else []:
                if isinstance(x, dict) and x.get("source_id"): X.setdefault(x["source_id"], x)
    prov = lambda r: (re.search(r"\(([A-Z]{2})\)$", str(r.get("location_raw_text") or "").strip()) or [0, ""])[1] if ("IT", "") in L.split(r)[1] else ""
    for i in T: place(*L.split(R[i]))                              # finds the misspelt names, which are then looked for as they stand
    for n, la, lo, cc in db.execute("select name, latitude, longitude, countrycode from allCountries where featureclass in ('P', 'A')"):
        k = key(n)
        if k in WANT: NEAR[k].append((cc, la, lo))
    assert X, "no catalogue entries in " + A[9]
    got = {}; why = C.Counter(); ex = C.defaultdict(list); left = C.Counter(); nots = 0
    for i in T:
        r = R[i]; n, g = L.split(r); p = None
        if n:
            p, w = place(n, g, prov(r))
            if p and w != "a known site" and not L.fits(g, *p): p = None
            if p and r["source_database"] == "UFO-search":                 # its catalogues also list launches, letters and meetings
                d = str(X.get(r.get("source_record_id"), {}).get("desc") or "")
                if not (T3.SEEN.search(d) and T3.SAW.search(d)) or T3.PAPER.search(d[:300]) or re.search(r"\b(launch\w*|test flight|missile|V-2|panel|bookstore)\b", d, re.I): p = None; nots += 1
                else: ex["EVENT"].append((n, got.get(i), d[:230]))
        if p: got[i] = [round(p[0], 3), round(p[1], 3)]; why[w] += 1; ex[w].append((n, sorted(g)[:2], got[i]))
        else: left["no town named" if not n else "unclear"] += 1
    print(len(got), "placed", dict(why), nots, "events that are not sightings; left", left)
    for k, v in ex.items(): print("\n##", k, len(v)); [print("  ", *t) for t in random.sample(v, min(45 if "one" not in k else 999, len(v)))]
    if dry: sys.exit()
    for i, v in got.items(): fix["moved"][str(i)] = v
    fix["off"] = sorted(off - set(got)); fix["about"] = fix["about"].split(" uap-src/fourth.py")[0] + " uap-src/fourth.py placed %d more." % len(got); json.dump(fix, open(A[6], "w"), separators=(",", ":"))
    loc = json.load(open(HERE + "data/located.json"))
    for i, v in got.items(): loc["at"][str(i)] = v
    loc["off"] = fix["off"]; json.dump(loc, open(HERE + "data/located.json", "w"), separators=(",", ":"))
    c = json.load(open(HERE + "data/places.json")); c.update(drawn=c["drawn"] + len(got), off=len(fix["off"]), fourth=len(got), unnamed=left["no town named"], unclear=left["unclear"]); json.dump(c, open(HERE + "data/places.json", "w"))
