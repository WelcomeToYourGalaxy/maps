# Assembles shadow_banks.html from the story, directory, records, essays and data, on the shared story-map engine
# (taken from real_estate.html). Paths are those of the build machine and need adjusting.
import json, re, sys, os, math, base64, collections, html as htmlmod
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import story_a, story_b, story_c, orgs, records, essays, gloss, pages
TEMPLATE = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/repo/maps/real_estate.html"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/work/sb/out/" + pages.FILE
DATA = HERE + "../data/"

tpl = open(TEMPLATE, encoding="utf-8").read()
lines = tpl.split("\n")
di = next(i for i, l in enumerate(lines) if l.startswith("window.REALESTATE_DATA = "))
T = json.loads(lines[di][len("window.REALESTATE_DATA = "):].rstrip().rstrip(";"))

# ---------------------------------------------------------------- countries
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in T["cty"].items()}
for n, iso, r in [("Cayman Islands", "CYM", "la"), ("Bermuda", "BMU", "na"), ("British Virgin Islands", "VGB", "la"), ("Jersey", "JEY", "eu"), ("Guernsey", "GGY", "eu"), ("Isle of Man", "IMN", "eu"), ("Curaçao", "CUW", "la"), ("Macao", "MAC", "ea")]:
    CTY[n] = {"iso": iso, "r": r, "flows": [], "players": [], "ex": []}
CEN = dict(T["cen"])
CEN.update({"CYM": [-81.25, 19.31], "BMU": [-64.75, 32.31], "VGB": [-64.62, 18.43]})
ISO2N = {v["iso"]: n for n, v in CTY.items()}
CITY = orgs.CITY

# ---------------------------------------------------------------- directory
TYPES = [list(t) for t in orgs.TYPES]
bycity = collections.defaultdict(list)
for o in orgs.ORGS: bycity[o[4]].append(o[0])
PLAY = []
for (k, n, t, c, city, url, d, sm, top, cite) in orgs.ORGS:
    assert c in CTY, c
    lng, lat = CITY[city]
    grp = bycity[city]; i = grp.index(k)
    if len(grp) > 1:   # a fixed short distance apart, on a spiral, the same at every zoom
        ang = i * 2.39996323; rad = 0.035 * math.sqrt(i + 0.6)
        lat = lat + rad * math.sin(ang); lng = lng + rad * math.cos(ang) / max(0.3, math.cos(math.radians(lat)))
    PLAY.append({"k": k, "n": n, "t": t, "c": c, "city": city, "url": url, "cite": cite, "d": d, "sm": sm, "top": top, "own": [], "prec": "city", "links": [], "flows": [], "lat": round(lat, 4), "lng": round(lng, 4), "r": CTY[c]["r"]})
PBY = {p["k"]: p for p in PLAY}

# ---------------------------------------------------------------- records
EX = []
for (rid, n, c, city, y, status, inside, d, cite, url, org) in records.REC:
    assert c in CTY, c; assert org in PBY, org
    lng, lat = CITY[city]
    EX.append({"id": rid, "n": n, "c": c, "lat": lat, "lng": lng, "y": y, "status": status, "d": d, "inside": inside, "cite": cite, "url": url, "org": org, "who": PBY[org]["n"]})
EXI = {e["id"]: i for i, e in enumerate(EX)}
# records that share a spot are set a little apart
seen = collections.Counter()
for e in EX:
    key = (e["lat"], e["lng"]); j = seen[key]; seen[key] += 1
    if j: e["lat"] = round(e["lat"] - 0.05 * math.sin(j * 2.4) * math.sqrt(j), 4); e["lng"] = round(e["lng"] + 0.07 * math.cos(j * 2.4) * math.sqrt(j), 4)

