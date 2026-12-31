# -*- coding: utf-8 -*-
"""Builds space_industry.html (First Come, First Served) on the shared story-map engine, taken from offshore.html.
Run:  python3 build.py [out.html]"""
import json, re, sys, os, base64, io, math, collections, html as H
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import common as C, story_a, story_b, orgs as OG, records as RC, essays as ES

REPO = HERE + "../"; TEMPLATE = REPO + "offshore.html"
DATA = HERE + "data/"
OUT = sys.argv[1] if len(sys.argv) > 1 else REPO + "space_industry.html"
BUILT = "30 December 2026"; BUILT_ISO = "2026-12-30"
TITLE = "Free for All"
LEDE = "Who owns the space industry, who pays for it, who writes its rules, and what it is doing to a sky the law says belongs to everyone."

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
SER["pay"] = {"label": "Working satellites, by country of owner", "unit": "", "fmt": "int", "breaks": [10, 100, 1000], "src": C.CELES, "srcname": CELN,
              "v": keepc(yr(D["pay"], 2026)), "none": "No working satellite registered to this country"}
SER["junk"] = {"label": "Tracked wreckage and dead rocket stages in orbit, by country of owner", "unit": "", "fmt": "int", "breaks": [10, 100, 1000], "src": C.CELES, "srcname": CELN,
               "v": keepc(yr(D["junk"], 2026)), "none": "None registered to this country"}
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
WDORG = [o for o in WD["rows"] if o["k"] != "port"]
for o in WDORG:
    PTS.append([round(o["lng"], 4), round(o["lat"], 4), o["n"], KI[o["k"]], o["d"], o["c"], GROUP.get(o["k"], 0), o["y"] or 0])
WDN = collections.Counter(o["k"] for o in WDORG)
WDC = collections.Counter(o["c"] for o in WDORG if o["c"])
WDG = collections.Counter(GROUP.get(o["k"], 0) for o in WDORG)
assert len(PTS) > 600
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
NHL = sum("h" in r for r in LA["rows"]); NAMZ = sum("Amazon Leo" in r["n"] for r in LIB)
LAU = {"asof": LA["asof"], "types": LA["types"], "prov": LA["prov"], "loc": LA["loc"], "hl": [list(x) for x in HL.H],
       "rows": [({k: v for k, v in r.items() if k not in ("h", "u")} if not r.get("x") else r) for r in LA["rows"]]}
top5 = sorted((r[4].split()[0] and int(r[4].split()[0]) for r in D["rings"]), reverse=True)[:5]
USLOC = {12, 27, 11, 21}
print("spaceports", len(SP), dict(SPN), "places", len({o["c"] for o in SP}), "launches", len(LIB), len(LA["rows"]), "highlighted", NHL)
checks2 = [(len(SP), 229), (len({o["c"] for o in SP}), 58), (SPN[0], 31), (SPN[1], 45), (SPN[2], 23), (SPN[3], 130), (sum(top5), 1058), (len(LIB), 495), (len(LA["rows"]), 501), (NHL, 80), (sum("h" in r for r in LIB), 74),
           (LTY["Communications"], 165), (LTY["Government/Top Secret"], 68), (NAMZ, 90), (LPR["SpaceX"], 138), (sum(v for k, v in LPR.most_common(5)), 355), (LLO[12] + LLO[27], 211), (LLO[13], 78), (LLO[11], 62), (LLO[10], 49), (LLO[14], 21), (sum(LLO[i] for i in USLOC), 293),
           (sum(LLO[i] for i in (8, 17, 185)), 10)]
