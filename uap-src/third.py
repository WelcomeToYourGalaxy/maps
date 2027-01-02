# -*- coding: utf-8 -*-
"""Run after second.py. Goes back to the catalogues that UFOSINT was made from, because its copies often lost the state, the town or the position that the original gives.
 1 MUFON cases, joined by case number and day to a public copy of MUFON's UFO Stalker, which gives town, state, country and often coordinates
 2 Larry Hatch's *U* catalogue, which gives a latitude and longitude for each report
 3 Catalogues written as sentences (Johnson, Eberhart, RR0, Overmeire, NICAP, Magonia and others). A report is placed when all the towns its text names with a state or country lie together,
   or when those in the first sentence that names any do. Entries about a letter, a book, a hearing or a meeting are not sightings and are left alone.
Positions are those of the town, and never finer than about a kilometre.
Run: python3 third.py <the eight arguments of second.py> <ufo-stalker-json folder> <ufo_data/bin folder> <mufon.csv> [dry]
 ufo-stalker-json  github.com/Coldsp33d/UFO-Awesome-v2
 ufo_data          github.com/richgel999/ufo_data
 mufon.csv         github.com/jcarlosgarcia/mufon-crawler"""
import collections as C, csv, datetime, glob, gzip, json, os, random, re, sys
from multiprocessing import Pool
import locate as L, second as S
from locate import km, HERE
from regions import key, region
SEEN = re.compile(r"\b(objects?|sightings?|silver\w*|figures?|dwar\w+|lights?|dis[ck]s?|saucers?|ufos?|craft|cigar|spheres?|ball|balls|orbs?|globes?|fireballs?|humanoids?|creatures?|beings?|entit\w+|landed|hover\w*|radar|flying|glow\w*|luminous|triang\w+|cylind\w+|oval|egg|dome\w*|bright|meteors?|airships?|rockets?)\b", re.I)
SAW = re.compile(r"\b(saw|sees?|seen|sight\w*|observ\w+|report\w*|watch\w*|notic\w+|spot\w*|encounter\w*|track\w*|landed|hover\w*|witness\w*|flew|flies|flying|appear\w*|photograph\w*|film\w*|chas\w+|follow\w*|abduct\w*|pass\w*|descend\w*|moved|moving|awak\w+|awoke|videotap\w+)\b", re.I)
PAPER = re.compile(r"\b(letter|memo\w*|publish\w*|article|book|magazine|conference|lecture\w*|press release|hearing|committee|symposium|meeting|founded|founder|interview\w*|director|documents?|journalist|announce\w*|broadcast|television|author|testif\w*|congress\w*|professor|essay|newsletter|born|dies|died|headquarter\w*|contract|research project|states that|claims? that|tells)\b", re.I)
W1 = r"(?:St\.|Mt\.|Ft\.|S[ãa]o|[A-ZÀ-Þ][\w'’À-ÿ-]+)"; RUN = W1 + r"(?:[ -](?:" + W1 + r"|of|de|la|le|del|du|di|da|do|dos|des|el|en|sur|les|am|an|der|upon|the))*"
LED = r"(?:^|[\s(\"“])"
def places(s):
    """(town, {(country, state)}) for each "Town, State", "Town, County, Country" and "Town (Country)" in the text, in order"""
    o = []; s = re.sub(r"\]\([^)]*\)", "", s.replace("\\", "").replace("[now closed]", "").replace("[", "")); s = re.sub(r"\[.*?\]", " ", s)
    for m in re.finditer(LED + "(" + RUN + r")(?:(?:, | \()(" + RUN + r")(?: [Dd]epartment| [Pp]rovince| [Rr]egion| [Cc]ounty| [Dd]istrict)?)?(?:,? \(|, | in )((?:[A-Z]\.){2,3}|" + W1 + r"(?: " + W1 + r"){0,2})", s):
        if re.search(r"(?:\bfrom|(?:ologist|investigator|researcher|author)\b[^.]{0,40} (?:of|in)|director\b.{0,30})\s*$", s[:m.start(1)]) and s[m.end():m.end() + 4] != " to ": continue     # where somebody comes from
        a, mid, z = m[1], m[2], m[3]; w = z.split(" "); g = set()
        for k in range(len(w), 0, -1):
            t = " ".join(w[:k]); 
            if len(t) < 4 and not re.fullmatch(r"(?:[A-Z]\.){2,3}|USA|UK|[A-Z]{2}", t): continue
            h = region(t, "") 
            if h: g = h; break
        if mid and g:
            h = region(mid)
            if h and any(x[1] for x in h) and {x[0] for x in h} & {x[0] for x in g}: g = {x for x in h if x[0] in {y[0] for y in g}}
        if not g and mid and region(mid): g = region(mid); mid = None
        if g and not region(a): o.append((a, g))
    return o