# ---------------------------------------------------------------- series
S = json.load(open(DATA + "series.json"))
SRC_FSB = "https://www.fsb.org/2026/12/global-monitoring-report-on-nonbank-financial-intermediation-2026/"
NAME_FSB = "Financial Stability Board, Global Monitoring Report on Nonbank Financial Intermediation 2026, underlying data"
chg = {i: [round(v[0] - S["fsb_share08"][i][0], 1), 2025] for i, v in S["fsb_share"].items() if i in S["fsb_share08"]}
SER = {
 "fsb_share": {"label": "Financial assets held outside banks, per cent of all financial firms' assets", "unit": "%", "breaks": [30, 50, 70], "src": SRC_FSB, "srcname": NAME_FSB, "v": S["fsb_share"]},
 "fsb_gdp": {"label": "Non-bank financial assets, per cent of yearly output", "unit": "%", "breaks": [100, 300, 1000], "src": SRC_FSB, "srcname": NAME_FSB, "v": S["fsb_gdp"]},
 "fsb_change": {"label": "Change in the share of financial assets held outside banks, 2008 to 2025, percentage points", "unit": " pts", "breaks": [0, 5, 15], "signed": True, "src": SRC_FSB, "srcname": NAME_FSB, "v": chg},
 "bis_nbshare": {"label": "Credit to households and businesses not supplied by domestic banks, per cent", "unit": "%", "breaks": [25, 40, 55], "src": "https://data.bis.org/topics/TOTAL_CREDIT", "srcname": "Bank for International Settlements, credit to the non-financial sector", "v": {i: v[:2] for i, v in S["bis_nbshare"].items()}},
 "wb_mf": {"label": "Investment fund assets, per cent of yearly output", "unit": "%", "breaks": [10, 50, 150], "src": "https://data360.worldbank.org/en/indicator/FD_SCONBF03", "srcname": "World Bank, Global Financial Development data (mutual fund assets to GDP)", "v": S["wb_mf"]},
 "wb_pf": {"label": "Pension fund assets, per cent of yearly output", "unit": "%", "breaks": [10, 50, 100], "src": "https://data360.worldbank.org/en/indicator/FD_SCONBF02", "srcname": "World Bank, Global Financial Development data (pension fund assets to GDP)", "v": S["wb_pf"]},
 "fx_informal": {"label": "Adults who borrowed in the past year, but not from a bank, similar institution or mobile money account, per cent", "unit": "%", "breaks": [15, 30, 50], "src": "https://www.worldbank.org/en/publication/globalfindex", "srcname": "World Bank, Global Findex Database", "v": {i: v[:2] for i, v in S["fx_informal"].items()}},
 "fsb_usd": {"label": "Non-bank financial assets, trillion dollars", "unit": "", "fmt": "d1", "breaks": [1, 5, 20], "src": SRC_FSB, "srcname": NAME_FSB, "v": S["fsb_usd"]},
 "fsb_bank_share": {"label": "Financial assets held by banks, per cent of all financial firms' assets", "unit": "%", "breaks": [30, 45, 60], "src": SRC_FSB, "srcname": NAME_FSB, "v": S["fsb_bank_share"]},
 "wb_ins": {"label": "Insurance company assets, per cent of yearly output", "unit": "%", "breaks": [10, 30, 80], "src": "https://data360.worldbank.org/en/indicator/FD_SCONBF01", "srcname": "World Bank, Global Financial Development data (insurance company assets to GDP)", "v": S["wb_ins"]},
}
STORYSER = ["fsb_share", "bis_nbshare", "wb_mf", "wb_pf", "fsb_gdp", "fx_informal", "fsb_change"]
for k, s_ in SER.items():
    s_["v"] = {i: v for i, v in s_["v"].items() if i in CEN or i in ISO2N}

