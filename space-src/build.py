# -*- coding: utf-8 -*-
"""Builds space_industry.html (Free for All) on the shared story-map engine, taken from offshore.html.
Run:  python3 build.py [out.html]"""
import json, re, sys, os, base64, io, math, collections, html as H
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import common as C, story, orgs as OG, records as RC, essays as ES

REPO = HERE + "../"; TEMPLATE = REPO + "offshore.html"
DATA = HERE + "data/"
OUT = sys.argv[1] if len(sys.argv) > 1 else REPO + "space_industry.html"
BUILT = "31 December 2026"; BUILT_ISO = "2026-12-31"
TITLE = "Free for All"
LEDE = "Who is going to the Moon and Mars, who pays for it, who writes the rules, and who ends up owning the way there."

h = open(TEMPLATE, encoding="utf-8").read()
TV = "window.OFFSHORE_DATA = "
a = h.index(TV) + len(TV); b = h.index("</script>", a)
old = json.loads(h[a:b].strip().rstrip(";"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in old["cty"].items()}
REG = old["regions"]; CEN = dict(old["cen"])
ALIAS = {"South Korea": "Korea, Rep.", "North Korea": "Korea, DPR", "Turkey": "Turkiye"}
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
SER["lsite"] = {"label": "Launches that reached orbit from this country's territory, 2020 to 2026", "unit": "", "fmt": "int", "breaks": [10, 50, 200], "src": C.CELES, "srcname": CELN,
                "v": keepc(yr(D["lcty"], 2026)), "tip": {iso("France"): "all from Kourou in French Guiana", iso("Kazakhstan"): "all from Baikonur, which Russia leases", iso("New Zealand"): "all by the American-owned company Rocket Lab"},
                "none": "No launch to orbit from here since 2020"}
ost = {**{c: 1 for c in D["ost_p"]}, **{c: 0 for c in D["ost_s"] if c not in D["ost_p"]}}
SER["ost"] = {"label": "Outer Space Treaty of 1967", "unit": "", "cat": 1, "cats": ["Signed but never ratified", "Party to the treaty"], "breaks": [0.5], "src": C.UNSTATUS,
              "srcname": "List of parties to the Outer Space Treaty as kept by Wikipedia from the depositaries' records (118 parties and 20 signatories as of October 2025)",
              "v": keepc({k: [v, 2025] for k, v in ost.items()}), "none": "Neither signed nor joined"}
moon = {**{c: 1 for c in D["moon_p"]}, **{c: 0 for c in D["moon_s"]}}
SER["moon"] = {"label": "Moon Agreement of 1979", "unit": "", "cat": 1, "cats": ["Signed but never ratified", "Party to the agreement"], "breaks": [0.5], "src": C.MOONTEXT,
               "srcname": "List of parties to the Moon Agreement as kept by Wikipedia from the United Nations treaty records (17 parties, 4 signatories)",
               "v": keepc({k: [v, 2026] for k, v in moon.items()}), "tip": {iso("France"): "signed in 1980", iso("India"): "signed in 1982"}, "none": "Not a party. Saudi Arabia joined in 2012 and has withdrawn"}
both = [c for c in D["artemis"] if c in D["ilrs"]]
bloc = {**{c: 0 for c in D["ilrs"]}, **{c: 1 for c in D["artemis"]}}
SER["bloc"] = {"label": "Moon blocs: the Artemis Accords and the International Lunar Research Station", "unit": "", "cat": 1, "cats": ["Member of the Chinese and Russian lunar station project only", "Signed the Artemis Accords"], "breaks": [0.5],
               "src": C.ARTWIKI, "srcname": "Lists of Artemis Accords signatories (79, to 13 December 2026) and of members of the International Lunar Research Station (13) as kept by Wikipedia; NASA confirmed 76 signatories on 28 September 2026",
               "v": keepc({k: [v, 2026] for k, v in bloc.items()}), "tip": {iso(c): "also a member of the Chinese and Russian lunar station project" for c in both}, "none": "Joined neither"}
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
          (L_["New Zealand"], 78), (L_["Russia"], 75), (L_["Kazakhstan"], 57), (len(D["rings"]), 38), (len(D["artemis"]), 79), (len(D["ilrs"]), 13), (len(both), 4), (len(D["ost_p"]), 118), (len(D["ost_s"]), 20),
          (len(D["moon_p"]), 17), (len(D["moon_s"]), 4), (unassigned, 411), (sum(D["paysyr"][str(y)] for y in range(1957, 1987)), 3560)]
for got, want in checks: assert got == want, (got, want)
assert round(100.0 * P_["United States"] / D["active"]) == 75 and round(100.0 * D["names"]["STARLINK"] / D["active"]) == 63
assert round(100.0 * (J_["Russia"] + J_["United States"] + J_["China"]) / (D["debris"] + D["rb"])) == 95
assert int(RB["Cape Canaveral and Kennedy Space Center, Florida"][4].split()[0]) + int(RB["Vandenberg, California"][4].split()[0]) == 697
assert 746909 / D["active"] > 40 and round(1e6 / D["active"]) == 56 and 207152 + 148696 > 355000

# ---------------------------------------------------------------- the entity layer: space organisations and sites from Wikidata
WD = json.load(open(DATA + "entities.json"))
WDKIND = dict(WD["kinds"])
PTK = [WDKIND[k] for k in ["agency", "launch", "spaceco", "industry", "maker", "aero", "operator", "port"]]
KI = {k: i for i, k in enumerate(["agency", "launch", "spaceco", "industry", "maker", "aero", "operator", "port"])}
GROUP = {"agency": 1}          # 0 companies, 1 government bodies; the spaceports are in the layer of their own below
GROUPNAME = ["Companies", "Government agencies and public bodies"]
PTS = []
WDORG = [o for o in WD["rows"] if o["k"] not in ("port", "operator")]   # spaceports have a layer of their own; bodies recorded only as satellite operators are outside this map's scope
NOPER = sum(o["k"] == "operator" for o in WD["rows"])
for o in WDORG:
    PTS.append([round(o["lng"], 4), round(o["lat"], 4), o["n"], KI[o["k"]], o["d"], o["c"], GROUP.get(o["k"], 0), o["y"] or 0])
