# -*- coding: utf-8 -*-
"""Builds shadow_banks.html (The Shadow Half) on the shared story-map engine, taken from offshore.html.
Run:  python3 build.py [out.html]   (paths below are those of the build machine and need adjusting)"""
import json, re, sys, os, base64, io, math, collections, html as H
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import common as C, story_a, story_b, orgs as OG, records as RC, essays as ES

REPO = "/home/claude/maps/"; TEMPLATE = REPO + "offshore.html"
DATA = HERE + "data/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out/shadow_banks.html"
BUILT = "17 December 2026"; BUILT_ISO = "2026-12-17"
TITLE = "The Shadow Half"
LEDE = "How more than half of the world's money came to sit with lenders that are not banks, who runs them, who watches them and who pays when they fail."

h = open(TEMPLATE, encoding="utf-8").read()
TV = "window.OFFSHORE_DATA = "
a = h.index(TV) + len(TV); b = h.index("</script>", a)
old = json.loads(h[a:b].strip().rstrip(";"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in old["cty"].items()}
ISO2NAME = {v["iso"]: n for n, v in CTY.items()}
REG = old["regions"]; CEN = dict(old["cen"])
ALIAS = {"Türkiye": "Turkiye", "Turkey": "Turkiye", "South Korea": "Korea, Rep.", "Korea": "Korea, Rep.", "Hong Kong SAR": "Hong Kong", "Russia": "Russian Federation", "Bahamas": "Bahamas, The"}
def cn(n):
    n2 = ALIAS.get(n, n)
    if n2 not in CTY and n in CTY: n2 = n
    assert n2 in CTY, "country not in map: " + n; return n2
for k in list(ALIAS):
    if ALIAS[k] not in CTY and k in CTY: del ALIAS[k]
def iso(n): return CTY[cn(n)]["iso"]

# ---------------------------------------------------------------- country series
FSB = json.load(open(DATA + "fsb2025.json")); WB = json.load(open(DATA + "wb.json"))
GROUPS = ("21+EA group", "29 group", "Advanced economies", "Emerging markets", "Euro area", "FSB jurisdictions")
J = {n: v for n, v in FSB.items() if n not in GROUPS}
assert len(J) == 28, len(J)
GMR, DASH = C.GMR, "Financial Stability Board, Global Monitoring Dashboard on Nonbank Financial Intermediation 2026 (underlying data, end of 2025)"
SER = {}
SER["share"] = {"label": "Share of all financial assets held outside banks", "unit": "%", "breaks": [30, 50, 70], "src": GMR, "srcname": DASH,
                "v": {iso(n): [v["share"], 2025] for n, v in J.items()}, "tip": {iso(n): "%s trillion dollars outside banks; banks hold %s per cent" % (format(v["nbfi"], ".2f"), format(v["bankshare"], ".0f")) for n, v in J.items()},
                "none": "Not in the Board's count"}
SER["usd"] = {"label": "Assets held by financial firms that are not banks, trillion US dollars", "unit": "", "fmt": "d1", "breaks": [1, 5, 20], "src": GMR, "srcname": DASH,
              "v": {iso(n): [v["nbfi"], 2025] for n, v in J.items()}, "none": "Not in the Board's count"}
SER["gdp"] = {"label": "Assets held outside banks, as a percentage of yearly output", "unit": "%", "breaks": [150, 300, 600], "src": GMR, "srcname": DASH,
              "v": {iso(n): [round(v["gdp"]), 2025] for n, v in J.items()}, "tip": {iso(n): "%s trillion dollars" % format(v["nbfi"], ".2f") for n, v in J.items()}, "none": "Not in the Board's count"}
SER["chg"] = {"label": "Rise in the share of financial assets held outside banks, 2008 to 2025, percentage points", "unit": "", "fmt": "d1", "breaks": [5, 10, 20], "src": GMR, "srcname": DASH + "; the map subtracts the 2008 share from the 2025 share",
              "v": {iso(n): [round(v["share"] - v["share08"], 1), 2025] for n, v in J.items()}, "tip": {iso(n): "%s per cent in 2008, %s per cent in 2025" % (format(v["share08"], ".1f"), format(v["share"], ".1f")) for n, v in J.items()},
              "none": "Not in the Board's count"}
MEMBERS = ["Argentina", "Australia", "Brazil", "Canada", "China", "France", "Germany", "Hong Kong SAR", "India", "Indonesia", "Italy", "Japan", "Korea", "Mexico", "Netherlands", "Russia", "Saudi Arabia",
           "Singapore", "South Africa", "Spain", "Switzerland", "Türkiye", "United Kingdom", "United States"]
mem_page = open(DATA + "fsb_members.html", encoding="utf-8", errors="ignore").read()
heads = [H.unescape(re.sub(r"<[^>]+>", "", x)).strip().rstrip("*") for x in re.findall(r"<h[2345][^>]*>(.*?)</h[2345]>", mem_page, flags=re.S)]
for m in MEMBERS: assert {"United Kingdom": "UK", "United States": "US"}.get(m, m) in heads, "not on the Board's member page: " + m
assert "European Commission" in heads and "European Central Bank (ECB)" in heads
assert "Russian authorities have agreed not to participate in FSB meetings at present" in re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", mem_page))
for bad in ("Luxembourg", "Ireland", "Cayman Islands", "Belgium", "Chile"): assert bad not in heads, bad
MEMISO = {iso(n) for n in MEMBERS}
NOSEAT = sorted(n for n in J if iso(n) not in MEMISO)
assert NOSEAT == ["Belgium", "Cayman Islands", "Chile", "Ireland", "Luxembourg"], NOSEAT
SER["fsbm"] = {"label": "Seats on the Financial Stability Board, 2026", "unit": "", "cat": 1, "cats": ["In the yearly count, no seat of its own", "Has a seat on the Board"], "breaks": [0.5], "src": C.FSBMEM,
               "srcname": "Financial Stability Board, Members of the FSB (page updated 3 November 2026)", "v": {**{iso(n): [1, 2026] for n in MEMBERS}, **{iso(n): [0, 2026] for n in NOSEAT}},
               "tip": {iso("Russia"): "listed with a note that its authorities have agreed not to take part in meetings at present", iso("Luxembourg"): "represented through European Union bodies",
                       iso("Ireland"): "represented through European Union bodies", iso("Belgium"): "represented through European Union bodies", iso("Cayman Islands"): "18.93 trillion dollars of nonbank assets"},
               "none": "No seat. The European Union also has a seat"}
keepc = lambda d: {k: v for k, v in d.items() if k in CEN}
SER["wbp"] = {"label": "Pension fund assets, as a percentage of yearly output", "unit": "%", "breaks": [10, 50, 100], "src": C.WBGFDD, "srcname": "World Bank, Global Financial Development Database, series GFDD.DI.13 (latest year from 2015 to 2020)",
              "v": keepc(WB["wbp"]), "none": "No figure published"}
SER["wbn"] = {"label": "Assets of financial firms other than banks, as a percentage of yearly output", "unit": "%", "breaks": [10, 30, 60], "src": C.WBGFDD,
              "srcname": "World Bank, Global Financial Development Database, series GFDD.DI.03 (latest year from 2015 to 2021)", "v": keepc(WB["wbn"]), "none": "No figure published"}
for k, s in SER.items():
    for i2 in s["v"]: assert i2 in CEN, (k, i2)

# ---------------------------------------------------------------- figures quoted in the story, checked against the data
V = lambda k, n: SER[k]["v"][iso(n)][0]
G = FSB["21+EA group"]
near = lambda x, y, tol=0.006: abs(x - y) <= tol * max(abs(y), 1e-9) + 0.051
checks = [(G["nbfi"], 298.1), (G["share"], 52.5), (G["share08"], 40.0), (G["bank"], 210.8), (G["gdp"], 299.6), (V("share", "United States"), 66.5), (V("share", "China"), 26.5), (V("share", "Luxembourg"), 94.1),
          (V("share", "Cayman Islands"), 98.3), (V("usd", "United States"), 105.82), (V("usd", "Luxembourg"), 23.35), (V("usd", "Cayman Islands"), 18.93), (V("usd", "Ireland"), 11.09),
          (V("usd", "Luxembourg") + V("usd", "Cayman Islands") + V("usd", "Ireland"), 53.37), (V("wbn", "South Africa"), 84.0), (V("wbn", "Thailand"), 60.0), (V("wbn", "Morocco"), 59.5)]
for got, want in checks: assert near(got, want), (got, want)
assert V("usd", "United Kingdom") + V("usd", "Japan") + V("usd", "Germany") + V("usd", "France") < 53.37
assert V("gdp", "Luxembourg") > 20000
assert 13187 + 18360 == 31547
rose = [n for n in J if V("chg", n) > 0]; assert len(rose) >= 26, len(rose)

# ---------------------------------------------------------------- the rings: nonbank assets by place
RINGS = []
RLL = {"United States": (-98.5, 39.5), "Cayman Islands": (-81.38, 19.29), "Luxembourg": (6.13, 49.61), "Ireland": (-6.26, 53.35), "Hong Kong": (114.17, 22.30), "Singapore": (103.82, 1.35), "Canada": (-79.38, 43.65),
       "United Kingdom": (-0.10, 51.51), "China": (116.40, 39.90), "Japan": (139.69, 35.69), "Australia": (151.21, -33.87), "Brazil": (-46.63, -23.55), "India": (72.88, 19.08), "France": (2.35, 48.86), "Germany": (8.68, 50.11),
       "Netherlands": (4.90, 52.37), "Switzerland": (8.54, 47.37)}
for n, v in sorted(J.items(), key=lambda z: -z[1]["nbfi"]):
    ll = RLL.get(n) or tuple(CEN[iso(n)])
    RINGS.append([round(ll[0], 3), round(ll[1], 3), v["nbfi"], cn(n) if cn(n) != "Korea, Rep." else "South Korea", "nonbank assets"])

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
        p = {"k": k, "n": name, "t": t, "c": c, "city": city.replace(" AL", ", Alabama").replace(" VA", ", Virginia"), "url": url, "cite": "", "d": d, "sm": sm, "top": top, "own": [], "prec": "city", "links": [], "flows": [],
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
 {"t": "The Other Half: What a Shadow Bank Is", "d": "What a shadow bank does, the three protections it works without, how much money it holds and its five main kinds."},
 {"t": "The Top: Who Writes the Rules", "d": "The board in Basel that counts the money and cannot order, and the national watchdogs whose powers were left unused or removed."},
 {"t": "The Owners and Their Addresses", "d": "The few giant firms that run the money, whose money it is, and the small places where the funds are registered."},
 {"t": "The Pipes: How Banks Feed It", "d": "Bank lending to shadow banks, the overnight loan market, borrowing that multiplies losses, and the agencies that grade the loans."},
 {"t": "At Your Door: Where You Meet It", "d": "The mortgage company, the corporate landlord, the hospital and care home owned by a fund, the retirement account and the loan on a phone."},
 {"t": "When It Breaks: Runs and Rescues", "d": "What a run is, the rescues of 2008, the failures since, and who has paid each time."},
 {"t": "The Dark End: Crime", "d": "The checks funds are spared, what investigators have said, the underground networks and one fraud."},
 {"t": "Why It Stays, and the Whole in One View", "d": "The case for leaving it alone, the careers of its regulators, what happened to the rules, and every level together."},
]
FLOWS = story_a.FLOWS + story_b.FLOWS
NOTE_W = "This slide shades no country, because it explains a rule that applies everywhere. The numbers are a worked example made to show the rule; they describe no real person or firm."
RING_NOTE = " The rings show the assets held by financial firms that are not banks in each place the Board counts, sized by the amount; hover over a ring for the figure."
nslides = nreg = nwork = ndata = 0
used_ser, used_ex, used_pl = set(), set(), set()
for f in FLOWS:
    assert 0 <= f["part"] < len(PARTS)
    f["cty"] = {}; exs = []; lngs, lats = [], []
    for st in f["steps"]:
        nslides += 1; nreg += st["reg"]; nwork += st["w"]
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
                st["m"] = ("Every country and territory with a published figure is shaded, in the bands shown in the key; those left clear have no published figure. Nothing the source publishes is left out. Hover over a country for its figure and the year it is for. Source: " + SER[k]["srcname"] + "."
                           if not SER[k].get("cat") else "The countries are shaded in the two classes shown in the key. Hover over a country for the detail. Source: " + SER[k]["srcname"] + ".")
                if st.get("rings"): st["m"] += RING_NOTE
        elif st["w"] and st["m"] is None: st["m"] = NOTE_W
        elif st["m"] is None:
            bits = []
            if st["add"]: bits.append("the countries the slide names are shaded")
            if st["pins"]: bits.append("each labelled point is a place the text names")
            if st["arcs"]: bits.append("the lines join places the text links")
            if st["pl"]: bits.append("the ringed organisations are those the text names")
            st["m"] = "On this slide " + "; ".join(bits) + ". Nothing else is drawn." if bits else "Nothing is shaded on this slide."
        if not st["data"] and not st["w"]:
            for p in st["pins"]: lngs.append(p[0]); lats.append(p[1])
    f["ex"] = exs
    f["regs"] = sorted({CTY[c]["r"] for c in f["cty"]})
    f["bb"] = [round(min(lngs) - 4, 2), round(max(min(lats) - 4, -60), 2), round(max(lngs) + 4, 2), round(min(max(lats) + 4, 75), 2)] if lngs else [-170, -55, 180, 75]
    for c, role in f["cty"].items(): CTY[c]["flows"].append([f["id"], role])
for p in PLAYERS: CTY[p["c"]]["players"].append(p["k"])
for i2, e in enumerate(EX): CTY[e["c"]]["ex"].append(i2)
unused_ex = [e["id"] for i2, e in enumerate(EX) if i2 not in used_ex]
print("chapters", len(FLOWS), "slides", nslides, "regional", nreg, "worked", nwork, "data", ndata, "players", len(PLAYERS), "records", len(EX), "unused records", unused_ex)
print("series used", sorted(used_ser), "unused", sorted(set(SER) - used_ser))
print("players not named in a slide:", [p["k"] for p in PLAYERS if not p["flows"]])
assert not unused_ex and not (set(SER) - used_ser)

# words that must not appear
ALLTEXT = " ".join([f["sum"] + " " + f["bridge"] + " " + f["rec"] + " " + f["kick"] + " " + f["title"] + " " + " ".join(s["t"] + " " + s["cap"] for s in f["steps"]) for f in FLOWS] + [e["html"] + " " + e["kick"] + " " + e["title"] for e in ES.ESSAYS]
                   + [e["d"] + " " + e["inside"] + " " + e["n"] for e in EX] + [p["d"] for p in PLAYERS] + list(RC.GLOSS.values()))
PLAIN = re.sub(r"<[^>]+>", " ", ALLTEXT)
for bad in ["middlem", " dearer", " dear ", "spiral", " I ", " my ", " our ", " we ", " We ", " Our ", "—", "Welcome to Your Galaxy", "genuinely", "straightforward", "delve", "tapestry", "landscape", "crucial", "testament", "It's worth noting",
            "not just", "Not just", "isn't just", "more than just", " realm", "navigate", "underscore", "pivotal"]:
    assert bad not in PLAIN, "banned: " + bad + " | " + PLAIN[max(0, PLAIN.index(bad) - 80):PLAIN.index(bad) + 80]
NWORDS = len(PLAIN.split())
print("words", NWORDS)

# ---------------------------------------------------------------- pages
ntop = sum(p["top"] for p in PLAYERS); nsm = sum(p["sm"] for p in PLAYERS)
bytype = collections.Counter(p["t"] for p in PLAYERS); toptype = collections.Counter(p["t"] for p in PLAYERS if p["top"])
byreg = collections.Counter(p["r"] for p in PLAYERS); REGNAME = {r["k"]: r["n"] for r in REG}
pct = lambda x, n: "%d per cent" % round(100.0 * x / n)
pc = {p["c"] for p in PLAYERS}
TOP5 = [n for n, v in sorted(J.items(), key=lambda z: -z[1]["nbfi"])[:5]]
assert TOP5 == ["United States", "China", "Luxembourg", "Cayman Islands", "United Kingdom"], TOP5
cov5 = [n for n in TOP5 if cn(n) in pc]
top5usd = sum(J[n]["nbfi"] for n in TOP5); allusd = sum(v["nbfi"] for v in J.values())
PARTDESC = ["Part 1 says what a shadow bank is, how much money the sector holds and what its five main kinds do.",
            "Part 2 starts at the top: the board in Basel that counts the money and can only advise, and the national watchdogs below it.",
            "Part 3 is the level of ownership: the few giant firms that run the money, the savers it belongs to, and the small places where the funds are registered.",
            "Part 4 shows how banks supply shadow banks with money, so that the two are one system.",
            "Part 5 comes down to street level: the mortgage company, the landlord, the hospital and care home, the retirement account and the loan on a phone.",
            "Part 6 is what happens when a shadow bank fails: the rescues of 2008, the failures since and who paid.",
            "Part 7 covers the use of the same openings by criminals.",
            "Part 8 explains why the system has been left as it is, and ends by putting every level in one view."]
ABOUT = """
<h2>About This Map</h2>

<p class="big">A shadow bank is a firm that does a bank's work, taking money from one group of people and passing it to another, without being a bank or following bank rules. This map shows who they are, who watches them, where an ordinary household meets them and who pays when they fail.</p>

<p>It is written for a reader who has never been taught any of this. The story runs from the top down. It begins with the bodies that write the rules for the world, moves to national regulators, then to the firms that own the system, the places where its funds are registered and the banks that supply it with money, and arrives at the mortgage, the landlord, the workplace, the pension and the small loan. Each level is presented as a result of the one above it. Terms are explained where they first appear, and several slides work through an idea with small numbers.</p>

<p>The map is about shadow banking as a system. It does not rate individual firms and it gives no investment advice.</p>


<h3>One Story in %(nparts)d Parts</h3>

<p>The story has %(nch)d chapters and %(nsl)d slides. %(parts)s</p>

<p>To follow the story in order, press Play the story. You can also pick any chapter from the list on the left. Each chapter opens with a box holding a one-line recap of the chapter before, the new chapter's introduction and a passage on what its slides show and why each matters. The box fades as the slides begin, and each slide's text appears in the panel on the right.</p>

<p>The buttons along the bottom play or pause, move one slide forward or back, switch chapters, change the reading speed and show or hide the slide text. Pressing <i>On the map</i> at the top of a slide leaves only the note saying what the map is drawing, and <i>Show the slide text</i> brings the text back. Words with a dotted underline are defined when you hover over them. Any box can be closed with its ×.</p>

<p>Slides marked <i>Regional Example</i> show one country's case of a wider pattern. There are %(nreg)d of them. Slides that compare countries shade every country and territory the source reports on, in the bands shown in the key, and hovering over a country gives its figure and year.</p>


<h3>Hearing the Story Read Aloud</h3>

<p>The <i>Read aloud</i> control at the top of the screen reads each chapter introduction and each slide in turn, and moves to the next when it finishes. With an essay from the reference library open, it reads the essay instead, and returns to the story when the essay is closed. <i>Female</i> and <i>Male</i> choose the voice. The voices are the ones built into the reader's own browser and device, so they differ from one computer or phone to another, and a device with only one English voice will use it for both. Pressing the control again stops the reading.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Every slide has a note headed <i>On the map</i>. It says which countries, organisations, lines and points are drawn and why. A slide draws only what its own text or source names. Where a source gives a figure for every country it covers, every one of them is shaded. Where a slide explains a general rule with a worked example, nothing is shaded and the note says so. The organisations a slide names are ringed.</p>


<h3>The Points: Three Layers</h3>

<p><b>The directory</b> has %(npl)d organisations with descriptions. It holds the international bodies that count shadow banking and write the rules, the national regulators of the largest markets, the regulators of the main fund addresses, the largest asset managers, private-markets firms and hedge fund firms, the lenders, landlords and failed firms the story examines, the banks behind them, the rating agencies, and the auditors and researchers whose work is cited. Being in the directory means an organisation is a significant part of the system or of the record about it. The Method box says how much of the system the directory covers.</p>

<p><b>The rings</b> are the %(nrings)d countries and territories in the Financial Stability Board's count, each sized by the assets its financial firms other than banks held at the end of 2025. They are drawn on the slides that discuss where the money is registered, in the chapter on addresses and in the closing chapter, and can be switched on in the key at any time.</p>

<p><b>The diamonds</b> are the %(nex)d documented records, each at the place it concerns.</p>

<p>The key can switch each kind on and off. <i>Show only the largest of each kind</i> hides %(nsm)d smaller bodies. <i>Show only the bodies with the most weight</i> leaves the %(ntop)d bodies of the closing slide. Place names are switched on and off in the basemap box on the right, below the choice of basemap and of globe or flat map.</p>


<h3>The Index, the Story and the Reference Library</h3>

<p>The Index sits below the search box. It lists every organisation in the directory, every country named in the story and every documented record, in alphabetical order. Beneath it is the story, chapter by chapter. The Reference Library of %(ness)d essays has its own box at the lower left of the screen. The essays are not a second telling of the story. Each takes one criticism of shadow banking, such as lighter rules for the same work, rescues at public expense or the lack of reliable figures, and gathers the case for it from across the chapters. The last essay sets out the defence.</p>


<h3>How to Read It</h3>

<p>Countries are shaded only while a story slide is playing. On slides that use a full dataset, a country left clear has no published figure. On other slides, a country that is not named is simply not part of that slide's source. Clicking any country at any time opens a card with every figure the map's datasets publish for it.</p>

<p>The %(nex)d documented records inside the chapters are the evidence for the claims. Each opens with one line on what it shows, then the detail, then a link to the source so that a reader can check the original.</p>

<p class="mute">The Method section explains what counts as a chapter, how slides are sourced, where the data comes from, how much of the system is mapped and what is not covered.</p>
""" % {"nparts": len(PARTS), "nch": len(FLOWS), "nsl": nslides, "parts": " ".join(PARTDESC), "nreg": nreg, "npl": len(PLAYERS), "nrings": len(RINGS), "nex": len(EX), "nsm": nsm, "ntop": ntop, "ness": len(ES.ESSAYS)}

rows_type = "".join("<tr><td>%s</td><td>%d</td><td>%d</td></tr>" % (H.escape(t[1]), bytype[t[0]], toptype[t[0]]) for t in TYPES)
rows_reg = "".join("<tr><td>%s</td><td>%d (%s)</td></tr>" % (REGNAME[k], v, pct(v, len(PLAYERS))) for k, v in byreg.most_common())
SERLIST = [("share", ""), ("usd", ""), ("gdp", "rounded to the nearest whole number"), ("chg", "a subtraction made for this map from two columns of the same file"), ("fsbm", "a list, not a measurement"),
           ("wbp", "the latest year the World Bank publishes for each country"), ("wbn", "the latest year the World Bank publishes for each country; the series is narrower than the Board's count and the two should not be compared")]
li_ser = "".join("<li><b>%s</b> (%s): %d countries and territories%s.</li>" % (H.escape(SER[k]["label"]), H.escape(SER[k]["srcname"]), len(SER[k]["v"]), ("; " + t) if t else "") for k, t in SERLIST)
METHOD = """
<h2>What the Map Shows</h2>

<p>The map has four layers: the story, the directory of organisations, the rings showing where nonbank financial assets are held, and the documented records, which appear inside the story as evidence and can be opened on their own. The map was built on %(built)s.</p>


<h2>What Counts as a Chapter</h2>

<p>Each chapter covers one level of the system or one consequence of it. The order runs from the top down: the international bodies, the national regulators, the owning firms, the places of registration, the banks that fund the sector, the points at which a household meets it, its failures, its use in crime and the reasons it has not been changed. A single scandal, fine or failed firm does not make a chapter. A case appears only as a slide marked <i>Regional Example</i>, and only where it shows a mechanism the chapter has already explained. There are %(nreg)d such slides.</p>


<h2>How Slides Are Sourced</h2>

<p>Every slide that states a fact names one source, linked beneath it, and each chapter lists further reading. Official publications are used wherever they exist: the Financial Stability Board's Global Monitoring Report and dashboard data of 15 December 2026, its report on private credit of 6 May 2026 and its review of March 2020; the Federal Reserve's Financial Stability Report of November 2026; the United States Treasury, Financial Stability Oversight Council, Government Accountability Office, Department of Justice, Securities and Exchange Commission, Federal Trade Commission, Department of Labor and Financial Crimes Enforcement Network; the Bank of England; the Cayman Islands Monetary Authority; and the World Bank. One academic study is used, a working paper of the National Bureau of Economic Research on nursing homes. News reports are used for company results, for court cases outside the United States and for the events of 2025: the Boston Globe, Fortune, Caixin, CNN, Reuters as reported by others, and specialist legal and financial publications.</p>

<p><b>Worked examples.</b> %(nwork)d slides explain an idea with small invented numbers. Each is marked in its <i>On the map</i> note, shades no country and describes no real firm.</p>

<p><b>Statements of common knowledge.</b> A small number of background facts are stated without a link because they are matters of public record: the limits of deposit insurance in the United States and the European Union, the founding of the Financial Stability Board by the Group of Twenty in 2009 and its location in Basel, the overturning of MetLife's designation in court in 2016, the founding of Invitation Homes by Blackstone in 2012 and the sale of its last shares in 2019, the bankruptcy of Steward Health Care in May 2024, the takeover of Credit Suisse by UBS in 2023, and the years in which the named former officials held office. Readers who rely on any of these should check them.</p>

<p><b>A figure that depends on definition.</b> The total of 298.1 trillion dollars is the Board's broad measure and includes pension funds and insurers. The Board's narrow measure of bank-like activity is 81.3 trillion dollars. The story gives both. Estimates of private credit range from 1.5 to more than 2.6 trillion dollars depending on whether fund assets or loans are counted and who is counting, and each slide says which figure it is quoting.</p>


<h2>The Country Data</h2>

<p>%(ndata)d slides shade countries from a full dataset. Every country and territory the source publishes is shaded; nothing is filtered. The Board's figures cover 28 individual jurisdictions and the euro area as a group; the euro area total is not drawn because it is not a country. Totals quoted in the story are the Board's own for its group of 21 jurisdictions and the euro area.</p>

<ul>%(li_ser)s</ul>


<h2>The Rings</h2>

<p>Each ring is one of the %(nrings)d jurisdictions in the Board's data, sized by the assets of its nonbank financial sector at the end of 2025 in trillions of dollars. A ring is placed at the country's financial centre or centre point, not at any firm's address. The figures record where funds and firms are registered, which for Luxembourg, the Cayman Islands and Ireland is not where the money comes from or where it is managed.</p>


<h2>How Much of the System Is Mapped</h2>

<table class="cov">
<tr><th>Kind</th><th>In the directory</th><th>Counted among the bodies with most weight</th></tr>
%(rows_type)s
</table>

<p><b>What can be measured.</b> The five jurisdictions with the largest nonbank assets in the Board's data, the United States, China, Luxembourg, the Cayman Islands and Britain, hold %(top5usd)s of the %(allusd)s trillion dollars the 28 jurisdictions report, which is %(top5pct)s. The directory has at least one regulator or firm in %(ncov5)d of the five.</p>

<table class="cov">
<tr><th>Region</th><th>Bodies in the directory</th></tr>
%(rows_reg)s
</table>

<p><b>What cannot.</b> There is no public list of the world's private funds, hedge funds or finance companies, so no percentage can be given for the share of them that is mapped. The United States alone counted 100,947 private funds in 2022. The directory holds the largest managers by their own published figures and the firms the story names. It under-represents Asia, Africa and Latin America, where lenders outside banks are numerous and small and where the official record is thinnest.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject and what the story covers</th><th>Depth</th></tr>
<tr><td><b>What shadow banks are and how they work</b><div class="mute">The comparison with a bank, the missing protections, five kinds of firm, runs, borrowing and bundled loans. Missing: the detailed mechanics of derivatives, clearing houses and each kind of bundled security.</div></td><td>Full for a first reader</td></tr>
<tr><td><b>Who governs them</b><div class="mute">The Financial Stability Board, the Basel Committee, and regulators in the United States, Britain and China. Missing: the European Union's fund rules in detail, Japan, and most national regimes.</div></td><td>Moderate</td></tr>
<tr><td><b>Who owns them and where they are registered</b><div class="mute">The largest managers and the three main fund addresses. Missing: Delaware and other American states in figures, sovereign wealth funds and family offices as a group.</div></td><td>Moderate</td></tr>
<tr><td><b>Effects on households</b><div class="mute">American home loans and rented houses, one hospital chain, nursing homes, retirement accounts and Indian lending apps. Missing: country-by-country evidence outside the United States, payday and car-title lending in figures, pay-later schemes in figures, and student loans.</div></td><td>Partial; mostly United States</td></tr>
<tr><td><b>Failures</b><div class="mute">2008, March 2020, Archegos, British pension funds, China's lending platforms, Zhongzhi, First Brands and Tricolor. Missing: Long-Term Capital Management in 1998, India's finance company defaults of 2018, Greensill, and the property developers behind China's losses.</div></td><td>Moderate</td></tr>
<tr><td><b>Crime</b><div class="mute">The exemption of fund managers from laundering checks, one leaked bulletin, underground networks and one fraud. Missing: tax treatment of fund managers' pay, insider trading cases, sanctions evasion in detail and digital coins beyond one case. The map of offshore centres covers tax and secrecy more fully.</div></td><td>Partial</td></tr>
<tr><td><b>Why it persists</b><div class="mute">The official defence, named former officials and a dated list of rule changes. Missing: figures for lobbying spending and campaign donations by the industry.</div></td><td>Partial</td></tr>
</table>

<p>Most of the measured examples are from the United States and Britain. That reflects where regulators, auditors and courts have published the most, not where shadow banking does the most harm or good.</p>
""" % {"built": BUILT, "nreg": nreg, "nwork": nwork, "ndata": ndata, "li_ser": li_ser, "nrings": len(RINGS), "rows_type": rows_type, "rows_reg": rows_reg,
       "top5usd": format(top5usd, ".1f"), "allusd": format(allusd, ".1f"), "top5pct": pct(top5usd, allusd), "ncov5": len(cov5)}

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
centred("THE SHADOW", font(17), 1019, 1.3)
d.line([(cx - 52, 1052), (cx + 52, 1052)], fill=ink, width=2)
centred("HALF", font(21), 1061, 4.0)
buf = io.BytesIO(); img.save(buf, "WEBP", quality=90, method=6)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(HERE + "plate.webp", "wb").write(buf.getvalue())
bg = Image.new("RGBA", img.size, (20, 30, 30, 255)); bg.alpha_composite(img); bg.convert("RGB").crop((0, 960, 260, 1140)).resize((780, 540)).save("/tmp/check_cart.png")
h = h[:pa] + base64.b64encode(buf.getvalue()).decode() + h[pb:]

# ---------------------------------------------------------------- assemble
DATA_OUT = {"meta": {"built": BUILT_ISO, "title": TITLE}, "types": TYPES, "regions": REG, "parts": PARTS, "flows": FLOWS, "players": PLAYERS, "ex": EX, "cty": CTY, "gloss": RC.GLOSS, "cen": CEN,
            "series": SER, "storyser": sorted(used_ser), "pts": [], "ptk": [], "pow": None, "ba": {"pts": RINGS, "total": len(RINGS)}, "essays": ES.ESSAYS, "dg": []}
a = h.index(TV); b = h.index("</script>", a)
h = h[:a] + "window.SHADOW_DATA = " + json.dumps(DATA_OUT, ensure_ascii=False, separators=(",", ":")) + ";\n" + h[b:]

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
resub(r"/\* Legally Elsewhere:.*?\*/", "/* The Shadow Half: what shadow banks are, who watches them, who owns them, where a household meets them and who pays when they fail.\n   Built on the shared story-map engine. The map is organised by flows: chapters that play as a story on the map.\n   Players (the major bodies, and the bodies whose findings the story rests on) sit at their head-office cities; the records are evidence inside the flows. */")
rep("const D = window.OFFSHORE_DATA;", "const D = window.SHADOW_DATA;")
rep('["get", "c"], 1, 3, 100, 5, 1000, 8, 10000, 13, 50000, 20, 210000, 30]', '["get", "c"], 0.1, 3, 1, 6, 5, 11, 12, 16, 25, 23, 110, 38]')
rep("Where leaked offshore entities were registered <span", "Where the money outside banks sits <span")
resub(r"Each ring is a country, territory or American state named as the place of registration in the public database of offshore leaks, sized by the number of companies, trusts and foundations registered there\. They appear on their own in Chapter 2\. Hover for the count\.",
      "Each ring is a country or territory in the yearly count made by the Financial Stability Board, sized by the assets that financial firms other than banks held there at the end of 2025. Hover for the figure.")
rep("""Number(p.c).toLocaleString("en") + ' entities in the leaked files were registered here<br>Source: ICIJ, Offshore Leaks Database</span>'""",
    """Number(p.c).toFixed(2) + ' trillion dollars held by financial firms that are not banks, end of 2025<br>Source: Financial Stability Board</span>'""")
rep("The largest bodies in the offshore system, and the researchers, journalists and inspectors the story rests on, each in its head-office city.", "The largest bodies in shadow banking and its oversight, and the auditors and researchers the story rests on, each in its head-office city.")
rep("The regulators and registers of the largest centres, the states behind them, the four accounting firms, the largest offshore law firms, formation firms and private banks, and the bodies that write the rules.",
    "The bodies that write the rules, the national regulators with the most power, the regulators of the three main fund addresses, the largest managers and the largest bank.")
rep("Ticked, the map hides the smaller bodies, such as a promotional body, a mid-sized firm or a research group, and leaves every large one.", "Ticked, the map hides the smaller bodies, such as a single agency, a mid-sized firm or a research group, and leaves every large one.")
rep("Each essay takes one of the main criticisms made of the offshore system", "Each essay takes one of the main criticisms made of shadow banking")
rep("""One story in ' + PARTS.length + ' parts. It starts with what offshore is and how it is built, then follows the companies, the fortunes and the criminals that use it, the other trades that moved there, and who pays for it. Click a chapter to start there.""",
    """One story in ' + PARTS.length + ' parts. It starts with what a shadow bank is, then works from the bodies that write the rules down through the owners, the fund addresses and the banks to the lender at your door, and ends with the failures and who paid for them. Click a chapter to start there.""")
rep("S = { flows: true, players: true, schools: true, ba: true, ex: false, off: {}", "S = { flows: true, players: true, schools: true, ba: false, ex: false, off: {}")
rep("""Reference Library: <span id="libN"></span> Long Essays""", """Reference Library: <span id="libN"></span> Essays""")
left = collections.Counter(re.findall(r"[Oo]ffshore|leaked|Legally|Elsewhere|ICIJ|OFFSHORE|tax haven", h[:h.index("window.SHADOW_DATA")] + h[h.index("</script>", h.index("window.SHADOW_DATA")):].split('window.PLATE_IMG')[0]))
print("left-over template words outside the data:", left)
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h))