# ---------------------------------------------------------------- flows
FL = story_a.A + story_b.B + story_c.C
FLOWS = []
NOTE_W = "This slide shades no country, because it explains a rule that applies everywhere. The numbers are a worked example made to show the rule; they describe no real person or firm."
for f in FL:
    steps = []; fcty = {}; fpl = []; fex = []; pts = []
    for st in f["steps"]:
        for c, r in st["add"].items():
            assert c in CTY, c; assert r < len(f["roles"]), (f["id"], c, r)
            fcty.setdefault(c, r)
            if CTY[c]["iso"] in CEN: pts.append(CEN[CTY[c]["iso"]])
        pins = [[CITY[p[0]][0], CITY[p[0]][1], p[1]] for p in st["pins"]]
        arcs = [[CITY[a], CITY[b]] for a, b in st["arcs"]]; an = [[a, b] for a, b in st["arcs"]]
        pts += [[p[0], p[1]] for p in pins] + [x for a in arcs for x in a]
        for p in st["pl"]:
            assert p in PBY, (f["id"], p)
            if p not in fpl: fpl.append(p)
        exi = [EXI[e] for e in st["ex"]]
        for e in exi:
            if e not in fex: fex.append(e)
        ll, z = st["ll"], st["z"]
        if ll is None:
            if pins and not st["data"]:
                xs = [p[0] for p in pins]; ys = [p[1] for p in pins]; ll = [round(sum(xs) / len(xs), 2), round(sum(ys) / len(ys), 2)]; z = 4.2
            else: ll, z = [15, 18], 1.15
        if z is None: z = 3.0
        m = st["m"]
        if m is None:
            if st["data"]:
                m = "Every country with a published figure is shaded, in the bands shown in the key; countries left clear have no published figure. Nothing the source publishes is left out. Hover over a country for its figure and the year it is for. Source: " + SER[st["data"]]["srcname"] + "."
            elif st["w"]: m = NOTE_W
            else:
                m = "On this slide the countries the slide names are shaded; each labelled point is a place or body the text names, and the ringed organisations are those the slide mentions or draws on." + (" The line joins the places the slide connects." if arcs else "") + " Nothing else is drawn."
        steps.append({"y": st["y"], "p": st["p"], "ll": ll, "z": z, "cap": st["cap"], "t": st["t"], "w": 1 if (st["w"] or st["ov"]) else 0, "ov": st["ov"], "nosrc": False, "reg": st["reg"], "m": m, "plt": None, "add": st["add"], "arcs": arcs, "an": an, "pins": pins, "pl": st["pl"], "ex": exi, "src": st["src"], "net": None, "data": ({"k": st["data"]} if st["data"] else None), **({"top": 1} if st["top"] else {})})
    if pts:
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; bb = [min(xs) - 4, min(ys) - 4, max(xs) + 4, max(ys) + 4]
    else: bb = [-150, -40, 160, 65]
    if bb[2] - bb[0] > 200: bb = [-150, -40, 160, 65]
    FLOWS.append({"id": f["id"], "part": f["part"], "scope": "world", "title": f["title"], "kick": f["kick"], "sum": f["sum"], "out": "", "roles": f["roles"], "steps": steps, "players": fpl, "src": f["src"], "rec": f["rec"], "bridge": f["bridge"], "cty": fcty, "ex": fex, "regs": sorted({CTY[c]["r"] for c in fcty}), "dg": f["dg"], "bb": [round(x, 2) for x in bb]})
    for c, r in fcty.items(): CTY[c]["flows"].append([f["id"], r])
    for p in fpl: PBY[p]["flows"].append(f["id"])
for p in PLAY:
    CTY[p["c"]]["players"].append(p["k"])
for i, e in enumerate(EX): CTY[e["c"]]["ex"].append(i)
FID = {f["id"] for f in FLOWS}
dgkeys = {n[0] for g_ in gloss.DG for n in g_[1]}
for f in FLOWS:
    for k in f["dg"]: assert k in dgkeys, (f["id"], k)
for e in essays.ESSAYS:
    for k in e["flows"]: assert k in FID, (e["id"], k)
unused = [e["id"] for i, e in enumerate(EX) if not any(i in f["ex"] for f in FLOWS)]
print("records not attached to a slide:", unused)

# ---------------------------------------------------------------- dots
def pt(s_):
    m = re.match(r"Point\(([-\d.eE]+) ([-\d.eE]+)\)", s_); return (float(m.group(1)), float(m.group(2))) if m else None
raw = json.load(open(DATA + "wd_dots.json"))
try:
    for k, v in json.load(open(DATA + "wd_extra.json")).items(): raw.setdefault(k, []); raw[k] = (raw[k] or []) + v
except Exception as ex_: print("no extra dots", ex_)
PTK = [k for k in raw if raw[k]]
PTS = []; seenq = set(); kc = collections.Counter()
for ki, k in enumerate(PTK):
    for q, name, coord, country in raw[k]:
        if q in seenq: continue
        p_ = pt(coord)
        if not p_ or not name or re.fullmatch(r"Q\d+", name):
            if not p_: continue
        seenq.add(q); kc[k] += 1
        PTS.append([round(p_[0], 4), round(p_[1], 4), name if not re.fullmatch(r"Q\d+", name or "") else "", ki, country or ""])
print("dots", len(PTS), dict(kc))