for got, want in checks2: assert got == want, (got, want)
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
 {"t": "The Machine: What the Space Industry Is", "d": "What reaches the ground from orbit, how many satellites there are and whose, how much money is involved, and the five working parts."},
 {"t": "The Top: Who Writes the Rules", "d": "Five treaties with no enforcer, a registry that gives places to whoever files first, and the rules the launching countries wrote for themselves."},
 {"t": "The State: Who Pays, and What For", "d": "The public budgets behind the industry, the military share of them, and how close the regulators stand to the firms they license."},
 {"t": "The Owners: Who Holds the Sky", "d": "The company that launches and owns most of what is in orbit, who controls it, and the race among fleets to fill low orbit."},
 {"t": "The Ground: Where It Launches From", "d": "The launch sites, the communities moved or fenced out for them, what falls downrange and the workers who build the rockets."},
 {"t": "The Bill: What It Leaves Behind", "d": "Junk in orbit, hardware falling on land and through airspace, metal and soot in the upper air, and streaks across the night sky."},
 {"t": "The Next Claim, and the Whole in One View", "d": "The Moon's south pole, the first sale of a resource from beyond the Earth, and every level of the story together."},
]
FLOWS = story_a.FLOWS + story_b.FLOWS
NOTE_W = "This slide shades no country, because it explains something that applies everywhere."
RING_NOTE = " The rings are the 38 sites from which satellites have reached orbit, sized by the number of launches since 1957; hover over a ring for the count."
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
PARTDESC = ["Part 1 says what the space industry is: what it delivers to the ground, how many satellites there are and whose, and the five working parts.",
            "Part 2 starts at the top, with the treaties, the radio registry in Geneva and the rules the launching countries have written for themselves.",
            "Part 3 follows the public money, the military share of it and the ties between the regulators and the firms they license.",
            "Part 4 is ownership: the company that launches and owns most of what is in orbit, and the race among fleets to fill low orbit.",
            "Part 5 comes down to the ground, to the launch sites, the people moved for them and the workers who build the rockets.",
            "Part 6 is what is left behind: junk in orbit, falling hardware, metal in the upper air and a changed night sky.",
            "Part 7 covers the Moon, where the same pattern is starting again, and ends by putting every level in one view."]
