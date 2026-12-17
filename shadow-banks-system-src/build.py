# Assembles shadow_bank_system.html from the story, directory, records, essays and data, on the shared story-map engine.
# The engine (basemaps, starfield, place-names switch, read aloud, slide panel, chart of the system, library box) is taken
# unchanged from shadow_banking.html; only the data, the page text and the atlas plate are replaced.
# python3 build.py <shadow_banking.html> <output>
import json, re, sys, os, math, base64, collections, html as htmlmod
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import story, orgs, records, essays, gloss, pages
TEMPLATE = sys.argv[1] if len(sys.argv) > 1 else HERE + "../shadow_banking.html"
OUT = sys.argv[2] if len(sys.argv) > 2 else HERE + "out/" + pages.FILE
DATA = HERE + "data/"

tpl = open(TEMPLATE, encoding="utf-8").read()
lines = tpl.split("\n")
di = next(i for i, l in enumerate(lines) if l.startswith("window.SHADOWBANK_DATA = "))
T = json.loads(lines[di][len("window.SHADOWBANK_DATA = "):].rstrip().rstrip(";"))

# ---------------------------------------------------------------- countries
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in T["cty"].items()}
for n, iso, r in [("Cayman Islands", "CYM", "la"), ("Bermuda", "BMU", "na"), ("British Virgin Islands", "VGB", "la"), ("Jersey", "JEY", "eu"), ("Guernsey", "GGY", "eu"), ("Isle of Man", "IMN", "eu"), ("Curaçao", "CUW", "la"), ("Macao", "MAC", "ea")]:
    CTY.setdefault(n, {"iso": iso, "r": r, "flows": [], "players": [], "ex": []})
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
FL = story.C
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
                xs = [p[0] for p in pins]; ys = [p[1] for p in pins]; ll = [round((min(xs) + max(xs)) / 2, 2), round((min(ys) + max(ys)) / 2, 2)]
                span = max(max(xs) - min(xs), (max(ys) - min(ys)) * 1.6, 1.0); z = round(max(1.4, min(5.0, math.log2(360 / span) - 0.9)), 2)
            else: ll, z = [15, 18], 1.15
        if z is None: z = 3.0
        m = st["m"]
        if m is None:
            if st["data"]:
                m = "Every country with a published figure is shaded, in the bands shown in the key; countries left clear have no published figure. Nothing the source publishes is left out. Hover over a country for its figure and the year it is for. Source: " + SER[st["data"]]["srcname"] + "."
            elif st["w"]: m = NOTE_W
            else:
                m = "On this slide the countries the slide names are shaded; each labelled point is a place or body the text names, and the ringed organisations are those the slide mentions or draws on." + (" The line joins the places the slide connects." if arcs else "") + " Nothing else is drawn."
        steps.append({"y": st["y"], "p": st["p"], "ll": ll, "z": z, "cap": st["cap"], "t": st["t"], "w": 1 if (st["w"] or st["ov"]) else 0, "ov": st["ov"], "nosrc": False, "reg": st["reg"], "m": m, "plt": None, "add": st["add"], "arcs": arcs, "an": an, "pins": pins, "pl": st["pl"], "ex": exi, "src": st["src"], "net": None, "dg": st["dg"], "data": ({"k": st["data"]} if st["data"] else None), **({"top": 1} if st["top"] else {})})
    if pts:
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; bb = [min(xs) - 4, min(ys) - 4, max(xs) + 4, max(ys) + 4]
    else: bb = [-150, -40, 160, 65]
    if bb[2] - bb[0] > 200: bb = [-150, -40, 160, 65]
    FLOWS.append({"id": f["id"], "part": f["part"], "scope": "world", "title": f["title"], "kick": f["kick"], "sum": f["sum"], "out": "", "roles": f["roles"], "steps": steps, "players": fpl, "src": f["src"], "rec": f["rec"], "bridge": f["bridge"], "cty": fcty, "ex": fex, "regs": sorted({CTY[c]["r"] for c in fcty}), "dgc": f["dgc"], "bb": [round(x, 2) for x in bb]})
    for c, r in fcty.items(): CTY[c]["flows"].append([f["id"], r])
    for p in fpl: PBY[p]["flows"].append(f["id"])