# ---------------------------------------------------------------- essays
ESS = [{"id": e["id"], "title": e["title"], "kick": e["kick"], "html": e["html"], "src": [{"t": a, "u": b} for a, b in e["src"]], "flows": e["flows"]} for e in essays.ESSAYS]

D = {"meta": {"built": "2026-12-16", "title": pages.TITLE}, "types": TYPES, "regions": T["regions"], "parts": story_a.PARTS, "flows": FLOWS, "players": PLAY, "ex": EX,
     "cty": CTY, "gloss": gloss.G, "cen": CEN, "series": SER, "storyser": STORYSER, "pts": PTS, "ptk": PTK, "pow": {"total": len(PTS), "file": ""}, "ba": {"pts": [], "total": 0}, "essays": ESS, "dg": gloss.DG}

# ---------------------------------------------------------------- checks on the wording
alltext = json.dumps({k: D[k] for k in ("parts", "flows", "players", "ex", "essays", "gloss", "dg")}, ensure_ascii=False)
for bad in ["middlem", " dear", "spiral", " our ", " I ", "coins", " we ", "Suppression", "Galaxy", "nothing is argued", "utilize"]:
    for m in re.finditer(re.escape(bad), alltext): print("WORD:", bad, "|", alltext[max(0, m.start() - 60):m.start() + 60].replace("\n", " "))

# ---------------------------------------------------------------- page text
steps_all = [s_ for f in FLOWS for s_ in f["steps"]]
reg_steps = [(f, s_) for f in FLOWS for s_ in f["steps"] if s_["reg"]]
usuk = sum(1 for f, s_ in reg_steps if set(s_["add"]) & {"United States", "United Kingdom"})
tc = collections.Counter(p["t"] for p in PLAY); tt = collections.Counter(p["t"] for p in PLAY if p["top"])
esc = lambda x: htmlmod.escape(x, quote=False)
typerows = "".join("<tr><td>%s</td><td>%d</td><td>%d</td></tr>" % (esc(t[1]), tc[t[0]], tt[t[0]]) for t in TYPES)
rc = collections.Counter(p["r"] for p in PLAY); RN = {r["k"]: r["n"] for r in T["regions"]}
regrows = "".join("<tr><td>%s</td><td>%d (%d per cent)</td></tr>" % (RN[k], v, round(100 * v / len(PLAY))) for k, v in rc.most_common())
usd = S["fsb_usd"]; top10 = sorted(usd, key=lambda i: -usd[i][0])[:10]; tot29 = 294.64
stdc = {CTY[p["c"]]["iso"] for p in PLAY if p["t"] == "std"}
EA = {"DEU", "FRA", "ITA", "ESP", "NLD", "BEL", "IRL", "LUX"}   # euro area members among the 28: the ECB is their central bank
cov = {i for i in usd if i in stdc or i in EA}
print("top10", [(ISO2N[i], usd[i][0]) for i in top10], "missing regulator:", [ISO2N[i] for i in top10 if i not in cov], "| of 28 missing:", [ISO2N[i] for i in usd if i not in cov])
ST = dict(nparts=len(story_a.PARTS), nch=len(FLOWS), nsl=len(steps_all), nreg=len(reg_steps), nregus=usuk, norg=len(PLAY), ndots=format(len(PTS), ","), nsm=sum(p["sm"] for p in PLAY), ntop=sum(p["top"] for p in PLAY),
          ness=len(ESS), nex=len(EX), nw=sum(1 for s_ in steps_all if s_["w"] and not s_.get("top") and not s_.get("ov")), nser=sum(1 for s_ in steps_all if s_["data"]), nbis=len(SER["bis_nbshare"]["v"]), nmf=len(SER["wb_mf"]["v"]), npf=len(SER["wb_pf"]["v"]), nins=len(SER["wb_ins"]["v"]), nfx=len(SER["fx_informal"]["v"]),
          dotkinds="; ".join("%s %d" % (k, kc[k]) for k in PTK if kc[k]), typerows=typerows, toppct=round(100 * sum(p["top"] for p in PLAY) / len(PLAY)), regrows=regrows,
          top10=", ".join(("the " if ISO2N[i] in ("United States", "United Kingdom", "Cayman Islands", "Netherlands") else "") + ISO2N[i] for i in top10), top10pct=round(100 * sum(usd[i][0] for i in top10) / tot29), nreg28=len(cov), reg28pct=round(100 * len(cov) / len(usd)))