ABOUT = """
<h2>About This Map</h2>

<p class="big">The space industry is the business of building rockets and satellites and selling what they do. This map shows who owns it, who pays for it, who writes its rules, and what it costs the people who had no part in those decisions.</p>

<p>It is written for a reader who has never been taught any of this. The story runs from the top down. It first explains the working parts. It then begins with the treaties and the bodies that hand out places in orbit, moves to the governments that pay and license, then to the companies that own, the places rockets leave from, and the waste left in orbit, in the air and on the ground. Each level is presented as a result of the one above it. Terms are explained where they first appear.</p>

<p>The map is about the industry as a system. It makes no judgement on the science done in space or on the worth of any single satellite, and the last essay in the reference library sets out the industry's own case.</p>


<h3>One Story in %(nparts)d Parts</h3>

<p>The story has %(nch)d chapters and %(nsl)d slides. %(parts)s</p>

<p>To follow the story in order, press Play the story. You can also pick any chapter from the list on the left. Each chapter opens with a box holding a one-line recap of the chapter before, the new chapter's introduction and a passage on what its slides show and why each matters. The box fades as the slides begin, and each slide's text appears in the panel on the right.</p>

<p>The buttons along the bottom play or pause, move one slide forward or back, switch chapters, change the reading speed and show or hide the slide text. Pressing <i>On the map</i> at the top of a slide leaves only the note saying what the map is drawing, and <i>Show the slide text</i> brings the text back. Words with a dotted underline are defined when you hover over them. Any box can be closed with its ×.</p>

<p>Slides marked <i>Regional Example</i> show one country's case of a wider pattern. There are %(nreg)d of them. Slides that compare countries shade every country the source has a figure for, in the bands shown in the key, and hovering over a country gives its figure.</p>


<h3>Hearing the Story Read Aloud</h3>

<p>The <i>Read aloud</i> control at the top of the screen reads each chapter introduction and each slide in turn, and moves to the next when it finishes. With an essay from the reference library open, it reads the essay instead, and returns to the story when the essay is closed. <i>Female</i> and <i>Male</i> choose the voice. The voices are the ones built into the reader's own browser and device, so they differ from one computer or phone to another, and a device with only one English voice will use it for both. Pressing the control again stops the reading.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Every slide has a note headed <i>On the map</i>. It says which countries, organisations, lines and points are drawn and why. A slide draws only what its own text or source names. Where a source gives a figure for every country it covers, every one of them is shaded. Where a slide explains a general rule, nothing is shaded and the note says so. The organisations a slide names are ringed.</p>


<h3>The Points: Five Layers</h3>

<p><b>The directory</b> has %(npl)d organisations with descriptions. It holds the United Nations bodies that keep the treaties and the radio registry, the national regulators that grant licences, the main space agencies and military space forces, the launch companies, the largest satellite operators and contractors, firms selling services on the Moon, and the auditors, researchers, courts and communities whose findings the story uses. Being in the directory means an organisation is a significant part of the system or of the record about it. The Method box says how much of the system the directory covers.</p>

<p><b>The rings</b> are the %(nrings)d sites from which satellites have reached orbit, each sized by the number of launches it has made since 1957. They are drawn on the slides that discuss launch sites and can be switched on at any time in the key.</p>

<p><b>The upward markers</b> are every spaceport in the world: %(nsp)d launch sites, whether open, closed or planned. Their colour says which, a planned site is drawn in outline, and a larger marker means more launches. Hovering gives a site's record. Clicking opens a card with the launches booked from it. <i>Show only the spaceports</i> in the key hides everything else.</p>

<p><b>The small dots</b> are every space organisation on the public record: %(nwd)d of them, taken from Wikidata rather than chosen for this map. They are shaded in two colours, for companies and for government bodies, and show their names when you zoom in. Hovering gives what each one is, its country and a line of description. This layer is the industry at large; the directory above is the smaller set of bodies the story itself uses.</p>

<p><b>The diamonds</b> are the %(nex)d documented records, each at the place it concerns.</p>

<p>The key can switch each kind on and off. <i>Show only the largest of each kind</i> hides %(nsm)d smaller bodies. <i>Show only the bodies with the most weight</i> leaves the %(ntop)d bodies of the closing slide. Place names are switched on and off in the basemap box on the right, below the choice of basemap and of globe or flat map.</p>


<h3>The Launch Box</h3>

<p>The box on the right headed <i>Upcoming launches</i> lists every flight on the public launch calendar, soonest first: %(nlau)d when this map was built. The %(nhl)d headliners are highlighted, each with a line on what it is. Clicking a launch turns the globe to its spaceport. The buttons show all of them, the headliners alone, or the military and secret ones. The list renews itself when the page is opened. While the story is playing, the <i>Launches</i> button above the slide brings the box back.</p>


<h3>The Index, the Story and the Reference Library</h3>

<p>The Index sits below the search box. It lists every organisation in the directory, every country named in the story and every documented record, in alphabetical order. Beneath it is the story, chapter by chapter. The Reference Library of %(ness)d essays has its own box at the lower left of the screen. The essays are not a second telling of the story. Each takes one criticism of the industry, such as a shared sky divided by filing, public money ending in private ownership, or waste nobody pays for, and gathers the case for it from across the chapters. The last essay sets out the defence.</p>


<h3>How to Read It</h3>

<p>Countries are shaded only while a story slide is playing. On slides that use a full dataset, a country left clear has no figure in the source. On other slides, a country that is not named is simply not part of that slide's source. Clicking any country at any time opens a card with every figure the map's datasets hold for it.</p>

<p>The %(nex)d documented records inside the chapters are the evidence for the claims. Each opens with one line on what it shows, then the detail, then a link to the source so that a reader can check the original.</p>

<p class="mute">The Method section explains what counts as a chapter, how slides are sourced, where the data comes from, how much of the system is mapped and what is not covered.</p>
""" % {"nparts": len(PARTS), "nch": len(FLOWS), "nsl": nslides, "parts": " ".join(PARTDESC), "nreg": nreg, "npl": len(PLAYERS), "nrings": len(RINGS), "nex": len(EX), "nsm": nsm, "ntop": ntop, "ness": len(ES.ESSAYS), "nwd": len(PTS), "nsp": len(SP), "nlau": len(LA["rows"]), "nhl": NHL}