for p in PLAY:
    CTY[p["c"]]["players"].append(p["k"])
for i, e in enumerate(EX): CTY[e["c"]]["ex"].append(i)
FID = {f["id"] for f in FLOWS}
dgkeys = {n[0] for c_ in story.DG.values() for n in c_["nodes"]}
for c_ in story.DG.values():
    for e_ in c_["edges"]: assert e_[0] in dgkeys and e_[1] in dgkeys, e_
    for n in c_["nodes"]:
        for k in (n[5] if len(n) > 5 else []): assert k in PBY, (n[0], k)
for f in FLOWS:
    for s_ in f["steps"]:
        for k in s_["dg"]: assert k in dgkeys, (f["id"], k)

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
REMAP = {"pension": "saver", "lobby": "nations", "credit": "private", "rescued": "rescue", "chain": "banks", "buyout": "worker", "savings": "capitals", "dirty": "dark", "world": "havens", "rules": "nations", "leverage": "bets", "reach": "havens"}
for e in essays.ESSAYS: e["flows"] = list(dict.fromkeys(REMAP.get(k, k) for k in e["flows"]))
ESS_ = 0
ESS = [{"id": e["id"], "title": e["title"], "kick": e["kick"], "html": e["html"], "src": [{"t": a, "u": b} for a, b in e["src"]], "flows": e["flows"]} for e in essays.ESSAYS]

for e in essays.ESSAYS:
    for k in e["flows"]: assert k in FID, (e["id"], k)
D = {"meta": {"built": "2026-12-17", "title": pages.TITLE}, "types": TYPES, "regions": T["regions"], "parts": story.PARTS, "flows": FLOWS, "players": PLAY, "ex": EX,
     "cty": CTY, "gloss": gloss.G, "cen": CEN, "series": SER, "storyser": STORYSER, "pts": PTS, "ptk": PTK, "pow": {"total": len(PTS), "file": ""}, "ba": {"pts": [], "total": 0}, "essays": ESS, "dg": story.DG}

# ---------------------------------------------------------------- checks on the wording
alltext = json.dumps({k: D[k] for k in ("parts", "flows", "players", "ex", "essays", "gloss", "dg")}, ensure_ascii=False)
for bad in ["middlem", " dear", "spiral", " our ", " I ", "coins", " we ", "Suppression", "Galaxy", "nothing is argued", "utilize", "genuinely", "honestly", "straightforward", " he ", " his ", "beside the point", "No conspiracy"]:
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
ST = dict(nparts=len(story.PARTS), nch=len(FLOWS), nsl=len(steps_all), nreg=len(reg_steps), nregus=usuk, norg=len(PLAY), ndots=format(len(PTS), ","), nsm=sum(p["sm"] for p in PLAY), ntop=sum(p["top"] for p in PLAY),
          ness=len(ESS), nex=len(EX), nw=sum(1 for s_ in steps_all if s_["w"] and not s_.get("top") and not s_.get("ov")), nser=sum(1 for s_ in steps_all if s_["data"]), nbis=len(SER["bis_nbshare"]["v"]), nmf=len(SER["wb_mf"]["v"]), npf=len(SER["wb_pf"]["v"]), nins=len(SER["wb_ins"]["v"]), nfx=len(SER["fx_informal"]["v"]),
          dotkinds="; ".join("%s %d" % (k, kc[k]) for k in PTK if kc[k]), typerows=typerows, toppct=round(100 * sum(p["top"] for p in PLAY) / len(PLAY)), regrows=regrows,
          top10=", ".join(("the " if ISO2N[i] in ("United States", "United Kingdom", "Cayman Islands", "Netherlands") else "") + ISO2N[i] for i in top10), top10pct=round(100 * sum(usd[i][0] for i in top10) / tot29), nreg28=len(cov), reg28pct=round(100 * len(cov) / len(usd)))
print({k: v for k, v in ST.items() if k not in ("typerows", "regrows")})
os.makedirs(HERE + "out", exist_ok=True); json.dump(ST, open(HERE + "out/stats.json", "w"), indent=1, default=str)


# ---------------------------------------------------------------- the template
h = tpl
def rep(a, b, n=1):
    global h
    c = h.count(a)
    if c < 1: raise SystemExit("text not in template: " + a[:90])
    if n and c != n: raise SystemExit("text found %d times, expected %d: %s" % (c, n, a[:90]))
    h = h.replace(a, b)