print({k: v for k, v in ST.items() if k not in ("typerows", "regrows")})
json.dump(ST, open(HERE + "../out/stats.json", "w"), indent=1, default=str)

# ---------------------------------------------------------------- the template
h = tpl
def rep(a, b, n=1):
    global h
    c = h.count(a)
    if c < 1: raise SystemExit("text not in template: " + a[:70])
    h = h.replace(a, b) if n == 0 else h.replace(a, b, n)
# data
h = h.replace(lines[di], "window.SHADOWBANK_DATA = " + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";")
rep("const D = window.REALESTATE_DATA;", "const D = window.SHADOWBANK_DATA;")
rep("realEstateMapGL", "shadowBankMapGL", 0); rep("realEstateMap", "shadowBankMap", 0)
# title, lede, pages
rep("<title>The House Always Wins</title>", "<title>" + esc(pages.TITLE) + "</title>")
rep("<h1>The House Always Wins</h1>", "<h1>" + esc(pages.TITLE) + "</h1>")
rep('<p class="lede">Why a roof costs more every year, who collects the difference, who wrote the rules that way, and who is left outside.</p>', '<p class="lede">' + esc(pages.LEDE) + "</p>")
a = h.index('<div id="story" class="card scroll">') + len('<div id="story" class="card scroll">'); b = h.index('</div>\n<button id="storyClose"')
h = h[:a] + pages.about(ST) + "\n" + h[b:]
a = h.index('<div id="info" class="card scroll">') + len('<div id="info" class="card scroll">'); b = h.index('</div>\n<button id="infoClose"')
h = h[:a] + pages.method(ST) + "\n" + h[b:]
# engine wording
rep("/* The House Always Wins: how real estate works, who is paid at each step, who owns the result and who is left outside.", "/* Banking in the Dark: how shadow banking works, who owns it, how it stays outside the rules, who rescues it and who pays.")
rep('''attribution: 'Property bodies: <a href="https://www.wikidata.org/" target="_blank" rel="noopener">Wikidata</a> (CC0) · Land deals: <a href="https://landmatrix.org/" target="_blank" rel="noopener">Land Matrix</a> (CC BY 4.0)' ''', '''attribution: 'Fund and lending firms: <a href="https://www.wikidata.org/" target="_blank" rel="noopener">Wikidata</a> (CC0)' ''')
rep('''esc(GIGA.total.toLocaleString("en") + " property bodies from Wikidata · " + D.ba.total.toLocaleString("en") + " land deals from Land Matrix")''', '''esc(GIGA.total.toLocaleString("en") + " fund and lending firms from Wikidata")''')
rep("It starts with what a roof now costs and who is shut out, then shows why the price only goes up, who collects, who wrote the rules that way and what is kept out of sight. Click a chapter to start there.", pages.KEY_STORY)
rep("The largest organisations in real estate, good or bad, and the regulators, auditors and researchers the story rests on, each in its headquarters city.", "The largest organisations in shadow banking, good or bad, the firms in the story that failed, and the central banks, regulators and researchers it rests on, each in its headquarters city.")
rep("The largest owners, developers, agents, listing sites and lenders, the central banks of the ten largest property markets, and the bodies that set or lobby on the rules.", "The central banks that have mounted rescues, the main regulators and standard-setters, the largest managers, lenders and rating agencies, and the main trade bodies.")
rep("Ticked, the map hides the smaller bodies, such as a single regulator, a trade association, a research group or a mid-sized firm, and leaves every large one.", "Ticked, the map hides the smaller bodies, such as a single national regulator, a research group, a mid-sized firm or a smaller failed firm, and leaves every large one.")
rep("Property companies and housing bodies, from Wikidata", "Funds, managers and small lenders, from Wikidata")
rep("Property companies, developers, property trusts, housing associations and cooperatives, mortgage banks and estate agencies recorded in Wikidata, each at its own location or headquarters.", "Hedge funds, private equity firms, asset managers, investment companies, trust companies, pawnbrokers and microfinance organisations recorded in Wikidata, each at its own location or headquarters.")
a = h.index('''  h += '<label class="chk"><input type="checkbox" data-lay="ba"'''); b = h.index('''  h += '<label class="chk"><input type="checkbox" data-lay="ex"''')
h = h[:a] + h[b:]
rep('"Unnamed property body"', '"Unnamed firm"')
rep("Each essay takes one of the main criticisms made of the property industry and sets out the whole case in one place.", "Each essay takes one of the main criticisms made of shadow banking and sets out the whole case in one place.")
rep("the dashes run the way money moves.", "the dashes run the way the money or the obligation moves.")
# the atlas plate with this map's cartouche
plate = HERE + "plate.webp"
if os.path.exists(plate):
    a = h.index('window.PLATE_IMG = "data:image/webp;base64,') + len('window.PLATE_IMG = "data:image/webp;base64,'); b = h.index('"', a)
    h = h[:a] + base64.b64encode(open(plate, "rb").read()).decode() + h[b:]
