# -*- coding: utf-8 -*-
"""Builds critical_nodes.html (Signed Off) on the shared story-map engine, taken from religion.html.
Run:  python3 build.py   (paths below are those of the build machine and need adjusting)"""
import json, re, sys, os, base64, math
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import story_b as S, orgs as OG, records as RC, pages as PG
import geonamescache

REPO = "/home/claude/repo/"
TEMPLATE = REPO + "religion.html"
OUT = HERE + "out/critical_nodes.html"
BUILT = "30 November 2026"

base = json.load(open(HERE + "data/base.json"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in base["cty"].items()}
ISO2NAME = {v["iso"]: n for n, v in CTY.items()}
REG = base["regions"]; CEN = base["cen"]
def region_of(ll):
    best, bd = None, 1e9
    for r in REG:
        d = ((ll[0] - r["ll"][0]) ** 2 + (ll[1] - r["ll"][1]) ** 2) ** .5
        if d < bd: best, bd = r["k"], d
    return best

# ---------------------------------------------------------------- country series
wb = json.load(open(HERE + "data/wb.json")); who = json.load(open(HERE + "data/who.json"))
WBI = "https://data.worldbank.org/indicator/"
def wbser(k, label, unit, breaks, name):
    v = {i: [round(x[0], 1), x[1]] for i, x in wb[k]["v"].items() if i in ISO2NAME}
    return {"label": label, "unit": unit, "breaks": breaks, "src": WBI + wb[k]["ind"], "srcname": name + " (" + wb[k]["ind"] + ")", "v": v}
SER = {
 "hom": wbser("hom", "Intentional homicides per 100,000 people", "", [2, 5, 15], "World Bank, from the UN Office on Drugs and Crime"),
 "dreg": wbser("dreg", "Deaths registered with a cause, per cent", "%", [50, 75, 90], "World Bank, from the World Health Organization"),
 "breg": wbser("breg", "Births registered, children under five, per cent", "%", [50, 75, 90], "World Bank, from UNICEF"),
 "spi": wbser("spi", "Statistical performance score, 0 to 100", "", [50, 65, 80], "World Bank, Statistical Performance Indicators"),
 "illdef": {"label": "Registered deaths given an ill-defined cause, per cent", "unit": "%", "breaks": [5, 10, 20], "src": "https://www.who.int/data/gho/data/indicators/indicator-details/GHO/ill-defined-causes-in-cause-of-death-registration-(-)",
            "srcname": "World Health Organization, Global Health Observatory (WHS10_9)", "v": {i: x for i, x in who["WHS10_9"].items() if i in ISO2NAME}},
}
for k in ["dreg", "breg", "spi"]: SER[k]["invert"] = True
def cnt(k, f): return sum(1 for v in SER[k]["v"].values() if f(v[0]))
N = dict(hom_n=len(SER["hom"]["v"]), hom_hi=cnt("hom", lambda x: x >= 15), dreg_n=len(SER["dreg"]["v"]), dreg_low=cnt("dreg", lambda x: x < 50),
         illdef_n=len(SER["illdef"]["v"]), illdef_hi=cnt("illdef", lambda x: x >= 20), breg_n=len(SER["breg"]["v"]), breg_low=cnt("breg", lambda x: x < 50),
         spi_n=len(SER["spi"]["v"]), spi_low=cnt("spi", lambda x: x < 50))
_none = [n for n, v in CTY.items() if v["iso"] not in SER["dreg"]["v"]]; _af = sum(1 for n in _none if CTY[n]["r"] == "af")
assert _af * 2 > len(_none), (_af, len(_none))
N.update(dreg_none=len(_none), dreg_none_af=_af)
print("counts", N)
_miss = sorted(n for n, v in CTY.items() if v["iso"] not in SER["dreg"]["v"]); print("no death-registration figure:", len(_miss), _miss)
print("dreg<50:", sorted(ISO2NAME[i] for i, v in SER["dreg"]["v"].items() if v[0] < 50))
print("illdef>=20:", sorted(ISO2NAME[i] for i, v in SER["illdef"]["v"].items() if v[0] >= 20))

# ---------------------------------------------------------------- organisations
gc = geonamescache.GeonamesCache(); CITIES = gc.get_cities(); GCC = gc.get_countries()
def city_ll(name, cc):
    best = None
    for c in CITIES.values():
        if c["countrycode"] != cc: continue
        if c["name"] == name or name in c.get("alternatenames", []):
            if c["name"] == name and (best is None or best[2] != name or c["population"] > best[3]): best = (c["latitude"], c["longitude"], c["name"], c["population"])
            elif best is None or (best[2] != name and c["population"] > best[3]): best = (c["latitude"], c["longitude"], c["name"], c["population"])
    return best
PLAY = []; groups = {}; missing = []
for p in OG.O:
    assert p["c"] in CTY, p["c"]
    q = dict(k=p["k"], n=p["n"], t=p["t"], c=p["c"], city=p["city"], url=p["url"], cite=p["cite"], d=p["d"], sm=p["sm"], own=[], prec="city", links=OG.LINKS.get(p["k"], []), flows=[])
    if p["ll"]: la, ln = p["ll"]
    else:
        f = city_ll(p["city"], p["cc"])
        if not f: missing.append((p["k"], p["city"], p["cc"])); continue
        la, ln = f[0], f[1]
    groups.setdefault((round(la, 3), round(ln, 3)), []).append(q); q["lat"], q["lng"] = la, ln
    PLAY.append(q)
assert not missing, missing
N_DIR = len(PLAY)
# bodies that share a city are fanned out in a small ring so their circles do not sit on top of one another
for key, qs in groups.items():
    if len(qs) > 1:
        for i, q in enumerate(sorted(qs, key=lambda x: x["k"])):
            a = 2 * math.pi * i / len(qs); rad = 0.035 + 0.006 * len(qs)
            q["lat"] = round(q["lat"] + rad * math.sin(a), 4); q["lng"] = round(q["lng"] + rad * math.cos(a) / max(0.3, math.cos(math.radians(q["lat"]))), 4)
for q in PLAY: q["r"] = region_of([q["lng"], q["lat"]])
TOP = sorted({k for s_ in S.FLOWS[-1]["steps"] for k in s_["pl"]})
for q in PLAY:
    if q["k"] in TOP: q["top"] = 1
PBY = {p["k"]: p for p in PLAY}
assert len(PBY) == len(PLAY), "duplicate organisation key"
for k, ls in OG.LINKS.items():
    for k2, _ in ls: assert k2 in PBY and k in PBY, (k, k2)
TK = {t[0] for t in OG.TYPES}
for p in PLAY: assert p["t"] in TK, p["t"]
N.update(n_dir=N_DIR, n_top=len(TOP), recs=len(RC.R))

# ---------------------------------------------------------------- records
STAT = {"research": "study", "press": "reported", "company": "filing", "reference": "reported", "court": "ruling", "official": "official"}
EXK = list(RC.R.keys()); EX = []
for k in EXK:
    e = dict(RC.R[k]); assert e["c"] in CTY, e["c"]; assert (not e["org"]) or e["org"] in PBY, e["org"]; e["status"] = STAT[e["status"]]; EX.append(e)
EXI = {k: i for i, k in enumerate(EXK)}

# ---------------------------------------------------------------- text corrections applied to the story
FIX = []
_used = {a: 0 for a, _ in FIX}
def fix(x):
    for a, b in FIX:
        if a in x: x = x.replace(a, b); _used[a] += 1
    return x
TXT = ["title", "kick", "sum", "bridge", "out", "rec"]
def f(x):
    x = fix(x)
    return x % N if "%(" in x else x

# ---------------------------------------------------------------- the story
NICE = {"Korea, Rep.": "South Korea", "Turkiye": "Turkey", "Czech Republic": "Czechia"}
def nice(c): return NICE.get(c, c)
def join(xs): xs = list(xs); return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
REGBOX = {r["k"]: r for r in REG}
FLOWS = []; used_ex = set(); ndata = 0; nreg = 0
for fl in S.FLOWS:
    fl = dict(fl)
    for k in TXT: fl[k] = f(fl[k])
    steps = []; xs, ys = [], []; fcty = {}; fpl = []; fex = []; regs = set()
    for s in fl["steps"]:
        s = dict(s); s["t"] = f(s["t"]); s["note"] = f(s["note"]) if s["note"] else s["note"]
        for bad in ["dearer", " our ", "Our ", "investigat", "genuinely", "honestly"]: assert bad not in s["t"], (bad, s["cap"])
        for c in s["add"]: assert c in CTY, c
        for k in s["pl"]: assert k in PBY, k
        exi = [EXI[k] for k in s["ex"]]; used_ex.update(s["ex"])
        ser = SER[s["data"]["k"]] if s["data"] else None
        if ser:
            ndata += 1
            m = s["note"] or ("Every country with a published figure is shaded, in four bands shown in the key; countries left clear have no published figure. Nothing is left out. Hovering over a country shows its figure and the year it is for. Source: " + ser["srcname"] + ".")
            regs.update(r["k"] for r in REG)
        else:
            bits = []
            for ri, role in enumerate(fl["roles"]):
                cs = [nice(c) for c, r in s["add"].items() if r == ri]
                if cs: bits.append(role + ": " + join(cs) + ".")
            if s["an"]: bits.append("Lines: " + "; ".join(a_ + " to " + b_ for a_, b_ in s["an"]) + ".")
            if s["pins"]: bits.append("Labelled points: " + ", ".join(p[2] for p in s["pins"]) + ".")
            if s["pl"] and not s["note"]: bits.append("Ringed circles: the organisations named in this slide, each at its headquarters.")
            if exi: bits.append("Diamond: where the documented record behind this slide is placed.")
            bits.append(s["note"] or "Only places named in this slide or its source are drawn; earlier lines in the chapter stay on, fainter.")
            m = " ".join(bits)
            if not s["w"]:
                xs.append(s["ll"][0]); ys.append(s["ll"][1]); regs.add(region_of(s["ll"]))
            for a_ in s["arcs"]:
                assert abs(a_[0][0] - a_[1][0]) < 180, ("line would cross the Pacific edge", s["cap"])
                for pt in a_: xs.append(pt[0]); ys.append(pt[1])
            for p in s["pins"]: xs.append(p[0]); ys.append(p[1])
            for c in s["add"]: regs.add(CTY[c]["r"])
        if s["reg"]: nreg += 1
        steps.append({"y": s["y"], "p": s["p"], "ll": s["ll"], "z": s["z"], "cap": s["cap"], "t": s["t"], "w": s["w"], "nosrc": False, "reg": s["reg"], "m": m, "plt": None,
                      "add": {} if s["data"] else s["add"], "arcs": s["arcs"], "an": s["an"], "pins": s["pins"], "pl": [] if s["data"] else s["pl"], "ex": exi, "src": s["src"], "net": None, "data": s["data"], **({"top": True} if s.get("top") else {})})
        assert bool(s["reg"]) == s["t"].startswith("Regional Example: ") == s["cap"].startswith("Regional Example: "), s["cap"]
        for c, r in s["add"].items(): fcty[c] = r
        for k in s["pl"]:
            if k not in fpl: fpl.append(k)
        for i in exi:
            if i not in fex: fex.append(i)
    bb = [min(xs), min(ys), max(xs), max(ys)] if xs else [-170, -50, 170, 70]
    if not steps: regs.update(r["k"] for r in REG)
    order = [r["k"] for r in REG]
    FLOWS.append({"id": fl["id"], "part": fl["part"], "scope": fl["scope"], "title": fl["title"], "kick": fl["kick"], "sum": fl["sum"], "out": fl["out"], "roles": fl["roles"], "steps": steps,
                  "players": fpl, "src": fl["src"], "rec": fl["rec"], "bridge": fl["bridge"], "cty": fcty, "ex": fex, "bb": bb, "regs": [k for k in order if k in regs]})
    for k in fpl: PBY[k]["flows"].append(fl["id"])
    for c, r in fcty.items(): CTY[c]["flows"].append([fl["id"], r])
assert all(_used.values()), [a[:50] for a, n in _used.items() if not n]
assert used_ex == set(EXK), ("records not used in any slide", set(EXK) - used_ex)
for p in PLAY: CTY[p["c"]]["players"].append(p["k"])
for i, e in enumerate(EX): CTY[e["c"]]["ex"].append(i)
ids = [x["id"] for x in FLOWS]; assert len(ids) == len(set(ids))
unused = [p["k"] for p in PLAY if not p["flows"]]
print("organisations in no slide:", len(unused), unused)

DATA = {"meta": {"built": "2026-11-30", "title": PG.TITLE}, "types": OG.TYPES, "regions": REG, "parts": S.PARTS, "flows": FLOWS, "players": PLAY, "ex": EX,
        "cty": CTY, "gloss": RC.GLOSS, "cen": CEN, "series": SER}
# ---------------------------------------------------------------- the dots: financial institutions from Wikidata (an item under two classes is drawn once, under the first class in this order)
KN = [["forensic", "forensic institute or coroner's court"], ["prosecutor", "public prosecutor's office"], ["morgue", "morgue"], ["supreme", "supreme or constitutional court"], ["court", "court"], ["courthouse", "courthouse"],
      ["election", "election commission"], ["judcouncil", "judicial council"], ["anticorr", "anti-corruption agency"], ["police", "police station"], ["lawenf", "law enforcement agency"]]
PTS = []; kc = []; seen = set()
for ki, (fn, lab) in enumerate(KN):
    n0 = len(PTS)
    wdf = HERE + "data/wd/" + fn + ".json"
    if not os.path.exists(wdf): print("missing class file", fn); kc.append(0); continue
    for x in json.load(open(wdf)):
        q = x["i"]["value"].rsplit("/", 1)[-1]; m = re.match(r"Point\(([-\d.eE]+) ([-\d.eE]+)\)", x["c"]["value"])
        if q in seen or not m: continue
        seen.add(q); nm = x.get("iLabel", {}).get("value", ""); nm = "" if re.fullmatch(r"Q\d+", nm) else nm
        PTS.append([round(float(m.group(1)), 4), round(float(m.group(2)), 4), nm, ki, x.get("ccLabel", {}).get("value", "")])
    kc.append(len(PTS) - n0)
DATA["pts"] = PTS; DATA["ptk"] = [k[1] for k in KN]; DATA["pow"] = {"total": len(PTS), "file": ""}
N.update(pts_total=format(len(PTS), ","), n_kinds=len(KN), pts_kinds="; ".join(lab + " " + format(n, ",") for (fn, lab), n in sorted(zip(KN, kc), key=lambda z: -z[1])))
print("dots", len(PTS), dict(zip([k[0] for k in KN], kc)))
nslides = sum(len(x["steps"]) for x in FLOWS)
words = sum(len(re.sub(r"<[^>]+>", " ", x["sum"] + " " + x["bridge"] + " " + x["out"]).split()) + sum(len(s["t"].split()) for s in x["steps"]) for x in FLOWS)
print(len(S.PARTS), "parts", len(FLOWS), "chapters", nslides, "slides", len(PLAY), "organisations", len(EX), "records", len(SER), "country series", words, "story words")
for bad in ["dearer", "Welcome to Your Galaxy", "%(", " our ", "Our "]:
    assert bad not in json.dumps(FLOWS, ensure_ascii=False), bad
    assert bad not in PG.ABOUT + PG.METHOD or bad == "%(", bad

# ---------------------------------------------------------------- the page
h = open(TEMPLATE, encoding="utf-8").read()
PN = dict(N); PN.update(recs=len(EX), parts=len(S.PARTS), chapters=len(FLOWS), slides=nslides, orgs=len(PLAY), small=sum(1 for p in PLAY if p["sm"]), built=BUILT, n_data_slides=ndata, n_reg_slides=nreg)
def sub(a, b, count=1):
    global h
    assert h.count(a) >= 1, "not found: " + a[:70]
    assert count == 0 or h.count(a) == count, ("count", h.count(a), a[:70])
    h = h.replace(a, b)
sub("""map.addSource("schools", { type: "vector", url: "pmtiles://" + new URL(GIGA.file, location.href).href, attribution: 'Places of worship © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors' });""",
    """map.addSource("schools", { type: "geojson", data: { type: "FeatureCollection", features: D.pts.map((p) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { n: p[2], r: D.ptk[p[3]], d: p[4] } })) }, attribution: 'Courts, police and other offices: <a href="https://www.wikidata.org/" target="_blank" rel="noopener">Wikidata</a> (CC0)' });""")
sub("""addL({ id: "schools", type: "circle", source: "schools", "source-layer": "pow",
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 0.55, 3, 0.7, 5, 1.0, 7, 1.5, 9, 2.3, 13, 4],""", """addL({ id: "schools", type: "circle", source: "schools",
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.1, 4, 1.7, 7, 2.5, 9, 3.3, 13, 5],""")
sub(""" + " places of worship from OpenStreetMap")""", """ + " courts, police stations, morgues and other offices from Wikidata")""")
sub("""Places of worship, from OpenStreetMap <span""", """Courts, police stations and morgues, from Wikidata <span""")
sub("""Every church, mosque, temple, synagogue and shrine that OpenStreetMap volunteers have mapped, apart from those tagged as schools or town halls. Zoom in to separate them and hover for the name and religion. Remember the first chapter while you look: each dot is a collection point.""",
    """Courts, courthouses, police stations, law enforcement agencies, morgues, prosecution offices, forensic institutes, election commissions and related offices recorded in Wikidata: the buildings where the desks in the story sit. Zoom in to separate them and hover for the name, kind and country.""")
sub("""esc(p.n || "Unnamed place of worship")""", """esc(p.n || "Unnamed office")""")
sub("""'Source: OpenStreetMap contributors</span>'""", """'Source: Wikidata</span>'""")
sub("<title>The Business of Belief</title>", "<title>" + PG.TITLE + "</title>")
sub("<h1>The Business of Belief</h1>", "<h1>" + PG.TITLE + "</h1>")
a = h.index('  <p class="lede">'); b = h.index("</p>", a) + 4
h = h[:a] + '  <p class="lede">' + PG.LEDE + "</p>" + h[b:]
a = h.index('<div id="story" class="card scroll">') + len('<div id="story" class="card scroll">'); b = h.index('</div>\n<button id="storyClose"')
h = h[:a] + PG.ABOUT % PN + "\n" + h[b:]
a = h.index('<div id="info" class="card scroll">') + len('<div id="info" class="card scroll">'); b = h.index('</div>\n<button id="infoClose"')
h = h[:a] + PG.METHOD % PN + "\n" + h[b:]
a = h.index("window.RELIGION_DATA = "); b = h.index("\n", a)
h = h[:a] + "window.NODES_DATA = " + json.dumps(DATA, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";" + h[b:]
sub("const D = window.RELIGION_DATA;", "const D = window.NODES_DATA;")
a = h.index('window.PLATE_IMG = "data:image/webp;base64,') + len('window.PLATE_IMG = "data:image/webp;base64,'); b = h.index('"', a)
if len(sys.argv) > 1 and sys.argv[1] == "plate0":
    open(HERE + "plate0.webp", "wb").write(base64.b64decode(h[a:b])); print("wrote plate0.webp"); sys.exit()
h = h[:a] + base64.b64encode(open(HERE + "plate.webp", "rb").read()).decode() + h[b:]
sub("""/* The Business of Belief: who runs organised religion, who holds its money, what governments use it for.""", """/* Signed Off: critical nodes, the single points of failure a killing passes through, and the other signatures everything rests on.""")
sub("The major organisations in organised religion, good or bad, and the courts, inquiries and researchers the story rests on, each in its headquarters city.",
    "The bodies that write the rules for death certification, forensic science, prosecution and the other desks in the story, good or bad, and the researchers and reviewers the story rests on, each in its headquarters city.")
sub("Show only the bodies most responsible <span", "Show only the bodies that set the rules <span")
sub("""Bodies that direct a very large membership from one centre, hold a government\\'s power over a religion, link such bodies across borders, or pay and lobby for their aims, whether or not the story names them.""",
    """Bodies that write a standard for one of the desks in the story, inspect or accredit them, run one of the largest of them, or supply the method the others use, whether or not the story names them.""")
sub("""Ticked, the map hides the smaller bodies that are here only because the story names them, such as a single ministry or a local campaign group, and leaves every large one.""",
    """Ticked, the map hides the smaller bodies that are here only because the story names them, such as a single state office or a research project, and leaves every large one.""")
sub("""It starts with a short overview, then works down: how governments enforce belief and choose the leaders, what those in power get back, where the money goes, and what happens to the member.""",
    """It starts with what a critical node is, follows a killing from the body to the courtroom one desk at a time, then shows the same weak point under other records and what happens when an error is found.""")
sub("the dashes run the way money, authority or people move.", "the dashes run the way evidence, files or orders move.")
sub("Being on this map says only that this body is a significant part of organised religion, or of the record about it, not that it has done anything wrong.",
    "Being on this map says only that this body is a significant part of how deaths, evidence and records are certified, or of the record about it, not that it has done anything wrong.")
sub("map = window.religionMapGL = BM.maplibre;", "map = window.nodesMapGL = BM.maplibre;")
sub("window.religionMap = {", "window.nodesMap = {")
sub("""CulpritsBasemaps.create("map", { initial: "hell",""", """CulpritsBasemaps.create("map", { initial: "atlas",""")
# lines between places never wrap across the Pacific edge of the map
sub("""  while (x2 - x1 > 180) x2 -= 360; while (x2 - x1 < -180) x2 += 360;
  const dx = x2 - x1, dy = y2 - y1, d = Math.hypot(dx, dy);""", """  const dx = x2 - x1, dy = y2 - y1, d = Math.hypot(dx, dy);""")
# a legend with its own labels (used for counts)
sub("""  const b = ser.breaks, lab = (x) => fmtv(x, ser), out = [];
  for (let i = 0; i <= b.length; i++) out.push('<span><i class="sw" style="background:' + binCol(i, ser) + '"></i>' + (i === 0 ? "under " + lab(b[0]) : i === b.length ? lab(b[i - 1]) + " or more" : lab(b[i - 1]) + " to " + lab(b[i])) + '</span>');
  return '<div class="dleg">' + out.join("") + '<span><i class="sw" style="background:transparent;border:1px solid var(--line)"></i>No figure published</span></div>';""",
    """  const b = ser.breaks, lab = (x) => fmtv(x, ser), out = [];
  for (let i = 0; i <= b.length; i++) out.push('<span><i class="sw" style="background:' + binCol(i, ser) + '"></i>' + (ser.labs ? esc(ser.labs[i]) : i === 0 ? "under " + lab(b[0]) : i === b.length ? lab(b[i - 1]) + " or more" : lab(b[i - 1]) + " to " + lab(b[i])) + '</span>');
  return '<div class="dleg">' + out.join("") + (ser.labs ? '' : '<span><i class="sw" style="background:transparent;border:1px solid var(--line)"></i>No figure published</span>') + '</div>';""")
# the engine's layer of accused clergy is not used here: drop its legend entry and tooltip
_n = len(h); h = "\n".join(l for l in h.split("\n") if not ('data-lay="ba"' in l or "BishopAccountability.org, read on" in l or 'f.layer.id === "ba"' in l)); assert len(h) < _n
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h), "bytes")
js = h[h.index("const D = window.NODES_DATA;"):]
for w in ["religio", "worship", "church", "belief", "faith", "bishop", "abuse"]:
    hits = [m.start() for m in re.finditer(w, js, flags=re.I)]
    if hits: print("left in code:", w, len(hits), "|", js[max(0, hits[0] - 70):hits[0] + 70].replace("\n", " "))
pre = h[:h.index("window.NODES_DATA")]
pre = re.sub(r'window\.PLATE_IMG = "[^"]*"', "", pre)
for w in ["religio", "worship", "church", "belief", "faith", "bishop"]:
    hits = [m.start() for m in re.finditer(w, pre, flags=re.I)]
    if hits: print("left before data:", w, len(hits), "|", pre[max(0, hits[0] - 70):hits[0] + 70].replace("\n", " "))