TIME = lambda d: re.match(r"\d{4}-\d\d-\d\d", str(d or ""))
LEAD = re.compile(r"^(?:In|At|Near|Over|On|From|Outside|The|A|An|And|Two|Three|Four|Five|Several|Many|Witnesses?|Residents?|Police|Officers?|North|South|East|West|Around|Just|While|When|Rural|Downtown|Between|Above|Off|By|After|Before) ")
def tries(n):
    n = n.replace("’", "'"); o = []
    while True:
        m = LEAD.match(n + " ")
        if not m or len(n.split(" ")) < 2: break
        o.append(n) if m[0].strip() in ("North", "South", "East", "West", "The") else 0; n = n[m.end():]
    return o + [n]
def town(n, g):
    for t in tries(n):
        if S.NOT.search(t.upper()) or key(t) in S.LARGE or len(key(t)) < 3: continue
        q, far = L.find(t.upper(), g) if not S.MIL.search(t.upper()) else ([], 0)
        if q and far <= 50 and (q[0][0] >= L.SURE or len(q) == 1): return q[0][1:3]
        if q: return None
        ks, far = S.cand(t)
        if far > 50: return None
        v = S.gazetteer(ks, g, "", False)
        if v: return v[1]
    return None
def text(x):
    """position from one catalogue entry, and how"""
    d = re.sub(r"^\W*Translated from French\W*", "", str(x.get("desc") or "").replace("\\", "")); loc = x.get("location") or []; loc = [loc] if isinstance(loc, str) else loc
    first = re.sub(r"(\b(?:Mr|Mrs|Ms|Dr|Lt|Col|Capt|Sgt|Maj|Gen|St|Mt|Ft|Cmdr|Jr|Sr|[ap]\.m|[A-Z]))\.", r"\1․", d); parts = [t.replace("․", ".") for t in re.split(r"(?<=[.!?]) (?=[A-Z])", first)]; first = parts[0]
    if not (SEEN.search(d) and SAW.search(d)): return None, "not a sighting, or not clearly one"
    if PAPER.search(first): return None, "not a sighting, or not clearly one"
    a = [(n, g) for s in loc for n, g in places(s)]; b = places(d); got = [(n, p) for n, g in a + b if (p := town(n, g))]
    if not a and not b: return None, "its text names no town with a state or country"
    if not got: return None, "its town was not found or is unclear"
    p = got[0][1]
    if all(km(*p, *q) < 60 for n, q in got) and len(got) == len(a + b): return p, "every town in its text agrees"
    f = next((f for t in parts if (f := places(t))), []); f = [town(n, g) for n, g in f]
    if f and all(f) and all(km(*f[0], *q) < 60 for q in f): return f[0], "the first sentence that names a town"
    if a and len({n for n, g in a}) == 1 and len(loc) == 1 and (q := town(*a[0])): return q, "the catalogue's own place field"
    return None, "its text names towns far apart"