else: print("NO PLATE: cartouche still carries the template's title")
# ---------------------------------------------------------------- engine changes of round two (the same as on the offshore map)
def rep2(old_s, new_s, count=1):
    global h
    assert h.count(old_s) == count, (h.count(old_s), old_s[:90])
    h = h.replace(old_s, new_s)
# ---------------------------------------------------------------- the starfield behind the map
import random as _rnd
_r = _rnd.Random(11)
_sv = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000" viewBox="0 0 1600 1000"><rect width="1600" height="1000" fill="#040a12"/>']
for _i in range(340):
    _x, _y = round(_r.uniform(0, 1600), 1), round(_r.uniform(0, 1000), 1)
    _rr = round(_r.choice([0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.3, 1.6]) * (1.5 if _r.random() < 0.05 else 1), 2)
    _o = round(_r.uniform(0.18, 0.5) + (0.3 if _rr > 1.2 else 0), 2)
    _c = _r.choice(["#e9eef4", "#e9eef4", "#dfe8f2", "#f0ece2", "#cdd9e6"])
    _sv.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>' % (_x, _y, _rr, _c, min(_o, 0.82)))
_sv.append("</svg>")
STARS = "data:image/svg+xml;base64," + base64.b64encode("".join(_sv).encode()).decode()

# ---- the place-names switch moves from the key into the basemap box
rep2("""h += '<label class="chk"><input type="checkbox" id="tNames"' + (NAMES ? " checked" : "") + '><span class="sw" style="background:transparent"></span>Place names on the map</label>' +
    '<div class="desc">Untick to hide country, city and sea names on every basemap.</div>';
  $("#legBody").innerHTML = h;""", """$("#legBody").innerHTML = h;""")
rep2("""  $("#tNames").addEventListener("change", (e) => { NAMES = e.target.checked; if (NAMES) BM.set(BM.current()); else applyNames(); });
  $$("#legBody .fc")""", """  $$("#legBody .fc")""")
rep2("""'<div class="psec">View</div><div class="seg"><button type="button" class="btn on" data-proj="globe">Globe</button><button type="button" class="btn" data-proj="mercator">Flat map</button></div>';""",
    """'<div class="psec">View</div><div class="seg"><button type="button" class="btn on" data-proj="globe">Globe</button><button type="button" class="btn" data-proj="mercator">Flat map</button></div>' +
    '<label class="chk" style="margin-top:12px"><input type="checkbox" id="tNames"' + (NAMES ? " checked" : "") + '><span class="sw" style="background:transparent"></span>Place names on the map</label>' +
    '<div class="desc">Untick to hide country, city and sea names on every basemap.</div>';
  $("#tNames").addEventListener("change", (e) => { NAMES = e.target.checked; if (NAMES) BM.set(BM.current()); else applyNames(); });""")

# ---- no expanding ring in open water: it is drawn only where the camera sits on a named place
rep2("""map.getSource("pulse").setData(FC(s.data || s.net || s.w ? [] : [ptF(s.ll)]));""",
    """const atPlace = !s.pins.length || s.pins.some((p) => Math.abs(p[0] - s.ll[0]) < 1.2 && Math.abs(p[1] - s.ll[1]) < 1.2);
  map.getSource("pulse").setData(FC(s.data || s.net || s.w || !atPlace ? [] : [ptF(s.ll)]));""")