h = h.replace(lines[di], "window.SHADOWBANK_DATA = " + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";")
OLD = T["meta"]["title"]
rep("<title>" + OLD + "</title>", "<title>" + esc(pages.TITLE) + "</title>")
rep("<h1>" + OLD + "</h1>", "<h1>" + esc(pages.TITLE) + "</h1>")
a = h.index('<p class="lede">'); b_ = h.index("</p>", a)
h = h[:a] + '<p class="lede">' + esc(pages.LEDE) + h[b_:]
a = h.index('<div id="story" class="card scroll">') + len('<div id="story" class="card scroll">'); b_ = h.index('</div>\n<button id="storyClose"')
h = h[:a] + pages.about(ST) + "\n" + h[b_:]
a = h.index('<div id="info" class="card scroll">') + len('<div id="info" class="card scroll">'); b_ = h.index('</div>\n<button id="infoClose"')
h = h[:a] + pages.method(ST) + "\n" + h[b_:]
rep("/* Too Big to See: what shadow banks are, who lets them, who rescues them and who is left with the risk.", "/* Banks in All but Name: shadow banking from the top of the system down.")
rep("It starts with what a shadow bank is and how the system is laid out, then goes down its four levels: the world bodies, the governments, the firms and the people. Click a chapter to start there.", pages.KEY_STORY)
rep("A bird\\'s-eye chart of the four levels and every kind of body in them. It follows the slides while the story plays.", pages.KEY_CHART.replace("'", "\\'"))

# ---------------------------------------------------------------- framing: the library adds the padding twice when it is passed to
# cameraForBounds on the globe, which put a slide's places off to one side. The padding is set on the map first and the box is
# then fitted with none of its own; the zoom is checked against the free part of the screen.
rep("""    try { cam = map.cameraForBounds([[x0, y0], [x1, y1]], { padding: pad(), maxZoom: zc }); } catch (e) { cam = null; }
    if (cam && cam.center) { const cc = cam.center; moveCam({ center: [cc.lng != null ? cc.lng : cc[0], cc.lat != null ? cc.lat : cc[1]], zoom: Math.min(cam.zoom, zc), padding: pad(), duration: ms }); return; }""",
"""    const pp = pad(); { const g = $("#dg"); if (g && g.classList.contains("on") && !g.classList.contains("min") && window.innerWidth > 820) { const r0 = g.getBoundingClientRect(); if (r0.width) pp.left = Math.max(pp.left, r0.right + 12); } }
    try { map.setPadding(pp); cam = map.cameraForBounds([[x0, y0], [x1, y1]], { padding: 0, maxZoom: zc }); } catch (e) { cam = null; }
    if (cam && cam.center) { const cc = cam.center, W = Math.max(200, window.innerWidth - pp.left - pp.right), H = Math.max(200, window.innerHeight - pp.top - pp.bottom);
      const zf = Math.log2(Math.min(W * 360 / (Math.max(sx, 0.5) * 1.3 * 512), H * 180 / (Math.max(sy, 0.5) * 1.5 * 512)));
      moveCam({ center: [cc.lng != null ? cc.lng : cc[0], cc.lat != null ? cc.lat : cc[1]], zoom: Math.min(cam.zoom, zc, zf), padding: pp, duration: ms }); return; }""")

# ---------------------------------------------------------------- the atlas plate with this map's cartouche
plate = HERE + "plate.webp"
a = h.index('window.PLATE_IMG = "data:image/webp;base64,') + len('window.PLATE_IMG = "data:image/webp;base64,'); b_ = h.index('"', a)
h = h[:a] + base64.b64encode(open(plate, "rb").read()).decode() + h[b_:]

for bad in [OLD, "four levels", "Four Levels", "Not part of the story", "Who gains, and who carries"]:
    idx = [m.start() for m in re.finditer(re.escape(bad), h)]
    idx = [i for i in idx if not (h.rfind("PLATE_IMG", 0, i) > h.rfind("</script>", 0, i))]
    if idx: print("LEFTOVER:", bad, len(idx), "|", h[max(0, idx[0] - 80):idx[0] + 80].replace("\n", " "))
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h))