rows_type = "".join("<tr><td>%s</td><td>%d</td><td>%d</td></tr>" % (H.escape(t[1]), bytype[t[0]], toptype[t[0]]) for t in TYPES)
rows_reg = "".join("<tr><td>%s</td><td>%d (%s)</td></tr>" % (REGNAME[k], v, pct(v, len(PLAYERS))) for k, v in byreg.most_common())
SERLIST = [("pay", "satellites the catalogue marks as operational, partly operational, on standby, spare or extended mission, in orbit around the Earth"), ("junk", "objects the catalogue types as debris or rocket body, in orbit around the Earth"),
           ("lsite", "launches are counted by the catalogue's international designator, so a launch that put nothing into orbit is not counted; launches from ships, aircraft and submarines are drawn as rings and not given to any country"),
           ("ost", "a list, not a measurement"), ("moon", "a list, not a measurement"), ("bloc", "a list, not a measurement; four countries are in both and are shown as Artemis signatories with a note")]
li_ser = "".join("<li><b>%s</b> (%s): %d countries%s.</li>" % (H.escape(SER[k]["label"]), H.escape(SER[k]["srcname"]), len(SER[k]["v"]), ("; " + t) if t else "") for k, t in SERLIST)
un_list = "; ".join("%s %d" % (H.escape(k), v) for k, v in sorted(D["pay_un"].items(), key=lambda z: -z[1])[:8])
METHOD = """
<h2>What the Map Shows</h2>

<p>The map has six layers: the story, the directory of organisations, every space organisation Wikidata holds a position for, every spaceport in the world, the rings marking the sites that have reached orbit, and the documented records, which appear inside the story as evidence and can be opened on their own. Beside it is a calendar of upcoming launches. The map was built on %(built)s.</p>


<h2>What Counts as a Chapter</h2>

<p>Each chapter covers one level of the system or one consequence of it. The order runs from the top down: the working parts, the treaties, the radio registry, the rules made by launching countries, public money, the military, the regulators, the owning companies, the launch sites, the waste, and the Moon.</p>


<h2>How Slides Are Sourced</h2>

<p>Every slide that states a fact names one source, linked beneath it, and each chapter lists further reading. Official publications are used wherever they exist: the United Nations Office for Outer Space Affairs, the International Telecommunication Union, the Federal Communications Commission, the Government Accountability Office, NASA and its Office of Inspector General, the Congressional Research Service, the National Oceanic and Atmospheric Administration, the European Space Agency and the Inter-American Court of Human Rights. Four peer-reviewed or submitted studies are used, on ozone, on metals in the stratosphere, on satellite trails in telescope images and on collision risk. Industry figures come from the Space Foundation, Novaspace and BryceTech. News reports are used for company events, for the reporting by Reuters on Ukraine, on spy satellites and on worker injuries, and for events of 2025 and 2026.</p>

<p><b>Counts made for this map.</b> Figures for working satellites, debris, launches by year and launches by site were counted for this map from the public satellite catalogue as published by CelesTrak on %(asof)s. The catalogue is the United States Space Force's record of tracked objects. It does not list some classified satellites, and its owner field follows the launching state's registration, so a satellite is counted for the country that registered it. Objects registered to the former Soviet Union are counted for Russia. The %(un)d working satellites registered to international organisations, to two countries jointly or to an owner not yet determined are not shaded for any country; the largest groups are: %(un_list)s.</p>

<p><b>Lists of treaty parties and signatories.</b> The lists of countries behind the three maps of treaties and accords were read from the tables kept by Wikipedia, which follow the depositaries' and NASA's records. The totals were checked against a United Nations or NASA statement where one exists: NASA counted 76 Artemis Accords signatories on 28 September 2026, and the three later signatures are from the Wikipedia table alone.</p>

<p><b>Statements of common knowledge.</b> A number of background facts are stated without their own link because they are matters of public record: the altitudes and periods of orbits; the dates and main articles of the five United Nations space treaties; the Bogotá Declaration of 1976; the end of deliberate degrading of the civilian GPS signal in 2000; the founding dates of national space commands; Donald Kessler's paper of 1978; the Federal Communications Commission's five-year rule of 2022; the details of the house struck in Florida in March 2024; and the head-office cities, founding dates and descriptions of the organisations in the directory. Readers who rely on any of these should check them.</p>

<p><b>Figures that are estimates.</b> China publishes no space budget, and the figure given for it is the consulting firm's estimate. Counts of debris from weapons tests differ between trackers and over time, and the slide gives the lower published figures. The figures for satellites applied for at the radio registry are one astronomer's reading of the filings. Most filed satellites will not be built, and the story says so.</p>


<h2>The Country Data</h2>

<p>%(ndata)d slides shade countries from a full list or count. Every country in the source is shaded; nothing is filtered.</p>

<ul>%(li_ser)s</ul>


<h2>Every Space Organisation on the Record</h2>

<p>The layer of small dots holds %(nwd)d organisations, read from Wikidata on %(wdasof)s through its public query service. Wikidata's own data is released into the public domain under the Creative Commons CC0 dedication.</p>

<p>Nothing was chosen by hand. An entry is on the map if Wikidata records it as any of the following and gives a position, either its own or its headquarters': a space agency; a launch service provider; a space company; an organisation whose industry is the space industry; a maker whose products include a launch vehicle; an aerospace manufacturer whose industry is the space industry; or the operator of at least one satellite. The spaceports Wikidata records are in the spaceport layer instead. The counts by kind are: %(wdkinds)s. Where an organisation meets more than one rule it is drawn once, under the first of those kinds. %(wdnolabel)d items that met a rule were left out because Wikidata holds no English name for them, and nothing else was dropped.</p>

<p>This is a record made by volunteers, so it is uneven. It holds %(wdus)d entries for the United States and a handful for most countries, it is fuller for organisations with a Wikipedia article, and an organisation missing from it is not necessarily missing from the industry. Its descriptions, countries and founding years are Wikidata's, not this map's, and are not checked here. It is drawn as a separate layer for that reason: the directory of %(npl2)d bodies is the set the story uses and states its sources for.</p>


<h2>Every Spaceport</h2>

<p>The layer holds %(nsp)d launch sites. It merges five public lists: the list of rocket launch sites kept by Wikipedia; the launch locations in Launch Library 2; every item Wikidata records as a spaceport; the launch sites in the CelesTrak satellite catalogue; and the American aviation regulator's list of spaceports. Entries within 25 kilometres of each other were treated as one site unless the lists clearly name two. Nothing in the five lists was left out for being small, old or doubtful. The card for each site names the lists it came from.</p>

<p>The sites are put in four classes. <i>Launches to orbit since 2020</i> (%(s0)d) follows the satellite catalogue, and includes three places counted with a neighbour: the Kennedy Space Center, the commercial pads at Wenchang and the port of Haiyang. <i>Open</i> (%(s1)d) means a source gives the site as active or it holds a current American licence. <i>Planned</i> (%(s2)d) covers sites announced, under construction, or finished with no launch. <i>Closed</i> (%(s3)d) covers the rest, including places for which no source gives a date, so a few of them may still be used for small rockets. Sites on the Moon are not included. Fifteen planned sites are listed by their source without a position and are placed at the town, airport, island or region named.</p>


<h2>The Launch Calendar</h2>

<p>The calendar is Launch Library 2, a public database kept by The Space Devs, a group of volunteers. A copy of its %(nlib)d upcoming launches from 30 December 2026 is stored in this page. When the page is opened, the reader's browser asks Launch Library 2 for the current list and shows that instead, and keeps it for six hours. If the request fails, the stored copy is shown with flights that should have left taken out. Next Spaceflight, another public calendar, does not offer its list for reuse, so it is linked and not copied. All 18 launches on its first page on 30 December 2026 are in the list here.</p>

<p>The %(nhl)d headliners were picked for this map. A launch is highlighted if it carries people or a craft built for them, goes to the Moon, a planet, an asteroid or a comet, carries a major telescope, is the first flight of a large new rocket, or is a first of its kind in business. The list takes in every future mission on the site When Rockets Fly. %(nx)d of those have no entry in Launch Library 2 yet and were added by hand, with a source for each. Dates given only as a year or a quarter are targets, and most will slip. The label <i>Military or secret</i> follows the database's own category, which leaves out some launches with a military customer.</p>


<h2>The Rings</h2>

<p>Each ring is one of the %(nrings)d launch sites named in the catalogue, sized by the number of launches from it that placed at least one object in orbit since 1957. Hovering over a ring also gives its count since 2020. Sites at sea and air-launch areas are placed at their usual operating area. The site codes are the catalogue's; their coordinates were added for this map.</p>


<h2>How Much of the System Is Mapped</h2>

<table class="cov">
<tr><th>Kind</th><th>In the directory</th><th>Counted among the bodies with most weight</th></tr>
%(rows_type)s
</table>

<p><b>What can be measured.</b> The operators in the directory own the five largest low-orbit fleets, which together are %(fleet)s of the %(active)s working satellites in the catalogue, or %(fleetpct)s. The launch companies and agencies in the directory operate the sites behind %(lpct)s of the launches since 2020.</p>

<table class="cov">
<tr><th>Region</th><th>Bodies in the directory</th></tr>
%(rows_reg)s
</table>

<p><b>What cannot.</b> There is no public list of the world's space companies, which number in the thousands, so no percentage can be given for the share of them that is mapped. The directory holds the bodies the story names and the largest of each kind. It leans heavily toward the United States, where most of the satellites, most of the money and most of the published audits are.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject and what the story covers</th><th>Depth</th></tr>
<tr><td><b>How the industry works</b><div class="mute">Orbits, the chain from rocket to customer, launch sites, radio frequencies and positions. Missing: how rockets and satellites are engineered, satellite manufacturing as a business, and space insurance.</div></td><td>Full for a first reader</td></tr>
<tr><td><b>Who writes the rules</b><div class="mute">The five treaties, the United Nations committee, the radio registry, the American licensing agencies, national resource laws, the Artemis Accords and the rival lunar project. Missing: export controls, remote-sensing licences, and the licensing systems of China, Russia, India and Europe in detail.</div></td><td>Moderate; mostly United States below treaty level</td></tr>
<tr><td><b>Who pays</b><div class="mute">World government budgets, the military share, cost-plus contracting, public support for one company, launch indemnity. Missing: country-by-country budgets on the map, European and Chinese contracting, and private venture investment.</div></td><td>Moderate</td></tr>
<tr><td><b>Military use</b><div class="mute">The Space Force budget, a spy-satellite contract, weapons tests, control of navigation signals. Missing: jamming and cyber attacks on satellites, nuclear weapons in space, and the military programmes of China and Russia in detail.</div></td><td>Partial</td></tr>
<tr><td><b>Ownership</b><div class="mute">Launch and satellite shares, the 2026 share sale, the five largest fleets. Missing: the Earth-imaging business and who buys the pictures, satellite television, and most of the space tourism business.</div></td><td>Moderate</td></tr>
<tr><td><b>Launch sites and workers</b><div class="mute">Four displacements, one court ruling, one company town, one booster fall, one company's injury record. Missing: Kwajalein, Baikonur's fuel contamination, Kodiak, the Mahia Peninsula, and working conditions at other firms.</div></td><td>Partial</td></tr>
<tr><td><b>Waste</b><div class="mute">Tracked junk by owner, the collision cascade, falls onto land, airspace closures, metals and soot in the upper air, satellite trails. Missing: radio interference with astronomy, effects on wildlife, the carbon cost of launches, and the plans to remove debris.</div></td><td>Moderate</td></tr>
<tr><td><b>The Moon and beyond</b><div class="mute">The south pole, safety zones, one resource contract, one objection. Missing: Mars, asteroid mining ventures, private space stations and contamination of other worlds by Earth life.</div></td><td>Partial</td></tr>
</table>

<p>Most of the measured examples are from the United States. That reflects where three-quarters of the satellites are owned and where auditors, courts and reporters have published the most. It should not be read as a claim that other countries' programmes behave better.</p>
""" % {"built": BUILT, "asof": ASOF, "un": unassigned, "un_list": un_list, "ndata": ndata, "li_ser": li_ser, "nrings": len(RINGS), "rows_type": rows_type, "rows_reg": rows_reg,
       "fleet": format(sum(D["names"][k] for k in ("STARLINK", "ONEWEB", "KUIPER", "HULIANWANG", "QIANFAN")), ","), "active": format(D["active"], ","),
       "fleetpct": pct(sum(D["names"][k] for k in ("STARLINK", "ONEWEB", "KUIPER", "HULIANWANG", "QIANFAN")), D["active"]),
       "lpct": pct(sum(L_[c] for c in ("United States", "China", "Russia", "Kazakhstan", "France", "India", "Japan", "New Zealand")), 1499),
       "nwd": len(PTS), "wdasof": WD["asof"], "npl2": len(PLAYERS), "wdus": WDC["United States"], "wdnolabel": WDNONAME,
       "wdkinds": "; ".join("%s %d" % (H.escape(WDKIND[k].lower()), WDN[k]) for k in ["agency", "launch", "spaceco", "industry", "maker", "aero", "operator"] if WDN[k]),
       "nsp": len(SP), "s0": SPN[0], "s1": SPN[1], "s2": SPN[2], "s3": SPN[3], "nlib": len(LIB), "nx": len(LA["rows"]) - len(LIB), "nhl": NHL}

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
resub(r"/\* Legally Elsewhere:.*?\*/", "/* Free for All: who owns the space industry, who pays for it, who writes its rules and what it leaves behind.\n   Built on the shared story-map engine. The map is organised by flows: chapters that play as a story on the map.\n   Players (the major bodies, and the bodies whose findings the story rests on) sit at their head-office cities; the records are evidence inside the flows. */")
rep("const D = window.OFFSHORE_DATA;", "const D = window.SPACE_DATA;")
rep("schools: true, ba: true, ex: false", "schools: true, ports: true, portOnly: false, ba: false, ex: false")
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
      """  if (GIGA) h += '<label class="chk"><input type="checkbox" data-lay="schools"' + (S.schools ? " checked" : "") + '><span class="sw dot" style="background:' + P.sch[0] + '"></span>Every space organisation on the record <span class="n" style="margin-left:auto">' + GIGA.total.toLocaleString("en") + '</span></label>' +
    '<div class="desc">' + (D.ptg || []).map((g, i) => '<span style="white-space:nowrap"><i class="sw dot" style="background:' + P.sch[i * 2] + '"></i>' + esc(g) + '</span>').join(" ") +
    '<br>Every organisation Wikidata records as a space agency, a launch provider, a space company, a firm whose industry is the space industry, a maker of launch vehicles or the operator of a satellite, wherever it gives a position. These are not the map\\'s own selection and are not the directory above: they are the whole of the public record. Hover a point for what it is. Source: Wikidata (CC0).</div>';""")