if __name__ == "__main__":
    A = sys.argv; dry = "dry" in A; random.seed(7); L.load(A[3], A[4]); L.nuforc(A[2]); L.countries(A[5]); fix = json.load(open(A[6])); off = set(fix["off"]); un = {int(k): v for k, v in fix["unsure"].items()}; mv = {int(k): v for k, v in fix["moved"].items()}
    R = {o["properties"]["id"]: o["properties"] for f in sorted(glob.glob(A[1] + "/*.json.gz")) for o in json.load(gzip.open(f)).values()}
    nuke = lambda r: str(r.get("source_record_id")).startswith("NukeExplosions") or r.get("source_ref") == "Nuclear"
    at = lambda r: (r.get("lat", r.get("location_latitude")), r.get("lng", r.get("location_longitude")))
    T = [i for i, r in R.items() if not nuke(r) and (i in off or i in un or i not in mv and at(r)[0] is None)]; print(len(T), "to do")
    M = {}; mid = C.Counter()
    for f in sorted(glob.glob(A[9] + "/*.json")):
        try: d = json.load(open(f))
        except ValueError: continue
        for x in d.get("content", []):
            day = (datetime.date(1970, 1, 1) + datetime.timedelta(milliseconds=x["occurred"])).isoformat() if x.get("occurred") is not None else ""
            M[x["id"]] = x, day
            if not (x["city"] or "").strip() and x["latitude"]: mid[round(x["latitude"], 2), round(x["longitude"], 2)] += 1
    for x in csv.DictReader(open(A[11])):                          # the same site, 400 cases of March and April 2018
        m = re.match(r"(.*) \((.*)\)$", x["location"] or "")
        if m and x["latitude"]: M.setdefault(int(x["id"]), ({"city": m[1], "region": "", "country": m[2], "latitude": float(x["latitude"]), "longitude": float(x["longitude"])}, x["sighted_at"][:10]))
    X = {}
    for f in sorted(glob.glob(A[10] + "/*.json")):
        try: d = json.load(open(f, encoding="utf-8-sig"))
        except ValueError: continue
        for v in d.values() if isinstance(d, dict) else []:
            for x in v if isinstance(v, list) else []:
                if isinstance(x, dict) and x.get("source_id"): X.setdefault(x["source_id"], x)
    def case(r):
        if r["source_database"] != "UPDB" or r.get("upstream_source") != "MUFON" or not str(r.get("origin_record_id")).isdigit(): return None
        x, day = M.get(int(r["origin_record_id"]), (None, "")); d = str(r.get("date_event") or "")[:10]
        if not (x and TIME(d) and TIME(day)) or abs((datetime.date.fromisoformat(d[:10]) - datetime.date.fromisoformat(day)).days) > 1: return None
        c = region(x["country"] or ""); g = {y for y in region(x["region"] or "") if y[1] and y[0] in {z[0] for z in c}} or c; return x, g
    W = set()                                                      # every name that may have to be looked up in the full GeoNames list
    for i in T:
        r = R[i]; j = case(r); x = X.get(r.get("source_record_id")) if r["source_database"] == "UFO-search" else None
        if j: W.update(S.cand(j[0]["city"] or "")[0])
        if x:
            loc = x.get("location") or []; loc = [loc] if isinstance(loc, str) else loc
            for s in loc + [str(x.get("desc") or "")]:
                for n, g in places(s): [W.update(S.cand(t)[0]) for t in tries(n)]
    S.WK = (W, C.defaultdict(list), A[7]); S.E = C.defaultdict(list); S.F = {}
    with Pool(4) as p:
        for o, f in p.map(S.scan, [(i, i + 200000) for i in range(0, 9600000, 200000)], chunksize=1): [S.E[q[0]].append(q[1:]) for q in o if q[1] < 9]
    got = {}; why = C.Counter(); ex = C.defaultdict(list)
    def mufon(x, g):
        n = (x["city"] or "").strip()
        if not n or not g: return None, "MUFON's own list names only a state or country"
        la, lo = x["latitude"], x["longitude"]; p = None
        q, far = L.find(n.upper(), g)
        if q and far <= 50 and (q[0][0] >= L.SURE or len(q) == 1): p = q[0][1:3]
        elif q and la: p = next((u[1:3] for u in q if km(la, lo, u[1], u[2]) < 40), None)
        if p and la and L.fits(g, la, lo) and km(la, lo, *p) > 80 and not mid[round(la, 2), round(lo, 2)]: return None, "MUFON's town and position disagree"
        if p: return p, "MUFON's own town and state"
        v = S.gazetteer(S.cand(n)[0], g, "", False) if not S.NOT.search(n.upper()) else None
        if v: return v[1], "MUFON's own town and state"
        if la and L.fits(g, la, lo) and mid[round(la, 2), round(lo, 2)] < 2 and not re.search(r"COUNTY|DESERT|STATE|UNKNOWN", n.upper()): return (round(la, 2), round(lo, 2)), "MUFON's own position"
        return None, "MUFON's town was not found"
    for i in T:
        r = R[i]; j = case(r); u = r.get("source_record_id"); x = X.get(u) if r["source_database"] == "UFO-search" else None; n, g = L.split(r)
        if j: p, w = mufon(*j)
        elif x and str(u).startswith("Hatch"):
            m = re.match(r"(-?[\d.]+) (-?[\d.]+)$", (x.get("key_vals") or {}).get("LatLong", "")); p = (float(m[1]), float(m[2])) if m else None; w = "Hatch's own position"
            if not p or p == (0, 0) or not n or re.search(r"\b(COUNTY|DESERT|STATE|PROVINCE|CENTRAL|UNKNOWN)\b", n.upper()) or n.upper().endswith(" CO"): p, w = None, "Hatch names only an area"
            elif g and not L.fits(g, *p): p, w = None, "Hatch's position is outside the country or state he names"
        elif x: p, w = text(x)
        else: p, w = None, "no original found for " + r["source_database"] + " " + str(r.get("upstream_source") or "")
        if p and g and not j and not L.fits(g, *p): p, w = None, "the text and the record name different countries"
        was = "uncertain" if i in un else "no town named" if not n else "town unclear or not found"
        why[was, w, bool(p)] += 1
        if p: got[i] = [round(p[0], 3), round(p[1], 3)]; ex[w].append((i, n, got[i], j[0]["city"] + ", " + str(j[0]["region"]) if j else str(x.get("desc"))[:330]))
        else: ex["NO " + w].append((i, n, sorted(g)[:2], str((x or {}).get("desc"))[:260]))
    bad = {}; ok = 0                                                # MUFON reports that already had a place, checked the same way
    done = set(T)
    for i, r in R.items():
        if i in done: continue
        j = case(r); 
        if not j: continue
        p, w = mufon(*j); q = mv.get(i) or at(r)
        if p and q and q[0] is not None:
            if km(*p, *q) > 60: bad[i] = [round(p[0], 3), round(p[1], 3)]; ex["WRONG BEFORE"].append((i, L.split(r)[0], q, bad[i], j[0]["city"], j[0]["region"]))
            else: ok += 1
    for k, v in sorted(why.items(), key=lambda t: (not t[0][2], -t[1])): print("%6d %s %s | %s" % (v, "placed" if k[2] else "left  ", *k[:2]))
    print(len(got), "placed;", ok, "earlier MUFON places confirmed,", len(bad), "wrong and corrected")
    for k, v in ex.items():
        if "no original" in k: continue
        print("\n##", k, len(v)); [print("  ", *t) for t in random.sample(v, min(12, len(v)))]
    if dry: sys.exit()
    left = C.Counter("no town named" if not L.split(R[i])[0] else "unclear" for i in T if i not in got and i not in un)
    for i, v in {**got, **bad}.items(): fix["moved"][str(i)] = v; fix["unsure"].pop(str(i), None)
    fix["off"] = sorted(off - set(got)); fix["about"] = fix["about"].split(" Then uap-src/third.py")[0] + " Then uap-src/third.py placed %d more from the original catalogues and corrected %d." % (len(got), len(bad)); json.dump(fix, open(A[6], "w"), separators=(",", ":"))
    loc = json.load(open(HERE + "data/located.json"))
    for i, v in {**got, **bad}.items(): loc["at"][str(i)] = v; loc["unsure"].pop(str(i), None)
    loc["off"] = fix["off"]; json.dump(loc, open(HERE + "data/located.json", "w"), separators=(",", ":"))
    c = json.load(open(HERE + "data/places.json")); ring = sum(len(v) > 0 for v in fix["unsure"].values())
    c.update(drawn=c["drawn"] + len(got) - (c["ring"] - ring), ring=ring, nolikely=len(fix["unsure"]) - ring, off=len(fix["off"]), third=len(got), thirdfixed=len(bad), unnamed=left["no town named"], unclear=left["unclear"]); json.dump(c, open(HERE + "data/places.json", "w"))
