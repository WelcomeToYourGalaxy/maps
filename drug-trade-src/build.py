# -*- coding: utf-8 -*-
"""Builds drug_trade.html (The Protected Trade) on the shared story-map engine, taken from shadow_banks.html.
Run:  python3 build.py [out.html]   (paths below are those of the build machine and need adjusting)"""
import json, re, sys, os, base64, io, math, collections, html as H
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import common as C, story_a, story_b, story_c, orgs as OG, records as RC, essays as ES

REPO = "/home/claude/repos/maps/"; TEMPLATE = REPO + "shadow_banks.html"
DATA = HERE + "../data/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out/drug_trade.html"
BUILT = "18 December 2026"; BUILT_ISO = "2026-12-18"
TITLE = "The Protected Trade: Who Runs the Drug Underworld"
LEDE = "How a banned business came to sit inside governments, banks and companies: who writes the rules, who is paid, who is punished and why it lasts."

h = open(TEMPLATE, encoding="utf-8").read()
TV = "window.SHADOW_DATA = "
a = h.index(TV) + len(TV); b = h.index("</script>", a)
old = json.loads(h[a:b].strip().rstrip(";"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in old["cty"].items()}
REG = old["regions"]; CEN = dict(old["cen"])
ALIAS = {"Turkey": "Turkiye", "Türkiye": "Turkiye", "South Korea": "Korea, Rep.", "North Korea": "Korea, DPR", "Russia": "Russian Federation", "The Bahamas": "Bahamas",
         "Burma": "Myanmar", "Lao PDR": "Laos", "Brunei Darussalam": "Brunei", "State of Palestine (Gaza)": "Palestine", "Macau": "Macao", "Syria": "Syria", "Iran": "Iran", "Egypt": "Egypt", "Yemen": "Yemen",
         "Venezuela": "Venezuela", "Laos": "Laos", "Gambia": "Gambia, The", "Kyrgyzstan": "Kyrgyz Republic", "Slovakia": "Slovak Republic"}
LOW = {n.lower(): n for n in CTY}
def cn(n, soft=False):
    for cand in (n, ALIAS.get(n, n)):
        if cand in CTY: return cand
    for cand in (n, ALIAS.get(n, n)):
        for k in CTY:
            if k.lower().startswith(cand.lower() + ",") or k.lower() == cand.lower(): return k
    if soft: return None
    raise AssertionError("country not in map: " + n)
def iso(n): return CTY[cn(n)]["iso"]

# ---------------------------------------------------------------- the companion map's dataset
CAP = json.load(open(DATA + "capture.json"))
ROWS = CAP["rows"]; assert len(ROWS) == 193
miss = [n for n in ROWS if not cn(n, True)]
print("index countries without a shape on this map:", miss)
OCI = "Global Initiative Against Transnational Organized Crime, Global Organized Crime Index 2025 (scores from 1 to 10, assessed for 2024)"
def ser(key, rnd=2): return {iso(n): [round(v[key], rnd), 2025] for n, v in ROWS.items() if cn(n, True) and CTY[cn(n)]["iso"] in CEN}
SER = {}
SER["sea"] = {"label": "Officials inside the state taking part in organised crime (state-embedded actors), score from 1 to 10", "unit": "", "fmt": "d1", "breaks": [4, 6, 7.5], "src": C.GITOC, "srcname": OCI, "v": ser("sea"), "none": "Not scored"}
SER["exp"] = {"label": "Open state and large drug markets combined, score from 1 to 10", "unit": "", "fmt": "d1", "breaks": [4, 6, 7.5], "src": C.CAPTURE,
              "srcname": "Drug Underworld Map: a figure calculated from the Global Organized Crime Index 2025 (the score for state-embedded actors combined with the scores for the cocaine, heroin, synthetic drug and cannabis markets); it is not a number the Index itself publishes",
              "v": ser("exp"), "tip": {iso(n): "officials inside the state %s; largest drug market %s" % (format(v["sea"], ".1f"), format(v["drug"], ".1f")) for n, v in ROWS.items() if cn(n, True)}, "none": "Not scored"}
SER["res"] = {"label": "Resilience to organised crime, score from 1 to 10 (higher is stronger)", "unit": "", "fmt": "d1", "breaks": [3.5, 5, 6.5], "src": C.GITOC, "srcname": OCI, "v": ser("res"), "none": "Not scored"}
DP = {3: ["China", "Indonesia", "Iran", "Kuwait", "North Korea", "Saudi Arabia", "Singapore", "Vietnam"],
      2: ["Bahrain", "Bangladesh", "Egypt", "Iraq", "Lao PDR", "Libya", "Malaysia", "Pakistan", "Sri Lanka", "Sudan", "Thailand", "United Arab Emirates", "Yemen"],
      1: ["Algeria", "Maldives", "South Sudan", "Taiwan", "United States"],
      0: ["Brunei Darussalam", "Cuba", "India", "Jordan", "Mauritania", "Myanmar", "Oman", "Qatar", "South Korea", "State of Palestine (Gaza)", "Syria"]}
dpv, dpmiss = {}, []
for lvl, lst in DP.items():
    for n in lst:
        k = cn(n, True)
        if k and CTY[k]["iso"] in CEN: dpv[CTY[k]["iso"]] = [lvl, 2025]
        else: dpmiss.append(n)
print("death-penalty jurisdictions without a shape:", dpmiss, "shaded", len(dpv))
EXE = {"Iran": "at least 955 executions for drugs confirmed in 2025", "Saudi Arabia": "240 executions for drugs confirmed in 2025", "Singapore": "15 executions for drugs confirmed in 2025", "Kuwait": "2 executions for drugs confirmed in 2025",
       "China": "executes people for drugs; the figures are a state secret", "Vietnam": "believed to execute people for drugs; no figures published", "North Korea": "believed to execute people for drugs; no figures published",
       "United States": "federal law allows death for very large trafficking offences; never used"}
SER["dp"] = {"label": "Countries that keep the death penalty for drug offences, 2025", "unit": "", "cat": 1,
             "cats": ["Listed by the report, class not given here", "On the books, not used", "Used rarely", "Used regularly"], "breaks": [0.5, 1.5, 2.5], "src": C.HRIPDF,
             "srcname": "Harm Reduction International, The Death Penalty for Drug Offences: Global Overview 2025 (March 2026). The report counts 36 countries, all shaded here; its tables also list Gaza",
             "v": dpv, "tip": {iso(n): t for n, t in EXE.items()}, "none": "No death penalty for drug offences"}
MAJ = ["Afghanistan", "The Bahamas", "Belize", "Bolivia", "Burma", "China", "Colombia", "Costa Rica", "Dominican Republic", "Ecuador", "El Salvador", "Guatemala", "Haiti", "Honduras", "India", "Jamaica", "Laos", "Mexico", "Nicaragua",
       "Pakistan", "Panama", "Peru", "Venezuela"]
FAILED = ["Afghanistan", "Bolivia", "Burma", "Colombia"]
assert len(MAJ) == 23
SER["maj"] = {"label": "The United States list of major drug producing and transit countries, for fiscal year 2027", "unit": "", "cat": 1, "cats": ["On the list", "On the list and marked as having failed demonstrably"], "breaks": [0.5],
              "src": C.MAJORS27, "srcname": "Presidential Determination on Major Drug Transit or Major Illicit Drug Producing Countries for Fiscal Year 2027 (15 September 2026); the 23 names are those of the fiscal year 2026 determination, which the 2027 list keeps",
              "v": {iso(n): [1 if n in FAILED else 0, 2026] for n in MAJ}, "tip": {iso("Venezuela"): "marked as failing every year from 2005 to 2025; removed from that class in 2026", iso("Colombia"): "first marked as failing in September 2025"},
              "none": "Not on the list. The United States does not list itself"}
for k, s in SER.items():
    for i2 in s["v"]: assert i2 in CEN, (k, i2)
V = lambda k, n: SER[k]["v"][iso(n)][0]
NHIGH = sum(1 for v in ROWS.values() if v["sea"] >= 7.5); assert NHIGH == 80
top5 = sorted(ROWS, key=lambda k: -ROWS[k]["exp"])[:5]; assert top5 == ["Syria", "Iran", "Myanmar", "Lebanon", "Afghanistan"], top5
top15 = sorted(ROWS, key=lambda k: -ROWS[k]["exp"])[:15]
for n in ("Paraguay", "Venezuela", "Brazil", "Guinea-Bissau"): assert n in top15, n
assert round(ROWS["Afghanistan"]["res"], 1) == 1.5 and round(ROWS["Myanmar"]["res"], 1) == 1.5 and round(ROWS["Korea, DPR"]["res"], 1) == 1.6
lowres = sorted(ROWS, key=lambda k: ROWS[k]["res"])[:4]; print("lowest resilience", [(k, ROWS[k]["res"]) for k in lowres], "highest", sorted(ROWS, key=lambda k: -ROWS[k]["res"])[:4])

# ---------------------------------------------------------------- groups and routes (the small dots and thin lines)
GT = {t["k"]: t["label"] for t in CAP["gtypes"]}
DOTS = []
for g in CAP["groups"]:
    DOTS.append([round(g["lng"], 3), round(g["lat"], 3), 1, g["n"].replace(" — ", ": "), (GT.get(g.get("ty"), "Group") + " · " + (g.get("geo") + ", " if g.get("geo") else "") + g["c"]).replace(" — ", ": ")])
assert len(DOTS) == 1179
ROUTES = []
for r in CAP["routes"]:
    pts = [[p[1], p[0]] for p in r["p"]]; cur = [pts[0]]
    for q in pts[1:]:
        if abs(q[0] - cur[-1][0]) > 180:
            if len(cur) > 1: ROUTES.append({"n": r["n"], "p": cur})
            cur = [q]
        else: cur.append(q)
    if len(cur) > 1: ROUTES.append({"n": r["n"], "p": cur})
print("groups", len(DOTS), "routes", len(CAP["routes"]), "route parts", len(ROUTES))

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
        p = {"k": k, "n": name, "t": t, "c": c, "city": city.replace(" VA", ", Virginia").replace(" OH", ", Ohio").replace(" NY", ", New York"), "url": url, "cite": "", "d": d, "sm": sm, "top": top, "own": [], "prec": "city", "links": [], "flows": [],
             "lat": round(y, 4), "lng": round(x, 4), "r": CTY[c]["r"]}
        PLAYERS.append(p); PK[k] = p

# ---------------------------------------------------------------- the records
EX, EXI = [], {}
OKST = ("official", "reported", "study", "ruling", "adopted", "filing", "inquiry", "settled", "convicted", "indicted", "designated", "investigation", "acquitted", "alleged")
for (rid, n, country, place, y, status, inside, d, cite, url, org, who) in RC.R:
    ll = C.P[place] if isinstance(place, str) else place
    assert rid not in EXI, rid; assert org is None or org in PK, org; assert status in OKST, status
    EXI[rid] = len(EX)
    EX.append({"id": rid, "n": n, "c": cn(country), "lat": ll[1], "lng": ll[0], "y": y, "status": status, "d": d, "inside": inside, "cite": cite, "url": url, "org": org, "who": who})
NCUR = len(EX)
SLAB = {"convicted": "Convicted", "indicted": "Indicted", "settled": "Settled with the authorities", "investigation": "Under investigation", "alleged": "Alleged, not proved", "acquitted": "Acquitted",
        "designated": "Placed on a sanctions list", "inquiry": "Examined by an official inquiry"}
BKL = {x[0]: x[1] for x in CAP["casebuckets"]}; SECL = {s["k"]: s["label"] for s in CAP["sectors"]}
FIX = {"more than .4 billion": "more than $2.4 billion",   # four records in the source file have lost a dollar figure; the first is restored from the court judgment, the others are reworded without the figure
       "having admitted taking more than .5 million in bribes; prosecutors put the laundered total at between .5 and .5 million over fourteen years.": "having admitted taking millions of dollars in bribes.",
       "said it was spending over 00 million on security in response": "said it was spending heavily on security in response",
       "had already found .2 billion in cash-for-gold deals": "had already found billions of dollars in cash-for-gold deals"}
def clean(t):
    for a2, b2 in FIX.items(): t = t.replace(a2, b2)
    return t.replace(" — ", ", ").replace("—", ", ")
CAPNAME = {}
sus = []
def add_cap(x, i, kind):
    name = x["n"].replace(" — ", ": ")
    c = cn(x["c"], True)
    if not c: print("record country not on map, skipped:", x["c"], name); return
    d = clean(x["d"])
    if re.search(r"(?<![\d$€£,.])\s\.\d", d): sus.append(name)
    if x.get("undone"): d += " " + clean(x["undone"])
    lab = (BKL.get(x.get("bk"), "Public office") if kind == "c" else SECL.get(x.get("s"), "Company"))
    role = x.get("rank") or x.get("role") or ""
    inside = (lab + ". " + SLAB[x["status"]] + ".") if not role else (clean(role[0].upper() + role[1:]) + ". " + SLAB[x["status"]] + ".")
    rid = "%s%03d" % (kind, i); EXI[rid] = len(EX); CAPNAME[name] = rid
    EX.append({"id": rid, "n": name, "c": c, "lat": x["lat"], "lng": x["lng"], "y": x["y"], "status": x["status"], "d": d, "inside": inside, "cite": clean(x["cite"]) + ". Record from the Drug Underworld Map",
               "url": x.get("url") or C.CAPTURE, "org": None, "who": lab})
for i, x in enumerate(CAP["cases"]): add_cap(x, i, "c")
for i, x in enumerate(CAP["entities"]): add_cap(x, i, "e")
print("records", len(EX), "written for the story", NCUR, "| possible stripped figures:", sus)
def resolve(e):
    if not e.startswith("~"): assert e in EXI, e; return e
    m = [rid for nm, rid in CAPNAME.items() if nm.startswith(e[1:])]
    assert len(m) >= 1, "no record starts with " + e[1:]
    return m[0]

# ---------------------------------------------------------------- the story
PARTS = [
 {"t": "The Deal: A Banned Trade That Keeps Growing", "d": "The record after fifty years, where the money goes, how the banned list was drawn and why the ban is the source of the profit."},
 {"t": "The Top: Who Writes the World's Drug Rules", "d": "The three treaties and the Vienna bodies that run them, and the one government that enforces them on the rest."},
 {"t": "The State: Where the Trade Sits Inside Government", "d": "Every government scored, then the record by rank: presidents, ministers and anti-drug chiefs, police, judges, port workers and spies."},
 {"t": "The Companies: Banks, Launderers, Shippers and Legal Dealers", "d": "The banks that moved the money, the trades that wash it, the firms that supply chemicals and transport, and the licensed drug industry."},
 {"t": "The Trade: Who Runs It and the Roads It Takes", "d": "The kinds of criminal group, what happens when their bosses are removed, and the routes of each product."},
 {"t": "At Your Door: Who Pays", "d": "The prisoner, the dead, the farmer and the forest, and the bodies that are paid to fight the war."},
 {"t": "Why It Stays, and the Whole in One View", "d": "What each level would lose if it ended, the verdicts already given, what happened where something else was tried, and every level together."},
]
FLOWS = story_a.FLOWS + story_b.FLOWS + story_c.FLOWS
NOTE_W = "This slide shades no country, because it explains a rule that applies everywhere. The numbers are a worked example made to show the rule; they describe no real person, port or group."
DOT_NOTE = " The small dots are named criminal groups and the thin lines are trafficking routes; both can be switched off in the key."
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
        st["ex"] = [EXI[resolve(e)] for e in st["ex"]]
        for e in st["ex"]:
            used_ex.add(e)
            if e not in exs: exs.append(e)
        st["add"] = {cn(k): v for k, v in st["add"].items()}
        for k, v in st["add"].items(): f["cty"][k] = v
        if st["data"]:
            ndata += 1; k = st["data"]["k"]; assert k in SER, k; used_ser.add(k)
            if st["m"] is None:
                st["m"] = ("Every country with a published score is shaded, in the bands shown in the key. Nothing the source publishes is left out. Hover over a country for its figure. Source: " + SER[k]["srcname"] + "."
                           if not SER[k].get("cat") else "The countries are shaded in the classes shown in the key. Hover over a country for the detail. Source: " + SER[k]["srcname"] + ".")
        elif st["w"] and st["m"] is None: st["m"] = NOTE_W
        elif st["m"] is None:
            bits = []
            if st["add"]: bits.append("the countries the slide names are shaded")
            if st["pins"]: bits.append("each labelled point is a place the text names")
            if st["arcs"]: bits.append("the lines join places the text links")
            if st["pl"]: bits.append("the ringed organisations are those the text names")
            if st["ex"]: bits.append("the diamonds are the documented records behind the slide")
            st["m"] = "On this slide " + "; ".join(bits) + "." if bits else "Nothing is shaded on this slide."
        if not st["data"] and not st["w"] and "small dot" not in st["m"] and "dots are named" not in st["m"] and "dot is a named" not in st["m"]: st["m"] += DOT_NOTE
        if not st["data"] and not st["w"]:
            for p in st["pins"]: lngs.append(p[0]); lats.append(p[1])
    f["ex"] = exs
    f["regs"] = sorted({CTY[c]["r"] for c in f["cty"]})
    f["bb"] = [round(min(lngs) - 4, 2), round(max(min(lats) - 4, -60), 2), round(max(lngs) + 4, 2), round(min(max(lats) + 4, 75), 2)] if lngs else [-170, -55, 180, 75]
    for c, role in f["cty"].items(): CTY[c]["flows"].append([f["id"], role])
for p in PLAYERS: CTY[p["c"]]["players"].append(p["k"])
for i2, e in enumerate(EX): CTY[e["c"]]["ex"].append(i2)
print("chapters", len(FLOWS), "slides", nslides, "regional", nreg, "worked", nwork, "data", ndata, "players", len(PLAYERS), "records used in slides", len(used_ex))
print("series used", sorted(used_ser), "unused", sorted(set(SER) - used_ser))
print("players not named in a slide:", [p["k"] for p in PLAYERS if not p["flows"]])
print("curated records not used:", [e["id"] for i2, e in enumerate(EX[:NCUR]) if i2 not in used_ex])
assert not (set(SER) - used_ser)

# words that must not appear in the text written for this map
MYTEXT = " ".join([f["sum"] + " " + f["bridge"] + " " + f["rec"] + " " + f["kick"] + " " + f["title"] + " " + " ".join(s["t"] + " " + s["cap"] + " " + (s["m"] or "") for s in f["steps"]) for f in FLOWS]
                  + [e["html"] + " " + e["kick"] + " " + e["title"] for e in ES.ESSAYS] + [e["d"] + " " + e["inside"] + " " + e["n"] for e in EX[:NCUR]] + [p["d"] for p in PLAYERS] + list(RC.GLOSS.values()) + [p["t"] + " " + p["d"] for p in PARTS])
PLAIN = re.sub(r"<[^>]+>", " ", MYTEXT).replace('"Of course we did."', "").replace("'Of Course We Did'", "")
for bad in ["middlem", " dearer", " dear ", "spiral", " I ", " my ", " our ", " we ", " We ", " Our ", "—", "Welcome to Your Galaxy", "genuinely", "straightforward", "delve", "tapestry", "landscape", "crucial", "testament", "It's worth noting",
            "not just", "Not just", "isn't just", "more than just", " realm", "navigate", "underscore", "pivotal", " coins", "shadow bank", "$"]:
    assert bad not in PLAIN, "banned: " + bad + " | " + PLAIN[max(0, PLAIN.index(bad) - 80):PLAIN.index(bad) + 80]
for m in re.finditer(r"\b[Hh]e\b|\b[Hh]is\b|\b[Hh]im\b", PLAIN): pass
NWORDS = len(PLAIN.split()); print("words written for this map", NWORDS)
unusedg = [k for k in RC.GLOSS if k not in PLAIN]; print("glossary words not in the text, dropped:", unusedg)
GLOSS = {k: v for k, v in RC.GLOSS.items() if k in PLAIN}

# ---------------------------------------------------------------- pages
ntop = sum(p["top"] for p in PLAYERS); nsm = sum(p["sm"] for p in PLAYERS)
bytype = collections.Counter(p["t"] for p in PLAYERS); toptype = collections.Counter(p["t"] for p in PLAYERS if p["top"])
byreg = collections.Counter(p["r"] for p in PLAYERS); REGNAME = {r["k"]: r["n"] for r in REG}
exreg = collections.Counter(CTY[e["c"]]["r"] for e in EX)
pct = lambda x, n: "%d per cent" % round(100.0 * x / n)
excty = {e["c"] for e in EX}
high = [n for n, v in ROWS.items() if v["sea"] >= 7.5 and cn(n, True)]
high_with = [n for n in high if cn(n) in excty]
top15_with = [n for n in top15 if cn(n, True) and cn(n) in excty]
NOFF = sum(1 for e in EX if e["id"][0] == "c" and e["id"][1:].isdigit()); NFIRM = sum(1 for e in EX if e["id"][0] == "e" and e["id"][1:].isdigit())
print("official records", NOFF, "company records", NFIRM, "high-score countries with a record", len(high_with), "of", len(high), "| top15 with record", len(top15_with))
PARTDESC = ["Part 1 sets out the record after fifty years of prohibition, how the list of banned drugs was drawn and why the ban is the source of the trade's profit.",
            "Part 2 starts at the top: the three drug treaties, the bodies in Vienna that run them, and the government that enforces them on other countries.",
            "Part 3 goes inside the state. It scores every government and then follows the court record down by rank, from presidents to port workers, and adds the intelligence services.",
            "Part 4 turns to the legal economy: the banks that moved the money, the trades that wash it, the chemical and shipping firms, and the licensed drug industry.",
            "Part 5 describes the criminal groups and the routes of each product.",
            "Part 6 comes down to the people who pay: the prisoner, the dead, the farmer and the forest. It ends with the bodies that are paid to fight the war.",
            "Part 7 explains why the system has lasted, and closes by putting every level in one view."]
ABOUT = """
<h2>About This Map</h2>

<p class="big">Drugs are banned in almost every country, and the drug trade is larger than it has ever been. This map shows where that trade meets governments, banks and companies: who writes the rules, who is paid, who is punished and why the arrangement has lasted.</p>

<p>It is written for a reader who has never been taught any of this. The story runs from the top down. It begins with the bodies that write the world's drug rules, moves to the government that enforces them, then to presidents, ministers, police and judges, then to banks and companies, then to the criminal groups and their routes, and arrives at the prisoner, the farmer and the person who dies. Each level is presented as a result of the one above it. Terms are explained where they first appear.</p>

<p>The map is a companion to the <a href="%(cap)s" target="_blank" rel="noopener">Drug Underworld Map</a>, which holds the full scored dataset and a live news feed. This map tells the story that the dataset supports. It gives no medical or legal advice.</p>


<h3>One Story in %(nparts)d Parts</h3>

<p>The story has %(nch)d chapters and %(nsl)d slides. %(parts)s</p>

<p>To follow the story in order, press Play the story. You can also pick any chapter from the list on the left. Each chapter opens with a box holding a one-line recap of the chapter before and the new chapter's introduction. The box fades as the slides begin, and each slide's text appears in the panel on the right.</p>

<p>The buttons along the bottom play or pause, move one slide forward or back, switch chapters, change the reading speed and show or hide the slide text. Pressing <i>On the map</i> at the top of a slide leaves only the note saying what the map is drawing, and <i>Show the slide text</i> brings the text back. Words with a dotted underline are defined when you hover over them. Any box can be closed with its ×.</p>

<p>Slides marked <i>Regional Example</i> show one country's case of a wider pattern. There are %(nreg)d of them. Slides that compare countries shade every country the source reports on, in the bands shown in the key, and hovering over a country gives its figure.</p>


<h3>Hearing the Story Read Aloud</h3>

<p>The <i>Read aloud</i> control at the top of the screen reads each chapter introduction and each slide in turn, and moves to the next when it finishes, until it is stopped. With an essay from the reference library open, it reads the essay instead, and returns to the story when the essay is closed. <i>Female</i> and <i>Male</i> choose the voice. The voices are the ones built into the reader's own browser and device, so they differ from one computer or phone to another, and a device with only one English voice will use it for both. Pressing the control again stops the reading.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Every slide has a note headed <i>On the map</i>. It says which countries, organisations, lines and points are drawn and why. A slide draws only what its own text or source names. Where a source gives a figure for every country it covers, every one of them is shaded. Where a slide explains a general rule with a worked example, nothing is shaded and the note says so. The organisations a slide names are ringed. Lines are not drawn across the Pacific edge of the map.</p>


<h3>The Points: Four Layers</h3>

<p><b>The directory</b> has %(npl)d organisations with descriptions: the United Nations bodies that run the drug treaties, the agencies and courts that enforce drug law across borders, the banks and companies the story examines, the largest criminal organisations, the main ports, and the researchers and auditors whose findings are cited. Being in the directory means an organisation is a significant part of the system or of the record about it.</p>

<p><b>The diamonds</b> are the %(nex)d documented records, each at the place it concerns. %(ncur)d were written for this story and each carries a link to its source. The other %(ncap)d come from the Drug Underworld Map: %(noff)d cases against public officials and %(nfirm)d against companies. Each of those is a conviction, an indictment, a sanctions listing, a settlement, an official inquiry or, where marked, an allegation that was not proved.</p>

<p><b>The small dots</b> are %(ndots)s criminal groups, cells and factions named in official and research reports, and <b>the thin lines</b> are %(nroutes)d trafficking routes. Both come from the Drug Underworld Map. They are shown from the start and can be switched off in the key. A dot records that a group has been named at that place. It is not evidence about any person.</p>

<p>The key can switch each kind on and off. <i>Show only the largest of each kind</i> hides %(nsm)d smaller bodies. <i>Show only the bodies with the most weight</i> leaves the %(ntop)d bodies of the closing slide. Place names are switched on and off in the basemap box on the right, below the choice of basemap and of globe or flat map.</p>


<h3>The Index, the Story and the Reference Library</h3>

<p>The Index sits below the search box. It lists every organisation in the directory, every country named in the story and every documented record, in alphabetical order. Beneath it is the story, chapter by chapter. The Reference Library of %(ness)d long essays has its own box at the lower left of the screen. The essays are not a second telling of the story. Each takes one of the main criticisms made of the drug war, such as punishment by rank, the protection of banks, the role of intelligence services or the drugs that stayed legal, and gathers the case for it from across the chapters, with the reply usually made to it. The last essay sets out the defence of prohibition.</p>


<h3>How to Read It</h3>

<p>Countries are shaded only while a story slide is playing. On slides that use a full dataset, a country left clear has no published figure. On other slides, a country that is not named is simply not part of that slide's source. Clicking any country at any time opens a card with every figure the map's datasets publish for it and every record placed there.</p>

<p>Each documented record opens with one line on what it shows, then the detail, then its source. A record marked as an indictment, an investigation or an allegation is not a finding of guilt.</p>

<p class="mute">The Method section explains how slides are sourced, where the data comes from, how much of the subject is mapped and what is not covered.</p>
""" % {"cap": C.CAPTURE, "nparts": len(PARTS), "nch": len(FLOWS), "nsl": nslides, "parts": " ".join(PARTDESC), "nreg": nreg, "npl": len(PLAYERS), "nex": len(EX), "ncur": NCUR, "ncap": len(EX) - NCUR, "noff": NOFF, "nfirm": NFIRM,
       "ndots": format(len(DOTS), ","), "nroutes": len(CAP["routes"]), "nsm": nsm, "ntop": ntop, "ness": len(ES.ESSAYS)}

rows_type = "".join("<tr><td>%s</td><td>%d</td><td>%d</td></tr>" % (H.escape(t[1]), bytype[t[0]], toptype[t[0]]) for t in TYPES)
rows_reg = "".join("<tr><td>%s</td><td>%d</td><td>%d (%s)</td></tr>" % (REGNAME[k], byreg.get(k, 0), exreg.get(k, 0), pct(exreg.get(k, 0), len(EX))) for k in [r["k"] for r in REG] if byreg.get(k, 0) or exreg.get(k, 0))
SERLIST = [("sea", ""), ("exp", "a calculation, not a published score"), ("res", ""), ("dp", "a list in four classes, not a measurement"), ("maj", "a list in two classes")]
li_ser = "".join("<li><b>%s</b> (%s): %d countries and territories%s.</li>" % (H.escape(SER[k]["label"]), H.escape(SER[k]["srcname"]), len(SER[k]["v"]), ("; " + t) if t else "") for k, t in SERLIST)
METHOD = """
<h2>What the Map Shows</h2>

<p>The map has five layers: the story, the directory of organisations, the documented records, the named criminal groups and the trafficking routes. The map was built on %(built)s.</p>


<h2>What Counts as a Chapter</h2>

<p>Each chapter covers one level of the system or one consequence of it. The order runs from the top down: the treaties and the bodies that run them, the enforcing government, the state by rank, the banks and companies, the criminal groups and routes, the people who pay, and the reasons the system has lasted.</p>


<h2>How Slides Are Sourced</h2>

<p>Every slide that states a measured fact names a source, linked beneath it, and each chapter lists further reading. Official publications are used wherever they exist: the United Nations Office on Drugs and Crime's World Drug Report 2026 and its 2011 study of illicit financial flows; the World Health Organization; the United States Department of Justice, Treasury, White House, Centers for Disease Control and Prevention, Federal Bureau of Investigation, National Institutes of Health and Special Inspector General for Afghanistan Reconstruction; a staff report of the United States House of Representatives; the International Criminal Court; and Europol. Research bodies are used for what governments do not publish: the Global Initiative Against Transnational Organized Crime, Harm Reduction International, Penal Reform International, the American Civil Liberties Union, the Institute for Justice, the Council on Foreign Relations and one paper in Environmental Research Letters. News reports are used for events of 2025 and 2026 and for interviews: the Associated Press through PBS, NPR, JURIST, the Guardian and Observer, and Harper's Magazine.</p>

<p><b>Records from the companion map.</b> %(ncap)d of the documented records are taken as they stand from the Drug Underworld Map, with their citations. Slides that rest on them link to that map. Where one of those records names a person who was indicted, investigated or sanctioned and not convicted, the record says so.</p>

<p><b>Worked examples.</b> %(nwork)d slide explains an idea with invented round numbers. It is marked in its <i>On the map</i> note, shades no country and describes no real person or group.</p>

<p><b>Statements of common knowledge.</b> Some background is stated without a link because it is a matter of public record: the dates and terms of the Opium Wars; the early opium laws of San Francisco, Canada and Queensland and Bayer's sale of heroin; the dates, parties and schedules of the three drug treaties and the size of the Commission and the Board; the legal status of cannabis in Uruguay, Canada, Germany and American states; the American certification law of 1986, the Kingpin Act of 1999 and the number of Drug Enforcement Administration offices found by its 2023 review; the trials of Manuel Noriega, Desi Bouterse and Genaro García Luna; the work of Alfred McCoy on Marseille and Laos and the New York Times report of 2009 on Ahmed Wali Karzai; the tobacco death figure of the World Health Organization; the opioid settlements of 2022 and 2025; the American sentencing laws of 1986 and 2010 and Singapore's drug law; the death tolls reported for Mexico, the Philippines, Thailand and Bangladesh; the history of aerial spraying in Colombia; the transfer of military equipment to American police; the capture and plea of Ismael Zambada; Ecuador's declaration of January 2024; and the investments by Altria and Constellation Brands. Readers who rely on any of these should check them.</p>

<p><b>Disputed matters.</b> The account of the 1994 Ehrlichman interview is disputed by his family. The claim by a former head of the United Nations drug office about drug money and banks in 2008 was rejected by the banking industry and named no bank. The Central Intelligence Agency denies that it trafficked drugs as an institution; the story states what American official inquiries found and says where wider claims were not proved. Gustavo Petro denies the grounds of the sanctions placed on him. Nicolás Maduro has pleaded not guilty and has not been tried.</p>


<h2>The Country Data</h2>

<p>%(ndata)d slides shade countries from a full dataset. Every country the source publishes is shaded; nothing is filtered.</p>

<ul>%(li_ser)s</ul>

<p>The three scores come from an index built on expert assessment. They are informed judgments, not counts, and the index was assessed for 2024, so it predates the fall of the Syrian government in December of that year.</p>


<h2>The Groups and Routes</h2>

<p>The %(ndots)s dots and %(nroutes)d routes are those of the Drug Underworld Map, which compiled them from official and research reporting and placed each group at the town or district most associated with it. They are a description of where the trade has been reported. They take no part in the country scores, and the presence of a group in a place is not evidence that any official or company there is involved.</p>


<h2>How Much of the Subject Is Mapped</h2>

<table class="cov">
<tr><th>Kind</th><th>In the directory</th><th>Counted among the bodies with most weight</th></tr>
%(rows_type)s
</table>

<p><b>What can be measured.</b> All three bodies that run the drug treaties are in the directory, with the two international bodies for money laundering and police cooperation. All 193 member states of the United Nations are scored. Of the %(nhigh)d countries scoring 7.5 or more for officials inside organised crime, %(nhw)d (%(phw)s) have at least one documented record on the map. Of the fifteen countries with the highest combined score, %(n15)d have one.</p>

<table class="cov">
<tr><th>Region</th><th>Bodies in the directory</th><th>Documented records</th></tr>
%(rows_reg)s
</table>

<p><b>What cannot.</b> There is no register of corrupted officials or of banks that handle drug money, so no percentage can be given for the share of them that is mapped. A case exists only where a prosecutor was free to bring it or where the United States chose to, and the United Nations estimates that about 0.2 per cent of laundered money is seized. The records are therefore a small and uneven sample, weighted towards countries with independent courts and towards targets of American enforcement. The directory names the criminal organisations the story discusses, not the largest by any agreed measure, because none exists.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject and what the story covers</th><th>Depth</th></tr>
<tr><td><b>The rules and who enforces them</b><div class="mute">The three treaties, the Vienna bodies, their funding and votes, the American list, sanctions, courts and strikes. Missing: the European Union's and China's own enforcement abroad, regional bodies in Africa, Asia and the Americas, and the history of the treaties before 1961.</div></td><td>Full for a first reader</td></tr>
<tr><td><b>The trade inside the state</b><div class="mute">Scores for every country and the court record by rank, with regional examples from Honduras, Guinea-Bissau, Syria, Mexico, Belgium and the Netherlands, Panama and Afghanistan. Missing: most countries' cases are on the map as records and are not told in the story.</div></td><td>Moderate</td></tr>
<tr><td><b>Banks and companies</b><div class="mute">Three bank cases, underground banking, casinos, gold, company agents, chemical suppliers, one shipping case, one food company and the American opioid industry. Missing: the full list of bank cases, encrypted-phone companies, online drug markets and the legal cannabis industry in detail.</div></td><td>Moderate</td></tr>
<tr><td><b>The criminal groups and routes</b><div class="mute">Kinds of group, the effect of removing leaders in Mexico and the main routes of four products. Missing: the internal workings of any group, the cannabis trade, and retail selling.</div></td><td>Partial</td></tr>
<tr><td><b>Who pays</b><div class="mute">Prison numbers, American arrests and sentencing, executions, killings in Mexico and the Philippines, overdoses, farmers, spraying and forest loss, forfeiture and budgets. Missing: treatment and health services, HIV and hepatitis, children, country-by-country prison data and the experience of people who use drugs.</div></td><td>Partial; much of it United States</td></tr>
<tr><td><b>Alternatives</b><div class="mute">Portugal, Oregon, legal cannabis and the arguments for prohibition. Missing: any proposal for reform. The map describes the system as it is.</div></td><td>Brief</td></tr>
</table>

<p>Most of the measured examples are from the United States, because its courts, auditors and agencies publish the most. That reflects where records are open, not where the trade's hold is greatest.</p>
""" % {"built": BUILT, "nwork": nwork, "ndata": ndata, "li_ser": li_ser, "rows_type": rows_type, "rows_reg": rows_reg, "ncap": len(EX) - NCUR, "ndots": format(len(DOTS), ","), "nroutes": len(CAP["routes"]),
       "nhigh": len(high), "nhw": len(high_with), "phw": pct(len(high_with), len(high)), "n15": len(top15_with)}
assert nwork == 1
PAGES = re.sub(r"<[^>]+>", " ", ABOUT + METHOD)
for bad in [" I ", " my ", " our ", " we ", "—", "wrote", "shadow bank"]: assert bad not in PAGES, bad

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
centred("THE PROTECTED", font(14), 1021, 0.9)
d.line([(cx - 52, 1052), (cx + 52, 1052)], fill=ink, width=2)
centred("TRADE", font(21), 1061, 4.0)
buf = io.BytesIO(); img.save(buf, "WEBP", quality=90, method=6)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(HERE + "plate.webp", "wb").write(buf.getvalue())
bg = Image.new("RGBA", img.size, (20, 30, 30, 255)); bg.alpha_composite(img); bg.convert("RGB").crop((0, 960, 260, 1140)).resize((780, 540)).save("/tmp/check_cart.png")
h = h[:pa] + base64.b64encode(buf.getvalue()).decode() + h[pb:]

# ---------------------------------------------------------------- assemble
DATA_OUT = {"meta": {"built": BUILT_ISO, "title": TITLE}, "types": TYPES, "regions": REG, "parts": PARTS, "flows": FLOWS, "players": PLAYERS, "ex": EX, "cty": CTY, "gloss": GLOSS, "cen": CEN,
            "series": SER, "storyser": sorted(used_ser), "pts": [], "ptk": [], "pow": None, "ba": {"pts": DOTS, "total": len(DOTS)}, "routes": ROUTES, "essays": ES.ESSAYS, "dg": []}
a = h.index(TV); b = h.index("</script>", a)
h = h[:a] + "window.DRUG_DATA = " + json.dumps(DATA_OUT, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";\n" + h[b:]

def rep(old_s, new_s, count=1):
    global h
    assert h.count(old_s) >= 1, "not found: " + old_s[:90]
    if count: assert h.count(old_s) == count, (h.count(old_s), old_s[:90])
    h = h.replace(old_s, new_s)
def resub(pat, new_s, flags=re.S):
    global h
    h2, n = re.subn(pat, lambda m: new_s, h, count=1, flags=flags); assert n == 1, pat[:80]; h = h2

rep("<title>The Shadow Half</title>", "<title>" + TITLE + "</title>")
rep("<h1>The Shadow Half</h1>", "<h1>" + TITLE + "</h1>")
resub(r'<p class="lede">.*?</p>', '<p class="lede">' + LEDE + "</p>")
resub(r'(?<=<div id="story" class="card scroll">).*?(?=</div>\s*<button id="storyClose")', ABOUT)
resub(r'(?<=<div id="info" class="card scroll">).*?(?=</div>\s*<button id="infoClose")', METHOD)
resub(r"/\* The Shadow Half:.*?\*/", "/* The Protected Trade: where the drug trade meets governments, banks and companies, from the treaty bodies down to the prisoner and the farmer.\n   Built on the shared story-map engine. The map is organised by flows: chapters that play as a story on the map.\n   Players sit at their head-office cities; the records are evidence inside the flows; the dots and thin lines are the groups and routes of the Drug Underworld Map. */")
rep("const D = window.SHADOW_DATA;", "const D = window.DRUG_DATA;")
rep('vote: "Public vote", official: "Official figures", study: "Research study" };',
    'vote: "Public vote", official: "Official figures", study: "Research study", convicted: "Conviction", indicted: "Indictment", designated: "Sanctions listing", investigation: "Investigation", acquitted: "Acquittal" };')
# the dots (criminal groups) and thin lines (routes)
rep('map.addSource("players", { type: "geojson", data: FC([]) });',
    'map.addSource("players", { type: "geojson", data: FC([]) });\n  map.addSource("routes", { type: "geojson", data: FC((D.routes || []).map((r) => lineF(r.p, { n: r.n }))) });')
resub(r'addL\(\{ id: "ba", type: "circle", source: "ba".*?\}\s*\}\);',
      'addL({ id: "routes", type: "line", source: "routes", layout: { visibility: "none", "line-cap": "round", "line-join": "round" },\n'
      '    paint: { "line-color": P.ln, "line-width": ["interpolate", ["linear"], ["zoom"], 1, 0.7, 5, 1.3, 8, 2], "line-opacity": 0.42 } });\n'
      '  addL({ id: "ba", type: "circle", source: "ba", layout: { visibility: "none" },\n'
      '    paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.6, 4, 2.6, 7, 4, 10, 6], "circle-color": P.ln, "circle-opacity": ["interpolate", ["linear"], ["zoom"], 1, 0.5, 5, 0.7, 8, 0.85],\n'
      '             "circle-stroke-color": P.halo, "circle-stroke-width": 0.6, "circle-stroke-opacity": 0.7, "circle-pitch-alignment": "map" } });')
rep('map.setPaintProperty("ba", "circle-stroke-color", "#ffffff"); }', 'map.setPaintProperty("ba", "circle-stroke-color", P.halo); }\n  if (map.getLayer("routes")) map.setPaintProperty("routes", "line-color", P.ln);')
rep('["ba", "arcs-all-case", "arcs-all",', '["routes", "ba", "arcs-all-case", "arcs-all",')
rep('vis("ba", !!S.ba || !!(STORY.f && TL.seg >= 0 && STORY.steps[TL.seg] && STORY.steps[TL.seg].rings));',
    '{ const st0 = STORY.f && TL.seg >= 0 && STORY.steps[TL.seg]; const on0 = st0 ? (!!st0.rings || (!!S.ba && !st0.data && !st0.w)) : !!S.ba; vis("ba", on0); vis("routes", on0); }')
rep('vis("ba", !!S.ba || !!s.rings); if (map.getLayer("ba") && map.getLayer("pins")) map.moveLayer("ba", "pins");',
    '{ const on1 = !!s.rings || (!!S.ba && !s.data && !s.w); vis("ba", on1); vis("routes", on1); }')
rep("""Number(p.c).toFixed(2) + ' trillion dollars held by financial firms that are not banks, end of 2025<br>Source: Financial Stability Board</span>'""",
    """esc(p.d) + '<br>Named criminal group. Source: Drug Underworld Map</span>'""")
rep('function binOf(v, ser) { if (ser.cat) return v ? 3 : 0;', 'function binOf(v, ser) { if (ser.cat) return ser.cats.length > 2 ? Math.min(3, v) : (v ? 3 : 0);')
rep("""style="background:' + binCol(i ? 3 : 0, ser) + '"></i>' + esc(c) + '</span>'""", """style="background:' + binCol(ser.cats.length > 2 ? i : (i ? 3 : 0), ser) + '"></i>' + esc(c) + '</span>'""")
rep("""border:1px solid var(--line)"></i>No figure published</span></div>';""", """border:1px solid var(--line)"></i>' + esc(ser.none || "No figure published") + '</span></div>';""")
import re as _re
_n = len(_re.findall(r"(\w+)\.cats\[(\w+(?:\[0\])?) \? 1 : 0\]", h)); assert _n >= 1
h = _re.sub(r"(\w+)\.cats\[(\w+(?:\[0\])?) \? 1 : 0\]", lambda m: "%s.cats[%s.cats.length > 2 ? %s : (%s ? 1 : 0)]" % (m.group(1), m.group(1), m.group(2), m.group(2)), h)
rep("""'</div></td><td>' + esc(fmtv(v[0], s)) + '</td></tr>'""", """'</div></td><td>' + esc(s.cat ? s.cats[s.cats.length > 2 ? v[0] : (v[0] ? 1 : 0)] : fmtv(v[0], s)) + '</td></tr>'""")
rep("Where the money outside banks sits <span", "Named criminal groups, and trafficking routes <span")
rep("Each ring is a country or territory in the yearly count made by the Financial Stability Board, sized by the assets that financial firms other than banks held there at the end of 2025. Hover for the figure.",
    "Each small dot is a criminal group, cell or faction named in official or research reports, at the place most associated with it. The thin lines are trafficking routes. Both come from the Drug Underworld Map. Hover over a dot for its name.")
rep("The largest bodies in shadow banking and its oversight, and the auditors and researchers the story rests on, each in its head-office city.",
    "The bodies that write and enforce the drug rules of the world, the banks, companies and criminal organisations the story examines, and the researchers it rests on, each at its head office or home ground.")
rep("The bodies that write the rules, the national regulators with the most power, the regulators of the three main fund addresses, the largest managers and the largest bank.",
    "The treaty bodies, the enforcing agencies and courts, and the largest bank, company and criminal organisations at each level of the story.")
rep("Ticked, the map hides the smaller bodies, such as a single agency, a mid-sized firm or a research group, and leaves every large one.", "Ticked, the map hides the smaller bodies, such as a single distributor, a second-rank port or a campaign group, and leaves every large one.")
rep("Each essay takes one of the main criticisms made of shadow banking", "Each essay takes one of the main criticisms made of the drug war")
rep("""One story in ' + PARTS.length + ' parts. It starts with what a shadow bank is, then works from the bodies that write the rules down through the owners, the fund addresses and the banks to the lender at your door, and ends with the failures and who paid for them. Click a chapter to start there.""",
    """One story in ' + PARTS.length + ' parts. It starts with the record of fifty years of prohibition, then works from the bodies that write the rules down through presidents, police, banks and companies to the prisoner and the farmer, and ends with why the system lasts. Click a chapter to start there.""")
rep("""Reference Library: <span id="libN"></span> Essays""", """Reference Library: <span id="libN"></span> Long Essays""")
outside = h[:h.index("window.DRUG_DATA")] + h[h.index("</script>", h.index("window.DRUG_DATA")):].split('window.PLATE_IMG')[0]
left = collections.Counter(re.findall(r"[Ss]hadow [Bb]ank\w*|Shadow Half|SHADOW|nonbank|Financial Stability Board|trillion", outside))
print("left-over template words outside the data:", left)
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h))