rep("""(GIGA ? '<br>' + esc(GIGA.total.toLocaleString("en") + " " + D.ba.total.toLocaleString("en") + "") : "")""",
    """(GIGA ? '<br>' + esc(GIGA.total.toLocaleString("en") + " space organisations on the public record \u00b7 " + PORTS.length + " spaceports \u00b7 " + D.lau.rows.length + " upcoming launches") : "")""")
rep("Where leaked offshore entities were registered <span", "Where rockets leave from <span")
resub(r"Each ring is a country, territory or American state named as the place of registration in the public database of offshore leaks, sized by the number of companies, trusts and foundations registered there\. They appear on their own in Chapter 2\. Hover for the count\.",
      "Each ring is a site from which satellites have reached orbit, sized by the number of launches since 1957. Hover for the count.")
rep("""Number(p.c).toLocaleString("en") + ' entities in the leaked files were registered here<br>Source: ICIJ, Offshore Leaks Database</span>'""",
    """Number(p.c).toLocaleString("en") + ' launches that reached orbit since 1957' + (p.d ? ', ' + esc(p.d) : '') + '<br>Source: CelesTrak satellite catalogue</span>'""")
rep("The largest bodies in the offshore system, and the researchers, journalists and inspectors the story rests on, each in its head-office city.", "The largest bodies in the space industry and its oversight, and the auditors, researchers and courts the story rests on, each in its head-office city.")
rep("The regulators and registers of the largest centres, the states behind them, the four accounting firms, the largest offshore law firms, formation firms and private banks, and the bodies that write the rules.",
    "The bodies that keep the treaties and the radio registry, the licensing desks, the agencies and military forces with the largest budgets, and the companies that own the most.")