# ---- with the slide text hidden, the note on what is drawn stays, and each box opens the other
rep2("""if (TL.textOff) { el.innerHTML = '<button type="button" class="btn" id="slideOpen" style="width:100%">Show the slide text</button>'; el.classList.add("on"); el.classList.add("mini");""",
    """if (TL.textOff) { el.innerHTML = (s && s.m ? '<div class="sl-h"><span>Chapter ' + (f.i + 1) + ' · slide ' + (k + 1) + ' of ' + n + '</span></div><div class="sl-m" style="margin-top:4px;border-top:0;padding-top:0"><b>On the map.</b> ' + esc(s.m) + '</div>' : '') + '<button type="button" class="btn" id="slideOpen" style="width:100%;margin-top:8px">Show the slide text</button>'; el.classList.add("on"); el.classList.add("mini");""")
rep2("""'</span><button type="button" class="tog" id="slideX" title="Hide the slide text">&times;</button></div>'""",
    """'</span><button type="button" class="tog" id="slideMini" title="Show only the note on what the map is drawing">On the map</button><button type="button" class="tog" id="slideX" title="Hide the slide text">&times;</button></div>'""")
rep2("""$("#slideX").addEventListener("click", () => { TL.textOff = true; const b = $("#tlText"); if (b) b.classList.add("off"); showSlide(TL.seg); });""",
    """$("#slideX").addEventListener("click", () => { TL.textOff = true; const b = $("#tlText"); if (b) b.classList.add("off"); showSlide(TL.seg); });
  $("#slideMini").addEventListener("click", () => { TL.textOff = true; const b = $("#tlText"); if (b) b.classList.add("off"); showSlide(TL.seg); });""")

# ---- read aloud follows an open essay, and returns to the story when it is closed
rep2("""function rdText() {
  const f = STORY.f; if (!f) return "";""",
    """function rdEssay() {
  const sel = S.sel; if (!sel || sel[0] !== "m" || !$("#det").classList.contains("open")) return null;
  return ESSAYS.find((x) => x.id === sel[1]) || null;
}
function rdText() {
  const m = rdEssay(); if (m) return "Reference library. " + m.title + ". " + rdPlain(m.kick) + " " + rdPlain(m.html);
  const f = STORY.f; if (!f) return "";""")
rep2("""function rdNext() {
  const f = STORY.f; if (!RD.on || !f) return;""",
    """function rdNext() {
  if (rdEssay()) { rdStop(); return; }
  const f = STORY.f; if (!RD.on || !f) return;""")
rep2("""    if (!STORY.f) openFlow(FLOWS[0].id, true, false); else rdSpeak();""",
    """    if (rdEssay()) rdSpeak(); else if (!STORY.f) openFlow(FLOWS[0].id, true, false); else rdSpeak();""")
rep2("""  show('<div class="hp">' + h + '</div>', ["m", id]);
  map.getSource("plinks").setData(FC([]));""",
    """  show('<div class="hp">' + h + '</div>', ["m", id]);
  map.getSource("plinks").setData(FC([]));
  if (RD.on) setTimeout(rdSpeak, 120);""")
rep2("""function closeDet() { $("#det").classList.remove("open"); S.sel = null;""",
    """function closeDet() { const wasEssay = !!rdEssay(); $("#det").classList.remove("open"); S.sel = null;
  if (wasEssay && RD.on) { if (STORY.f) setTimeout(rdSpeak, 120); else rdStop(); }""")

# ---- the library box
rep2("""'<div class="desc"><b style="font-weight:400;color:#f0ece4">Not part of the story, and not needed to follow it.</b> Each essay""",
    """'<div class="desc">Each essay""")

# ---- stars behind the globe and the flat map
rep2("#map{position:absolute;inset:0;background:#040a12}", "#map{position:absolute;inset:0;background:#040a12 url(\"" + STARS + "\") center/cover no-repeat}")
rep2("#rcol:has(#slide.mini){width:230px}", "#rcol:has(#slide.mini){width:min(340px,calc(100vw - 24px))}")

for bad in ["real estate", "Real estate", "property industry", "Land Matrix", "House Always", "REALESTATE", "Not part of the story"]:
    # the plate image is base64 and cannot contain these words by chance in a way that matters
    idx = [m.start() for m in re.finditer(bad, h)]
    idx = [i for i in idx if not (h.rfind("PLATE_IMG", 0, i) > h.rfind("</script>", 0, i))]
    if idx: print("LEFTOVER:", bad, len(idx), "|", h[max(0, idx[0] - 80):idx[0] + 80].replace("\n", " "))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h))