WDN = collections.Counter(o["k"] for o in WDORG)
WDC = collections.Counter(o["c"] for o in WDORG if o["c"])
WDG = collections.Counter(GROUP.get(o["k"], 0) for o in WDORG)
assert len(PTS) == 310 and NOPER == 349
print("entities", len(PTS), dict(WDN), "groups", dict(WDG))
WDNONAME = 16   # items that met a rule and have no English name
assert WDNONAME + len(WD["rows"]) == 769
POW = {"total": len(PTS)}

# ---------------------------------------------------------------- every spaceport, and the launch calendar
SP = json.load(open(DATA + "spaceports.json"))["rows"]
PORTS = [[o["lng"], o["lat"], o["n"], o["c"], o["st"], o.get("tot") or 0, o.get("s20") or 0, o["dates"], o.get("note", ""), o.get("ids", []), [k for k in ("CT", "LL", "FAA", "WP", "WD") if k in o["src"]]] for o in SP]
SPN = collections.Counter(o["st"] for o in SP)
import headliners as HL
LA = json.load(open(DATA + "launches.json"))
LIB = [r for r in LA["rows"] if not r.get("x")]
LTY = collections.Counter(LA["types"][r["ty"]] for r in LIB); LPR = collections.Counter(LA["prov"][r["pr"]] for r in LIB); LLO = collections.Counter(r["lo"] for r in LIB)
BYRE = re.compile(HL.BY); MOONRE = re.compile(HL.MOON)
BYR = [r for r in LA["rows"] if BYRE.search(r["n"])]
NHL = sum("h" in r for r in LA["rows"]); NAMZ = sum("Amazon Leo" in r["n"] for r in LIB)
LAU = {"asof": LA["asof"], "types": LA["types"], "prov": LA["prov"], "loc": LA["loc"], "hl": [list(x) for x in HL.H], "by": HL.BY,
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
TYPES = OG.TYPES; TK = {t[0] for t in TYPES}
groups = collections.defaultdict(list)
for o in OG.O: groups[o[4]].append(o)
PLAYERS, PK = [], {}
for city, lst in groups.items():
    lng, lat = OG.CITY[city]; n = len(lst)
    for j, (k, name, t, country, cty, url, d, top, sm) in enumerate(lst):
        assert t in TK, t; assert k not in PK, k
        if n == 1: x, y = lng, lat
        else:
            ring = 0; idx = j; cap = 6
            while idx >= cap: idx -= cap; ring += 1; cap = 6 * (ring + 1)
            rad = 0.045 * (ring + 1); ang = 2 * math.pi * idx / min(cap, n - (j - idx)) + ring * 0.5
            x = lng + rad * math.cos(ang) / max(0.3, math.cos(math.radians(lat))); y = lat + rad * math.sin(ang)
        c = cn(country)
        cityname = {"Melbourne FL": "Melbourne, Florida", "San Jose CR": "San José", "Cambridge MA": "Cambridge, Massachusetts", "Evry": "Évry-Courcouronnes", "Brasilia": "Brasília"}.get(city, city)
        p = {"k": k, "n": name, "t": t, "c": c, "city": cityname, "url": url, "cite": "", "d": d, "sm": sm, "top": top, "own": [], "prec": "city", "links": [], "flows": [],
             "lat": round(y, 4), "lng": round(x, 4), "r": CTY[c]["r"]}
        PLAYERS.append(p); PK[k] = p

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
 {"t": "The Machine: What Space Exploration Is", "d": "Who has gone beyond Earth orbit, what it costs and the working parts."},
 {"t": "The Top: Who Writes the Rules", "d": "Treaties with no enforcer, and the rules the countries with rockets wrote for themselves."},
 {"t": "The Money: Who Pays, and Who Owns", "d": "The public budgets behind the Moon programme, the companies that own the landers, and the science that was cut."},
 {"t": "The Ground: Where It Launches From", "d": "The launch sites, the communities moved for them, and the rocket being tested for the Moon and Mars."},
 {"t": "The Next Claim, and the Whole in One View", "d": "The Moon's south pole, the first sale of a resource from beyond the Earth, Mars, and every level together."},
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
            if st["pl"]: bits.append("the ringed organisations are those the text names or whose findings it uses")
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

# words that must not appear
ALLTEXT = " ".join([f["sum"] + " " + f["bridge"] + " " + f["rec"] + " " + f["kick"] + " " + f["title"] + " " + " ".join(s["t"] + " " + s["cap"] for s in f["steps"]) for f in FLOWS] + [e["html"] + " " + e["kick"] + " " + e["title"] for e in ES.ESSAYS]
                   + [e["d"] + " " + e["inside"] + " " + e["n"] for e in EX] + [p["d"] for p in PLAYERS] + list(RC.GLOSS.values()) + [x[1] for x in HL.H] + [x[5] for x in HL.X] + [o.get("note", "") for o in SP])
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
PARTDESC = ["Part 1 says what space exploration is: who has gone beyond Earth orbit, what it costs and the working parts.",
            "Part 2 starts at the top, with the treaties and the rules the countries with rockets have written for themselves.",
            "Part 3 follows the public money to the Moon rocket, the landers two companies own, and the Mars mission that was cut.",
            "Part 4 comes down to the ground, to the launch sites, the people moved for them and the rocket being tested for the Moon and Mars.",
            "Part 5 covers the Moon and Mars, where the first claims are being made, and ends by putting every level in one view."]
ABOUT = """
<h2>About This Map</h2>

<p class="big">This map is about space exploration: sending people and machines beyond Earth orbit, to the Moon, the planets and the asteroids. It shows who is going, who pays, who writes the rules and who ends up owning the way there.</p>

<p>Satellites that circle the Earth are outside its scope. It is written for a reader who has never been taught any of this, and it runs from the top down: the treaties, the governments that pay, the companies that own, the launch pads, and the Moon and Mars. Terms are explained where they first appear.</p>


<h3>One Story in %(nparts)d Parts</h3>

<p>The story has %(nch)d chapters and %(nsl)d slides. %(parts)s</p>

<p>To follow the story in order, press Play the story. You can also pick any chapter from the list on the left. Each chapter opens with a box holding a one-line recap of the chapter before and the new chapter's introduction. The box fades as the slides begin, and each slide's text appears in the panel on the right.</p>

<p>The buttons along the bottom play or pause, move one slide forward or back, switch chapters, change the reading speed and show or hide the slide text. Words with a dotted underline are defined when you hover over them. Any box can be closed with its ×.</p>

<p>Slides marked <i>Regional Example</i> show one country's case of a wider pattern. Slides that compare countries shade every country the source has a figure for, and hovering over a country gives its figure.</p>


<h3>Hearing the Story Read Aloud</h3>

<p>The <i>Read aloud</i> control at the top of the screen reads each chapter introduction and each slide in turn, and moves to the next when it finishes. With an essay from the reference library open, it reads the essay instead. <i>Female</i> and <i>Male</i> choose the voice. The voices are the ones built into the reader's own browser and device, so they differ from one computer or phone to another.</p>


<h3>The Two Launch Site Layers</h3>

<p><b>Where rockets leave from</b> is on when the map opens. It draws a ring at each of the %(nrings)d sites that have put something into orbit. A bigger ring means more launches since 1957. It answers one question: where has spaceflight really happened, and how much?</p>

<p><b>Every spaceport in the world</b> is off until you tick it. It draws an upward marker at all %(nsp)d launch sites on the public record. That takes in the %(nrings)d ringed sites and adds every other one: sites that are open and have never reached orbit, sites that are planned, and sites that have closed. The marker's colour says which. Clicking a marker lists the launches booked from it.</p>

<p>The first layer is a count of what has flown. The second is a register of every place built or planned for it.</p>


<h3>The Other Points</h3>

<p><b>The directory</b> has %(npl)d organisations with descriptions: the United Nations office that keeps the treaties, the licensing desks, the main space agencies, the laboratories that build planetary craft, the rocket companies and contractors, firms selling landings and resources on the Moon, and the auditors, researchers, courts and communities whose findings the story uses.</p>

<p><b>The small dots</b> are %(nwd)d space organisations taken from Wikidata rather than chosen for this map, shaded in two colours for companies and government bodies. Hovering gives what each one is.</p>

<p><b>The diamonds</b> are the %(nex)d documented records, each at the place it concerns.</p>

<p>The key can switch each kind on and off. <i>Show only the largest of each kind</i> hides %(nsm)d smaller bodies. <i>Show only the bodies with the most weight</i> leaves the %(ntop)d bodies of the closing slide. Place names are switched on and off beside the Flat map button in the basemap box.</p>


<h3>The Launch Box</h3>

<p>The box on the right headed <i>Upcoming launches</i> lists every flight on the public launch calendar, soonest first: %(nlau)d when this map was built. Each tab carries a date. Where no launch day has been announced, the date is the last day of the month, quarter or year the calendar gives, and the tab says so. <i>Moon and planets</i> shows the %(nby)d flights that leave Earth orbit. The %(nhl)d headliners are highlighted, each with a line on what it is. Clicking a launch turns the globe to its spaceport. The − button pulls the box up out of the way.</p>


<h3>The Reference Library</h3>

<p>The Reference Library of %(ness)d essays sits under the title box. Each essay takes one criticism of how exploration is run and gathers the case for it from across the chapters, with the reply its defenders make.</p>

<p class="mute">The Method section explains how slides are sourced, where the data comes from and what is not covered.</p>
""" % {"nparts": len(PARTS), "nch": len(FLOWS), "nsl": nslides, "parts": " ".join(PARTDESC), "npl": len(PLAYERS), "nrings": len(RINGS), "nex": len(EX), "nsm": nsm, "ntop": ntop, "ness": len(ES.ESSAYS), "nwd": len(PTS), "nsp": len(SP), "nlau": len(LA["rows"]), "nhl": NHL, "nby": len(BYR)}

rows_type = "".join("<tr><td>%s</td><td>%d</td><td>%d</td></tr>" % (H.escape(t[1]), bytype[t[0]], toptype[t[0]]) for t in TYPES)
rows_reg = "".join("<tr><td>%s</td><td>%d (%s)</td></tr>" % (REGNAME[k], v, pct(v, len(PLAYERS))) for k, v in byreg.most_common())
SERLIST = [("lsite", "launches are counted by the catalogue's international designator, so a launch that put nothing into orbit is not counted; launches from ships, aircraft and submarines are drawn as rings and not given to any country"),
           ("ost", "a list, not a measurement"), ("moon", "a list, not a measurement"), ("bloc", "a list, not a measurement; four countries are in both and are shown as Artemis signatories with a note")]
li_ser = "".join("<li><b>%s</b> (%s): %d countries%s.</li>" % (H.escape(SER[k]["label"]), H.escape(SER[k]["srcname"]), len(SER[k]["v"]), ("; " + t) if t else "") for k, t in SERLIST)
METHOD = """
<h2>What the Map Shows</h2>

<p>The map covers space exploration beyond Earth orbit. Satellites in Earth orbit, and the companies that only operate them, are left out. It has the story, a directory of organisations, a layer of space organisations from Wikidata, the rings marking the sites that have reached orbit, every spaceport in the world, and the documented records. Beside it is a calendar of upcoming launches. The map was built on %(built)s.</p>


<h2>How Slides Are Sourced</h2>

<p>Every slide that states a fact names one source, linked beneath it, and each chapter lists further reading. Official publications are used wherever they exist: the United Nations Office for Outer Space Affairs, NASA and its Office of Inspector General, and the Inter-American Court of Human Rights. Budget figures come from the consulting firm Novaspace. News reports are used for company events, for the Reuters reporting on worker injuries, and for events of 2025 and 2026.</p>

<p><b>Counts made for this map.</b> Launches by year and by site were counted from the public satellite catalogue as published by CelesTrak on %(asof)s. The catalogue is the United States Space Force's record of tracked objects. The figures for flights leaving Earth orbit were counted from the launch calendar stored in this page, by the rule given below.</p>

<p><b>Lists of treaty parties and signatories.</b> The lists of countries behind the three maps of treaties and accords were read from the tables kept by Wikipedia, which follow the depositaries' and NASA's records. NASA counted 76 Artemis Accords signatories on 28 September 2026, and the three later signatures are from the Wikipedia table alone.</p>

<p><b>Statements of common knowledge.</b> A number of background facts are stated without their own link because they are matters of public record: the Apollo flights and their crews; the dates of the first Moon landings by the Soviet Union, the United States, China, India and Japan and by two American companies; the three sites of NASA's deep space antennas; the dates and main articles of the United Nations space treaties; and the head-office cities and descriptions of the organisations in the directory. Readers who rely on any of these should check them.</p>

<p><b>Figures that are estimates or plans.</b> The 18 billion dollar figure for the Moon landers is the inspector's projection to 2030. Landing dates for the American and Chinese crews are the agencies' own targets. Novaspace's exploration total is its estimate, since China publishes no budget.</p>


<h2>The Country Data</h2>

<p>%(ndata)d slides shade countries from a full list or count. Every country in the source is shaded; nothing is filtered.</p>

<ul>%(li_ser)s</ul>


<h2>Space Organisations From Wikidata</h2>

<p>The layer of small dots holds %(nwd)d organisations, read from Wikidata on %(wdasof)s through its public query service. Wikidata's data is released into the public domain under the Creative Commons CC0 dedication.</p>

<p>An entry is on the map if Wikidata records it as any of the following and gives a position: a space agency; a launch service provider; a space company; an organisation whose industry is the space industry; a maker whose products include a launch vehicle; or an aerospace manufacturer whose industry is the space industry. The counts by kind are: %(wdkinds)s. A further %(noper)d bodies that Wikidata records only as the operator of a satellite were on this layer in the map's first version and have been taken off, because satellites are outside the map's scope. %(wdnolabel)d items were left out because Wikidata holds no English name for them.</p>

<p>This is a record made by volunteers, so it is uneven. It holds %(wdus)d entries for the United States and a handful for most countries. Its descriptions, countries and founding years are Wikidata's and are not checked here.</p>


<h2>The Directory</h2>

<p>The directory's %(npl2)d bodies were chosen for this map. Three of them were added from the listings of Jane's Space Systems and Industry 2010-2011 for their part in Moon and planetary missions: the Jet Propulsion Laboratory, the Lavochkin Association and the Institute of Space and Astronautical Science. Their descriptions here are brought up to date.</p>

<table class="cov">
<tr><th>Kind</th><th>In the directory</th><th>Counted among the bodies with most weight</th></tr>
%(rows_type)s
</table>

<table class="cov">
<tr><th>Region</th><th>Bodies in the directory</th></tr>
%(rows_reg)s
</table>


<h2>The Rings and the Spaceports</h2>

<p>Each ring is one of the %(nrings)d launch sites named in the satellite catalogue, sized by the number of launches from it that placed at least one object in orbit since 1957. Hovering over a ring also gives its count since 2020.</p>

<p>The spaceport layer holds %(nsp)d launch sites. It merges five public lists: the list of rocket launch sites kept by Wikipedia; the launch locations in Launch Library 2; every item Wikidata records as a spaceport; the launch sites in the CelesTrak catalogue; and the American aviation regulator's list of spaceports. Entries within 25 kilometres of each other were treated as one site unless the lists clearly name two. Nothing in the five lists was left out.</p>

<p>The sites are put in four classes. <i>Launches to orbit since 2020</i> (%(s0)d) follows the satellite catalogue. <i>Open</i> (%(s1)d) means a source gives the site as active or it holds a current American licence. <i>Planned</i> (%(s2)d) covers sites announced, under construction, or finished with no launch. <i>Closed</i> (%(s3)d) covers the rest, including places for which no source gives a date. Fifteen planned sites are listed by their source without a position and are placed at the town, airport, island or region named.</p>


<h2>The Launch Calendar</h2>

<p>The calendar is Launch Library 2, a public database kept by The Space Devs, a group of volunteers. A copy of its %(nlib)d upcoming launches from 30 December 2026 is stored in this page, with %(nx)d missions added by hand from named sources. When the page is opened, the reader's browser asks Launch Library 2 for the current list and shows that instead, and keeps it for six hours. Every launch the database lists is shown, whatever it carries. Next Spaceflight, another public calendar, does not offer its list for reuse, so it is linked and not copied.</p>

<p><b>Dates.</b> The database gives every launch a date and says how exact it is. Where it is exact to the day or the minute, the tab shows that day. Where the database knows only the month, quarter, half-year or year, it stores the last day of that period, and the tab shows that date with the words <i>no day set</i>. Those dates are targets, and most will slip.</p>

<p><b>Moon and planets.</b> A launch is counted as leaving Earth orbit if it is bound for the Moon, a planet, an asteroid or a comet: %(nby)d of the %(nlau)d stored. Crewed flights that stay in Earth orbit, among them Artemis III, and space telescopes are not counted.</p>

<p><b>Headliners.</b> The %(nhl)d headliners were picked for this map. A launch is highlighted if it carries people or a craft built for them, goes to the Moon, a planet, an asteroid or a comet, carries a major telescope, is the first flight of a large new rocket, or is a first of its kind in business. The list takes in every future mission on the site When Rockets Fly.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject and what the story covers</th><th>Depth</th></tr>
<tr><td><b>Everything in Earth orbit</b><div class="mute">Satellites, satellite internet, space stations, debris and military space are left out by design.</div></td><td>None</td></tr>
<tr><td><b>Who writes the rules</b><div class="mute">The treaties, the United Nations committee, national resource laws, the Artemis Accords and the rival lunar project. Missing: export controls, rules against carrying Earth life to other worlds, and the licensing systems of China, Russia, India and Europe.</div></td><td>Moderate</td></tr>
<tr><td><b>Who pays and who owns</b><div class="mute">World exploration budgets, the American Moon rocket and landers, one cancelled Mars mission. Missing: the budgets and contractors of China, Europe, India, Japan and Russia, and private investment.</div></td><td>Moderate; mostly United States</td></tr>
<tr><td><b>Launch sites and workers</b><div class="mute">Four displacements, one company town, two failed test flights, one company's injury record. Missing: Kwajalein, Baikonur's fuel contamination, and working conditions at other firms.</div></td><td>Partial</td></tr>
<tr><td><b>The Moon and beyond</b><div class="mute">The south pole, safety zones, one resource contract, one objection, one clause on Mars. Missing: asteroid mining ventures in detail, the science done by planetary missions, and the plans for bases.</div></td><td>Partial</td></tr>
</table>

<p>Most of the measured examples are from the United States. That reflects where most of the money is spent and where auditors, courts and reporters have published the most. It should not be read as a claim that other countries' programmes behave better.</p>
""" % {"built": BUILT, "asof": ASOF, "ndata": ndata, "li_ser": li_ser, "nrings": len(RINGS), "rows_type": rows_type, "rows_reg": rows_reg,
       "nwd": len(PTS), "wdasof": WD["asof"], "npl2": len(PLAYERS), "wdus": WDC["United States"], "wdnolabel": WDNONAME, "noper": NOPER,
       "wdkinds": "; ".join("%s %d" % (H.escape(WDKIND[k].lower()), WDN[k]) for k in ["agency", "launch", "spaceco", "industry", "maker", "aero"] if WDN[k]),
       "nsp": len(SP), "s0": SPN[0], "s1": SPN[1], "s2": SPN[2], "s3": SPN[3], "nlib": len(LIB), "nx": len(LA["rows"]) - len(LIB), "nhl": NHL, "nby": len(BYR), "nlau": len(LA["rows"])}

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
centred("FREE", font(26), 1012, 3.0)
d.line([(cx - 52, 1054), (cx + 52, 1054)], fill=ink, width=2)
centred("FOR ALL", font(22), 1062, 2.4)
buf = io.BytesIO(); img.save(buf, "WEBP", quality=90, method=6)
open(HERE + "plate.webp", "wb").write(buf.getvalue())
bg = Image.new("RGBA", img.size, (20, 30, 30, 255)); bg.alpha_composite(img); bg.convert("RGB").crop((0, 960, 260, 1140)).resize((780, 540)).save("/tmp/check_cart.png")
h = h[:pa] + base64.b64encode(buf.getvalue()).decode() + h[pb:]

# ---------------------------------------------------------------- assemble
DATA_OUT = {"meta": {"built": BUILT_ISO, "title": TITLE}, "types": TYPES, "regions": REG, "parts": PARTS, "flows": FLOWS, "players": PLAYERS, "ex": EX, "cty": CTY, "gloss": RC.GLOSS, "cen": CEN,
            "series": SER, "storyser": sorted(used_ser), "pts": PTS, "ptk": PTK, "pow": POW, "ptg": GROUPNAME, "ports": PORTS, "lau": LAU, "ba": {"pts": RINGS, "total": len(RINGS)}, "essays": ES.ESSAYS, "dg": []}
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
resub(r"/\* Legally Elsewhere:.*?\*/", "/* Free for All: who is going to the Moon and Mars, who pays, who writes the rules and who ends up owning the way there.\n   Built on the shared story-map engine. The map is organised by flows: chapters that play as a story on the map.\n   Players (the major bodies, and the bodies whose findings the story rests on) sit at their head-office cities; the records are evidence inside the flows. */")
rep("const D = window.OFFSHORE_DATA;", "const D = window.SPACE_DATA;")
rep("schools: true, ba: true, ex: false", "schools: true, ports: false, portOnly: false, ba: true, ex: false")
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
      map.addSource("schools", { type: "geojson", data: FC(D.pts.map((p) => ptF([p[0], p[1]], { n: p[2], r: D.ptk[p[3]], d: p[4] || "", c: p[5] || "", g: p[6], y: p[7] || 0 }))) });
      addL({ id: "schools", type: "circle", source: "schools",
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.7, 4, 2.6, 7, 3.6, 9, 4.6, 13, 6.5],
                 "circle-color": schCol(), "circle-stroke-color": P.halo, "circle-stroke-width": 0.6,
                 "circle-opacity": ["interpolate", ["linear"], ["zoom"], 0, 0.55, 4, 0.7, 7, 0.9, 10, 0.95], "circle-pitch-alignment": "map" } });
      addL({ id: "school-lab", type: "symbol", source: "schools", minzoom: 5.4,
        layout: { "text-field": ["get", "n"], "text-font": ["Jost-Regular"], "text-size": 10, "text-offset": [0, 0.8], "text-anchor": "top", "text-max-width": 11, "text-optional": true },
        paint: { "text-color": P.ink, "text-halo-color": P.halo, "text-halo-width": 1.3 } });
    } catch (e) { console.warn("entity layer unavailable", e); }
  }""")
rep("function schoolHtml(p) {", "function schCol() { return [\"match\", [\"get\", \"g\"], 1, P.sch[2], P.sch[0]]; }\nfunction schoolHtml(p) {")
resub(r"  const cap = \(x\) => String\(x\)\.replace\(/_/g, \" \"\)\.replace\(/\^\./, \(c\) => c\.toUpperCase\(\)\);\n  const bits = \[p\.r \? cap\(p\.r\) : \"\", p\.d \? cap\(p\.d\) : \"\"\]\.filter\(Boolean\)\.join\(\" \· \"\);\n  return '<b>' \+ esc\(p\.n \|\| \"Unnamed\"\) \+ '</b><br><span class=\"mute\">' \+ \(bits \? esc\(bits\) \+ '<br>' : ''\) \+ '</span>';",
      """  const head = [p.r || "", p.c || "", p.y ? "founded " + p.y : ""].filter(Boolean).join(" \u00b7 ");
  return '<b>' + esc(p.n || "Unnamed") + '</b><br><span class="mute">' + (head ? esc(head) + '<br>' : '') + (p.d ? esc(p.d) + '<br>' : '') + 'Source: Wikidata</span>';""")
rep('if (map.getLayer("schools")) map.setPaintProperty("schools", "circle-color", P.sch[0]);',
    'if (map.getLayer("schools")) { map.setPaintProperty("schools", "circle-color", schCol()); map.setPaintProperty("schools", "circle-stroke-color", P.halo); }\n  if (map.getLayer("school-lab")) { map.setPaintProperty("school-lab", "text-color", P.ink); map.setPaintProperty("school-lab", "text-halo-color", P.halo); }')
resub(r"  if \(GIGA\) h \+= '<label class=\"chk\"><input type=\"checkbox\" data-lay=\"schools\"' \+ \(S\.schools \? \" checked\" : \"\"\) \+ '><span class=\"sw dot\" style=\"background:' \+ P\.sch\[0\] \+ '\"></span>Points <span class=\"n\" style=\"margin-left:auto\">' \+ GIGA\.total\.toLocaleString\(\"en\"\) \+ '</span></label>' \+\n    '<div class=\"desc\"></div>';",
      """  if (GIGA) h += '<label class="chk"><input type="checkbox" data-lay="schools"' + (S.schools ? " checked" : "") + '><span class="sw dot" style="background:' + P.sch[0] + '"></span>Space organisations on the public record <span class="n" style="margin-left:auto">' + GIGA.total.toLocaleString("en") + '</span></label>' +
    '<div class="desc">' + (D.ptg || []).map((g, i) => '<span style="white-space:nowrap"><i class="sw dot" style="background:' + P.sch[i * 2] + '"></i>' + esc(g) + '</span>').join(" ") +
    '<br>Every organisation Wikidata records as a space agency, a launch provider, a space company, a firm in the space industry or a maker of launch vehicles, wherever it gives a position. Bodies that only operate satellites are left off. Hover a point for what it is. Source: Wikidata (CC0).</div>';""")
rep("""(GIGA ? '<br>' + esc(GIGA.total.toLocaleString("en") + " " + D.ba.total.toLocaleString("en") + "") : "")""",
    """(GIGA ? '<br>' + esc(GIGA.total.toLocaleString("en") + " space organisations on the public record \u00b7 " + PORTS.length + " spaceports \u00b7 " + D.lau.rows.length + " upcoming launches, " + D.lau.rows.filter((r) => new RegExp(D.lau.by).test(r.n)).length + " of them beyond Earth orbit") : "")""")
rep("Where leaked offshore entities were registered <span", "Where rockets leave from <span")
resub(r"Each ring is a country, territory or American state named as the place of registration in the public database of offshore leaks, sized by the number of companies, trusts and foundations registered there\. They appear on their own in Chapter 2\. Hover for the count\.",
      "Where spaceflight has happened: a ring at each of the 38 sites that have put something into orbit, bigger for more launches since 1957. Hover for the count. For every site, used or not, tick <i>Every spaceport in the world</i> above.")
rep("""Number(p.c).toLocaleString("en") + ' entities in the leaked files were registered here<br>Source: ICIJ, Offshore Leaks Database</span>'""",
    """Number(p.c).toLocaleString("en") + ' launches that reached orbit since 1957' + (p.d ? ', ' + esc(p.d) : '') + '<br>Source: CelesTrak satellite catalogue</span>'""")
rep("The largest bodies in the offshore system, and the researchers, journalists and inspectors the story rests on, each in its head-office city.", "The largest bodies in space exploration and its oversight, and the auditors, researchers and courts the story rests on, each in its head-office city.")
rep("The regulators and registers of the largest centres, the states behind them, the four accounting firms, the largest offshore law firms, formation firms and private banks, and the bodies that write the rules.",
    "The office that keeps the treaties, the licensing desks, the agencies with the largest budgets, and the companies that build the rockets and landers.")
rep("Ticked, the map hides the smaller bodies, such as a promotional body, a mid-sized firm or a research group, and leaves every large one.", "Ticked, the map hides the smaller bodies, such as a small national agency, a mid-sized firm or a research group, and leaves every large one.")
rep("Each essay takes one of the main criticisms made of the offshore system", "Each essay takes one of the main criticisms made of how space exploration is run")
rep("""One story in ' + PARTS.length + ' parts. It starts with what offshore is and how it is built, then follows the companies, the fortunes and the criminals that use it, the other trades that moved there, and who pays for it. Click a chapter to start there.""",
    """One story in ' + PARTS.length + ' parts. It starts with who has gone beyond Earth orbit, then works from the treaties down through the governments that pay and the companies that own to the launch pad, and ends on the Moon and Mars. Click a chapter to start there.""")
# ---- the spaceport layer and the launch box (add.js, add.css)
rep("</style>\n</head>", open(HERE + "add.css", encoding="utf-8").read() + "</style>\n</head>") if "</style>\n</head>" in h else resub(r"</style>", open(HERE + "add.css", encoding="utf-8").read() + "</style>")
rep("/* ---------- tooltip and glossary ---------- */", open(HERE + "add.js", encoding="utf-8").read() + "\n/* ---------- tooltip and glossary ---------- */")
rep('<div id="legBox" class="card">', """<div id="ovSw" class="card"><button type="button" data-ov="lau" title="Every launch on the public calendar">Upcoming launches</button><button type="button" data-ov="leg" title="The map's layers and toggles">On the map</button></div>
  <div id="lauBox" class="card"><div class="bh"><span class="psec">Upcoming launches</span><span class="bhr"><span id="lauUp"></span><button id="toggleLau" class="tog" type="button" title="Pull this box up or down">\u2212</button></span></div><div id="lauNext"></div><div id="lauCtl" class="lz-ctl"></div><input class="inp" id="lauQ" type="search" placeholder="Search a mission, rocket, company or site" autocomplete="off"><div id="lauList" class="scroll"></div>
    <div id="lauFoot">Click a launch to see its spaceport. Times are your own. <i>No day set</i>: the date is the end of the month, quarter or year announced. From <a href="https://thespacedevs.com/llapi" target="_blank" rel="noopener">Launch Library 2</a>; see also <a href="https://nextspaceflight.com/launches/" target="_blank" rel="noopener">Next Spaceflight</a>, <a href="https://whenrocketsfly.com/" target="_blank" rel="noopener">When Rockets Fly</a>.</div></div>
  <div id="legBox" class="card">""")
rep('title="Show the On the map box, with the map\'s toggles">On the map</button></div>', 'title="Show the On the map box, with the map\'s toggles">On the map</button><button type="button" data-view="lau" title="Show the calendar of upcoming launches">Launches</button></div>')
rep('document.body.classList.toggle("leg-view", v === "leg");', 'document.body.classList.toggle("leg-view", v === "leg"); document.body.classList.toggle("lau-story", v === "lau");')
rep('  addL({ id: "ba", type: "circle"', '  addPorts();\n  addL({ id: "ba", type: "circle"')
rep('["ba", "arcs-all-case"', '["ports", "ports-lab", "ba", "arcs-all-case"')
rep('  setPlayers(); paintOverview();\n}\nfunction vis(', '  restylePorts(); setPlayers(); paintOverview();\n}\nfunction vis(')
rep('vis("ex", S.ex); vis("schools", S.schools);', 'vis("ex", S.ex); vis("schools", S.schools); visPorts();')
rep('  vis("ba", !!S.ba || !!s.rings); if (map.getLayer("ba")', '  vis("schools", S.schools); visPorts(); vis("ba", !!S.ba || !!s.rings); if (map.getLayer("ba")')
rep('"arcs-now", "dots", "ba", "schools"];', '"arcs-now", "dots", "ports", "ba", "schools"];')
rep('    else if (f.layer.id === "schools") tip(schoolHtml(p)', '    else if (f.layer.id === "ports") tip(portHtml(p), oe.clientX, oe.clientY);\n    else if (f.layer.id === "schools") tip(schoolHtml(p)')
rep('{ layers: ["players", "ex-story", "ex", "arcs-hit"].filter(', '{ layers: ["players", "ex-story", "ex", "ports", "arcs-hit"].filter(')
rep('const pl = fs.filter((f) => f.layer.id === "players"); if (!pl.length) return fs;', 'const near1 = (f) => f.layer.id === "players" || f.layer.id === "ports", pl = fs.filter(near1); if (!pl.length) return fs;')
rep('return pl.concat(fs.filter((f) => f.layer.id !== "players")); };', 'return pl.concat(fs.filter((f) => !near1(f))); };')
rep('      const f = fs[0], p = f.properties;\n      const its = [];', '      const f = fs[0], p = f.properties;\n      if (f.layer.id === "ports") return openPort(p.i, false);\n      const its = [];')
rep('else if (s[0] === "m") openEssay(s[1]);', 'else if (s[0] === "s") openPort(s[1], false); else if (s[0] === "m") openEssay(s[1]);')
rep('  ESSAYS.forEach((m) => { if ((m.title', '  PORTS.forEach((p) => { if ((p.n + " " + p.c).toLowerCase().includes(q)) out.push(["s", p.i, p.n, "spaceport \u00b7 " + p.c]); });\n  LZ.rows.forEach((r) => { if ((r.n + " " + r.r).toLowerCase().includes(q)) out.push(["z", r.id, r.n, "launch \u00b7 " + lzDate(r, true)]); });\n  ESSAYS.forEach((m) => { if ((m.title')
rep('else if (k === "m") openEssay(v); else openExample(+v, true);', 'else if (k === "m") openEssay(v); else if (k === "s") openPort(+v, true); else if (k === "z") lzGo(v); else openExample(+v, true);')
rep('placeholder="Find a chapter, an organisation, a country, a record or an essay"', 'placeholder="Find a chapter, organisation, country, spaceport or launch"')
rep("  h += '<label class=\"chk\"><input type=\"checkbox\" data-lay=\"ba\"'", """  { const pc = [0, 0, 0, 0]; PORTS.forEach((p) => pc[p.st]++);
    h = '<label class="chk"><input type="checkbox" data-lay="ports"' + (S.ports ? " checked" : "") + '><span class="sw pad" style="background:' + portSw(0) + '"></span>Every spaceport in the world <span class="n" style="margin-left:auto">' + PORTS.length + '</span></label>' +
    '<div class="desc">' + PST.map((g, i) => '<span style="display:flex;align-items:center"><i class="sw pad' + (i === 2 ? ' o' : '') + '" style="background:' + (i === 2 ? 'var(--accent-hi)' : portSw(i)) + '"></i>' + esc(g) + '<span class="n" style="margin-left:auto">' + pc[i] + '</span></span>').join("") + 'Every launch site on the public record, whether it has reached orbit or not, with planned and closed ones. The rings below are only the 38 that have reached orbit. A larger marker means more launches, and planned sites are in outline. Click one for the launches booked from there.</div>' +
    '<label class="chk sub2"><input type="checkbox" id="portOnly"' + (S.portOnly ? " checked" : "") + '>Show only the spaceports</label><div class="desc ind">Hides every other point and line.</div>' + h; }
  h += '<label class="chk"><input type="checkbox" data-lay="ba"'""")
rep('  $("#legBody").innerHTML = h;\n', '  $("#legBody").innerHTML = h; $("#portOnly").addEventListener("change", (e) => { setPortOnly(e.target.checked); if (e.target.checked && !STORY.f) wholeWorld(); });\n')
rep("  buildLib(); wireRD();\n", "  buildLib(); wireRD(); wireLau();\n")
rep("openExample, navGo, showStep,", "openExample, openPort, lzGo, setPortOnly, LZ, PORTS, navGo, showStep,")

# ---- layout: the title box and the library box are one width and sit flush; place names beside the Flat map button
rep("""'<label class="chk" style="margin-top:12px"><input type="checkbox" id="tNames"' + (NAMES ? " checked" : "") + '><span class="sw" style="background:transparent"></span>Place names on the map</label>' +
    '<div class="desc">Untick to hide country, city and sea names on every basemap.</div>';""",
    """'<label class="chk nm" title="Untick to hide country, city and sea names on every basemap"><input type="checkbox" id="tNames"' + (NAMES ? " checked" : "") + '>Place names</label>';""")
rep("""data-proj="mercator">Flat map</button></div>' +""", """data-proj="mercator">Flat map</button>' +""")
rep("""'>Place names</label>';""", """'>Place names</label></div>';""")
rep('<div class="psec">View</div><div class="seg">', '<div class="psec">View</div><div class="seg vw">')
rep('function libSize() { const el = $("#lib"); document.documentElement.style.setProperty("--libh", (el.getBoundingClientRect().height + 12) + "px"); }',
    'function libSize() { const el = $("#lib"), k = $("#key"), wide = window.innerWidth > 820; document.documentElement.style.setProperty("--libh", (el.getBoundingClientRect().height + (wide ? 0 : 12)) + "px");\n  if (!wide) { el.style.top = ""; return; } const b = k.getBoundingClientRect(); el.style.top = (b.height ? Math.round(b.bottom) - 1 : 12) + "px"; }')
rep('libSize(); window.addEventListener("resize", libSize);', 'libSize(); window.addEventListener("resize", libSize); if (window.ResizeObserver) { const ro = new ResizeObserver(() => libSize()); ro.observe($("#key")); ro.observe($("#lib")); }')
# the rings are on when the map opens; inside the story they are drawn on the slides about launch sites, or once the reader has ticked them
rep('vis("ba", !!S.ba || !!(STORY.f && TL.seg >= 0 && STORY.steps[TL.seg] && STORY.steps[TL.seg].rings));',
    'vis("ba", STORY.f ? !!(TL.seg >= 0 && STORY.steps[TL.seg] && STORY.steps[TL.seg].rings) || (!!S.ba && BA_SET) : !!S.ba);')
rep('  vis("schools", S.schools); visPorts(); vis("ba", !!S.ba || !!s.rings);', '  vis("schools", S.schools); visPorts(); vis("ba", !!s.rings || (!!S.ba && BA_SET));')
# the rings are on from the start, so they are drawn lighter: a faint fill and a thin outline in the basemap's own line colour
rep('"circle-color": P.ln, "circle-opacity": 0.3,\n             "circle-stroke-color": "#ffffff", "circle-stroke-width": 1.5, "circle-stroke-opacity": 0.95,', '"circle-color": P.ln, "circle-opacity": 0.13,\n             "circle-stroke-color": P.ln, "circle-stroke-width": 1.3, "circle-stroke-opacity": 0.95,')
rep('setPaintProperty("ba", "circle-stroke-color", "#ffffff")', 'setPaintProperty("ba", "circle-stroke-color", P.ln)')
# entering the story folds the library away with the title box, so the two stay stacked and clear of the chapter box
rep('const k = $("#key"); k.classList.add("min"); $("#toggleKey").textContent = "+";\n    const t = $("#tr")', 'const k = $("#key"); k.classList.add("min"); $("#toggleKey").textContent = "+";\n    const lb = $("#lib"); lb.classList.add("min"); $("#libTog").innerHTML = "+";\n    const t = $("#tr")')
left = collections.Counter(re.findall(r"[Oo]ffshore|leaked|Legally|Elsewhere|ICIJ|OFFSHORE|tax haven", h[:h.index("window.SPACE_DATA")] + h[h.index("</script>", h.index("window.SPACE_DATA")):].split('window.PLATE_IMG')[0]))
print("left-over template words outside the data:", left)
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h))
