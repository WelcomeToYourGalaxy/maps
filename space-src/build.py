# -*- coding: utf-8 -*-
"""Builds space_industry.html (Who Runs Space) on the shared story-map engine, taken from offshore.html.
Run:  python3 build.py [out.html]"""
import json, re, sys, os, base64, io, math, collections, html as H
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import common as C, story, orgs as OG, records as RC, essays as ES, money as MO

REPO = HERE + "../"; TEMPLATE = REPO + "offshore.html"
DATA = HERE + "data/"
OUT = sys.argv[1] if len(sys.argv) > 1 else REPO + "space_industry.html"
BUILT = "1 January 2027"; BUILT_ISO = "2027-01-01"
TITLE = "Who Runs Space"
LEDE = "Every launch on the calendar, every spaceport, and the agencies, companies and people who run the space industry."

h = open(TEMPLATE, encoding="utf-8").read()
TV = "window.OFFSHORE_DATA = "
a = h.index(TV) + len(TV); b = h.index("</script>", a)
old = json.loads(h[a:b].strip().rstrip(";"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in old["cty"].items()}
REG = old["regions"]; CEN = dict(old["cen"])
ALIAS = {"South Korea": "Korea, Rep.", "North Korea": "Korea, DPR", "Turkey": "Turkiye", "Côte d'Ivoire": "Cote d'Ivoire"}
def cn(n):
    n2 = ALIAS.get(n, n)
    assert n2 in CTY, "country not in map: " + n; return n2
def iso(n): return CTY[cn(n)]["iso"]

# ---------------------------------------------------------------- country series
D = json.load(open(DATA + "series.json"))
ASOF = "28 December 2026"; assert D["asof"] == "2026-12-28"
CELN = "CelesTrak satellite catalogue (public copy of the United States Space Force catalogue), file of " + ASOF + "; counted for this map"
keepc = lambda d: {iso(k): v for k, v in d.items() if iso(k) in CEN}
yr = lambda d, y: {k: [v, y] for k, v in d.items() if v}
SER = {}
BOTH = sorted(c for c in D["ilrs"] if c in D["artemis"]); assert BOTH == ["Kazakhstan", "Senegal", "Serbia", "Thailand"], BOTH
TEAMV = {}
for c in D["artemis"]:
    if iso(c) in CEN: TEAMV[iso(c)] = [0, 2026]
for c in D["ilrs"]:
    if iso(c) in CEN: TEAMV[iso(c)] = [1, 2026]
SER["teams"] = {"label": "The two Moon programmes, by the countries signed up to each", "unit": "", "cat": 1, "cats": ["American-led Artemis programme", "Chinese and Russian Moon base (International Lunar Research Station)"], "breaks": [0.5],
                "src": C.ARTWIKI, "srcname": "Wikipedia lists of the signatories of the Artemis Accords and the members of the International Lunar Research Station, read on 30 December 2026",
                "v": TEAMV, "none": "In neither", "tip": {iso(c): "also signed up to the American-led programme" for c in BOTH}}
import money as MO0
BUD = {n: v for n, v in MO0.BUDGET if n not in MO0.SHARED}
SER["budget"] = {"label": "Government spending on space in 2025, in millions of dollars", "unit": "", "fmt": "bud", "breaks": [100, 500, 2000, 10000],
                 "src": C.NOVACTY, "srcname": "Novaspace figures for 2025, as listed by New Space Economy on 26 January 2026", "v": {iso(k): [v, 2025] for k, v in BUD.items() if iso(k) in CEN}, "none": "No figure in the source"}
NBUD = len(SER["budget"]["v"]); assert NBUD == len(BUD) == 67, (NBUD, len(BUD))
SER["ost"] = {"label": "The Outer Space Treaty of 1967", "unit": "", "cat": 1, "cats": ["Bound by the treaty", "Signed, and not yet bound"], "breaks": [0.5],
              "src": C.UNSTATUS, "srcname": "United Nations Office for Outer Space Affairs, status of international agreements relating to activities in outer space", "none": "Neither",
              "v": {**{iso(c): [0, 2026] for c in D["ost_p"] if iso(c) in CEN}, **{iso(c): [1, 2026] for c in D["ost_s"] if iso(c) in CEN}}}
for k, s in SER.items():
    for i2 in s["v"]: assert i2 in CEN, (k, i2)

# ---------------------------------------------------------------- figures quoted in the story, checked against the data
P_, J_, L_ = D["pay"], D["junk"], D["lcty"]
unassigned = D["active"] - sum(P_.values())
RB = {r[3]: r for r in D["rings"]}
checks = [(D["active"], 17718), (P_["United States"], 13318), (P_["China"], 1660), (P_["United Kingdom"], 732), (P_["Russia"], 405), (len(P_), 77), (D["names"]["STARLINK"], 11167), (D["names"]["ONEWEB"], 683),
          (D["names"]["KUIPER"], 451), (D["names"]["HULIANWANG"], 288), (D["names"]["QIANFAN"], 275), (D["names"]["USA "], 652), (D["names"]["YAOGAN"], 202), (D["debris"], 12524), (D["rb"], 2314), (D["debris"] + D["rb"], 14838),
          (D["deadpay"], 2961), (J_["Russia"], 4926), (J_["United States"], 4593), (J_["China"], 4506), (D["paysyr"]["2010"], 121), (D["paysyr"]["2019"], 457), (D["paysyr"]["2020"], 1236), (D["paysyr"]["2025"], 4495),
          (D["launches"]["2015"], 83), (D["launches"]["2025"], 315), (D["launches"]["1967"], 127), (sum(D["launches"][str(y)] for y in range(2020, 2027)), 1499), (L_["United States"], 716), (L_["China"], 434),
          (L_["New Zealand"], 78), (L_["Russia"], 75), (L_["Kazakhstan"], 57), (len(D["rings"]), 38), (len(D["artemis"]), 79), (len(D["ilrs"]), 13), (len(D["ost_p"]), 118), (len(D["ost_s"]), 20),
          (len(D["moon_p"]), 17), (len(D["moon_s"]), 4), (unassigned, 411), (sum(D["paysyr"][str(y)] for y in range(1957, 1987)), 3560)]
for got, want in checks: assert got == want, (got, want)
assert round(100.0 * P_["United States"] / D["active"]) == 75 and round(100.0 * D["names"]["STARLINK"] / D["active"]) == 63
assert round(100.0 * (J_["Russia"] + J_["United States"] + J_["China"]) / (D["debris"] + D["rb"])) == 95
assert int(RB["Cape Canaveral and Kennedy Space Center, Florida"][4].split()[0]) + int(RB["Vandenberg, California"][4].split()[0]) == 697
assert 746909 / D["active"] > 40 and round(1e6 / D["active"]) == 56 and 207152 + 148696 > 355000

# ---------------------------------------------------------------- the entity layer: space organisations and sites from Wikidata
WD = json.load(open(DATA + "entities.json"))
WDKIND = dict(WD["kinds"])
import kinds as KD
TYPES = KD.KINDS; GI = {t[0]: i for i, t in enumerate(TYPES)}   # one list of kinds for every organisation and person on the map (kinds.py)
INDK = {"c": "con", "p": "con", "g": "agy", "m": "mi", "s": "ra", "r": "re", "u": "un", "o": "as", "f": "fi", "e": "mu", "l": "la", "i": "il", "k": "th", "w": "wa", "n": "ne", "q": "go", "t": "st", "y": "tu", "a": "sp", "v": "fa", "x": "tr", "h": "ga", "b": "cn", "j": "gnd", "z": "moon"}   # the letters in data/industry.json and data/more.json, and the kind each stands for
import audit as AU
PLACE = json.load(open(DATA + "places.json", encoding="utf-8"))   # the position of every body, checked in January 2027: [longitude, latitude, b building or site | s street | t town]
PTS = []
WDALL = [o for o in WD["rows"] if o["k"] not in ("port", "operator")]   # spaceports have a layer of their own; bodies recorded only as satellite operators are outside this map's scope
NOPER = sum(o["k"] == "operator" for o in WD["rows"]); assert len(WDALL) == 310 and NOPER == 349
WDORG = [o for o in WDALL if o["n"] not in AU.SAME and o["n"] not in AU.SATS]
def ctyname(n): return ALIAS.get(n, {"People's Republic of China": "China", "Democratic Republic of the Congo": "Congo, Dem. Rep.", "Czechia": "Czech Republic"}.get(n, n))
def put(name, group, d, country, year, city, src, url):
    p = PLACE["P:" + name]; c = ctyname(AU.COUNTRY.get(name, country or "")); assert c in CTY or c in ("French Guiana", "Macau"), (name, c)
    if name in AU.CLOSED: d = d + " It no longer operates under this name."
    PTS.append([p[0], p[1], name, 0, d, c, GI[KD.SORT.get(name, group)], year, AU.CITY.get(name, city), src, url, p[2]])
for o in WDORG:
    put(o["n"], "agy" if o["k"] == "agency" else "con", AU.TEXT[o["n"]], o["c"], o["y"] or 0, o.get("hq") or "", "W", "https://www.wikidata.org/wiki/" + o["q"])
WDN = collections.Counter(o["k"] for o in WDORG)
WDC = collections.Counter(ctyname(o["c"]) for o in WDORG if o["c"])
IND = [o for o in json.load(open(DATA + "industry.json", encoding="utf-8"))["rows"] if o["n"] not in AU.SAME and o["n"] not in AU.SATS]   # firms and bodies added by hand: s J = listed in Jane's 2010-2011, s A = added for this map
IND += json.load(open(DATA + "more.json", encoding="utf-8"))["rows"]   # the kinds added in January 2027: law firms, critics, unions, news, standards and the rest
WDNAMES = {o["n"].lower() for o in WDORG}
for o in IND:
    assert o["n"].lower() not in WDNAMES, o["n"]; k = AU.KIND.get(o["n"], o["k"])
    put(o["n"], INDK[k], o["d"], o["c"], 0, o["city"], o["s"], o["u"] or ("https://www.wikidata.org/wiki/" + o["q"] if o["q"] else ""))
NST = json.load(open(DATA + "nst.json", encoding="utf-8"))   # bodies added from the New Space Tracker directory, and six from the lists of major bodies: kind is a key of kinds.py
for o in NST["rows"]:
    put(o["n"], o["k"], o["d"] + (" It no longer operates under this name." if o.get("x") else ""), o["c"], 0, o["city"], o["s"], o["u"])
NNST = sum(o["s"] == "N" for o in NST["rows"]); NMAJ = len(NST["rows"]) - NNST
LSTS = json.load(open(DATA + "lists.json", encoding="utf-8"))   # bodies added from seven more lists: s P = Space Atlas, X = SpaceNexus, B = Space Bandits, I = International Astronautical Federation, L = NewSpace Index, U = United States spending records, A = single additions
for o in LSTS["rows"]:
    put(o["n"], o["k"], o["d"], o["c"], 0, o["city"], o["s"], o["u"])
NLS = collections.Counter(o["s"] for o in LSTS["rows"]); NMAJ += NLS["A"]; LSC = LSTS["counts"]
MOR2 = json.load(open(DATA + "more2.json", encoding="utf-8"))   # the fourth round, January 2027: s T = NASA's TechPort, E = the European Union's CORDIS, F = Factories in Space, and d + a letter for fourteen national and regional lists (OSRC in cards.js names them)
AU.CITY.update(MOR2["city"])   # towns put right in the same round
for o in MOR2["rows"]:
    put(o["n"], o["k"], o["d"], o["c"], o.get("y") or 0, o["city"], o["s"], o["u"])
MOR3 = json.load(open(DATA + "more3.json", encoding="utf-8"))   # the fifth round, January 2027: dF France, dJ and dR Japan, dK China, dP and dT Spain, dB Flanders, U = makers and researchers paid by NASA under space contracts, S = NASA's small-business research awards, I = International Astronautical Federation
AU.CITY.update(MOR3["city"])
for p in PTS:
    if p[2] in MOR3["city"]: p[8] = MOR3["city"][p[2]]
for o in MOR3["rows"]:
    put(o["n"], o["k"], o["d"], o["c"], 0, o["city"], o["s"], o["u"])
DROP3 = set(MOR3["drop"]); assert DROP3 <= {p[2] for p in PTS}; PTS[:] = [p for p in PTS if p[2] not in DROP3]   # second entries for a body already here under another name
NM3 = collections.Counter(o["s"] for o in MOR3["rows"])
FACN = json.load(open(DATA + "facts.json", encoding="utf-8")); FACC = collections.Counter(k for f in FACN.values() for k in f)
DIRS = [("dD", "Germany", "https://raumfahrtkoordinator.hessen.de/sites/raumfahrtkoordinator.hessen.de/files/2023-11/deutsche-raumfahrtakteure.pdf", "the German Aerospace Center, 2018"), ("dI", "Italy", "https://italianspaceindustry.it/", "the Italian Space Agency"), ("dU", "the United Kingdom", "https://www.ukspace.org/", "UKspace"), ("dC", "Canada", "https://www4.asc-csa.gc.ca/RSC-CSD/eng/Space", "the Canadian Space Agency"), ("dZ", "Czechia", "https://www.czechspaceportal.cz/", "the Czech Space Portal"), ("dH", "Switzerland", "https://space-innovation.ch/", "Space Innovation"), ("dL", "Luxembourg", "https://space-agency.public.lu/", "the Luxembourg Space Agency, 2026"), ("dN", "India", "https://ispa.space/", "the Indian Space Association"), ("dO", "Austria", "https://austria-in-space.at/", "the transport ministry, 2017"), ("dW", "Western Australia", "https://deed.wa.gov.au/", "the state government"), ("dA", "the rest of Australia", "https://www.spaceindustry.com.au/", "the Space Industry Association of Australia"), ("dS", "the Netherlands", "https://www.spacened.nl/", "SpaceNed"), ("dV", "Slovenia", "https://mzv.gov.cz/file/4549581/Catalogue_Space_Slovenia.pdf", "the enterprise agency"), ("dG", "Europe as a whole", "https://newspaceeconomy.ca/", "New Space Economy")]   # code, country, address, who keeps the list
NM2 = collections.Counter(o["s"] for o in MOR2["rows"]); DIRL = ", ".join('<a href="%s" target="_blank" rel="noopener">%s</a> (%s)' % (d[2], d[1], d[3]) for d in DIRS[:-1]) + " and, for " + '<a href="%s" target="_blank" rel="noopener">%s</a>, a list by %s' % (DIRS[-1][2], DIRS[-1][1], DIRS[-1][3]); assert {k for k in NM2 if k[0] == "d"} == {d[0] for d in DIRS}; NDIR = sum(v for k, v in NM2.items() if k[0] == "d"); NDIR3 = sum(v for k, v in NM3.items() if k[0] == "d"); DT3 = MOR3["test"]
assert set(KD.SORT) <= {p[2] for p in PTS}, set(KD.SORT) - {p[2] for p in PTS}
assert len({p[2] for p in PTS}) == len(PTS), [n for n, c in collections.Counter(p[2] for p in PTS).items() if c > 1]
ONAMES = {re.sub(r"\s*\(.*?\)", "", o[1]).lower() for o in OG.O}; twice = [p[2] for p in PTS if re.sub(r"\s*\(.*?\)", "", p[2]).lower() in ONAMES]; assert not twice, twice   # no body is drawn in both layers
for n, t in AU.SAME.items(): assert t == "#" or (t[0] == "=" and t[1:] in {p[2] for p in PTS}) or t in {o[0] for o in OG.O}, (n, t)
NWD, NIND = len(WDORG), len(IND); NJ = sum(o["s"] == "J" for o in IND); NADD = NIND - NJ + NMAJ
GRN = collections.Counter(TYPES[p[6]][0] for p in PTS); NPTC = len({p[5] for p in PTS if p[5]})
print("entities", len(PTS), "wikidata", NWD, "janes", NJ, "added", NADD, dict(GRN), "countries", NPTC)
WDNONAME = 16   # items that met a rule and have no English name
assert WDNONAME + len(WD["rows"]) == 769
POW = {"total": len(PTS)}

# ---------------------------------------------------------------- every spaceport, and the launch calendar
SP = json.load(open(DATA + "spaceports.json"))["rows"]
PORTS = [[o["lng"], o["lat"], {"Kennedy Space Center": "Kennedy Space Center launch pads"}.get(o["n"], o["n"]), o["c"], o["st"], o.get("tot") or 0, o.get("s20") or 0, o["dates"], o.get("note", ""), o.get("ids", []), [k for k in ("CT", "LL", "FAA", "WP", "WD") if k in o["src"]]] for o in SP]
SPN = collections.Counter(o["st"] for o in SP)
import headliners as HL
LA = json.load(open(DATA + "launches.json"))
LIB = [r for r in LA["rows"] if not r.get("x")]
LTY = collections.Counter(LA["types"][r["ty"]] for r in LIB); LPR = collections.Counter(LA["prov"][r["pr"]] for r in LIB); LLO = collections.Counter(r["lo"] for r in LIB)
BYRE = re.compile(HL.BY); MOONRE = re.compile(HL.MOON)
BYR = [r for r in LA["rows"] if BYRE.search(r["n"])]
SECRE = re.compile(HL.SEC)
NSEC = sum(1 for r in LIB if LA["types"][r["ty"]] == "Government/Top Secret" and SECRE.search(r["n"])); assert NSEC == 17, NSEC
NHL = sum("h" in r for r in LA["rows"]); NAMZ = sum("Amazon Leo" in r["n"] for r in LIB)
LAU = {"asof": LA["asof"], "types": LA["types"], "prov": LA["prov"], "loc": LA["loc"], "hl": [list(x) for x in HL.H], "by": HL.BY, "sec": HL.SEC, "mil": HL.MIL,
       "rows": [({k: v for k, v in r.items() if k not in ("h", "u")} if not r.get("x") else r) for r in LA["rows"]]}
top5 = sorted((r[4].split()[0] and int(r[4].split()[0]) for r in D["rings"]), reverse=True)[:5]
USLOC = {12, 27, 11, 21}
print("spaceports", len(SP), dict(SPN), "places", len({o["c"] for o in SP}), "launches", len(LIB), len(LA["rows"]), "highlighted", NHL)
checks2 = [(len(SP), 229), (len({o["c"] for o in SP}), 58), (SPN[0], 31), (SPN[1], 45), (SPN[2], 23), (SPN[3], 130), (sum(top5), 1058), (len(LIB), 495), (len(LA["rows"]), 501), (NHL, 80), (sum("h" in r for r in LIB), 74),
           (LTY["Communications"], 165), (LTY["Government/Top Secret"], 68), (NAMZ, 90), (LPR["SpaceX"], 138), (sum(v for k, v in LPR.most_common(5)), 355), (LLO[12] + LLO[27], 211), (LLO[13], 78), (LLO[11], 62), (LLO[10], 49), (LLO[14], 21), (sum(LLO[i] for i in USLOC), 293),
           (sum(LLO[i] for i in (8, 17, 185)), 10)]
for got, want in checks2: assert got == want, (got, want)
BYLO = collections.Counter(r["lo"] for r in BYR); BYPR = collections.Counter(LA["prov"][r["pr"]] for r in BYR if r["pr"] >= 0)
for got, want in [(len(BYR), 41), (sum(1 for r in BYR if MOONRE.search(r["n"])), 26), (BYLO[12] + BYLO[27], 22), (BYLO[8], 4), (BYLO[26], 4), (BYLO[14], 3), (BYLO[13], 3), (BYLO[18], 2), (BYPR["SpaceX"] + BYPR["Blue Origin"], 16),
                  (sum(r["p"] == "Day" for r in BYR), 4), (round(100 * len(BYR) / len(LA["rows"])), 8), (all("h" in r for r in BYR), True)]: assert got == want, (got, want)
assert [k for k, v in LPR.most_common(5)] == ["SpaceX", "United Launch Alliance", "Rocket Lab", "Arianespace", "Blue Origin"]
assert round(100 * 1058 / 1499) == 71 and round(100 * 165 / 495) == 33 and round(100 * 68 / 495) == 14 and round(100 * 74 / 495) == 15 and round(100 * 355 / 495) == 72 and round(100 * 293 / 495) == 59

# ---------------------------------------------------------------- the rings: launch sites
RINGS = [[r[0], r[1], r[2], r[3], r[4]] for r in D["rings"]]

# ---------------------------------------------------------------- the directory
TK = {t[0] for t in OG.TYPES}
groups = collections.defaultdict(list)
for o in OG.O: groups[o[4]].append(o)
OBY = {o[0]: o for o in OG.O}; PERSON = {}
for (k, name, role, org, since, note, url, top) in OG.P:
    o = OBY[org]; PERSON[k] = (role, org, since)
    groups[o[4]].append((k, name, "ppl", o[3], o[4], url, note, top, 0))
PLAYERS, PK = [], {}
for city, lst in groups.items():
    for (k, name, t, country, cty, url, d, top, sm) in lst:
        assert t in TK, t; assert k not in PK, k
        x, y, pr = PLACE["O:" + (PERSON[k][1] if k in PERSON else k)]   # people stand at the body they lead; marks that share an address are set side by side on screen (cards.js)
        c = cn(country)
        cityname = OG.CITYNAME.get(city, city)
        t = KD.PL.get(name, KD.KEY.get(t, t)); assert t in GI, t
        p = {"k": k, "n": name, "t": t, "c": c, "city": cityname, "url": url, "cite": "", "d": d, "sm": sm, "top": top, "own": [], "prec": pr, "links": [], "flows": [],
             "lat": round(y, 5), "lng": round(x, 5), "r": CTY[c]["r"]}
        if k in PERSON: p["role"], p["org"], p["y"] = PERSON[k]
        PLAYERS.append(p); PK[k] = p
for a, lst in OG.LINKS.items():
    for b2, how in lst: PK[a]["links"].append([b2, how])
NPPL = sum(p["t"] == "ppl" for p in PLAYERS); NORG = len(PLAYERS) - NPPL
PRC = collections.Counter(p[11] for p in PTS) + collections.Counter(p["prec"] for p in PLAYERS if p["t"] != "ppl"); assert sum(PRC.values()) == len(PTS) + NORG
print("positions", dict(PRC))

# ---------------------------------------------------------------- the records
EX, EXI = [], {}
for (rid, n, country, place, y, status, inside, d, cite, url, org, who) in RC.R:
    ll = C.P[place] if isinstance(place, str) else place
    assert rid not in EXI, rid; assert org is None or org in PK, org
    assert status in ("official", "reported", "study", "ruling", "adopted", "filing", "inquiry", "settled"), status
    EXI[rid] = len(EX)
    EX.append({"id": rid, "n": n, "c": cn(country), "lat": ll[1], "lng": ll[0], "y": y, "status": status, "d": d, "inside": inside, "cite": cite, "url": url, "org": org, "who": who})

# ---------------------------------------------------------------- the story
PARTS = [
 {"t": "Level 1: International Bodies", "d": "The coordinating bodies, Europe's shared agency and the two Moon groups."},
 {"t": "Level 2: Space Agencies", "d": "The six agencies that pay, who heads them, the centres they run, and the smaller agencies."},
 {"t": "Level 3: Builders", "d": "Who makes the hardware, where it is made, and who owns it."},
 {"t": "Level 4: The Ground, Before Launch", "d": "Where crews train, and how the pieces of a rocket reach the pad."},
 {"t": "Level 4: The Launch Sites", "d": "What a launch site is made of, who owns the main ones, and every site in the world."},
 {"t": "Level 4: The Ground, After Launch", "d": "Where craft are steered from and heard, and where they come down."},
 {"t": "Across All Levels", "d": "The money, the contracts and the law."},
 {"t": "The Whole Chain", "d": "Every level together, and the bodies with the most weight."},
]
FLOWS = story.FLOWS
NOTE_W = "This slide shades no country, because it explains something that applies everywhere."
RING_NOTE = " The rings are the 38 sites from which anything has reached orbit, sized by the number of launches since 1957; hover over a ring for the count."
PORT_NOTE = " The markers are the %d launch sites on the public record: %d that have been used to reach orbit since 2020, %d open sites that have not, %d planned or waiting (outlined) and %d that are closed or have no launch on record today. Hover over one for its record, or click it for more." % (len(SP), SPN[0], SPN[1], SPN[2], SPN[3])
nslides = nreg = nwork = ndata = 0
used_ser, used_ex, used_pl = set(), set(), set()
for f in FLOWS:
    assert 0 <= f["part"] < len(PARTS)
    f["cty"] = {}; exs = []; lngs, lats = [], []
    for st in f["steps"]:
        nslides += 1; nreg += st["reg"]; nwork += st["w"]
        if st["reg"]: assert st["cap"].startswith("Regional Example: ") and st["t"].startswith("Regional Example: "), st["cap"]
        for k in st["pl"]:
            assert k in PK, (f["id"], k); used_pl.add(k)
            if f["id"] not in PK[k]["flows"]: PK[k]["flows"].append(f["id"])
        for e in st["ex"]: assert e in EXI, (f["id"], e)
        st["ex"] = [EXI[e] for e in st["ex"]]
        for e in st["ex"]:
            used_ex.add(e)
            if e not in exs: exs.append(e)
        st["add"] = {cn(k): v for k, v in st["add"].items()}
        for k, v in st["add"].items(): f["cty"][k] = v
        if st["data"]:
            ndata += 1; k = st["data"]["k"]; assert k in SER, k; used_ser.add(k)
            if st["m"] is None:
                st["m"] = ("Every country with a figure in the source is shaded, in the bands shown in the key; those left clear have none. Nothing the source publishes for a country is left out. Hover over a country for its figure. Source: " + SER[k]["srcname"] + "."
                           if not SER[k].get("cat") else "The countries are shaded in the two classes shown in the key; those left clear are in neither. Hover over a country for the detail. Source: " + SER[k]["srcname"] + ".")
        elif st["m"] is None:
            bits = []
            if st["add"]: bits.append("the countries the slide names are shaded")
            if st["pins"]: bits.append("each labelled point is a place the text names")
            if st["arcs"]: bits.append("the lines join places the text links")
            if st["pl"]: bits.append("the ringed organisations and people are those the text names or whose findings it uses")
            if st["ex"]: bits.append("the diamonds are the documented records behind it")
            st["m"] = (NOTE_W + " " if st["w"] and not st["add"] else "") + ("On this slide " + "; ".join(bits) + "." if bits else "")
            st["m"] = st["m"].strip() or "Nothing is drawn on this slide."
        if st["rings"]: st["m"] += RING_NOTE
        if st.get("ports"): st["m"] += PORT_NOTE
        if not st["data"] and not st["w"]:
            for p in st["pins"]: lngs.append(p[0]); lats.append(p[1])
    f["ex"] = exs
    f["regs"] = sorted({CTY[c]["r"] for c in f["cty"]})
    f["bb"] = [round(min(lngs) - 4, 2), round(max(min(lats) - 4, -60), 2), round(max(lngs) + 4, 2), round(min(max(lats) + 4, 75), 2)] if lngs else [-170, -55, 180, 75]
    if f["bb"][2] - f["bb"][0] > 200: f["bb"] = [-170, -55, 180, 75]
    for c, role in f["cty"].items(): CTY[c]["flows"].append([f["id"], role])
for p in PLAYERS: CTY[p["c"]]["players"].append(p["k"])
for i2, e in enumerate(EX): CTY[e["c"]]["ex"].append(i2)
unused_ex = [e["id"] for i2, e in enumerate(EX) if i2 not in used_ex]
print("chapters", len(FLOWS), "slides", nslides, "regional", nreg, "worked", nwork, "data", ndata, "players", len(PLAYERS), "records", len(EX), "unused records", unused_ex)
print("series used", sorted(used_ser), "unused", sorted(set(SER) - used_ser))
print("players not named in a slide:", [p["k"] for p in PLAYERS if not p["flows"]])
assert not unused_ex and not (set(SER) - used_ser)
for e in ES.ESSAYS:
    for fid in e["flows"]: assert fid in {f["id"] for f in FLOWS}, fid

# ---------------------------------------------------------------- space law
import laws as LA2
LPT, LPI = [], {}
for i2, x in enumerate(LA2.L):
    g = LA2.G[x["place"]]; kk = (round(g[0], 4), round(g[1], 4))
    if kk not in LPI: LPI[kk] = len(LPT); LPT.append([g[0], g[1], g[2], []])
    x["pt"] = LPI[kk]; LPT[x["pt"]][3].append(i2)
LFI = {f[0]: i2 for i2, f in enumerate(LA2.FAM)}
for k, b in LA2.BOD.items(): assert b[2] is None or b[2] in PK, (k, b[2])
LAW = {"fams": [[f[1], f[2], f[0]] for f in LA2.FAM], "st": LA2.ST, "pts": LPT, "bod": {k: {"n": b[0], "d": b[1], "k": b[2] or "", "r": LA2.BROLE[k], "ll": [LA2.G[b[3]][0], LA2.G[b[3]][1], LA2.G[b[3]][2]] if b[3] else None} for k, b in LA2.BOD.items()},
       "laws": [{"id": x["id"], "fam": LFI[x["fam"]], "kind": x["kind"], "st": x["st"], "y": x["y"], "n": x["n"], "pl": LPT[x["pt"]][2], "pt": x["pt"], "t": x["t"], "u": x["u"], "by": x["by"], "rel": x["rel"], "big": x["big"], "f": x["f"], "b": x["b"], "r": x["r"], "e": x["e"], "why": {b: LA2.WHY[(x["id"], b)] for b in x["by"] if (x["id"], b) in LA2.WHY}, **({"edge": LA2.EDGE[x["id"]]} if x["id"] in LA2.EDGE else {})} for x in LA2.L],
       "form": LA2.FORM, "branch": LA2.BRANCH, "tier": LA2.TIER, "effect": LA2.EFFECT, "role": LA2.ROLE}
NLAW = len(LA2.L); NTIE = sum(len(x["rel"]) for x in LA2.L); LST = collections.Counter(x["st"] for x in LA2.L)
NCITY = len({x["place"] for x in LA2.L if len(LA2.G[x["place"]]) > 3})
# the scope text at the top of the law list: every figure in it is counted here
LC = sorted({re.split(r":", x["n"])[0] for x in LA2.L if x["fam"] == "na" and ":" in x["n"] and not x["n"].startswith(("European", "Hong Kong"))})
LEFF = collections.Counter(x["e"] for x in LA2.L); LFORM = collections.Counter(x["f"] for x in LA2.L); LPEND = LST["d"] + LST["w"] + LST["s"]
COV = {"United States", "China", "New Zealand", "Russia", "Kazakhstan", "India", "Japan", "Korea, Rep.", "French Guiana", "France", "Norway", "United Kingdom", "Australia", "Brazil"}
print("launch countries", dict(L_)); NOTC = {k: v for k, v in L_.items() if k not in COV}; print("not covered", NOTC)
PCOV = 100.0 * (sum(L_.values()) - sum(NOTC.values())) / sum(L_.values())
# how much of the field the list covers: each part that can be counted is set beside the best outside count of the same thing
UNLIST = """Algeria|Argentina|Armenia|Australia|Austria|Azerbaijan|Belarus|Belgium|Brazil|Canada|China|Colombia|Costa Rica|Djibouti|Denmark|Ecuador|Finland|France|Germany|Ghana|Indonesia|Italy|Japan|Kazakhstan|Kenya|Liechtenstein|Luxembourg|Namibia|Netherlands|New Zealand|Nigeria|Norway|Pakistan|Peru|Philippines|Poland|Portugal|South Korea|Russia|South Africa|Slovakia|Slovenia|Spain|Sweden|Tunisia|Türkiye|Ukraine|United Kingdom|United States|Uzbekistan""".split("|")   # countries in the United Nations collection of national space laws, read 1 January 2027
LTXT = {x["id"]: x for x in LA2.L}
AGENCYONLY = ["Peru", "Tunisia", "Belarus", "Colombia", "Ecuador", "Paraguay", "Kenya", "Saudi Arabia"]; POLICYONLY = ["Ghana", "Namibia", "Pakistan"]
for c in AGENCYONLY: assert c in LTXT["agencies"]["t"], c
for c in POLICYONLY + ["Kenya", "China"]: assert c in LTXT["policies"]["t"], c
LCD = {re.split(r":", x["n"])[0] for x in LA2.L if x["fam"] == "na" and x["st"] == "d" and ":" in x["n"]} - {re.split(r":", x["n"])[0] for x in LA2.L if x["fam"] == "na" and x["st"] in "fn"} - {"European Union"}
LCF = sorted((set(LC) - LCD) | {"Canada"}); LALL = len(LCF) + len(AGENCYONLY)   # Canada's law is filed under pictures from orbit
MISS = [c for c in UNLIST if c not in set(LCF) | set(AGENCYONLY) | set(POLICYONLY) | LCD]; assert len(UNLIST) == 50 and not MISS, MISS
TWO = ["baik", "lunar", "tsabr", "tsanz", "kwaj"]; assert all(k in LTXT for k in TWO)
assert LALL == 56 and len(LCD) == 4 and "Draft" not in LCD, (LALL, LCD)
LASOF = "1 January 2027"
SCOPE = """<p><b>In short, as of %(asof)s:</b> the list has nearly all the main laws of space, and a small sample of the minor ones. No one keeps a full count of every space law in the world, so no single percentage would be honest. This table sets each part that can be counted beside the best outside count.</p>
<table class="cov"><tr><th>Part of the field</th><th>On this list</th><th>Known to exist</th></tr>
<tr><td>United Nations treaties on space</td><td>5</td><td>5</td></tr>
<tr><td>United Nations declarations and sets of principles</td><td>5</td><td>5</td></tr>
<tr><td>Countries in the United Nations' own collection of national space laws and policies</td><td>50</td><td><a href="https://www.unoosa.org/oosa/en/ourwork/spacelaw/nationalspacelaw/index.html" target="_blank" rel="noopener">50</a></td></tr>
<tr><td>Countries with any space law, decree or rule in force</td><td>%(lall)d</td><td><a href="https://www.oecd.org/en/about/news/press-releases/2026/09/governments-remain-central-to-fostering-competitiveness-and-innovation-in-the-space-economy-as-private-investment-grows.html" target="_blank" rel="noopener">nearly 60</a>, counted by the OECD in 2025</td></tr>
<tr><td>Launches to orbit since 2020 that left from a country whose law is here</td><td>%(cov)d%%</td><td>100%%</td></tr>
<tr><td>Space agreements between two countries</td><td>%(two)d</td><td><a href="https://explorers.larc.nasa.gov/2023ESE/pdf_files/3_International%%20Participation_Kuhl.pdf" target="_blank" rel="noopener">over 700</a> for NASA alone, in 2023</td></tr>
<tr><td>Court rulings, arbitrations, votes and settlements</td><td>%(ju)d</td><td>no count exists</td></tr></table>
<h5>What the list covers</h5>
<p>Every world treaty on space. The main space law of each country that has one, and drafts from %(nd)d more. The main laws on mining, radio and orbits, crews, damage, weapons, exports, launch land, public money and pictures taken from orbit.</p>
<h5>What has only a few examples</h5>
<p>Some kinds of law exist in the hundreds, and most of them say much the same thing. For these the list shows a few typical ones and does not try to be complete: agreements between two countries, court cases, contracts, laws of American states, and the detailed rules that sit under a main law.</p>
<h5>What was left out</h5>
<p>Ordinary broadcasting and telephone laws, yearly budgets, and acts that only approve a treaty. Chile, Iran, Iraq, Kuwait, Lithuania and Qatar are reported to have space laws or decrees that could not be checked, so they are left out too.</p>
<h5>What most of them do</h5>
<p>Of the %(n)d entries, %(gov)d are <i>gatekeeping</i>: they mainly decide who may reach, own, use or arm space, and on whose terms. Four more are <i>double-edged</i>: they protect in one part and open a door in another. Together that is %(pboth)d in every 100. Another %(pro)d mainly protect people, places or the shared use of space, and %(adm)d set up an agency, a register or a way of working. This sorting is a judgement made for this map, and two careful people could place some entries differently.</p>
<h5>How to read the marks in the network</h5>
<p>A solid outline means the law was in force, decided, agreed or already ended on %(asof)s. A dashed outline means it was still pending on that date: proposed, under discussion, or signed and waiting to take effect. There are %(pend)d of those.</p>""" % {"asof": LASOF, "pend": LPEND, "lall": LALL, "nd": len(LCD), "two": len(TWO), "ju": LFORM["ju"], "cov": int(PCOV), "pboth": round(100.0 * (LEFF["gov"] + 4) / NLAW), "n": NLAW, "gov": LEFF["gov"], "pro": LEFF["pro"], "adm": LEFF["adm"]}
assert LEFF["two"] == 4 and LPEND == 11
LAW["asof"] = LASOF
LAW["scope"] = SCOPE
print("scope: countries", len(LC), "covered", round(PCOV, 2), dict(LEFF), dict(LFORM))
print("laws", NLAW, "places", len(LPT), "ties", NTIE, "bodies", len(LA2.BOD), dict(LST))

# words that must not appear
ALLTEXT = " ".join([f["sum"] + " " + f["bridge"] + " " + f["rec"] + " " + f["kick"] + " " + f["title"] + " " + " ".join(s["t"] + " " + s["cap"] for s in f["steps"]) for f in FLOWS] + [e["html"] + " " + e["kick"] + " " + e["title"] for e in ES.CRIT] + [x for a, b, rows in MO.SECTIONS for x in [a, b] + [y for r0 in rows for y in r0[:3]]]
                   + [e["d"] + " " + e["inside"] + " " + e["n"] for e in EX] + [p["d"] + " " + p.get("role", "") for p in PLAYERS] + [how for l in OG.LINKS.values() for _, how in l] + list(RC.GLOSS.values()) + [x[1] for x in HL.H] + [x[5] for x in HL.X] + [o.get("note", "") for o in SP] + [x["n"] + " " + x["t"] + " " + " ".join(z[1] for z in x["rel"]) for x in LA2.L] + [b[0] + " " + b[1] for b in LA2.BOD.values()] + list(LA2.WHY.values()) + [" ".join(z) for z in LA2.EDGE.values()] + [f[1] + " " + f[2] for f in LA2.FAM] + [SCOPE] + [" ".join(z[1:]) for z in LA2.FORM + LA2.BRANCH + LA2.EFFECT + LA2.ROLE] + [o["d"] for o in IND + NST["rows"] + LSTS["rows"]] + [t[1] + " " + t[2] for t in TYPES] + KD.FAM)
PLAIN = re.sub(r"<[^>]+>", " ", ALLTEXT)
for bad in ["middlem", " dearer", " dear ", "spiral", " I ", " my ", " our ", " we ", " We ", " Our ", "\u2014", "Welcome to Your Galaxy", "genuinely", "straightforward", "delve", "tapestry", "landscape", "crucial", "testament", "It's worth noting",
            "not just", "Not just", "isn't just", "more than just", " realm", "navigate", "underscore", "pivotal", "investigat" + "ive", " his own ", "mankind's", "manned"]:
    assert bad not in PLAIN, "banned: " + bad + " | " + PLAIN[max(0, PLAIN.index(bad) - 80):PLAIN.index(bad) + 80]
NWORDS = len(PLAIN.split())
print("words", NWORDS)

# ---------------------------------------------------------------- pages
ntop = sum(p["top"] for p in PLAYERS); nsm = sum(p["sm"] for p in PLAYERS)
bytype = collections.Counter(p["t"] for p in PLAYERS); toptype = collections.Counter(p["t"] for p in PLAYERS if p["top"])
byreg = collections.Counter(p["r"] for p in PLAYERS); REGNAME = {r["k"]: r["n"] for r in REG}
pct = lambda x, n: "%d per cent" % round(100.0 * x / n)
V3 = {"dt3_of": "{:,}".format(DT3["of"]), "dt3_f": "{:,}".format(DT3["found"]), "dt3_p": round(100 * DT3["found"] / DT3["of"]), "n3_fr": NM3["dF"], "n3_cn": NM3["dK"], "n3_jp": NM3["dJ"] + NM3["dR"], "n3_es": NM3["dP"] + NM3["dT"], "n3_be": NM3["dB"], "n3_us": NM3["U"] + NM3["S"], "n3_drop": len(DROP3), "n_small": MOR3["small"],
      "nf_all": "{:,}".format(sum(1 for p in PTS if "P:" + p[2] in FACN) + sum(1 for p in PLAYERS if "K:" + p["k"] in FACN)), **{"nf_" + k: "{:,}".format(v) for k, v in FACC.items()}}   # the numbers of the fifth round, for the Method page
import coverage as CO
CV = CO.measure({p[2] for p in PTS} | DROP3 | {p["n"] for p in PLAYERS}, LA, MO.BUDGET, MO.SHARED, MO.NASA, len(RINGS)); CVM = round(100 * CV["maj"] / CV["majn"]); CVF = sum(t["found"] for t in LSC["tests"]); CVN = sum(t["of"] for t in LSC["tests"]); CVA = 5 * round(20 * CVF / CVN); CVT = round((len(PTS) + NORG) / (CVF / CVN), -2)
DT = json.load(open(DATA + "more2.json", encoding="utf-8"))["test"]   # the harder test: of the names in the national directories, how many were here before any directory was added
CVA2T = int(round((len(PTS) + NORG - NDIR3) / (DT3["found"] / DT3["of"]), -3)); CVA2 = 5 * round(20 * (len(PTS) + NORG) / CVA2T)
CVT = int(CVT); assert CV["maj"] == CV["majn"], CV["miss"]
assert {x[1][1:] for x in json.load(open(DATA + "coverage.json", encoding="utf-8"))["rows"] if x[1][:1] == "@"} <= {p[2] for p in PORTS}
CVNOT = "; ".join(CV["not"][:-1]) + "; and " + CV["not"][-1]
print("coverage: major %d of %d, New Space Tracker %d of %d, Space Atlas %d, tests %d of %d, whole industry about %d, share %d%%" % (CV["maj"], CV["majn"], CV["all"], CV["dall"], LSC["atlas"]["in"], CVF, CVN, CVT, CVA))
NALLC = len({p[5] for p in PTS} | {p["c"] for p in PLAYERS})
PARTDESC = ["Level 1 is the international bodies.", "Level 2 is the space agencies that pay, and the centres they run.", "Level 3 is the builders, with their factories.",
            "Level 4 is the ground: crew training, the journey to the pad, the launch sites, and the control rooms, antennas and landing grounds.",
            "Three chapters then follow what runs through all four levels: the money, the contracts and the law. The last chapter puts everything together."]
# ---------------------------------------------------------------- the share of launch sites people were moved from
SPNAMES = {o["n"] for o in SP}; MV = C.MOVED
for m in MV: assert m[0] in SPNAMES, m[0]
NOTLAND = {"Sea Launch platform, Pacific", "Yellow Sea launch area (China)", "Air launch, Pacific off California", "Air launch, Atlantic off Florida", "San Marco platform, off Kenya", "South China Sea launch area (China)",
           "Submarine launch, Barents Sea", "Air launch, off the Canary Islands", "Sea launch area off Jiangsu (China)"}
RN = {r[3]: r[2] for r in D["rings"]}; assert NOTLAND <= set(RN)
LANDR = {k: v for k, v in RN.items() if k not in NOTLAND}; MVR = {m[1] for m in MV if m[1]}; assert MVR <= set(LANDR), MVR - set(LANDR)
assert len(LANDR) == 29 and len(MVR) == 11 and round(100 * len(MVR) / len(LANDR)) == 38 and sum(RN[k] for k in MVR) / sum(RN.values()) > 0.5
assert len(MV) == len({m[0] for m in MV}) == 21 and round(100 * len(MV) / len(SP)) == 9
rows_mv = "".join('<tr><td><b>%s</b>%s<div class="mute">%s</div></td><td><a href="%s" target="_blank" rel="noopener">%s</a></td></tr>' % (H.escape(m[0]), " *" if m[1] else "", H.escape(m[2]), H.escape(m[4]), H.escape(m[3])) for m in MV)
ABOUT = """
<h2>About This Map</h2>

<p class="big">This is a map of who runs the space industry: every launch on the public calendar, every spaceport, and the agencies, companies and people behind them. A story map, opened with the Story map button at the bottom of the screen, explains how the industry is put together from the top down, and then follows its money, its contracts and its law.</p>

<p>It covers the whole industry apart from satellites: everything that sends people and machines to space stations, the Moon, the planets and the asteroids. The launch calendar and the spaceports are complete, so they include flights that carry satellites. It is written for a reader who has never been taught any of this, and terms are explained where they first appear.</p>


<p><b>How much of the industry is mapped.</b> Not counting satellites, the map has every major organisation and launch site named by four outside lists. It also has every organisation on the two largest open directories of the industry, on five smaller lists and on twenty-one national and regional lists that could be confirmed and placed. No one has a full list of the whole industry. On two international lists that had not been used to make the map, at least %(cva)d per cent of the organisations were already here. The small firms that sell parts and services in one country are harder to find. By the strictest test, the map has about %(cva2)d per cent of everything. The Method page shows how this was counted.</p>

<p><b>What an entry says.</b> Clicking a dot opens a card. It gives what the body does, where it is and, where a public record has it, the year it was founded, who owns it, its staff and revenue, who backs it, the money it has had from NASA, other American agencies and the European Union, its lobbying in the United States, and the rockets, engines and spacecraft it has built or flown. Most small firms have only a few of these. A missing line means that no record was found. It does not mean that the figure is zero. <i>Size</i> and <i>Influence</i> are counts made for this map from those figures, and are shown only where enough of them are known.</p>


<h3>The Main Map</h3>

<p><b>Upcoming launches.</b> The box on the right lists every flight on the public launch calendar, soonest first: %(nlau)d when this map was built. Each tab carries a date. Where no launch day has been announced, the date is the last day of the month, quarter or year the calendar gives, and the tab says so. <i>Moon and planets</i> shows the %(nby)d flights that leave Earth orbit. The %(nhl)d headliners are highlighted, each with a line on what it is. <i>Military</i> and <i>Secret</i> pick out flights for armed forces and for spy agencies. Hovering over a button says what it covers. Clicking a launch takes the map in close to its spaceport. The − button pulls the box up out of the way.</p>

<p><b>Organisations and people.</b> One layer holds %(npos)s organisations in %(nallc)d countries and territories, and %(nppl)d people. The organisations are sorted into %(ngr)d kinds under five headings, and people have a sixth. Each heading has its own colour: %(famlist)s. The kinds run from space agencies and rocket builders to law firms, insurers, trade unions, news outlets and the residents who oppose launch sites. Each organisation is drawn once. A larger dot marks one of the %(norg)d main bodies, those with a part in the story map or a large share of the money and the building. The hollow rings are people: the heads of the agencies and companies, and the crews of Artemis II and Artemis III. Each stands beside the body they lead or work for and keeps the same place at every zoom.</p>

<p><b>The cards.</b> Clicking any mark opens its card in the middle of the screen, and the map moves so that the place shows above it. The card says what the body does, where it is and where the entry comes from, and whether its dot stands at the building, on the street, only in the town, or only in the country. A main body's card also lists its people, the largest sums it is paid, the laws it is tied to, and the bodies it pays, owns or controls, with a line on the map to each while the card is open. Where several organisations stand on the same spot, clicking it opens a list of them. Clicking a country opens a card that says in words whether it has signed up to either Moon programme, what its government spent on space in 2025 and whether it is bound by the Outer Space Treaty, with a list of everything in it.</p>

<p><b>Switching things on and off.</b> The <i>On the map</i> box lists the layers. Every spaceport, the rings where rockets leave from, and the organisations and people are on when the map opens. The space laws are off. Under <i>Organisations and people</i>, clicking a heading hides or shows all its kinds, clicking a kind hides or shows that one, and double-clicking a kind shows only that one. <i>Show only the largest bodies and people</i> hides the small dots and %(nsm)d of the main bodies. <i>Show only the bodies with the most weight</i> leaves %(ntop)d bodies and people. Lines between places are drawn in the story map, on the slides they belong to, and not on the main map.</p>

<p><b>Finding things.</b> The search box at the top left finds an organisation, person, country, spaceport, launch, law or chapter, and the index below it lists every organisation and person by name. Place names are switched on and off beside the Flat map button in the basemap box. The library of guides fills the left side beneath the title box.</p>


<h3>Space Law</h3>

<p>The three buttons at the top of the map open the law list, the law network and the money list.</p>

<p><b>Space law</b> is a list of %(nlaw)d treaties, laws, rules, orders and court rulings, grouped by subject. The <i>Scope</i> section at the top sets each part of the field that can be counted beside the best outside count, and says what is here in full, what has only a few examples and what is left out. The filters on the left are the same as the network's, and the number of laws that match is shown above the list. Clicking a title opens its page in the middle of the screen, and the map behind it moves so that the place where the law was made shows above the box. The page says in plain words what the text does and why it was made, how it connects to other laws, and who made it, works under it or lobbied on it. The find box takes a name, a country or a year. The arrows at the top go back and forward.</p>

<p><b>Law network</b> draws how the laws connect. Three buttons choose what it shows. <i>Legal instruments</i> shows the laws and the ties between them. <i>Responsible bodies</i> shows the %(nbod)d bodies behind the laws, joined where they share one, with a thicker line for more. <i>Both</i> puts them together. Hovering over a mark lights up everything it is tied to, and clicking opens its page. Scroll to zoom in and out, and more names appear as you zoom in.</p>

<p>The filters on the left of the network sort the laws by subject (the colour of the mark), type of instrument (its shape), branch of power (the colour of its outline), level, status (a dashed outline means the law was still pending on %(lasof)s), year, what the law does, and whether a body is tied to it. The bodies are sorted by role (the colour of the circle). Clicking a line hides or shows it, and double-clicking shows only that one. The numbers change as the filters do. No law is rated as good or bad.</p>

<p>To see all the laws on the map at once, tick <i>Space laws</i> in the <i>On the map</i> box.</p>


<h3>Money and Contracts</h3>

<p>The <i>Money and contracts</i> button opens %(nmon)d amounts in %(nmsec)d lists: NASA's largest contracts, launches for the American military, Europe's support for its rockets, orders for Moon cars and mining, every American federal contract by company, what the companies took in and lost, and what each government spent in 2025. The lists are folded when the box opens, and clicking a heading opens one. Each amount links to its source, and clicking a name opens that body's card.</p>


<h3>The Two Launch Site Layers</h3>

<p>Both are on when the map opens, and they answer different questions.</p>

<p><b>Every spaceport in the world</b> draws an upward marker at all %(nsp)d launch sites on the public record. They include sites that have never reached orbit, sites that are planned and sites that have closed, and the marker's colour says which. Clicking a marker lists the launches booked from it.</p>

<p><b>Where rockets leave from</b> draws a ring around the %(nrings)d of those sites that have put something into orbit. A bigger ring means more launches since 1957, so the rings show where spaceflight has happened and how much.</p>

<p>While the story map is open, each slide draws only the layers it is about, and the ticks in the <i>On the map</i> box show which those are. Ticking or unticking a layer there takes effect at once and lasts until the story is closed.</p>


<h3>The Story Map</h3>

<p>The Story map button at the bottom of the screen opens a rundown of the industry in %(nsl)d slides. The industry is stacked in four levels. %(parts)s</p>

<p>Each chapter opens with a box holding a one-line recap of the chapter before and the new chapter's introduction. The box fades as the slides begin, and each slide's text appears in the panel on the right. The buttons along the bottom play or pause, move one slide forward or back, switch chapters, change the reading speed and show or hide the slide text. Words with a dotted underline are defined when you hover over them. After the last slide, the forward button opens a closing box that leads back to the main map or to the start. The &times; on the control bar leaves the story at any point.</p>

<p>Three slides shade countries: the two Moon groups, government spending and the treaty of 1967. Hovering over a country gives its figure or its group.</p>


<h3>Hearing the Story Read Aloud</h3>

<p>The <i>Read aloud</i> control appears at the top of the screen once the story map is open. It reads each chapter introduction and each slide in turn, and moves to the next when it finishes. With a guide from the reference library open over the story, it reads the guide instead. <i>Female</i> and <i>Male</i> choose the voice. The voices are the ones built into the reader's own browser and device, so they differ from one computer or phone to another.</p>


<h3>The Reference Library</h3>

<p>The Reference Library of %(ness)d guides sits under the title box. Each makes one criticism of the industry: what the launch calendar hides, who pays for the Moon landers and who keeps them, the people moved for rocket ranges, the race for the Moon's south pole, what launches do to air, land and water, who gets hurt, who controls the industry, and who space is for. Each ends with its sources.</p>

<p class="mute">The Method section explains how slides are sourced, where the data comes from and what is not covered.</p>
""" % {"nsl": nslides, "parts": " ".join(PARTDESC), "norg": NORG, "nppl": NPPL, "nrings": len(RINGS), "nex": len(EX), "nsm": nsm, "ntop": ntop, "ness": len(ES.ESSAYS), "nposf": "{:,}".format(len(PTS) + NORG), "cva": CVA, "cva2": CVA2, "cva2t": "{:,}".format(CVA2T), "dt_of": "{:,}".format(DT["of"]), "dt_f": "{:,}".format(DT["found"]), "dt_p": round(100 * DT["found"] / DT["of"]), "ndir": "{:,}".format(NDIR), **V3, "dirlist": DIRL, "nm_drop": MOR2["dropped"], "nm_TEF": "{:,}".format(NM2["T"] + NM2["E"] + NM2["F"]), **{"nm_" + k: "{:,}".format(v) for k, v in NM2.items()}, "cvt": "{:,}".format(CVT), "cvnot": CVNOT, "nnst": NNST, "cvf": CVF, "cvn": CVN, **{"ls_" + k: "{:,}".format(v) for k, v in NLS.items()}, **{"la_" + k: "{:,}".format(v) for k, v in LSC["atlas"].items()}, **{"li_" + k: "{:,}".format(v) for k, v in LSC["iaf"].items()}, "ls_small": NLS["X"] + NLS["B"], "ls_rest": "{:,}".format(sum(NLS[k] for k in "XBILU")), **{"cv_" + k: ("{:,}".format(v) if k in ("all", "dall", "dsize") else v) for k, v in CV.items()}, "ngr": len(TYPES) - 1, "famlist": "; ".join(f.lower() for f in KD.FAM), "nallc": NALLC, "lasof": LASOF, "nsame": len(AU.SAME), "nsats": len(AU.SATS), "npos": "{:,}".format(len(PTS) + NORG), "nposb": "{:,}".format(PRC["b"]), "nposs": PRC["s"], "npost": "{:,}".format(PRC["t"]), "nposc": PRC["c"], "nwd": NWD, "npt": len(PTS), "nj": NJ, "nadd": NADD, "nsp": len(SP), "nlau": len(LA["rows"]), "nhl": NHL, "nby": len(BYR), "nlaw": NLAW, "nfam": len(LA2.FAM), "nbod": len(LA2.BOD), "nmon": MO.NROWS, "nmsec": len(MO.SECTIONS)}

ALLT = collections.Counter(TYPES[p[6]][0] for p in PTS) + bytype; ALLN = len(PTS) + len(PLAYERS); assert sum(ALLT.values()) == ALLN and all(ALLT[t[0]] for t in TYPES)
rows_type = "".join('<tr><td colspan="3"><b>%s</b></td></tr>' % H.escape(f) + "".join("<tr><td>%s</td><td>%d</td><td>%d</td></tr>" % (H.escape(t[1]), ALLT[t[0]], bytype[t[0]]) for t in TYPES if t[3] == i) for i, f in enumerate(KD.FAM))
WDASOF = "%d %s %s" % (int(WD["asof"][8:]), {"12": "December", "01": "January"}[WD["asof"][5:7]], WD["asof"][:4])
REGX = {"French Guiana": CTY["Brazil"]["r"], "Macau": CTY["China"]["r"]}
allreg = byreg + collections.Counter(CTY[p[5]]["r"] if p[5] in CTY else REGX[p[5]] for p in PTS); assert sum(allreg.values()) == ALLN, (sum(allreg.values()), ALLN)
rows_reg = "".join("<tr><td>%s</td><td>%d (%s)</td></tr>" % (REGNAME[k], v, pct(v, ALLN) if 200 * v >= ALLN else "under 1 per cent") for k, v in allreg.most_common())
NUS = sum(p[5] == "United States" for p in PTS) + sum(p["c"] == "United States" for p in PLAYERS if p["t"] != "ppl")
SERLIST = [("teams", "countries in both lists are shaded with the second group"), ("budget", "the European Union and the shared European agencies are in the source and have no country to shade"), ("ost", "")]
li_ser = "".join("<li><b>%s</b> (%s): %d countries%s.</li>" % (H.escape(SER[k]["label"]), H.escape(SER[k]["srcname"]), len(SER[k]["v"]), ("; " + t) if t else "") for k, t in SERLIST)
METHOD = """
<h2>What the Map Shows</h2>

<p>The map covers the space industry, apart from satellites. It has a calendar of upcoming launches, a layer of %(npos)s organisations and %(nppl)d people, every spaceport in the world, rings marking the sites that have reached orbit, a list of space law with its network, a list of money and contracts, a library of guides, and a story map. The map was built on %(built)s.</p>


<h2 id="cover">How Much of the Industry Is Mapped</h2>

<p>No one has a full list of the space industry, so its size can only be judged from lists made by others. These measures were taken on %(built)s. All leave satellites out.</p>

<table class="cov">
<tr><th>What was measured</th><th>On the map</th><th>On the list</th><th>Share</th></tr>
<tr><td><b>Major organisations and launch sites</b><div class="mute">Everything named by four outside lists.</div></td><td>%(cv_maj)d</td><td>%(cv_majn)d</td><td><b>100 per cent</b></td></tr>
<tr><td><b>New Space Tracker</b><div class="mute">An open directory. Those that could be confirmed and placed.</div></td><td>%(cv_all)s</td><td>%(cv_dall)s</td><td><b>100 per cent</b></td></tr>
<tr><td><b>Space Atlas</b><div class="mute">The largest open directory.</div></td><td>%(la_in)s</td><td>%(la_in)s</td><td><b>100 per cent</b></td></tr>
<tr><td><b>Members of the International Astronautical Federation</b></td><td>%(li_in)s</td><td>%(li_in)s</td><td><b>100 per cent</b></td></tr>
<tr><td><b>Fourteen national and regional lists</b><div class="mute">Those that do more than satellites. The member list of the Space Industry Association of Australia is not in this count.</div></td><td>%(dt_of)s</td><td>%(dt_of)s</td><td><b>100 per cent</b></td></tr>
<tr><td><b>Six more, for France, China, Japan, Spain and Flanders</b><div class="mute">Those that do more than satellites.</div></td><td>%(dt3_of)s</td><td>%(dt3_of)s</td><td><b>100 per cent</b></td></tr>
<tr><td><b>Two international lists not used to make the map</b><div class="mute">The test for bodies known outside their own country.</div></td><td>%(cvf)d</td><td>%(cvn)d</td><td><b>%(cva)d per cent</b></td></tr>
<tr><td><b>The whole industry, down to small local suppliers</b><div class="mute">An estimate, from how few of the names on the last six country lists were here before those lists were added.</div></td><td>%(nposf)s</td><td>about %(cva2t)s</td><td><b>about %(cva2)d per cent</b></td></tr>
</table>

<p><b>Major.</b> Anything named by one of four outside lists counts as major: the %(cv_sites)d launch sites in the satellite catalogue that have reached orbit; the space agency, or the office that does its work, of each government and shared body that spent 100 million dollars or more on space in 2025; the %(cv_nlp)d organisations with a flight on the public launch calendar; and the %(cv_nco)d holders of the NASA contracts listed on this map. A body on several lists is counted once. Qatar spent more than 100 million dollars and is not counted, because it has no space agency and its money goes to a satellite company. Two contract holders are on the map through the company that bought them or the centre they run.</p>

<p><b>New Space Tracker.</b> The <a href="https://newspacetracker.com/" target="_blank" rel="noopener">New Space Tracker</a> lists %(cv_dsize)s space organisations in its file of 7 October 2026, shared under the Creative Commons Attribution 4.0 licence. Each was compared with the map, and %(nnst)d that were missing were added. %(cv_dsat)s were left out because they only make, run or use satellites and the data and signals they carry. %(cv_ddup)d are a second entry for a body, or a product or branch of one, and were counted once. %(cv_dnot)d were left out for other reasons: %(cvnot)s.</p>

<p><b>Space Atlas.</b> <a href="https://spaceatlas.space/open-data" target="_blank" rel="noopener">Space Atlas</a> lists %(la_size)s space organisations in its open file of 1 January 2027, under the same licence. It reaches further than the first directory, into observatories, university groups, student rocket teams, museums, societies and podcasts. %(la_here)s of its entries were on the map already under some name, and %(ls_P)s were added. %(la_sat)s were left out because they deal only with satellites, by the Atlas's own labels or by what is known of them. That group takes in student teams that build small satellites and makers of satellite navigation receivers. %(la_not)s were left out because no space work by them could be confirmed.</p>

<p><b>The smaller lists.</b> The <a href="https://www.iafastro.org/membership/all-members/" target="_blank" rel="noopener">International Astronautical Federation</a> shows %(li_size)s members, and %(ls_I)s were added. <a href="https://spacenexus.us/datasets" target="_blank" rel="noopener">SpaceNexus</a> and <a href="https://www.spacebandits.io/data" target="_blank" rel="noopener">Space Bandits</a>, two open lists of companies, gave %(ls_small)d. The list of small rockets kept by <a href="https://www.newspace.im/launchers" target="_blank" rel="noopener">NewSpace Index</a> gave %(ls_L)s, most of them projects that have ended. The <a href="https://www.usaspending.gov/" target="_blank" rel="noopener">spending records of the United States government</a> gave %(ls_U)s, taken by hand from the 700 payees that NASA awarded most between October 2023 and September 2026. Power companies, office suppliers and others with no space work of their own were not taken from that list, so it is not counted as complete.</p>

<p><b>Project records.</b> Three records of who works on space projects were added in January 2027. <a href="https://techport.nasa.gov/" target="_blank" rel="noopener">TechPort</a>, NASA's record of its technology projects, gave %(nm_T)s organisations. <a href="https://cordis.europa.eu/" target="_blank" rel="noopener">CORDIS</a>, the European Union's record of the research it has paid for since 2007, gave %(nm_E)s. <a href="https://www.factoriesinspace.com/" target="_blank" rel="noopener">Factories in Space</a>, a list of plans to make things in orbit and mine the Moon, gave %(nm_F)s. Projects about aircraft, the Earth's weather or satellites alone were left out. Many of these bodies did one space project and mostly do other work, and the card says which project.</p>

<p><b>National directories.</b> Fourteen lists were then added: %(dirlist)s. Together they gave %(ndir)s organisations. Firms that the lists describe as working only on satellites were left out. Some of these books are several years old, and a few of the firms may have changed name or closed since.</p>

<p><b>The second round of countries.</b> On 2 January 2027 more lists were read. The French space agency's <a href="https://cnes.fr/entreprises/catalogue-industrie-spatiale" target="_blank" rel="noopener">catalogue of the space industry</a> gave %(n3_fr)d organisations. The <a href="https://www.cww.net.cn/article?id=611299" target="_blank" rel="noopener">271 members of China's commercial space consortium</a>, published in July 2026, gave %(n3_cn)d. Their English names are this map's own where the firm gives none. The <a href="https://aerospacebiz.jaxa.jp/japanese-space-industry/" target="_blank" rel="noopener">catalogue of the Japan Aerospace Exploration Agency</a> and a <a href="https://sorabatake.jp/en/" target="_blank" rel="noopener">survey of Japanese companies by Sorabatake</a> gave %(n3_jp)d. A <a href="https://www.ehu.eus/aula-espazio/master/directorio_v6.pdf" target="_blank" rel="noopener">Spanish directory of 2014</a> and the 2024 yearbook of the Spanish trade body TEDAE gave %(n3_es)d, and the members of Flemish Space Industry %(n3_be)d. The yearbook is not in the count above. For the United States, %(n3_us)d machine shops, laboratories and small firms were taken from NASA's own payments: those with space contracts worth 100,000 dollars or more in all, those with three or more of them, and those that won a NASA research award for small businesses since 2010. Firms that work only on satellites or aircraft were left out.</p>

<p><b>The international test.</b> The map was tested on two lists that had played no part in it, <a href="https://satbase.com/companies" target="_blank" rel="noopener">SatBase</a> and <a href="https://spaceidb.com/companies" target="_blank" rel="noopener">SpaceIDB</a>. Without their satellite firms they name %(cvn)d organisations, and %(cvf)d of these were already here. The test was made before the project records and directories were added, so the share can only have risen since.</p>

<p><b>The whole industry.</b> Lists like those hold companies that are known abroad. The country lists reach down to machine shops, software houses, consultants and university groups. Of the %(dt3_of)s names on the last six, %(dt3_f)s were on the map before those lists were added, or %(dt3_p)d per cent. An earlier test on thirteen lists gave %(dt_p)d per cent, %(dt_f)s of %(dt_of)s. If the same is true everywhere, the whole industry is about %(cva2t)s organisations and the map now has about %(cva2)d per cent of them. The share has hardly moved since the last count, because China's list showed that more was missing there than had been thought. This is a rough figure. It depends on where the industry ends: a count for the British government found 1,907 organisations doing some space work in the United Kingdom alone in 2022 and 2023, satellites included. What is missing is mostly small suppliers in China, South Korea, Russia, Spain and the United States. About 300 South Korean companies worked on the Nuri rocket, and no list of them was found.</p>


<h2>How Slides Are Sourced</h2>

<p>Every slide that states a fact names one source, linked beneath it, and each chapter lists further reading. The agencies' and builders' own pages are used wherever they say who does what and where: NASA, the European, French and Indian agencies, Blue Origin, ArianeGroup and Mitsubishi Heavy Industries. Wikipedia is used for lists, such as NASA's centres, antenna sites and launch sites. News reports fill the gaps, and carry most of the chapters on money and contracts.</p>

<p><b>People.</b> The %(nppl)d people on the map are the heads of the bodies the story names and the crews of Artemis II and Artemis III. Each post was checked in December 2026 against a source dated 2025 or 2026, linked on the person's card. Posts change, and a card is only as current as its source. Heads of bodies whose current holder could not be confirmed from a dated source were left out.</p>

<p><b>The two Moon groups.</b> The countries shaded on the slide The Two Moon Groups are the 79 signatories of the Artemis Accords and the 13 members of the International Lunar Research Station, as listed by Wikipedia on 30 December 2026. The four countries in both lists are shaded with the second group, and hovering over them says so. China's own count of 17 includes international organisations.</p>

<p><b>Counts made for this map.</b> Launches by year and by site were counted from the public satellite catalogue as published by CelesTrak on %(asof)s. The catalogue is the United States Space Force's record of tracked objects. The figures for flights leaving Earth orbit were counted from the launch calendar stored in this page, by the rule given below.</p>

<p><b>Statements of common knowledge.</b> Some background facts are stated without their own link because they are matters of public record: the sites and centres of the agencies; the antenna sites and control rooms of NASA, the European Space Agency, China, Russia, Japan and India; where crews train; where craft and samples come down and are kept; who builds which rocket, engine, capsule and probe; who owns which launch site; and the head-office cities and descriptions of the organisations on the map. Readers who rely on any of these should check them.</p>


<h2>The Country Data</h2>

<p>Three slides shade countries from a full list. Every country in the source is shaded; nothing is filtered.</p>

<ul>%(li_ser)s</ul>


<h2>Organisations and People</h2>

<p>The layer holds %(npos)s organisations and %(nppl)d people. The organisations come from the places below.</p>

<p><b>Chosen for the story: %(norg)d.</b> These are the main bodies, drawn as larger dots: the bodies on each of the story's levels, the largest contractors, the main regulators, and the factories, centres and antennas they run. The lines drawn from a body's card show what it pays for, owns or controls, and each is described on the card. Several builders of planetary craft come from Jane's directory, among them the Jet Propulsion Laboratory, the Lavochkin Association and the Institute of Space and Astronautical Science, with their descriptions brought up to date.</p>

<p><b>Jane's directory: %(nj)d.</b> These are listed in Jane's Space Systems and Industry 2010-2011, a trade directory. Its pages were read by machine and the names, towns and countries picked out by hand. Plants and offices with their own listing have their own dot. Bodies listed only for making, running or selling satellites were not taken. Some pages could not be read, mainly part of the American section from JAXA to L-3, and a part of the Japanese one, so some bodies will be missing. Where a firm is known to have closed, merged or changed its name, its description says so; other changes since 2011 may not be noted.</p>

<p><b>Wikidata: %(nwd)d.</b> These were read from Wikidata on %(wdasof)s through its public query service. Its data is in the public domain under the Creative Commons CC0 dedication. An entry was taken if Wikidata gives it a position and records it as any of the following: a space agency; a launch service provider; a space company; an organisation whose industry is the space industry; a maker whose products include a launch vehicle; or an aerospace manufacturer whose industry is the space industry. %(wdnolabel)d items were left out because Wikidata holds no English name for them. The record is made by volunteers and is uneven: %(wdus)d of the entries are in the United States, and most countries have a handful. The founding years are Wikidata's and are not checked here.</p>

<p><b>Added for this map: %(nadd)d.</b> These are bodies the other sources lack. They include newer rocket firms and suppliers, universities, museums, laboratories, military commands, investors and insurers. In January 2027, 210 more were added: law firms, space law schools, policy institutes, critics and watchdogs, news outlets, ministries and regulators, standards bodies, trade unions, start-up programmes, trade fairs, transport, fuel suppliers, builders, training sites and sellers of flights and relics. Law firms were taken from the Chambers rankings and its yearly guide to space law, whose chapters are each written by a firm in that country, and from firms that publish a space practice page. Most of the other kinds have no public list, so those are a selection. Each card links to the body's own website or, where that could not be reached, to an encyclopedia or Wikidata page.</p>

<p><b>Space Atlas: %(ls_P)s. New Space Tracker: %(nnst)d. Smaller lists: %(ls_rest)s.</b> These come from the lists described above, and the card of each names its list. The lists give a town for most. Street addresses were then read from the bodies' own websites and from public registers: the United States spending records, the French company register, the British company register and the world register of legal entity identifiers. An address in a register that looked like a private home was not used, and the dot stands in the town. Where the lists disagreed about a town, or a body's own website or register entry showed another, the entry was corrected. None of the lists' descriptions are copied here.</p>

<p><b>Project records: %(nm_TEF)s. National directories: %(ndir)s.</b> These come from the records described above. Descriptions say only what the source says: how many projects and the title of one, or the subjects a directory gives. The projects gave a town or an address for most. %(nm_drop)d bodies in NASA's record had no place at all and could not be identified, and were left out.</p>

<p><b>Descriptions.</b> The short descriptions were written for this map from general knowledge of each body and, for those found through the lists, from the subjects the list gives. Where nothing more was known of a body, the card says only how the list labels it. They include those that replaced the labels in Wikidata. They are not separately sourced, and the link on a card leads to the body and not to proof of the description.</p>

<p><b>Kinds.</b> Every organisation is put in one of %(ngr)d kinds by what it mainly does. Many do several things, such as Boeing, which builds rocket stages, capsules and missiles, and another person might sort some of them differently. The six headings give the colours.</p>

<table class="cov">
<tr><th>Kind</th><th>On the map</th><th>Of these, main bodies and people</th></tr>
%(rows_type)s
</table>

<p><b>Where they are.</b> %(nus)s of the %(npos)s organisations are in the United States. That reflects the size of its industry and also the sources, which are fuller for the United States and Europe than for the rest of the world.</p>

<table class="cov">
<tr><th>Region</th><th>Organisations and people</th></tr>
%(rows_reg)s
</table>

<p><b>Positions.</b> Every position was checked in January 2027. An address, often from the body's own website, or a name was looked up in OpenStreetMap, in the United States Census Bureau's address finder, in the address services of France, Canada, Luxembourg, Switzerland, the Netherlands and the United Kingdom, in the places file of the Overture Maps Foundation, or in Wikidata. American addresses also came from the government's register of research awards to small businesses. Towns are from GeoNames. Of the %(npos)s organisations, %(nposb)s stand at their building or site, %(nposs)d on their street and %(npost)s only in their town, because no address could be confirmed. %(n_small)d of those are American firms of one or two people. Their registered address may be a home, so they are kept at the town on purpose. A group inside a university is often placed at the university, which may have more than one campus. For %(nposc)d only the country is known, and the dot stands at the capital. Each card says which. Where several organisations share one spot, one dot stands for all of them and a click lists them. People are drawn 32 metres from the body they lead, at every zoom. Address data is from OpenStreetMap contributors, under the Open Database Licence, from the Overture Maps Foundation, under the Community Data License Agreement, and from GeoNames, under the Creative Commons Attribution 4.0 licence.</p>

<p><b>The audit of January 2027.</b> The organisations were first collected in two separate lists, and some bodies, such as the Jet Propulsion Laboratory and NASA, were in both and showed twice. The lists were compared by name and position, and %(nsame)d repeats were merged. %(nsats)d firms that only make or run satellites were taken out, because satellites are outside this map. The two lists are now one layer with one set of kinds. %(n3_drop)d more second entries were found and removed on 2 January 2027.</p>

<h2>Facts on the Cards</h2>

<p>%(nf_all)s of the organisations have something beyond a description. Each was matched to the records below by name and country. For divisions of a large company, the sums for NASA, contracts and lobbying are those of the whole company, and the card says so. Staff, revenue, size and influence are left off a division unless they are its own. A match by name can be wrong, above all for short names.</p>

<p><b>American money.</b> <i>From NASA</i> is the sum of contracts and grants since October 2007 in <a href="https://www.usaspending.gov/" target="_blank" rel="noopener">USAspending.gov</a>, on %(nf_na)s cards. Space Act agreements, which are neither, are not in that record. <i>U.S. contracts</i> adds other agencies and counts only what the record codes as space vehicles, launches or space research. It is shown where it is larger than the sum from NASA. <i>Small-firm awards</i> are research awards to small businesses from all agencies, from the files of <a href="https://www.sbir.gov/" target="_blank" rel="noopener">SBIR.gov</a>, on %(nf_sb)s cards.</p>

<p><b>European money.</b> The European Union's payments are for the space projects in its <a href="https://cordis.europa.eu/" target="_blank" rel="noopener">CORDIS</a> record since 2007, on %(nf_eu)s cards. What the European Space Agency pays each firm was not found.</p>

<p><b>Staff, revenue, owners and shares.</b> These come from Wikidata, the French catalogue, the company files of <a href="https://spacenexus.us/datasets" target="_blank" rel="noopener">SpaceNexus</a> and Space Bandits, and, for small American firms, their last application for a research award. The year is given where the record has one, and some are old. Sums raised and the names of investors are from SpaceNexus, shared under the Creative Commons Attribution 4.0 licence, and each latest round links to its source. Investors named are those that led a round, not all who took part.</p>

<p><b>Lobbying.</b> Reports filed in 2025 under the American Lobbying Disclosure Act were searched at <a href="https://lda.gov/" target="_blank" rel="noopener">lda.gov</a> for NASA, spaceflight, spaceports, rockets, Artemis and the Moon. A company's sum covers all it lobbied on, not space alone, and was worked out for the largest companies only.</p>

<p><b>Rockets, engines and spacecraft.</b> These were counted from Jonathan McDowell's <a href="https://planet4589.org/space/gcat/" target="_blank" rel="noopener">General Catalog of Artificial Space Objects</a>, shared under the Creative Commons Attribution 4.0 licence. Launches to orbit include failures, and the older names of a maker are counted with its present one. Satellites are left out.</p>

<p><b>Size and influence.</b> Both are counts made for this map, not anyone's rating. Each part scores 1 to 5, and the total runs from 3 to 15. Resting the pointer on the figure shows the parts. Size is the average of the parts known, times three.</p>

<table class="cov">
<tr><th>Part</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr>
<tr><td>Size: launches of its rockets</td><td>1 to 4</td><td>5 or more</td><td>20 or more</td><td>100 or more</td><td>300 or more</td></tr>
<tr><td>Size: yearly revenue, dollars</td><td>less</td><td>10 million</td><td>100 million</td><td>1 billion</td><td>10 billion</td></tr>
<tr><td>Size: staff</td><td>less</td><td>50</td><td>500</td><td>5,000</td><td>50,000</td></tr>
<tr><td>Influence: American lobbying in 2025, dollars</td><td>none found</td><td>any</td><td>100,000</td><td>1 million</td><td>5 million</td></tr>
<tr><td>Influence: owners, bodies under it and backers</td><td>none found</td><td>1</td><td>2</td><td>5</td><td>10</td></tr>
<tr><td>Influence: American government contracts, dollars</td><td>none found</td><td>any</td><td>10 million</td><td>100 million</td><td>1 billion</td></tr>
</table>


<h2>Money and Contracts</h2>

<p><b>NASA's contracts.</b> USAspending.gov, the American government's public record, was searched on 30 December 2026 for the 60 largest NASA contracts with any order placed since October 2025. The amount is what has been committed since each contract began. All 60 are listed except %(nskip)d: %(nskip2)d for satellites and instruments that watch the Earth, its weather or its climate, and one for an aircraft. Work that NASA orders in many small pieces, such as cargo flights to the space station, appears in the record as separate orders and may be too small to reach this list. What each contract is for has been put into plain words from the description in the record.</p>

<p><b>All federal contracts, by company.</b> These totals come from the same record, by company name, for October 2007 to September 2026. They leave out grants, tax credits, secret contracts and work done for another contractor.</p>

<p><b>Governments.</b> The figures for %(nbud)d countries and two shared European bodies are estimates by the consultancy Novaspace for 2025, as listed by New Space Economy. They cover all government spending on space, civil and military, and include satellites, because the source does not separate them. China does not publish a total. Added together, the list comes to more than the 137 billion dollars that Novaspace gives for the world, because money that countries pay to the shared European bodies is counted in both places.</p>

<p><b>Companies.</b> Revenue and losses are for 2025 and come from the companies' own results or from reports of them. Blue Origin publishes no accounts, so its figure is as reported in the press. Sums in this map are in United States dollars of the year given unless another currency is named, and are rounded.</p>


<h2>Space Law</h2>

<p>The %(nlaw)d entries were chosen to cover every part of the field, from the five United Nations treaties to the state law that closes a beach in Texas. %(nin)d are in force, %(nrul)d are rulings, votes, settlements or other decisions, %(nsoft)d were agreed without being binding, %(ndr)d are drafts, %(nend)d have ended, one is still under discussion and one is signed but waiting for enough countries to ratify it. Each page links one source: the text itself or an official page where one could be reached, and otherwise an encyclopedia entry, a law firm's or news report, or the research guide of the Space Court Foundation, which lists national space laws by country.</p>

<p>The texts from 2025 and 2026 were looked up in December 2026 and January 2027. For older ones, background such as who was in office, what prompted a law and what followed is stated as a matter of public record and does not have a link of its own. None of this is legal advice.</p>

<p><b>How the laws are sorted.</b> Nothing here says whether a law is good or bad. Where a page reports an objection to a law, it says who objects and on what ground. The subject headings group the list so that it can be read. For the filters in the network, each law was also sorted by type of instrument, by the branch of power it came from, by level and by status, all of which follow from the text itself. Agreements between two countries count as international. European Union laws count as international and as the work of a legislature.</p>

<p>The filter <i>What the law does</i> is a judgement. <i>Gatekeeping</i> means the text mainly decides who may reach, own, use or arm space, and on whose terms: %(egov)d entries. <i>Protective</i> means it mainly shields people, places, other countries or the shared use of space: %(epro)d. <i>Administrative</i> means it mainly sets up an agency, a register, a partnership or a way of working: %(eadm)d. <i>Double-edged</i> is kept for four treaties that protect in one part and open a door in another: the Outer Space Treaty and the agreements on liability, registration and the Moon. The page of each says what both edges are. Two careful people could place some entries differently.</p>

<p><b>The network.</b> Each of the %(ntie)d lines between two laws is a tie described on the law's page, such as carrying out a treaty or cutting against it. The lines from a law to a body say that the body made it, decided it, enforces it, works under it or lobbied on it. Where the reason is not plain, the law's page gives it in a few words beside the name. Lobbies and campaign groups are tied only to laws they are on record as having spoken on. %(nfree)d laws are tied to no body shown. Most are the law of one country whose lawmakers made nothing else on the list; a few have many authors and no single one. In the view of responsible bodies, a line joins two bodies that are tied to at least one law in common. The position of a mark has no meaning beyond its subject.</p>

<p><b>On the map.</b> A law is placed where it was made: the parliament, ministry, court or agency. Texts of the United Nations are at its headquarters in New York or its offices in Vienna and Geneva. %(ncity)d of the %(nlpt)d places are set at the town because the exact building was not confirmed.</p>

<p><b>How much of the field it covers.</b> No one keeps a full count of space laws, so the map gives no single percentage. The <i>Scope</i> section sets each part that can be counted beside an outside count, as of %(lasof)s: the United Nations' own collection of national space laws for countries, the count of countries with space rules published by the OECD, and NASA's count of its own agreements with other countries. The share of launches is counted from the satellite catalogue. Court rulings have no outside count. The entries were compared country by country with the United Nations collection in January 2027, and laws that it had and this list lacked were added.</p>

<p><b>What is left out.</b> The list does not have every space law there is. National laws on broadcasting and telephones, acts that only approve a treaty, yearly budgets, most two-country cooperation agreements and most state laws that subsidise spaceports are not here. Chile, Iran, Iraq, Kuwait, Lithuania and Qatar are listed by the research guide as having space decrees or laws that could not be checked well enough to describe.</p>


<h2>The Rings and the Spaceports</h2>

<p>Each ring is one of the %(nrings)d launch sites named in the satellite catalogue, sized by the number of launches from it that placed at least one object in orbit since 1957. Hovering over a ring also gives its count since 2020. The spaceports and the rings are both on when the map opens.</p>

<p>The spaceport layer holds %(nsp)d launch sites. It merges five public lists: the list of rocket launch sites kept by Wikipedia; the launch locations in Launch Library 2; every item Wikidata records as a spaceport; the launch sites in the CelesTrak catalogue; and the American aviation regulator's list of spaceports. Entries within 25 kilometres of each other were treated as one site unless the lists clearly name two. Nothing in the five lists was left out.</p>

<p>The sites are put in four classes. <i>Launches to orbit since 2020</i> (%(s0)d) follows the satellite catalogue. <i>Open</i> (%(s1)d) means a source gives the site as active or it holds a current American licence. <i>Planned</i> (%(s2)d) covers sites announced, under construction, or finished with no launch. <i>Closed</i> (%(s3)d) covers the rest, including places for which no source gives a date. Fifteen planned sites are listed by their source without a position and are placed at the town, airport, island or region named.</p>


<h2>The Launch Calendar</h2>

<p>The calendar is Launch Library 2, a public database kept by The Space Devs, a group of volunteers. A copy of its %(nlib)d upcoming launches from 30 December 2026 is stored in this page, with %(nx)d missions added by hand from named sources. When the page is opened, the reader's browser asks Launch Library 2 for the current list and shows that instead, and keeps it for six hours. Every launch the database lists is shown, whatever it carries. Next Spaceflight, another public calendar, does not offer its list for reuse, so it is linked and not copied.</p>

<p><b>Dates.</b> The database gives every launch a date and says how exact it is. Where it is exact to the day or the minute, the tab shows that day. Where the database knows only the month, quarter, half-year or year, it stores the last day of that period, and the tab shows that date with the words <i>no day set</i>. Those dates are targets, and most will slip.</p>

<p><b>Moon and planets.</b> A launch is counted as leaving Earth orbit if it is bound for the Moon, a planet, an asteroid or a comet: %(nby)d of the %(nlau)d stored. Crewed flights that stay in Earth orbit, among them Artemis III, and space telescopes are not counted.</p>

<p><b>Military and secret.</b> The database files %(nmil)d of its stored flights under one heading, Government/Top Secret. They are split here by who the flight is for. <i>Secret</i> (%(nsec)d) holds those for a spy agency: the United States National Reconnaissance Office, whose flights are numbered NROL, and Japan's Cabinet Satellite Intelligence Center, whose craft are called IGS. <i>Military</i> (%(narm)d) holds the rest, booked for the armed forces of the United States, Germany, Japan and India. Some military flights also carry cargo that is not disclosed.</p>

<p><b>Headliners.</b> The %(nhl)d headliners were picked for this map. A launch is highlighted if it carries people or a craft built for them, goes to the Moon, a planet, an asteroid or a comet, carries a major telescope, is the first flight of a large new rocket, or is a first of its kind in business. The list takes in every future mission on the site When Rockets Fly.</p>


<h2>Launch Sites People Were Moved From</h2>

<p>No one publishes a count of this, so it was made for this map in December 2026. A site is counted if a source says that people living there, or using the land, were moved or bought out to make room for it or for the base it stands on, or to clear the ground under its rockets. Sales are counted with removals, because most governments paid something, and a buyer with the power to take the land is not making an ordinary offer.</p>

<p><b>The sites that have reached orbit.</b> There are %(nrings)d, and 9 of them are at sea, in the air or under water. Of the 29 on land, 11 are counted, which is 38 per cent. They are marked * below. Cape Canaveral and Kennedy Space Center are one site in the launch records and count once here. Together the 11 account for 55 per cent of all launches to orbit since 1957.</p>

<p><b>All %(nsp)d sites.</b> At least 21 are counted, which is 9 per cent. A Wikipedia article was found and searched for about 60 per cent of the sites, and the larger ones were also looked up in news and history sources in several languages.</p>

<p><b>Read both as minimums.</b> No record was found for the other sites, which is not the same as a record that nobody was moved. Most of the small and closed ones have almost nothing written about them, and nothing could be found either way for Baikonur, Xichang, Taiyuan or Vandenberg, which are among the busiest. Starbase is counted because most of the village was bought up. SpaceX says it put no pressure on the owners, and several of them have said otherwise. The source for Kapustin Yar is a newspaper that names no archive.</p>

<table class="cov">
<tr><th>Site and what happened</th><th>Source</th></tr>
%(rows_mv)s
</table>


<h2>The Reference Library</h2>

<p>The eight guides were written for this map in December 2026 and January 2027. Each makes the case for one criticism of the industry. They draw on government and court records, studies, polls and news reports, which are listed at the end of each. A few statements in them, such as the findings on the two space shuttle accidents and the history of Apollo and early asteroid companies, are matters of public record and carry no link of their own. Where the industry or other researchers have answered a criticism, the guide gives the answer as well.</p>

<p>Together the eight guides cover the displacement of communities, falling debris, air and ozone, water and wildlife, injuries and deaths among workers, crews, passengers and bystanders, the use of animals, public money and private ownership, the concentration of the industry, conflicts of interest, lobbying, the military share, cuts to science, missed promises, ownership of the Moon, colonial thinking, sacred places and the contamination of other worlds. Space debris and the crowding of the sky by satellites are left out with satellites themselves.</p>


<h2>The Lines</h2>

<p>The main map draws no lines between places. In the story map, a line on a slide joins places that the slide's text links, such as a factory and the launch site its rockets are shipped to. On the main map, lines appear only while the card of a main body is open, and they run to the bodies it pays, owns or controls, or that pay, own or control it.</p>


<h2>What Is Covered and What Is Not</h2>

<p>Satellites are the one part of the industry left out: who builds them, who runs them, what they are used for and the debris they leave. They still appear where a complete list would be wrong without them, as in the launch calendar, government budgets, company totals and the list of laws.</p>

<table class="cov">
<tr><th>Subject, and what is on the map</th><th>Depth</th></tr>
<tr><td><b>Groups of countries</b><div class="mute">The two Moon groups, the European Space Agency, the space station partners and four coordinating bodies. The African Space Agency is on the map and not in the story. Missing: regional bodies in Latin America and the Arab world.</div></td><td>Broad</td></tr>
<tr><td><b>Agencies</b><div class="mute">The story covers the six largest, their heads and main centres, and nine smaller ones. %(nagy)d agencies are on the map. Missing: the heads of the smaller agencies, and some of their offices.</div></td><td>Broad</td></tr>
<tr><td><b>Builders</b><div class="mute">Rockets, large and small, in the United States, Europe, China, Russia, India, Japan and Israel; capsules; space stations; Moon landers, cars and suits; robot craft; passenger flights; space mining companies; engines, chips, parachutes and nuclear batteries. Missing: thousands of parts suppliers and most of China's newer firms.</div></td><td>Broad; fullest for the United States</td></tr>
<tr><td><b>Factories and test stands</b><div class="mute">The main rocket factories are in the story, and the test stands of the United States, Europe and India are on the map. Missing: the test stands of China, Russia and Japan, and most parts factories.</div></td><td>Partial</td></tr>
<tr><td><b>Training and transport</b><div class="mute">The main training centre of each crewed programme, some pools, centrifuges and closed practice bases, and the main routes to the pads. Missing: practice sites in deserts, caves and under the sea.</div></td><td>Moderate</td></tr>
<tr><td><b>Launch sites, control rooms, antennas, landing grounds and archives</b><div class="mute">Every launch site on the public record, the main control rooms, the deep space antennas, the landing places and the main collections of samples and data. Missing: tracking ships and the smaller ground stations.</div></td><td>Broad</td></tr>
<tr><td><b>Money</b><div class="mute">What each government spent in 2025, the largest budgets, the accounts of five American companies, and who owns the main builders. Missing: the accounts of Airbus, Boeing, Lockheed Martin and Northrop Grumman, which do not separate space exploration from their other work, and almost everything about Chinese and Russian companies.</div></td><td>Moderate; fullest for the United States</td></tr>
<tr><td><b>Contracts</b><div class="mute">NASA's largest contracts, the main American military launch contracts, Europe's support for its rockets and orders for Moon cars and mining. Missing: smaller contracts, secret ones, and those of agencies that publish no record.</div></td><td>Moderate; fullest for the United States</td></tr>
<tr><td><b>Law</b><div class="mute">Four slides in the story, and the full list with a page on each. What the list leaves out is given in the section above.</div></td><td>Broad</td></tr>
<tr><td><b>Everyone around the industry</b><div class="mute">Law firms, insurers, investors, lobbies, policy institutes, universities, unions, news outlets, trade fairs and museums. They are on the map and not in the story. Missing: most of those outside the United States and Europe.</div></td><td>A selection</td></tr>
<tr><td><b>Harm and criticism</b><div class="mute">The reference library, %(nwa)d critics and watchdogs on the map, and the count of sites people were moved from. Missing: harm in countries where nothing is published, above all in China and Russia.</div></td><td>Broad</td></tr>
</table>

<p>Most of the named examples are from the United States. That reflects where most of the money is spent and where auditors and reporters have published the most.</p>
""" % {"nskip": len(MO.SKIP), "nskip2": len(MO.SKIP) - 1, "nbud": NBUD, "nlaw": NLAW, "ntie": NTIE, "ncity": NCITY, "nlpt": len(LPT), "nin": LST["f"], "nrul": LST["r"], "nsoft": LST["n"], "ndr": LST["d"], "nend": LST["e"], "built": BUILT, "asof": ASOF, "ndata": ndata, "li_ser": li_ser, "nrings": len(RINGS), "rows_type": rows_type, "rows_reg": rows_reg, "rows_mv": rows_mv,
       "nposf": "{:,}".format(len(PTS) + NORG), "cva": CVA, "cva2": CVA2, "cva2t": "{:,}".format(CVA2T), "dt_of": "{:,}".format(DT["of"]), "dt_f": "{:,}".format(DT["found"]), "dt_p": round(100 * DT["found"] / DT["of"]), "ndir": "{:,}".format(NDIR), **V3, "dirlist": DIRL, "nm_drop": MOR2["dropped"], "nm_TEF": "{:,}".format(NM2["T"] + NM2["E"] + NM2["F"]), **{"nm_" + k: "{:,}".format(v) for k, v in NM2.items()}, "cvt": "{:,}".format(CVT), "cvnot": CVNOT, "nnst": NNST, "cvf": CVF, "cvn": CVN, **{"ls_" + k: "{:,}".format(v) for k, v in NLS.items()}, **{"la_" + k: "{:,}".format(v) for k, v in LSC["atlas"].items()}, **{"li_" + k: "{:,}".format(v) for k, v in LSC["iaf"].items()}, "ls_small": NLS["X"] + NLS["B"], "ls_rest": "{:,}".format(sum(NLS[k] for k in "XBILU")), **{"cv_" + k: ("{:,}".format(v) if k in ("all", "dall", "dsize") else v) for k, v in CV.items()}, "ngr": len(TYPES) - 1, "famlist": "; ".join(f.lower() for f in KD.FAM), "nallc": NALLC, "lasof": LASOF, "nsame": len(AU.SAME), "nsats": len(AU.SATS), "npos": "{:,}".format(len(PTS) + NORG), "nposb": "{:,}".format(PRC["b"]), "nposs": PRC["s"], "npost": "{:,}".format(PRC["t"]), "nposc": PRC["c"], "nwd": NWD, "npt": len(PTS), "nj": NJ, "nadd": NADD, "nus": "{:,}".format(NUS), "nagy": ALLT["agy"], "nwa": ALLT["wa"], "egov": LEFF["gov"], "epro": LEFF["pro"], "eadm": LEFF["adm"], "nfree": sum(not x["by"] for x in LA2.L), "wdasof": WDASOF, "norg": NORG, "nppl": NPPL, "wdus": WDC["United States"], "wdnolabel": WDNONAME,
       "wdkinds": "; ".join("%s %d" % (H.escape(WDKIND[k].lower()), WDN[k]) for k in ["agency", "launch", "spaceco", "industry", "maker", "aero"] if WDN[k]),
       "nsp": len(SP), "s0": SPN[0], "s1": SPN[1], "s2": SPN[2], "s3": SPN[3], "nlib": len(LIB), "nx": len(LA["rows"]) - len(LIB), "nhl": NHL, "nby": len(BYR), "nlau": len(LA["rows"]), "nmil": LTY["Government/Top Secret"], "nsec": NSEC, "narm": LTY["Government/Top Secret"] - NSEC}

# ---------------------------------------------------------------- the atlas plate, lettered for this map
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
pa = h.index('window.PLATE_IMG = "data:image/webp;base64,') + len('window.PLATE_IMG = "data:image/webp;base64,'); pb = h.index('"', pa)
src = Image.open(io.BytesIO(base64.b64decode(h[pa:pb]))).convert("RGBA")
x0, y0, x1, y1 = 27, 997, 196, 1112
p = np.array(src).astype(np.float32)
lcol = p[y0:y1, x0:x0 + 6, :3].mean(axis=1); rcol = p[y0:y1, x1 - 6:x1, :3].mean(axis=1)
blur = lambda c: np.array(Image.fromarray(c.astype(np.uint8)[:, None, :]).filter(ImageFilter.GaussianBlur(4)))[:, 0, :].astype(np.float32)
lcol, rcol = blur(lcol), blur(rcol)
t = np.linspace(0, 1, x1 - x0)[None, :, None]
fill = lcol[:, None, :] * (1 - t) + rcol[:, None, :] * t
fill += np.random.default_rng(7).normal(0, 2.2, fill.shape)
p[y0:y1, x0:x1, :3] = np.clip(fill, 0, 255)
img = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8), "RGBA"); d = ImageDraw.Draw(img)
ink = (78, 60, 37, 255)
def font(sz):
    f = ImageFont.truetype(REPO + "stock-market-src/cinzel.ttf", sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
cx = (24 + 198) / 2
def centred(text, f, y, sp):
    w = sum(d.textlength(c, font=f) for c in text) + sp * (len(text) - 1); x = cx - w / 2
    assert w < (x1 - x0) - 10, (text, w)
    for c in text: d.text((x, y), c, font=f, fill=ink); x += d.textlength(c, font=f) + sp
centred("WHO RUNS", font(21), 1016, 2.0)
d.line([(cx - 52, 1054), (cx + 52, 1054)], fill=ink, width=2)
centred("SPACE", font(26), 1062, 3.4)
buf = io.BytesIO(); img.save(buf, "WEBP", quality=90, method=6)
open(HERE + "plate.webp", "wb").write(buf.getvalue())
bg = Image.new("RGBA", img.size, (20, 30, 30, 255)); bg.alpha_composite(img); bg.convert("RGB").crop((0, 960, 260, 1140)).resize((780, 540)).save("/tmp/check_cart.png")
h = h[:pa] + base64.b64encode(buf.getvalue()).decode() + h[pb:]

# ---------------------------------------------------------------- assemble
FAC = json.load(open(DATA + "facts.json", encoding="utf-8")); IXP = {p[2]: i for i, p in enumerate(PTS)}; KNM = {p["k"] for p in PLAYERS}   # what public records say about each organisation: see README, "Facts on the cards"
def fref(k): return "k:" + k[2:] if k[:2] == "K:" and k[2:] in KNM else "o:%d" % IXP[k[2:]] if k[:2] == "P:" and k[2:] in IXP else ""
def fclean(f):
    f = dict(f)
    for a in ("pa", "ow"):
        if a in f: f[a] = [[fref(x[0]), x[1]] for x in f[a]]
    if "ch" in f: f["ch"] = [r for r in map(fref, f["ch"]) if r]
    return {k: v for k, v in f.items() if v not in ([], "", None)}
NFAC = collections.Counter()
for p in PTS:
    f = FAC.get("P:" + p[2]); 
    if f:
        f = fclean(f); p.append(f); NFAC.update(f.keys())
        if "na" in f:   # the sum is in the table, so the sentence that gave it goes, unless it is all there is
            t = re.sub(r" ?NASA awarded it [\d.]+ (million|billion) dollars between [^.]*\.", "", p[4])
            if t.strip(): p[4] = t
for p in PLAYERS:
    f = FAC.get("K:" + p["k"])
    if f and p["t"] != "ppl": p["f"] = fclean(f); NFAC.update(p["f"].keys());
print("facts on cards", len(FAC), dict(NFAC))
DATA_OUT = {"meta": {"built": BUILT_ISO, "title": TITLE}, "types": TYPES, "regions": REG, "parts": PARTS, "flows": FLOWS, "players": PLAYERS, "ex": EX, "cty": CTY, "gloss": RC.GLOSS, "cen": CEN,
            "series": SER, "storyser": sorted(used_ser), "pts": PTS, "pow": POW, "fam": KD.FAM, "cover": [CVA, CVA2], "ports": PORTS, "lau": LAU, "ba": {"pts": RINGS, "total": len(RINGS)}, "essays": ES.ESSAYS, "dg": [], "law": LAW, "money": [[a, b, [list(r) for r in rows]] for a, b, rows in MO.SECTIONS]}
a = h.index(TV); b = h.index("</script>", a)
h = h[:a] + "window.SPACE_DATA = " + json.dumps(DATA_OUT, ensure_ascii=False, separators=(",", ":")) + ";\n" + h[b:]

def rep(old_s, new_s, count=1):
    global h
    assert h.count(old_s) >= 1, "not found: " + old_s[:90]
    if count: assert h.count(old_s) == count, (h.count(old_s), old_s[:90])
    h = h.replace(old_s, new_s)
def resub(pat, new_s, flags=re.S):
    global h
    h2, n = re.subn(pat, lambda m: new_s, h, count=1, flags=flags); assert n == 1, pat[:80]; h = h2

rep("<title>Legally Elsewhere</title>", "<title>" + TITLE + "</title>")
rep("<h1>Legally Elsewhere</h1>", "<h1>" + TITLE + "</h1>")
resub(r'<p class="lede">.*?</p>', '<p class="lede">' + LEDE + "</p>")
resub(r'(?<=<div id="story" class="card scroll">).*?(?=</div>\s*<button id="storyClose")', ABOUT)
resub(r'(?<=<div id="info" class="card scroll">).*?(?=</div>\s*<button id="infoClose")', METHOD)
resub(r"/\* Legally Elsewhere:.*?\*/", "/* Who Runs Space: every launch, every spaceport, and the agencies, companies and people of the space industry, with a story map that explains it from the top down.\n   Built on the shared story-map engine. The map is organised by flows: chapters that play as a story on the map.\n   Players (the major bodies, and the bodies whose findings the story rests on) sit at their head-office cities; the records are evidence inside the flows. */")
rep("const D = window.OFFSHORE_DATA;", "const D = window.SPACE_DATA;")
rep("flows: true, players: true, schools: true, ba: true, ex: false", "flows: false, players: true, ports: true, portOnly: false, ba: true, ex: false")   # the lines between places belong to the story, so the main map draws none
# a slide may name the point the globe should face (cam), so that places on several continents are all in view; the flat map shows the whole world for such a slide
rep("const s = STORY.steps[k];\n  if (s.data || s.net || s.w) { const world", "const s = STORY.steps[k];\n  if (s.cam) { const g = proj !== \"mercator\"; if (g) moveCam({ center: s.cam, zoom: s.camz || startZoom() + Math.log2(Math.cos(s.cam[1] * Math.PI / 180)), padding: pad(), duration: ms }); else if (s.camz) moveCam({ center: s.cam, zoom: s.camz, padding: pad(), duration: ms }); else moveCam({ center: [10, 28], zoom: Math.log2(Math.max(500, window.innerWidth) / 512) - 0.12, duration: ms }); return; }\n  if (s.data || s.net || s.w) { const world")
rep("if (s.p && !s.w && !s.data && !s.net && !s.pins.length", "if (s.p && s.p !== \"The whole world\" && !s.w && !s.data && !s.net && !s.pins.length")
rep("FC(s.data || s.net || s.w || !atPlace ? [] : [ptF(s.ll)])", "FC(s.data || s.net || s.w || !atPlace || s.cam || s.p === \"The whole world\" ? [] : [ptF(s.ll)])")
rep("</i>No figure published</span></div>'", "</i>' + esc(ser.none || \"No figure published\") + '</span></div>'")
rep('["get", "c"], 1, 3, 100, 5, 1000, 8, 10000, 13, 50000, 20, 210000, 30]', '["get", "c"], 1, 3, 20, 6, 100, 10, 400, 16, 900, 22, 1700, 30]')
# the template's point layer was tied to a tile source it no longer uses; it is rebuilt here for the entity layer,
# coloured by group (companies, sites, government) from the basemap's own colours and labelled when zoomed in
resub(r"  if \(GIGA && window\.pmtiles\) \{.*?console\.warn\(\"schools layer unavailable\", e\); \}\n  \}",
      """  if (GIGA) {
    try {
      map.addSource("schools", { type: "geojson", data: FC(D.pts.map((p, i) => ptF([p[0], p[1]], { i, n: p[2], c: p[5] || "", g: p[6], y: p[7] || 0, h: p[8] || "" }))) });
      addL({ id: "schools", type: "circle", source: "schools",
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 2.3, 4, 3.5, 7, 4.8, 9, 5.8, 13, 7.5],
                 "circle-color": schCol(), "circle-stroke-color": P.halo, "circle-stroke-width": 0.6,
                 "circle-opacity": ["interpolate", ["linear"], ["zoom"], 0, 0.8, 4, 0.88, 7, 0.95, 10, 0.97], "circle-pitch-alignment": "map" } });
      addL({ id: "school-lab", type: "symbol", source: "schools", minzoom: 5.4,
        layout: { "text-field": ["get", "n"], "text-font": ["Jost-Regular"], "text-size": 10, "text-offset": [0, 0.8], "text-anchor": "top", "text-max-width": 11, "text-optional": true },
        paint: { "text-color": P.ink, "text-halo-color": P.halo, "text-halo-width": 1.3 } });
      ptgSet();
    } catch (e) { console.warn("entity layer unavailable", e); }
  }""")
rep('if (map.getLayer("schools")) map.setPaintProperty("schools", "circle-color", P.sch[0]);',
    'if (map.getLayer("schools")) { map.setPaintProperty("schools", "circle-color", schCol()); map.setPaintProperty("schools", "circle-stroke-color", P.halo); }\n  if (map.getLayer("school-lab")) { map.setPaintProperty("school-lab", "text-color", P.ink); map.setPaintProperty("school-lab", "text-halo-color", P.halo); }')
rep("""(GIGA ? '<br>' + esc(GIGA.total.toLocaleString("en") + " " + D.ba.total.toLocaleString("en") + "") : "")""",
    """(GIGA ? '<br>' + esc(GIGA.total.toLocaleString("en") + " more companies and bodies \u00b7 " + PORTS.length + " spaceports \u00b7 " + D.lau.rows.length + " upcoming launches, " + D.lau.rows.filter((r) => new RegExp(D.lau.by).test(r.n)).length + " of them beyond Earth orbit") : "")""")
rep("""Number(p.c).toLocaleString("en") + ' entities in the leaked files were registered here<br>Source: ICIJ, Offshore Leaks Database</span>'""",
    """Number(p.c).toLocaleString("en") + ' launches that reached orbit since 1957' + (p.d ? ', ' + esc(p.d) : '') + '<br>Source: CelesTrak satellite catalogue</span>'""")
resub(r"Each essay takes one of the main criticisms made of the offshore system[^<']*", "Eight guides, each on a criticism of the industry. Click a title to read one.")
resub(r"  h \+= '<div class=\"psec\">The Story, Chapter by Chapter</div>.*?Click a chapter to start there\.</div>';",
      """  h += '<div class="psec">Story Map</div><div class="desc" style="margin-top:0">How the industry is put together, from international bodies down to the launch pad, with the money, the contracts and the law, in ' + FLOWS.reduce((a, f) => a + f.steps.length, 0) + ' slides. Open it with the Story map button at the bottom of the screen.</div>' +
    '<details class="index chap"' + (S.chOpen ? " open" : "") + '><summary>Chapters (' + FLOWS.length + ')</summary><div class="desc" style="margin-top:2px">Click a chapter to start there.</div>';""")
rep('  $("#keyBody").innerHTML = h;\n  $("#find").addEventListener("input", findNow);',
    '  h += "</details>";\n  $("#keyBody").innerHTML = h;\n  { const ch = $("#keyBody details.chap"); ch.addEventListener("toggle", () => { S.chOpen = ch.open; }); }\n  $("#find").addEventListener("input", findNow);')
rep(". Every figure in the essay is sourced on the slide or record where it first appears.</div>'", ".</div>'")
rep('<span id="libN"></span> Long Essays', '<span id="libN"></span> Guides')
rep("rdPlain(m.kick) + \" \" + rdPlain(m.html)", "rdPlain(m.kick) + \" \" + rdPlain(m.html.replace(/<\\/h4>/g, \". </h4>\"))")
rep("Reference library \u00b7 essay '", "Reference library \u00b7 guide '")
# ---- the spaceport layer and the launch box (add.js, add.css)
rep("</style>\n</head>", open(HERE + "add.css", encoding="utf-8").read() + "</style>\n</head>") if "</style>\n</head>" in h else resub(r"</style>", open(HERE + "add.css", encoding="utf-8").read() + "</style>")
rep("/* ---------- tooltip and glossary ---------- */", open(HERE + "add.js", encoding="utf-8").read() + "\n/* ---------- tooltip and glossary ---------- */")
rep('<div id="legBox" class="card">', """<div id="ovSw" class="card"><button type="button" data-ov="lau" title="Every launch on the public calendar">Upcoming launches</button><button type="button" data-ov="leg" title="The map's layers and toggles">On the map</button></div>
  <div id="lauBox" class="card"><div class="bh"><span class="psec">Upcoming launches</span><span class="bhr"><span id="lauUp"></span><button id="toggleLau" class="tog" type="button" title="Pull this box up or down">\u2212</button></span></div><div id="lauNext"></div><div id="lauCtl" class="lz-ctl"></div><input class="inp" id="lauQ" type="search" placeholder="Search a mission, rocket, company or site" autocomplete="off"><div id="lauList" class="scroll"></div>
    <div id="lauFoot">From <a href="https://thespacedevs.com/llapi" target="_blank" rel="noopener">Launch Library 2</a>; see also <a href="https://nextspaceflight.com/launches/" target="_blank" rel="noopener">Next Spaceflight</a>, <a href="https://whenrocketsfly.com/" target="_blank" rel="noopener">When Rockets Fly</a>.</div></div>
  <div id="legBox" class="card">""")
rep('title="Show the On the map box, with the map\'s toggles">On the map</button></div>', 'title="Show the On the map box, with the map\'s toggles">On the map</button><button type="button" data-view="lau" title="Show the calendar of upcoming launches">Launches</button></div>')
rep('document.body.classList.toggle("leg-view", v === "leg");', 'document.body.classList.toggle("leg-view", v === "leg"); document.body.classList.toggle("lau-story", v === "lau");')
rep('  addL({ id: "ba", type: "circle"', '  addPorts();\n  addL({ id: "ba", type: "circle"')
rep('["ba", "arcs-all-case"', '["ports", "ports-lab", "ba", "arcs-all-case"')
rep('  setPlayers(); paintOverview();\n}\nfunction vis(', '  restylePorts(); setPlayers(); paintOverview();\n}\nfunction vis(')
resub(r'vis\("schools", S\.schools\); vis\("ba", !!S\.ba \|\| !!\(STORY\.f && TL\.seg >= 0 && STORY\.steps\[TL\.seg\] && STORY\.steps\[TL\.seg\]\.rings\)\);\n  \["players", "players-fp", "players-lab"\]\.forEach\(\(id\) => vis\(id, S\.players\)\);', "visLay();")
rep('["players", "players-fp", "players-lab"].forEach((id) => vis(id, S.players && !st.data && !st.net)); showSlide', 'visLay(); showSlide')
rep('  ["players", "players-fp", "players-lab"].forEach((id) => vis(id, S.players));\n}', '  visLay();\n}')
rep("setData(S.players ? playerFeatures() : FC([]))", "setData(playerFeatures())")
# what is drawn and what the ticks say come from one function (visLay, add.js), on the main map and inside the story alike
resub(r'  \["players", "players-fp", "players-lab"\]\.forEach\(\(id\) => vis\(id, S\.players && !s\.data && !s\.net\)\);\n  vis\("ba", !!S\.ba \|\| !!s\.rings\);', "  visLay();")
rep('"arcs-now", "dots", "ba", "schools"];', '"arcs-now", "dots", "ports", "ba", "schools"];')
rep('    else if (f.layer.id === "schools") tip(schoolHtml(p)', '    else if (f.layer.id === "ports") tip(portHtml(p), oe.clientX, oe.clientY);\n    else if (f.layer.id === "schools") tip(schoolHtml(p)')
rep('{ layers: ["players", "ex-story", "ex", "arcs-hit"].filter(', '{ layers: ["players", "ex-story", "ex", "ports", "arcs-hit"].filter(')
rep('const pl = fs.filter((f) => f.layer.id === "players"); if (!pl.length) return fs;', 'const near1 = (f) => f.layer.id === "players" || f.layer.id === "ports", pl = fs.filter(near1); if (!pl.length) return fs;')
rep('return pl.concat(fs.filter((f) => f.layer.id !== "players")); };', 'return pl.concat(fs.filter((f) => !near1(f))); };')
rep('      const f = fs[0], p = f.properties;\n      const its = [];', '      const f = fs[0], p = f.properties;\n      if (f.layer.id === "ports") return openPort(p.i, false);\n      const its = [];')
rep('else if (s[0] === "m") openEssay(s[1]);', 'else if (s[0] === "s") openPort(s[1], false); else if (s[0] === "m") openEssay(s[1]);')
rep('  ESSAYS.forEach((m) => { if ((m.title', '  PORTS.forEach((p) => { if ((p.n + " " + p.c).toLowerCase().includes(q)) out.push(["s", p.i, p.n, "spaceport \u00b7 " + p.c]); });\n  LZ.rows.forEach((r) => { if ((r.n + " " + r.r).toLowerCase().includes(q)) out.push(["z", r.id, r.n, "launch \u00b7 " + lzDate(r, true)]); });\n  ESSAYS.forEach((m) => { if ((m.title')
rep('else if (k === "m") openEssay(v); else openExample(+v, true);', 'else if (k === "m") openEssay(v); else if (k === "s") openPort(+v, true); else if (k === "z") lzGo(v); else openExample(+v, true);')
rep('placeholder="Find a chapter, an organisation, a country, a record or an essay"', 'placeholder="Find an organisation, person, spaceport, launch or country"')
rep("  buildLib(); wireRD();\n", "  buildLib(); wireRD(); wireLau();\n")
rep("openExample, navGo, showStep,", "openExample, openPort, openOrg, snap, lzGo, setPortOnly, LZ, PORTS, navGo, showStep,")

# ---- layout: the title box and the library box are one width with a small gap between them; place names beside the Flat map button
rep("""'<label class="chk" style="margin-top:12px"><input type="checkbox" id="tNames"' + (NAMES ? " checked" : "") + '><span class="sw" style="background:transparent"></span>Place names on the map</label>' +
    '<div class="desc">Untick to hide country, city and sea names on every basemap.</div>';""",
    """'<label class="chk nm" title="Untick to hide country, city and sea names on every basemap"><input type="checkbox" id="tNames"' + (NAMES ? " checked" : "") + '>Place names</label>';""")
rep("""data-proj="mercator">Flat map</button></div>' +""", """data-proj="mercator">Flat map</button>' +""")
rep("""'>Place names</label>';""", """'>Place names</label></div>';""")
rep('<div class="psec">View</div><div class="seg">', '<div class="psec">View</div><div class="seg vw">')
rep('function libSize() { const el = $("#lib"); document.documentElement.style.setProperty("--libh", (el.getBoundingClientRect().height + 12) + "px"); }',
    """function libSize() {   // open, the library takes all the room between the title box and the bottom of the screen; folded, it is only its heading
  const el = $("#lib"), k = $("#key"), wide = window.innerWidth > 820, open = !el.classList.contains("min");
  document.documentElement.style.setProperty("--libh", (wide && open ? 190 : el.getBoundingClientRect().height + (wide ? 6 : 12)) + "px");
  if (!wide) { el.style.top = el.style.height = ""; return; }
  const b = k.getBoundingClientRect(), t = b.height ? Math.round(b.bottom) + 6 : 12; el.style.top = t + "px"; el.style.height = open ? Math.max(150, window.innerHeight - t - 12) + "px" : "";
}
/* the three buttons for law and money sit at the top of the map, in the middle of the part left clear between the boxes on each side; on a phone they join the other buttons */
function topRow() {
  const r = $("#lawrow"), rd = $("#rd"), wide = window.innerWidth > 820; if (!r) return;
  if (!wide) { const b = $(".btnrow"); if (r.parentNode !== b) b.prepend(r); r.style.left = r.style.top = r.style.maxWidth = rd.style.left = rd.style.top = ""; return; }
  if (r.parentNode !== document.body) document.body.appendChild(r);
  const k = $("#key").getBoundingClientRect(), c = $("#rcol").getBoundingClientRect(), x0 = k.width ? k.right : 0, x1 = c.width ? c.left : window.innerWidth, mid = Math.round((x0 + x1) / 2);
  if (x1 - x0 < 130) {   // no room between the boxes on a narrow screen during the story: the row goes under the boxes on the left
    const l = $("#lib").getBoundingClientRect(); r.style.maxWidth = k.width + "px"; r.style.left = k.left + k.width / 2 + "px"; r.style.top = Math.round(l.bottom) + 6 + "px"; rd.style.left = k.left + 126 + "px"; rd.style.top = Math.round(r.getBoundingClientRect().bottom) + 8 + "px"; return;
  }
  r.style.top = ""; r.style.left = mid + "px"; r.style.maxWidth = Math.max(110, x1 - x0 - 16) + "px"; rd.style.left = mid + "px"; rd.style.top = Math.round(r.getBoundingClientRect().bottom) + 8 + "px";
}""")
rep('libSize(); window.addEventListener("resize", libSize);', 'libSize(); window.addEventListener("resize", libSize); if (window.ResizeObserver) { const ro = new ResizeObserver(() => libSize()); ro.observe($("#key")); ro.observe($("#lib")); const r2 = new ResizeObserver(topRow); r2.observe($("#key")); r2.observe($("#rcol")); r2.observe($("#lib")); new MutationObserver(topRow).observe(document.body, { attributes: true, attributeFilter: ["class"] }); }\n  topRow(); window.addEventListener("resize", topRow);')
# the rings are on from the start, so they are drawn lighter: a faint fill and a thin outline in the basemap's own line colour
rep('"circle-color": P.ln, "circle-opacity": 0.3,\n             "circle-stroke-color": "#ffffff", "circle-stroke-width": 1.5, "circle-stroke-opacity": 0.95,', '"circle-color": P.ln, "circle-opacity": 0.13,\n             "circle-stroke-color": P.ln, "circle-stroke-width": 1.3, "circle-stroke-opacity": 0.95,')
rep('setPaintProperty("ba", "circle-stroke-color", "#ffffff")', 'setPaintProperty("ba", "circle-stroke-color", P.ln); map.setPaintProperty("ba-case", "circle-stroke-color", P.halo)')
rep('  addL({ id: "ba", type: "circle"', """  addL({ id: "ba-case", type: "circle", source: "ba", layout: { visibility: "none" }, paint: { "circle-radius": ["interpolate", ["linear"], ["get", "c"], 1, 3, 20, 6, 100, 10, 400, 16, 900, 22, 1700, 30], "circle-color": "rgba(0,0,0,0)",
             "circle-stroke-color": P.halo, "circle-stroke-width": 3.4, "circle-stroke-opacity": 0.85, "circle-pitch-alignment": "map" } });   // a pale edge, so that the ring shows on dark sea and dark land
  addL({ id: "ba", type: "circle\"""")
rep('"ports-lab", "ba", "arcs-all-case"', '"ports-lab", "ba-case", "ba", "arcs-all-case"')
# entering the story folds the library away with the title box, so the two stay stacked and clear of the chapter box
rep('const k = $("#key"); k.classList.add("min"); $("#toggleKey").textContent = "+";\n    const t = $("#tr")', 'const k = $("#key"); k.classList.add("min"); $("#toggleKey").textContent = "+";\n    const lb = $("#lib"); lb.classList.add("min"); $("#libTog").innerHTML = "+";\n    const t = $("#tr")')
# ---- the main view is the map; the story opens from the Story map button at the bottom of the screen
rep('<button id="playBig" type="button">&#9654;&nbsp; Play the story</button>', '<button id="playBig" type="button">&#9654;&nbsp; Story map</button>')
resub(r"function lede\(\) \{.*?\n\}",
      """function lede() {
  const ns = FLOWS.reduce((a, f) => a + f.steps.length, 0), np = PLAY.filter((p) => p.t === "ppl").length;
  $("#lede2").innerHTML = esc((PLAY.length - np + D.pts.length).toLocaleString("en-US") + " organisations and " + np + " people \u00b7 " + PORTS.length + " spaceports") + '<br>' +
    esc(LAWS.length + " space laws and rulings \u00b7 story map of " + ns + " slides \u00b7 " + ESSAYS.length + " guides") + '<table class="ldt"><tr><th>What was measured</th><th>Share on the map</th></tr><tr><td>Major organisations and launch sites</td><td>100%</td></tr><tr><td>Organisations known internationally</td><td>at least ' + D.cover[0] + '%</td></tr><tr><td>Everything, down to small local suppliers</td><td>about ' + D.cover[1] + '%</td></tr></table><span class="ldn">Satellites are not counted. <a href="#" id="covA">How this was counted</a></span>';
  $("#covA").addEventListener("click", (e) => { e.preventDefault(); if (!$("#info").classList.contains("open")) $("#infoBtn").click(); setTimeout(() => { const t = $("#cover"), b = $("#info"); b.scrollTop += t.getBoundingClientRect().top - b.getBoundingClientRect().top - 60; }, 60); });
}""")
rep('glossify($("#detBody")); wireCard', '($("#detBody .cd") ? $$("#detBody .cd p") : [$("#detBody")]).forEach(glossify); wireCard')   # on a card only the text has its terms explained, not the table
# index: organisations and people apart
rep("""const ixP = PLAY.map((p) => [p.n, "p", p.k, TYPES[TYPE_I[p.t]][1] + " \u00b7 " + p.city]).sort(az);""",
    """const ixP = PLAY.filter((p) => p.t !== "ppl").map((p) => [p.n, "p", p.k, TYPES[TYPE_I[p.t]][1] + " \u00b7 " + p.city]).concat(D.pts.map((p, i) => [p[2], "o", i, TYPES[p[6]][1] + " \u00b7 " + (p[8] || p[5])])).sort(az);
  const ixQ = PLAY.filter((p) => p.t === "ppl").map((p) => [p.n, "p", p.k, p.role]).sort(az);""")
rep("""'<details><summary>Organisations (' + ixP.length + ')</summary>' + ixP.map(ixRow).join("") + '</details>' +""",
    """'<details><summary>Organisations (' + ixP.length + ')</summary>' + ixP.map(ixRow).join("") + '</details>' +
    '<details><summary>People (' + ixQ.length + ')</summary>' + ixQ.map(ixRow).join("") + '</details>' +""")
rep("""PLAY.forEach((p) => { if ((p.n + " " + p.city + " " + p.c).toLowerCase().includes(q)) out.push(["p", p.k, p.n, TYPES[TYPE_I[p.t]][1] + " \u00b7 " + p.city]); });""",
    """PLAY.forEach((p) => { if ((p.n + " " + p.city + " " + p.c + " " + (p.role || "")).toLowerCase().includes(q)) out.push(["p", p.k, p.n, p.role ? "person \u00b7 " + p.role : TYPES[TYPE_I[p.t]][1] + " \u00b7 " + p.city]); });""")
for bm, cols in KD.FAMCOL.items(): resub(r"(?<=\n  )" + bm + r":( *)\{ seq:", bm + ": { fam: " + json.dumps(cols) + ", seq:")
# people are drawn as hollow rings in the colour of their kind
rep("const typeCol = (t) => P.p[TYPE_I[t] % P.p.length];",
    """const typeCol = (t) => P.fam[TYPES[TYPE_I[t]][3]];
const isPP = [">=", ["get", "pp"], 1], ppR = (a, b, c) => ["match", ["get", "pp"], 1, a, 2, b, c], plHalo = () => (P.light ? "#ffffff" : P.halo);
const plFill = () => ["case", isPP, plHalo(), ["get", "c"]], plStroke = () => ["case", isPP, ["get", "c"], plHalo()];""")
rep("""{ k: p.k, n: p.n, t: p.t, c: typeCol(p.t), fp: 0 })""", """{ k: p.k, n: p.n, t: p.t, c: typeCol(p.t), fp: 0, pp: p.t === "ppl" ? 1 : 0 })""")
rep("""paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 4.2, 6, 6.2, 10, 7.5], "circle-color": ["get", "c"],
             "circle-stroke-color": P.halo, "circle-stroke-width": ["interpolate", ["linear"], ["zoom"], 1, 1.3, 6, 1.8], "circle-pitch-alignment": "map" } });""",
    """paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, ppR(1, 2.6, 4.2), 6, ppR(1.5, 4.2, 6.2), 10, ppR(1.9, 5.4, 7.5), 13.5, ppR(2.2, 5.6, 7.8), 15, ppR(5.8, 6, 8.5)], "circle-color": plFill(),
             "circle-stroke-color": plStroke(), "circle-stroke-width": ["interpolate", ["linear"], ["zoom"], 1, ppR(0, 1.7, 1.3), 6, ppR(0, 2.2, 1.8), 13.5, ppR(0.6, 2.2, 1.8), 15, ppR(2.2, 2.2, 2)], "circle-pitch-alignment": "map" } });""")
rep("""map.setPaintProperty("players", "circle-stroke-color", P.light ? "#ffffff" : P.halo);""",
    """map.setPaintProperty("players", "circle-stroke-color", plStroke()); map.setPaintProperty("players", "circle-color", plFill());""")
rep("""tip('<b>' + esc(p.n) + '</b><br><span class="mute">' + esc(TYPES[TYPE_I[p.t]][1]) + '</span>', oe.clientX, oe.clientY);""", "tip(playHtml(p.k), oe.clientX, oe.clientY);")
# cards: a person's card gives the post and the body; a body's card lists its people
rep("""'<div class="hp-sub">' + esc(p.city) + ', <a href="#" data-cty="' + esc(p.c) + '">' + esc(p.c) + '</a>' + (p.y ? ' \u00b7 since ' + esc(p.y) : '') + '</div>' +""",
    """(p.role ? '<div class="hp-sub">' + esc(p.role) + (p.y ? ' \u00b7 since ' + esc(p.y) : '') + '</div><div class="chips">' + plChip(p.org) + '</div>'
      : '<div class="hp-sub">' + esc(p.city) + ', <a href="#" data-cty="' + esc(p.c) + '">' + esc(p.c) + '</a></div>') +""")
rep('<div class="hp-h">Owns, controls or funds</div>', '<div class="hp-h">Pays, owns or controls</div>')
rep('<div class="hp-h">Owned, controlled or funded by</div>', '<div class="hp-h">Paid, owned or controlled by</div>')
rep("""by.map(([k2, how]) => esc(PBY[k2].n) + ' ' + esc(how)).join(" \u00b7 ") + '</div>';""",
    """by.map(([k2, how]) => esc(PBY[k2].n) + ': ' + esc(how)).join(" \u00b7 ") + '</div>';
  { const ppl = PLAY.filter((q) => q.org === p.k); if (ppl.length) h += '<div class="hp-h">People</div><div class="chips">' + ppl.map((q) => plChip(q.k)).join("") + '</div><div class="sub">' + ppl.map((q) => esc(q.n) + ': ' + esc(q.role)).join(" \u00b7 ") + '</div>'; }
  h += monCard(p.k);""")
rep("""'<br><span class="mute">Placed ' + (p.prec === "address" ? "at its headquarters" : "in its headquarters city") + '. Bodies that share a city are set a short distance apart.</span></div>';""",
    """'<br><span class="mute">' + (p.role ? 'Placed at the body this person leads or works for. The post was checked against the linked source in December 2026.' : 'Placed in its head-office city or at its site. Bodies and people that share a city are set a short distance apart.') + '</span></div>';""")
# the list of documented records is empty, so its switch, index and counts are left out
resub(r"    '<details><summary>Documented Records \(' \+ ixE\.length \+ '\)</summary>' \+ ixE\.map\(ixRow\)\.join\(\"\"\) \+ '</details></details>';", "    '</details>';")
rep("Organisations, records and sources for this chapter", "Organisations and sources for this chapter")
# the template shifted mid-sized areas twice to clear the side panels (once in cameraForBounds, once as padding); the box's own midpoint is the right centre
rep("const cc = cam.center; moveCam({ center: [cc.lng != null ? cc.lng : cc[0], cc.lat != null ? cc.lat : cc[1]],", "moveCam({ center: [(x0 + x1) / 2, (y0 + y1) / 2],")
# ---- space law: the box, its network and the map layer (laws.py, lawbox.js, lawbox.css)
rep("/* Who Runs Space: the launch box and its tabs */", open(HERE + "lawbox.css", encoding="utf-8").read() + "/* Who Runs Space: the launch box and its tabs */")
rep("</style>\n</head>", open(HERE + "cards.css", encoding="utf-8").read() + "</style>\n</head>") if "</style>\n</head>" in h else resub(r"</style>", open(HERE + "cards.css", encoding="utf-8").read() + "</style>")
rep("&#8592; Back</button>", "&#8592;</button>"); rep("Forward &#8594;</button>", "&#8594;</button>")
# ---- speed: no blur under the boxes (it was redrawn on every frame), relief in tiles of twice the size (a quarter as many), more pictures fetched at once, quicker fades
rep("backdrop-filter:blur(6px)}", "}")
resub(r'(World_Hillshade/MapServer/tile/\{z\}/\{y\}/\{x\}"\],\s*)tileSize: 256', 'World_Hillshade/MapServer/tile/{z}/{y}/{x}"], tileSize: 512')
resub(r'(World_Imagery/MapServer/tile/\{z\}/\{y\}/\{x\}"\],\s*)tileSize: 256', 'World_Imagery/MapServer/tile/{z}/{y}/{x}"], tileSize: 320')
rep('paint: Object.assign({ "raster-opacity": 1 }, BASE_GRADE.atlas)', 'paint: Object.assign({ "raster-opacity": 1, "raster-fade-duration": 90 }, BASE_GRADE.atlas)')
rep('paint: { "raster-opacity": zs(4, .18, 9, .34, 13, .46) }', 'paint: { "raster-opacity": zs(4, .18, 9, .34, 13, .46), "raster-fade-duration": 90 }')
rep('const BM = CulpritsBasemaps.create("map", {', 'try { maplibregl.setMaxParallelImageRequests(40); maplibregl.setWorkerCount(3); } catch (e) {}\nconst BM = CulpritsBasemaps.create("map", {')
def cut(name, nxt):   # takes one of the template's functions out, where cards.js has its own
    global h
    a = h.index("\nfunction " + name + "("); b = h.index("\n" + nxt, a + 5); h = h[:a] + h[b:]
cut("openPlayer", "function openCountry("); cut("openCountry", "function openExample("); cut("openPort", "/* the calendar:"); cut("playerFeatures", "function setPlayers("); cut("openList", "const NAVNAME")
cut("buildLeg", "/* ---------- every spaceport"); cut("schoolHtml", "\n/* ---------- the story: one sequence")
rep('vis("arcs-hl", !STORY.f);', 'vis("arcs-hl", S.flows && !STORY.f);')
rep("/* ---------- tooltip and glossary ---------- */", open(HERE + "leg.js", encoding="utf-8").read() + "\n" + open(HERE + "lawbox.js", encoding="utf-8").read() + "\n" + open(HERE + "cards.js", encoding="utf-8").read() + "\n/* ---------- tooltip and glossary ---------- */")
rep('<div id="rcol">', """<div id="bevShade" class="min"></div>
<div id="bev" class="card min" role="dialog" aria-label="Space law"><div class="bvh"><button id="bevBack" type="button" title="Back" aria-label="Back">&#8592;</button><button id="bevFwd" type="button" title="Forward" aria-label="Forward">&#8594;</button>
<button id="bevTabM" class="tab" type="button">Space law</button><button id="bevTabW" class="tab" type="button">Law network</button><button id="bevTabC" class="tab" type="button">Money and contracts</button><span class="sp"></span><button id="bevMin" type="button" title="Close" aria-label="Close">&times;</button></div>
<div id="bevBody" class="scroll"></div></div>
<div id="rcol">""")
rep('<div id="rcol">', '<div id="lawrow"><div id="bevBtn" class="card" role="button" tabindex="0" title="Every space law on the map, by subject">Space law</div><div id="webBtn" class="card" role="button" tabindex="0" title="How the laws connect to each other and to the bodies behind them">Law network</div><div id="monBtn" class="card" role="button" tabindex="0" title="Who pays, for what, and how much">Money and contracts</div></div>\n<div id="rcol">')
rep("ports: true, portOnly: false, ba: true", "ports: true, portOnly: false, laws: false, ba: true")
rep("KEEP = { players: S.players,", "KEEP = { laws: S.laws, players: S.players,")
rep("  addPorts();\n", "  addPorts(); addLaws();\n")
rep('["ports", "ports-lab", "ba-case", "ba", "arcs-all-case"', '["laws", "ports", "ports-lab", "ba-case", "ba", "arcs-all-case"')
rep("  restylePorts(); setPlayers(); paintOverview();\n}", "  restylePorts(); restyleLaws(); setPlayers(); paintOverview();\n}")
rep('"arcs-now", "dots", "ports", "ba", "schools"];', '"arcs-now", "dots", "laws", "ports", "ba", "schools"];')
rep('const near1 = (f) => f.layer.id === "players" || f.layer.id === "ports",', 'const near1 = (f) => f.layer.id === "players" || f.layer.id === "ports" || f.layer.id === "laws",')
rep('    else if (f.layer.id === "ports") tip(portHtml(p)', '    else if (f.layer.id === "laws") tip(lawTip(p.i), oe.clientX, oe.clientY);\n    else if (f.layer.id === "ports") tip(portHtml(p)')
rep('{ layers: ["players", "ex-story", "ex", "ports", "arcs-hit"].filter(', '{ layers: ["players", "ex-story", "ex", "laws", "ports", "arcs-hit"].filter(')
rep('      if (f.layer.id === "ports") return openPort(p.i, false);', '      if (f.layer.id === "laws") return PIC.place(p.i);\n      if (f.layer.id === "ports") return openPort(p.i, false);')
rep('  LZ.rows.forEach((r) => { if ((r.n + " " + r.r).toLowerCase()', '  LAWS.forEach((x) => { if ((x.n + " " + x.pl).toLowerCase().includes(q)) out.push(["l", x.i, x.n, "space law \u00b7 " + x.y]); });\n  LZ.rows.forEach((r) => { if ((r.n + " " + r.r).toLowerCase()')
rep('else if (k === "s") openPort(+v, true);', 'else if (k === "s") openPort(+v, true); else if (k === "l") PIC.law(+v);')
rep('placeholder="Find an organisation, person, spaceport, launch or country"', 'placeholder="Find anything on the map"')
rep("wireRD(); wireLau();", "wireRD(); wireLau(); PIC.start();")
# ---- the small dots can be clicked, searched, listed and filtered by kind
rep('|| f.layer.id === "laws",', '|| f.layer.id === "laws" || f.layer.id === "schools",')
rep('"ex-story", "ex", "laws", "ports", "arcs-hit"].filter(', '"ex-story", "ex", "laws", "ports", "schools", "arcs-hit"].filter(')
rep('      if (f.layer.id === "laws") return PIC.place(p.i);', '      if (f.layer.id === "laws") return PIC.place(p.i);\n      if (f.layer.id === "schools") return openOrg(p.i, false);')
# a click or a hover on a place with several marks gives the list of them
rep("""      const f = fs[0], p = f.properties;\n      if (f.layer.id === "laws") return PIC.place(p.i);""", """      const f = fs[0], p = f.properties, stk = stackAt(fs, e.point);\n      if (stk.length > 1) return openList(stk.join("|"));\n      if (stk.length === 1) return stk[0][0] === "p" ? openPlayer(stk[0].slice(2), false) : openOrg(+stk[0].slice(2), false);\n      if (f.layer.id === "laws") return PIC.place(p.i);""")
rep("""    if (f.layer.id === "players") tip(playHtml(p.k), oe.clientX, oe.clientY);""", """    const stk = stackAt(fs, e.point); if (stk.length > 1) tip(stackTip(stk), oe.clientX, oe.clientY); else if (stk.length === 1 && stk[0][0] === "p") tip(playHtml(stk[0].slice(2)), oe.clientX, oe.clientY);
    else if (f.layer.id === "players") tip(playHtml(p.k), oe.clientX, oe.clientY);""")
# a person's name is written only close up, where the ring stands clear of the body's dot
rep("""addL({ id: "players-lab", type: "symbol", source: "players", minzoom: 5.2,""", """addL({ id: "players-lab", type: "symbol", source: "players", minzoom: 5.2, filter: ["any", ["!=", ["get", "pp"], 1], [">=", ["zoom"], 15]],""")
# the basemap's shops, schools, bus stops and other points of interest have nothing to do with this map
rep("    add(placeLayers());\n    for (const id of [\"outline-places-dot\", \"outline-places-name\"]) show(id, true);\n", "")
# the switch for place names works on every basemap, the ones with names in a picture layer included
resub(r"function applyNames\(\) \{.*?\n\}\n", """const isName = (l) => (l.type === "symbol" && /-name-/.test(l.id) || l.id === "labels") && MINE.indexOf(l.id) < 0;
function applyNames() {
  if (NAMES || !map || !map.getStyle()) return;
  (map.getStyle().layers || []).forEach((l) => { if (isName(l) && (l.layout || {}).visibility !== "none") try { map.setLayoutProperty(l.id, "visibility", "none"); } catch (e) {} });
}
""")
rep('  $("#detBody").innerHTML = html;', '  $("#detBody").innerHTML = html; { const g = $("#detGrip"), ck = $("#detBody .cd .ck"); g.innerHTML = ""; if (ck) g.appendChild(ck); }')
rep('if (!(t.id === "detGrip" ||', 'if (!(t.id === "detGrip" || (t.closest && t.closest("#detGrip")) ||')
rep("  navPush(sel); S.sel = sel;\n", "  navPush(sel); S.sel = sel; orgMark(sel);\n")
resub(r"function closeDet\(\) \{", "function closeDet() { orgMark(null);")
rep('else if (s[0] === "s") openPort(s[1], false);', 'else if (s[0] === "s") openPort(s[1], false); else if (s[0] === "o") openOrg(s[1], false);')
rep('m: "essay", l: "list" };', 'm: "essay", l: "list", s: "spaceport", o: "organisation" };')
rep('  Object.keys(CTY).forEach((n) => { if (n.toLowerCase().includes(q)) out.push(["c", n, n, "country"]); });',
    '  D.pts.forEach((p, i) => { if ((p[2] + " " + p[8] + " " + p[5]).toLowerCase().includes(q)) out.push(["o", i, p[2], TYPES[p[6]][1] + " \u00b7 " + (p[8] || p[5])]); });\n  Object.keys(CTY).forEach((n) => { if (n.toLowerCase().includes(q)) out.push(["c", n, n, "country"]); });')
rep('else if (k === "l") PIC.law(+v);', 'else if (k === "l") PIC.law(+v); else if (k === "o") openOrg(+v, true);')
rep('if (k === "p") openPlayer(v, true); else if (k === "c") openCountry(v, true); else openExample(+v, true); }));\n', 'if (k === "p") openPlayer(v, true); else if (k === "c") openCountry(v, true); else if (k === "o") openOrg(+v, true); else openExample(+v, true); }));\n')
rep("openExample, openPort, openOrg, snap, lzGo,", "openExample, openPort, openOrg, snap, PIC, WEB, lzGo,")
rep('  el.innerHTML = h; el.scrollTop = 0;\n  el.classList.add("on"); el._want = true;', '  el.innerHTML = h; el.scrollTop = 0;\n  el.classList.add("on"); midBox(); el._want = true;')
rep("function hideChap() {", """// the chapter box sits in the middle of the map, moved up only if it would cover the story controls
function midBox() {
  const el = $("#chapBox"), H = window.innerHeight, rd = $("#rd"), b = Math.max(0, botBox(), window.innerWidth <= 820 && rd && rd.offsetHeight ? H - rd.getBoundingClientRect().top : 0);
  el.style.maxHeight = Math.round(H - b - 24) + "px"; const h = el.offsetHeight || 0;
  el.style.top = Math.round(Math.max(h / 2 + 12, Math.min(H / 2, H - b - h / 2 - 8))) + "px";
}
window.addEventListener("resize", () => { if ($("#chapBox").classList.contains("on")) midBox(); });
function hideChap() {""")
rep('#chapBox{position:fixed;z-index:880;left:50%;top:9vh;right:auto;margin:0;transform:translate(-50%,8px);', '#chapBox{position:fixed;z-index:880;left:50%;top:50%;right:auto;margin:0;transform:translate(-50%,calc(-50% + 8px));')
rep('#chapBox.in{opacity:1;transform:translate(-50%,0)}', '#chapBox.in{opacity:1;transform:translate(-50%,-50%)}')
rep('#chapBox{top:6vh;max-height:82vh}', '#chapBox{max-height:82vh}')
rep('@media (max-width:820px){#chapBox{left:8px!important;right:8px!important;top:8px}#chapBox .cb-b{max-height:18vh}', '@media (max-width:820px){#chapBox .cb-b{max-height:none}')
rep("""'<div class="cb-r"><b>Recap.</b> ' + esc(f.rec) + '</div><div class="cb-b">' + f.out + '</div>' +
      '<div class="cb-f"><button type="button" class="btn" id="chapGo">Back to the map</button></div>';""",
    """'<div class="cb-t">That is the whole industry</div><div class="cb-b">' + esc(f.rec) + '<br><br>Everything the story named is on the main map, where every launch, spaceport, organisation and law can be opened. The guides in the Reference Library set out the criticisms.</div>' +
      '<div class="cb-f"><button type="button" class="btn" id="chapAgain">Start the story again</button><button type="button" class="btn" id="chapGo" style="margin-left:8px">Back to the main map</button></div>';""")
rep('$("#chapX").addEventListener("click", (kind !== "end" && !f.steps.length) ? closeFlow : go);', '$("#chapX").addEventListener("click", (kind !== "end" && !f.steps.length) ? closeFlow : go); { const ag = $("#chapAgain"); if (ag) ag.addEventListener("click", () => openFlow(FLOWS[0].id, true, false)); }')
rep('  TL.playing = false; setPlayIcon(); drawTL();\n}\nfunction buildTL', '  TL.playing = false; TL.phase = "outro"; $("#slide").classList.remove("on"); setPlayIcon(); chapBox("end"); drawTL();\n}\nfunction buildTL')
rep('if (TL.phase === "outro") { if (d < 0) { hideChap(); TL.phase = "steps"; showStep(n - 1); } return; }', 'if (TL.phase === "outro") { if (d < 0) { hideChap(); TL.phase = "steps"; showStep(n - 1); } else closeFlow(); return; }')
rep('const q = FLOWS[f.i + 1]; if (q) openFlow(q.id, true, false); }', 'const q = FLOWS[f.i + 1]; if (q) openFlow(q.id, true, false); else if (TL.phase === "outro") closeFlow(); else { pauseTL(); showOutro(); } }')
rep('const nx = FLOWS[f.i + 1]; if (nx) openFlow(nx.id, true, false); else rdStop();', 'const nx = FLOWS[f.i + 1]; if (nx) openFlow(nx.id, true, false); else { rdStop(); showOutro(); }')
rep("  STORY.f = null; STORY.steps = []; TL.phase = null;", "  STORY.f = null; STORY.steps = []; LAY_USER = {}; TL.phase = null;")
rep("el.innerHTML = '<div class=\"sl-h\"><span>Chapter ' + (f.i + 1) + ' \u00b7 Slide ' + (k + 1)", "el.innerHTML = (k === n - 1 && !FLOWS[f.i + 1] ? '<button type=\"button\" class=\"btn\" id=\"slEnd\">End of the story: back to the main map</button>' : '') + '<div class=\"sl-h\"><span>Chapter ' + (f.i + 1) + ' \u00b7 Slide ' + (k + 1)")
rep('  $("#slideX").addEventListener(', '  { const e1 = $("#slEnd"); if (e1) e1.addEventListener("click", closeFlow); }\n  $("#slideX").addEventListener(')
rep('if (f === "int") return String(Math.round(v));', 'if (f === "bud") return v >= 1000 ? "$" + (v / 1000).toFixed(v >= 1e4 ? 0 : 1) + "bn" : "$" + Math.round(v) + "m";\n  if (f === "int") return String(Math.round(v));')
rep('"pins", "pin-lab", "pulse"]\n', '"pins", "pin-lab", "pulse", "lawhi", "lawhi-lab"]\n')
left = collections.Counter(re.findall(r"[Oo]ffshore|leaked|Legally|Elsewhere|ICIJ|OFFSHORE|tax haven", h[:h.index("window.SPACE_DATA")] + h[h.index("</script>", h.index("window.SPACE_DATA")):].split('window.PLATE_IMG')[0]))
print("left-over template words outside the data:", left)
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h))