rep("Ticked, the map hides the smaller bodies, such as a promotional body, a mid-sized firm or a research group, and leaves every large one.", "Ticked, the map hides the smaller bodies, such as a small national agency, a mid-sized firm or a research group, and leaves every large one.")
rep("Each essay takes one of the main criticisms made of the offshore system", "Each essay takes one of the main criticisms made of the space industry")
rep("""One story in ' + PARTS.length + ' parts. It starts with what offshore is and how it is built, then follows the companies, the fortunes and the criminals that use it, the other trades that moved there, and who pays for it. Click a chapter to start there.""",
    """One story in ' + PARTS.length + ' parts. It starts with what the space industry is, then works from the treaties at the top down through the governments that pay and the companies that own to the launch pad, and ends with what is left behind. Click a chapter to start there.""")
# ---- the spaceport layer and the launch box (add.js, add.css)
rep("</style>\n</head>", open(HERE + "add.css", encoding="utf-8").read() + "</style>\n</head>") if "</style>\n</head>" in h else resub(r"</style>", open(HERE + "add.css", encoding="utf-8").read() + "</style>")
rep("/* ---------- tooltip and glossary ---------- */", open(HERE + "add.js", encoding="utf-8").read() + "\n/* ---------- tooltip and glossary ---------- */")
rep('<div id="legBox" class="card">', """<div id="ovSw" class="card"><button type="button" data-ov="lau" title="Every launch on the public calendar">Upcoming launches</button><button type="button" data-ov="leg" title="The map's layers and toggles">On the map</button></div>
  <div id="lauBox" class="card"><div class="bh"><span class="psec">Upcoming launches</span><span id="lauUp"></span></div><div id="lauNext"></div><div id="lauCtl" class="lz-ctl"></div><input class="inp" id="lauQ" type="search" placeholder="Search a mission, rocket, company or site" autocomplete="off"><div id="lauList" class="scroll"></div>
    <div id="lauFoot">Click a launch to see its spaceport. Times are your own. From <a href="https://thespacedevs.com/llapi" target="_blank" rel="noopener">Launch Library 2</a>; see also <a href="https://nextspaceflight.com/launches/" target="_blank" rel="noopener">Next Spaceflight</a>, <a href="https://whenrocketsfly.com/" target="_blank" rel="noopener">When Rockets Fly</a>.</div></div>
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
    '<div class="desc">' + PST.map((g, i) => '<span style="display:flex;align-items:center"><i class="sw pad' + (i === 2 ? ' o' : '') + '" style="background:' + (i === 2 ? 'var(--accent-hi)' : portSw(i)) + '"></i>' + esc(g) + '<span class="n" style="margin-left:auto">' + pc[i] + '</span></span>').join("") + 'A larger marker means more launches. Sites that are planned are drawn in outline. Hover for the record, click for the launches booked from there.</div>' +
    '<label class="chk sub2"><input type="checkbox" id="portOnly"' + (S.portOnly ? " checked" : "") + '>Show only the spaceports</label><div class="desc ind">Hides every other point and line.</div>' + h; }
  h += '<label class="chk"><input type="checkbox" data-lay="ba"'""")
rep('  $("#legBody").innerHTML = h;\n', '  $("#legBody").innerHTML = h; $("#portOnly").addEventListener("change", (e) => { setPortOnly(e.target.checked); if (e.target.checked && !STORY.f) wholeWorld(); });\n')
rep("  buildLib(); wireRD();\n", "  buildLib(); wireRD(); wireLau();\n")
rep("openExample, navGo, showStep,", "openExample, openPort, lzGo, setPortOnly, LZ, PORTS, navGo, showStep,")
left = collections.Counter(re.findall(r"[Oo]ffshore|leaked|Legally|Elsewhere|ICIJ|OFFSHORE|tax haven", h[:h.index("window.SPACE_DATA")] + h[h.index("</script>", h.index("window.SPACE_DATA")):].split('window.PLATE_IMG')[0]))
print("left-over template words outside the data:", left)
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h))
