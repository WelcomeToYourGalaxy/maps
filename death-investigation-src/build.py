# -*- coding: utf-8 -*-
"""Builds death_investigation.html (Natural Causes) on the shared story-map engine, taken from religion.html.
Run:  python3 build.py [out.html]   (REPO below is the path of a checkout of the maps repo and needs adjusting)"""
import json, re, sys, os, base64, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import story as S, orgs as OG, records as RC, pages as PG

REPO = os.environ.get("MAPS_REPO", "/home/claude/repo/"); TEMPLATE = REPO + "religion.html"
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; DATA = HERE + "data/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/build/death_investigation.html"
BUILT = "5 December 2026"

h = open(TEMPLATE, encoding="utf-8").read()
a = h.index("window.RELIGION_DATA = ") + len("window.RELIGION_DATA = "); b = h.index("\n", a)
old = json.loads(h[a:b].rstrip(";"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in old["cty"].items()}
ISO2NAME = {v["iso"]: n for n, v in CTY.items()}
REG = old["regions"]; CEN = old["cen"]

# ---------------------------------------------------------------- country series
raw = json.load(open(DATA + "series.json"))
def ser(k, label, unit, breaks, src, srcname, dec=0):
    v = {i: [round(x[0], dec) if dec else int(round(x[0])), x[1]] for i, x in raw[k].items() if i in ISO2NAME}
    return {"label": label, "unit": unit, "breaks": breaks, "src": src, "srcname": srcname, "v": v}
SER = {
 "cod": ser("codwb", "Deaths registered with a cause of death, per cent", "%", [50, 80, 95], S.WB_COD, "World Bank, Completeness of death registration with cause-of-death information (SP.REG.DTHS.ZS), from the World Health Organization"),
 "birth": ser("birth", "Births registered, per cent of children under five", "%", [50, 80, 95], S.WB_BIRTH, "World Bank, Completeness of birth registration (SP.REG.BRTH.ZS)", dec=1),
 "ill": ser("ill", "Registered deaths given an ill-defined cause of death, per cent", "%", [5, 10, 20], S.GHO_ILL, "World Health Organization, Global Health Observatory, Ill-defined causes in cause-of-death registration (WHS10_9)", dec=1),
}
XT = json.load(open(DATA + "extra.json"))
_ha = json.load(open(os.environ.get("HOM_AREAS", "/home/claude/build/death_investigation_areas.json"))); HOM_N = len(_ha["geo"]["features"]); HOM_C = len(_ha["meta"]); del _ha
SER["crem"] = {"label": "Deaths followed by cremation, per cent", "unit": "%", "breaks": [25, 50, 80], "src": S.CREM, "srcname": "The Cremation Society, International Statistics 2022",
               "v": {i: [round(v[0], 1), v[1]] for i, v in XT["crem"].items() if i in ISO2NAME}}
V = lambda k, i: SER[k]["v"][i][0]
assert V("crem", "JPN") > 99.9 and round(V("crem", "KOR")) == 90 and round(V("crem", "DNK")) == 87 and round(V("crem", "CZE")) == 86 and round(V("crem", "SWE")) == 83 and round(V("crem", "GBR")) == 80 and round(V("crem", "USA")) == 59
LC = XT["labs_country"]; assert len(XT["labs"]) == 808 and LC["USA"] == 655 and LC["Mexico"] == 97 and LC["Malaysia"] == 16 and LC["Panama"] == 10 and LC["Nigeria"] == 1 and LC["Morocco"] == 1
X2 = json.load(open(DATA + "extra2.json"))
def ser2(key, label, breaks, src, srcname, mul=1, fmt="int", invert=False):
    d = {"label": label, "unit": "", "fmt": fmt, "breaks": breaks, "src": src, "srcname": srcname, "v": {i: [round(v[0] * mul, 1) if fmt == "d1" else int(round(v[0] * mul)), v[1]] for i, v in X2[key].items() if i in ISO2NAME}}
    if invert: d["invert"] = True
    return d
SER["pkill"] = ser2("pkill", "People killed by police, for every 10 million people", [5, 30, 100], S.WP_POL, "Wikipedia, List of countries with annual rates and counts for killings by law enforcement officers", fmt="d1")
SER["pkill"]["tip"] = {i: v[2] + " people killed" for i, v in X2["pkill"].items() if i in ISO2NAME}
SER["wjp23"] = ser2("wjp23", "Police and military do not use office for private gain, score out of 100 (lower is more corrupt)", [33, 50, 67], S.WJP, "World Justice Project, Rule of Law Index 2025, sub-factor 2.3", mul=100, invert=True)
SER["wjp85"] = ser2("wjp85", "Criminal system is free of corruption, score out of 100 (lower is more corrupt)", [33, 50, 67], S.WJP, "World Justice Project, Rule of Law Index 2025, sub-factor 8.5", mul=100, invert=True)
W = lambda k, i: SER[k]["v"][i][0]
assert [W("wjp23", i) for i in ["COD", "KHM", "CMR", "KEN", "UGA", "MEX", "NGA", "IND", "DNK", "FIN"]] == [20, 21, 25, 26, 26, 31, 35, 43, 97, 97]
assert [W("wjp85", i) for i in ["KHM", "BOL", "CMR", "COD", "PRY", "VEN", "MEX", "NGA", "PHL", "IND", "RUS", "USA", "GBR"]] == [16, 18, 22, 22, 23, 23, 28, 37, 44, 46, 46, 76, 86]
assert min(SER["wjp23"]["v"].values())[0] == 20 and min(SER["wjp85"]["v"].values())[0] == 16
for i in ["LBY", "SYR", "IRQ", "PRK", "CUB"]: assert i not in SER["wjp85"]["v"], i
for i in ["CHN", "RUS", "SAU"]: assert i not in SER["pkill"]["v"], i
PKC = lambda i: X2["pkill"][i][2]
assert [PKC(i) for i in ["VEN", "PHL", "BRA", "SLV", "USA", "GBR", "JPN"]] == ["5286", "6069+", "6602", "1087", "1096", "3", "2"]
FUN = X2["fun"]; eu = sum(1 for p in FUN if -11 < p[0] < 40 and 35 < p[1] < 71); assert eu * 2 > len(FUN)
LABS_ALL = XT["labs"] + [[p[0], p[1], p[2], p[3].split("|")[0] + "|European Network of Forensic Science Institutes, member||"] for p in X2["enfsi"]] + [[p[0], p[1], p[2], "|Wikidata entry||"] for p in X2["wdlabs"]]
MT = {}
for ft in XT["usmdi"]["features"]: MT[ft["properties"]["t"]] = MT.get(ft["properties"]["t"], 0) + 1
assert MT == {"state": 17, "county_me": 6, "coroner": 13, "mix": 15}, MT
assert len(XT["fe"]) == 31496
def cnt(k, f): return sum(1 for v in SER[k]["v"].values() if f(v[0]))
# figures quoted in the text, checked against the data
assert round(raw["codwb"]["WLD"][0]) == 67 and raw["codwb"]["WLD"][1] == 2015 and round(raw["codreg"]["GLOBAL"][0]) == 48
assert round(raw["codreg"]["AFR"][0]) == 6 and round(raw["codreg"]["SEAR"][0]) == 10 and round(raw["codreg"]["EMR"][0]) == 32 and round(raw["codreg"]["WPR"][0]) == 64 and round(raw["codreg"]["AMR"][0]) == 94 and round(raw["codreg"]["EUR"][0]) == 97
assert V("cod", "IND") == 10 and round(raw["birth"]["WLD"][0]) == 72 and V("birth", "ETH") < 3 and V("birth", "SOM") == 5.9
for i in ["NGA", "PAK", "IDN", "BGD", "ETH", "COD"]: assert i not in SER["cod"]["v"], i
mm = json.load(open(DATA + "mm.json")); mx = max(p[4] for p in mm["pts"])
PTS = [[p[0], p[1], p[2], p[3], round((p[4] / mx) ** 0.5, 3)] for p in mm["pts"]]
viol = sum(p[4] for p in mm["pts"] if p[3].split("|")[3] == "Violence"); unk = sum(p[4] for p in mm["pts"] if p[3].split("|")[3] == "Mixed or unknown")
drown = sum(p[4] for p in mm["pts"] if p[3].split("|")[3] == "Drowning"); assert drown * 2 > mm["total"]
N = dict(cod_n=len(SER["cod"]["v"]), cod_none=len(CTY) - len(SER["cod"]["v"]), cod_low=cnt("cod", lambda x: x < 50), birth_n=len(SER["birth"]["v"]), birth_low=cnt("birth", lambda x: x < 50),
         ill_n=len(SER["ill"]["v"]), ill_high=cnt("ill", lambda x: x >= 20), mm_n=format(len(PTS), ","), mm_tot=format(mm["total"], ","),
         mm_viol=format(round(viol, -2), ","), mm_unk=format(round(unk, -2), ","))
WD = raw["wld"]["cdr"] * raw["wld"]["pop"] / 1000 / 1e6   # world deaths in a year, millions (World Bank crude death rate x population)
N.update(crem_n=len(SER["crem"]["v"]), fe_n=format(len(XT["fe"]), ","), labs_n=len(XT["labs"]), labs_us=LC["USA"], labs_mx=LC["Mexico"])
cm = lambda n: format(n, ",")
N.update(pk_rows=X2["pkill_rows"], fun0=cm(X2["fun_n"][0]), fun1=cm(X2["fun_n"][1]), fun2=cm(X2["fun_n"][2]), fun_all=cm(len(FUN)), off0=cm(X2["off_n"][0]), off1=X2["off_n"][1], enfsi_n=len(X2["enfsi"]), enfsi_c=X2["enfsi_countries"], wdl_n=len(X2["wdlabs"]),
         labs_all=len(LABS_ALL), wjp_n=len(SER["wjp23"]["v"]), wjp23_low=sum(1 for v in X2["wjp23"].values() if v[0] < 0.5), wjp85_low=sum(1 for v in X2["wjp85"].values() if v[0] < 0.5), wjp21_low=sum(1 for v in X2["wjp21"].values() if v[0] < 0.5))
assert N["fun0"] == "35,318" and N["fun1"] == "5,525" and N["fun2"] == "3,601" and N["off0"] == "2,576" and N["off1"] == 158 and N["wjp23_low"] == 52 and N["wjp85_low"] == 67 and N["wjp_n"] == 142 and N["pk_rows"] == 65
N.update(wdeaths=str(round(WD)), wlow=str(round(WD * 0.69)), whigh=str(round(WD * 0.89)), wyear=str(raw["wld"]["year"]))
print("counts", N)
TXT = ["title", "kick", "sum", "bridge", "out", "rec"]
def f(x): return x % N if "%(" in x else x

# ---------------------------------------------------------------- the bodies
PLAY = []
for o in OG.B:
    q = dict(o); q.pop("src", None); PLAY.append(q)
for q in PLAY:
    assert q["c"] in CTY, q["c"]
    q["own"] = []; q["prec"] = "city"; q["links"] = OG.LINKS.get(q["k"], []); q["flows"] = []; q["r"] = CTY[q["c"]]["r"]
PBY = {p["k"]: p for p in PLAY}; assert len(PBY) == len(PLAY)
for k in OG.TOP: PBY[k]["top"] = 1
for k, ls in OG.LINKS.items():
    for k2, _ in ls: assert k2 in PBY and k in PBY, (k, k2)
TK = {t[0] for t in OG.TYPES}
for p in PLAY: assert p["t"] in TK

# ---------------------------------------------------------------- records
EXK = list(RC.R.keys()); EX = []
for k in EXK:
    r_ = dict(RC.R[k]); assert r_["c"] in CTY, r_["c"]; assert (not r_["org"]) or r_["org"] in PBY, r_["org"]; EX.append(r_)
EXI = {k: i for i, k in enumerate(EXK)}

# ---------------------------------------------------------------- the story
def nice(c): return {"Turkiye": "Türkiye", "Korea, Rep.": "South Korea", "Czech Republic": "Czechia"}.get(c, c)
def join(xs): xs = list(xs); return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
REGBOX = {r["k"]: r for r in REG}
def region_of(ll):
    best, bd = None, 1e9
    for r in REG:
        d = ((ll[0] - r["ll"][0]) ** 2 + (ll[1] - r["ll"][1]) ** 2) ** .5
        if d < bd: best, bd = r["k"], d
    return best
FLOWS = []; used_ex = set(); used_pl = set()
for fl in S.FLOWS:
    fl = dict(fl)
    for k in TXT: fl[k] = f(fl[k])
    steps = []; xs, ys = [], []; fcty = {}; fpl = []; fex = []; regs = set()
    for s in fl["steps"]:
        s = dict(s); s["t"] = re.sub(r"</?b>", "", f(s["t"]).replace("<br><br>", "\n\n")); assert "%(" not in s["t"] and "<" not in s["t"], s["cap"]
        for c in s["add"]: assert c in CTY, c
        for k in s["pl"]: assert k in PBY, k
        used_pl.update(s["pl"]); exi = [EXI[k] for k in s["ex"]]; used_ex.update(s["ex"])
        ser = SER[s["data"]["k"]] if s["data"] else None
        if ser:
            m = s["note"] or ("Every country with a published figure is shaded, in four bands shown in the key, using the most recent year the source gives; countries left clear have no figure. Nothing is left out. Each figure is also written on its country, and hovering shows the year. Source: " + ser["srcname"] + ".")
            regs.update(r["k"] for r in REG)
        else:
            bits = []
            for ri, role in enumerate(fl["roles"]):
                cs = [nice(c) for c, r in s["add"].items() if r == ri]
                if cs and not s["note"]: bits.append(role + ": " + join(cs) + ".")
            if s["an"] and not s["note"]: bits.append("Lines: " + "; ".join(a_ + " to " + b_ for a_, b_ in s["an"]) + ".")
            if s["pins"] and not s["note"]: bits.append("Labelled points: " + ", ".join(p[2] for p in s["pins"]) + ".")
            if s["pl"] and not s["note"]: bits.append("Ringed circles: the bodies named in this slide, each at its headquarters.")
            if exi and not s["note"]: bits.append("Diamond: where the documented record behind this slide is placed.")
            bits.append(s["note"] or "Only places named in this slide's source are drawn.")
            m = " ".join(bits)
            if not s["w"]:
                xs.append(s["ll"][0]); ys.append(s["ll"][1]); regs.add(region_of(s["ll"]))
            for a_ in s["arcs"]:
                assert abs(a_[0][0] - a_[1][0]) < 360
                for pt in a_: xs.append(pt[0]); ys.append(pt[1])
            for p in s["pins"]: xs.append(p[0]); ys.append(p[1])
            for c in s["add"]: regs.add(CTY[c]["r"])
        steps.append({"y": s["y"], "p": s["p"], "ll": s["ll"], "z": s["z"], "cap": s["cap"], "t": s["t"], "w": s["w"], "nosrc": False, "reg": s["reg"], "m": m, "plt": None,
                      "add": s["add"], "arcs": s["arcs"], "an": s["an"], "pins": s["pins"], "pl": [] if s["data"] else s["pl"], "pts": s.get("pts", 0), "ex": exi, "src": s["src"], "net": None, "data": s["data"]})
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
assert used_ex == set(EXK), ("records not used in any slide", set(EXK) - used_ex)
assert used_pl == set(PBY), ("bodies not named in any slide", set(PBY) - used_pl)
for p in PLAY: CTY[p["c"]]["players"].append(p["k"])
for i, r_ in enumerate(EX): CTY[r_["c"]]["ex"].append(i)
ids = [x["id"] for x in FLOWS]; assert len(ids) == len(set(ids))

DATA_OUT = {"meta": {"built": "2026-12-05", "title": PG.TITLE}, "types": OG.TYPES, "regions": REG, "parts": S.PARTS, "flows": FLOWS, "players": PLAY, "ex": EX,
            "cty": CTY, "gloss": RC.GLOSS, "cen": CEN, "series": SER,
            "xl": {"fe": XT["fe"], "labs": LABS_ALL, "fun": FUN, "mort": X2["off"]}, "xk": {"fun": X2["fun_kinds"], "mort": ["Mortuary (OpenStreetMap)", "Coroner, medical examiner, forensic medicine institute or morgue (Wikidata)"]}, "usmdi": XT["usmdi"],
            "pts": PTS, "pow": {"total": len(PTS), "file": ""}}
nslides = sum(len(x["steps"]) for x in FLOWS)
words = sum(len(re.sub(r"<[^>]+>", " ", x["sum"] + " " + x["bridge"]).split()) + sum(len(s["t"].split()) for s in x["steps"]) for x in FLOWS)
print(len(S.PARTS), "parts", len(FLOWS), "chapters", nslides, "slides", len(PLAY), "bodies", len(EX), "records", len(PTS), "dots", words, "story words")
alltext = json.dumps(FLOWS, ensure_ascii=False) + PG.ABOUT + PG.METHOD + json.dumps(PLAY, ensure_ascii=False) + json.dumps(EX, ensure_ascii=False)
for bad in ["dearer", "Welcome to Your Galaxy", " our ", "Our ", " we ", "We ", " us "]:
    assert bad not in alltext.replace("%(", ""), (bad, alltext[max(0, alltext.find(bad) - 80):alltext.find(bad) + 40])

# ---------------------------------------------------------------- the page
PN = dict(N); PN.update(hom_n=format(HOM_N, ','), hom_c=HOM_C); PN.update(parts=len(S.PARTS), chapters=len(FLOWS), slides=nslides, orgs=len(PLAY), recs=len(EX), built=BUILT)
def sub(a, b, count=1):
    global h
    assert h.count(a) >= 1, "not found: " + a[:70]
    assert count == 0 or h.count(a) == count, ("count", h.count(a), a[:70])
    h = h.replace(a, b)
ATTR = """'Migrant deaths: <a href="https://missingmigrants.iom.int/downloads" target="_blank" rel="noopener">IOM Missing Migrants Project</a>'"""
sub("""map.addSource("schools", { type: "vector", url: "pmtiles://" + new URL(GIGA.file, location.href).href, attribution: 'Places of worship © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors' });""",
    """map.addSource("schools", { type: "geojson", data: { type: "FeatureCollection", features: D.pts.map((p) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { n: p[2], h: p[3], s: p[4] } })) }, attribution: """ + ATTR + """ });""")
sub("""addL({ id: "schools", type: "circle", source: "schools", "source-layer": "pow",
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 0.55, 3, 0.7, 5, 1.0, 7, 1.5, 9, 2.3, 13, 4],
                 "circle-color": P.sch[0],
                 "circle-opacity": ["interpolate", ["linear"], ["zoom"], 0, 0.4, 4, 0.5, 7, 0.7, 10, 0.9], "circle-pitch-alignment": "map" } });""",
    """addL({ id: "schools", type: "circle", source: "schools",
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, ["+", 0.9, ["*", 7, ["get", "s"]]], 3, ["+", 1.3, ["*", 11, ["get", "s"]]], 6, ["+", 2.2, ["*", 16, ["get", "s"]]], 10, ["+", 3.6, ["*", 22, ["get", "s"]]]],
                 "circle-color": P.sch[1], "circle-opacity": 0.62, "circle-stroke-color": P.halo, "circle-stroke-width": 0.4, "circle-stroke-opacity": 0.6, "circle-pitch-alignment": "map" } });""")
sub("""if (map.getLayer("schools")) map.setPaintProperty("schools", "circle-color", P.sch[0]);""", """if (map.getLayer("schools")) { map.setPaintProperty("schools", "circle-color", P.sch[1]); map.setPaintProperty("schools", "circle-stroke-color", P.halo); }""")
a = h.index("function schoolHtml(p) {"); b = h.index("\n}\n", a) + 3
h = h[:a] + """function schoolHtml(p) {
  const a = String(p.h || "").split("|"), dead = +a[1] || 0, miss = +a[2] || 0;
  return '<b>' + esc(p.n || a[5] || "Recorded incident") + '</b><br><span class="mute">' + esc(a[0] || "") + (a[5] ? ' · ' + esc(a[5]) : '') + '</span><br>Dead: <b>' + dead + '</b>' + (miss ? ' · Missing: <b>' + miss + '</b>' : '') +
    '<br>How they died, as recorded: ' + esc(a[3] || "not given") + (a[4] ? '<br>Route: ' + esc(a[4]) : '') + '<br><span class="mute">Source: IOM Missing Migrants Project</span>';
}
""" + h[b:]
sub("""function wireMap() {""", """function wireMap() {
  map.on("click", "schools", (e) => { const f = e.features && e.features[0]; if (f) setTimeout(() => tip(schoolHtml(f.properties), e.originalEvent.clientX, e.originalEvent.clientY), 30); });""")
sub("""const S = { flows: true, players: true, schools: true,""", """const S = { flows: true, players: true, schools: false,""")
sub("""vis("schools", S.schools);""", """vis("schools", S.schools || !!(STORY.f && SHOWPTS));""")
sub("""function enterSeg(k, ms) {
  TL.seg = k; const s = STORY.steps[k]; lastPaint = "";""", """let SHOWPTS = false;
function enterSeg(k, ms) {
  TL.seg = k; const s = STORY.steps[k]; lastPaint = "";
  SHOWPTS = !!s.pts; vis("schools", S.schools || SHOWPTS);""")
sub(""" + " places of worship from OpenStreetMap")""", """ + " recorded incidents of death on migration routes")""")
sub("""Places of worship, from OpenStreetMap <span""", """Deaths on migration routes <span""")
sub("""Every church, mosque, temple, synagogue and shrine that OpenStreetMap volunteers have mapped, apart from those tagged as schools or town halls. Zoom in to separate them and hover for the name and religion. Remember the first chapter while you look: each dot is a collection point.""",
    """Every incident in which people died or went missing on a migration route, as recorded by the IOM Missing Migrants Project since 2014. A larger dot means more people. More than two thirds of the dead it has documented were never identified. Hover or click for the date, place and number of people.""")
# ---------------------------------------------------------------- three more layers: police-encounter deaths, accredited laboratories, US states by system
sub("""      addL({ id: "schools", type: "circle", source: "schools",""", """      const xfc = (a) => ({ type: "FeatureCollection", features: a.map((p) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { n: p[2], h: p[3] } })) });
      map.addSource("usmdi", { type: "geojson", data: D.usmdi, attribution: 'US systems: <a href="https://www.cdc.gov/comec/state-mec-organizations/index.html" target="_blank" rel="noopener">CDC</a>' });
      map.addSource("fe", { type: "geojson", data: xfc(D.xl.fe), attribution: 'Police encounters: <a href="https://fatalencounters.org/" target="_blank" rel="noopener">Fatal Encounters</a>' });
      map.addSource("labs", { type: "geojson", data: xfc(D.xl.labs), attribution: 'Accreditations: <a href="https://search.anab.org/" target="_blank" rel="noopener">ANAB</a>' });
      addL({ id: "usmdi", type: "fill", source: "usmdi", layout: { visibility: "none" }, paint: { "fill-color": mdiCol(), "fill-opacity": 0.62 } });
      addL({ id: "usmdi-ln", type: "line", source: "usmdi", layout: { visibility: "none" }, paint: { "line-color": P.halo, "line-width": 0.7, "line-opacity": 0.8 } });
      addL({ id: "fe", type: "circle", source: "fe", layout: { visibility: "none" },
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 0.7, 3, 1.1, 5, 1.7, 7, 2.6, 10, 4.2], "circle-color": P.sch[1], "circle-opacity": ["interpolate", ["linear"], ["zoom"], 0, 0.35, 4, 0.45, 7, 0.7, 10, 0.9], "circle-pitch-alignment": "map" } });
      addL({ id: "labs", type: "circle", source: "labs", layout: { visibility: "none" },
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 2.1, 3, 2.8, 6, 4.2, 10, 6], "circle-color": P.sch[0], "circle-opacity": 0.85, "circle-stroke-color": P.halo, "circle-stroke-width": 0.7, "circle-pitch-alignment": "map" } });
      addL({ id: "schools", type: "circle", source: "schools",""")
sub("""function vis(id, on) {""", """const MDI = [["state", "State medical examiner"], ["county_me", "County or district medical examiners"], ["mix", "Mixture of medical examiners and coroners"], ["coroner", "County coroners"]];
function mdiCols() { return [P.role[0], P.role[2], P.sch[2], P.sch[1]]; }
function mdiCol() { const c = mdiCols(), m = ["match", ["get", "t"]]; MDI.forEach((x, i) => m.push(x[0], c[i])); m.push("rgba(0,0,0,0)"); return m; }
function mdiKey() { const c = mdiCols(); return '<div class="dleg">' + MDI.map((x, i) => '<span><i class="sw" style="background:' + c[i] + '"></i>' + x[1] + '</span>').join("") + '</div>'; }
function visX() { const on = (k) => !!S[k] || !!(STORY.f && SHOWPTS === k); vis("fe", on("fe")); vis("labs", on("labs")); vis("usmdi", on("usmdi")); vis("usmdi-ln", on("usmdi")); }
function feHtml(p) { const a = String(p.h || "").split("|"); return '<b>' + esc(p.n || "Name not given") + '</b><br><span class="mute">' + esc(a[0] || "") + (a[1] ? ' · ' + esc(a[1]) : '') + '</span>' + (a[2] ? '<br>Highest force recorded: ' + esc(a[2]) : '') + (a[3] ? '<br>Agency: ' + esc(a[3]) : '') + '<br><span class="mute">Source: Fatal Encounters</span>'; }
function labHtml(p) { const a = String(p.h || "").split("|"); return '<b>' + esc(p.n) + '</b><br><span class="mute">' + esc(a[0] || "") + '</span><br>' + esc(a[1] || "") + (a[3] ? ' · ' + esc(a[3]) : '') + (a[2] ? '<br>Covers: ' + esc(a[2]) : '') + '<br><span class="mute">Source: ANAB directory</span>'; }
function mdiHtml(p) { const m = MDI.find((x) => x[0] === p.t); return '<b>' + esc(p.n) + '</b><br>' + (m ? m[1] : '') + '<br><span class="mute">' + esc(p.d || "") + '<br>Source: CDC</span>'; }
function vis(id, on) {""")
sub("""  if (map.getLayer("schools")) { map.setPaintProperty("schools", "circle-color", P.sch[1]);""", """  if (map.getLayer("fe")) { map.setPaintProperty("fe", "circle-color", P.sch[1]); map.setPaintProperty("labs", "circle-color", P.sch[0]); map.setPaintProperty("labs", "circle-stroke-color", P.halo); map.setPaintProperty("usmdi", "fill-color", mdiCol()); map.setPaintProperty("usmdi-ln", "line-color", P.halo); }
  if (map.getLayer("schools")) { map.setPaintProperty("schools", "circle-color", P.sch[1]);""")
sub("""vis("schools", S.schools || !!(STORY.f && SHOWPTS));""", """vis("schools", S.schools || !!(STORY.f && SHOWPTS === 1)); visX();""")
sub("""  SHOWPTS = !!s.pts; vis("schools", S.schools || SHOWPTS);""", """  SHOWPTS = s.pts || false; vis("schools", S.schools || SHOWPTS === 1); visX();""")
sub("""const S = { flows: true, players: true, schools: false,""", """const S = { flows: true, players: true, schools: false, fe: false, labs: false, usmdi: false,""")
sub("""  h += '<label class="chk"><input type="checkbox" data-lay="ex"'""", """  h += '<label class="chk"><input type="checkbox" data-lay="fe"' + (S.fe ? " checked" : "") + '><span class="sw dot" style="background:' + P.sch[1] + '"></span>Deaths in police encounters, United States <span class="n" style="margin-left:auto">' + D.xl.fe.length.toLocaleString("en") + '</span></label>' +
    '<div class="desc">Every death during an encounter with police that Fatal Encounters recorded from 2000 to 2021, one dot each. It includes deaths in car chases and suicides during standoffs. Hover or click for the name, date, place and agency.</div>' +
    '<label class="chk"><input type="checkbox" data-lay="usmdi"' + (S.usmdi ? " checked" : "") + '><span class="sw" style="background:' + P.sch[1] + '"></span>Who rules on a death, by American state <span class="n" style="margin-left:auto">51</span></label>' +
    '<div class="desc">Each state shaded by the death investigation system the federal health agency lists for it. Hover a state for the detail.' + mdiKey() + '</div>' +
    '<label class="chk"><input type="checkbox" data-lay="labs"' + (S.labs ? " checked" : "") + '><span class="sw dot" style="background:' + P.sch[0] + ';box-shadow:0 0 0 1px ' + P.halo + '"></span>Accredited forensic laboratories <span class="n" style="margin-left:auto">' + D.xl.labs.length.toLocaleString("en") + '</span></label>' +
    '<div class="desc">Every forensic laboratory and crime scene unit accredited by one body, the ANSI National Accreditation Board. Other countries\\' accrediting bodies are not included. Hover or click for the name and the kinds of work covered.</div>';
  h += '<label class="chk"><input type="checkbox" data-lay="ex"'""")
sub("""const hoverable = ["players", "arcs-hit", "ex", "ex-story", "arcs-now", "dots", "ba", "schools"];""", """const hoverable = ["players", "arcs-hit", "ex", "ex-story", "arcs-now", "dots", "ba", "schools", "labs", "fe", "usmdi"];""")
sub("""    else if (f.layer.id === "schools") tip(schoolHtml(p), oe.clientX, oe.clientY);""", """    else if (f.layer.id === "schools") tip(schoolHtml(p), oe.clientX, oe.clientY);
    else if (f.layer.id === "fe") tip(feHtml(p), oe.clientX, oe.clientY);
    else if (f.layer.id === "labs") tip(labHtml(p), oe.clientX, oe.clientY);
    else if (f.layer.id === "usmdi") tip(mdiHtml(p), oe.clientX, oe.clientY);""")
sub("""function wireMap() {
  map.on("click", "schools",""", """function wireMap() {
  [["fe", feHtml], ["labs", labHtml]].forEach(([id, fn]) => map.on("click", id, (e) => { const f = e.features && e.features[0]; if (f) setTimeout(() => tip(fn(f.properties), e.originalEvent.clientX, e.originalEvent.clientY), 30); }));
  map.on("click", "schools",""")
sub("""    (ser ? legendHtml(ser) : '') + roles +""", """    (ser ? legendHtml(ser) : '') + (s.pts === "usmdi" ? mdiKey() : '') + roles +""")
# ---------------------------------------------------------------- round 5 layers: funeral trade, mortuaries and offices, police stations, prisons, homicide by area
sub("""      addL({ id: "usmdi", type: "fill", source: "usmdi",""", """      const xfk = (a) => ({ type: "FeatureCollection", features: a.map((p) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { n: p[2], k: p[3] } })) });
      map.addSource("hom", { type: "geojson", data: { type: "FeatureCollection", features: [] }, attribution: 'Homicide by area: the sources listed on <a href="homicide.html" target="_blank" rel="noopener">Homicide Worldwide</a>' });
      map.addSource("fun", { type: "geojson", data: xfk(D.xl.fun), attribution: 'Funeral trade and mortuaries © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors' });
      map.addSource("mort", { type: "geojson", data: xfk(D.xl.mort) });
      const BT = "https://welcometoyourgalaxy.github.io/culprits-buildings/tiles/buildings/";
      map.addSource("pol", { type: "vector", url: "pmtiles://" + BT + "police_stations.pmtiles", attribution: "Police stations and prisons: the culprits atlas's buildings files" });
      map.addSource("pris", { type: "vector", url: "pmtiles://" + BT + "prisons.pmtiles" });
      addL({ id: "hom", type: "fill", source: "hom", layout: { visibility: "none" }, paint: { "fill-color": homCol(), "fill-opacity": 0.6 } });
      addL({ id: "hom-ln", type: "line", source: "hom", layout: { visibility: "none" }, minzoom: 4, paint: { "line-color": P.halo, "line-width": 0.4, "line-opacity": 0.5 } });
      const dotR = ["interpolate", ["linear"], ["zoom"], 0, 0.6, 3, 0.9, 5, 1.4, 8, 2.5, 11, 3.8, 14, 5], dotO = ["interpolate", ["linear"], ["zoom"], 0, 0.45, 4, 0.55, 7, 0.8, 10, 0.95];
      addL({ id: "pol", type: "circle", source: "pol", "source-layer": "buildings", layout: { visibility: "none" }, paint: { "circle-radius": dotR, "circle-color": P.role[1], "circle-opacity": dotO, "circle-pitch-alignment": "map" } });
      addL({ id: "pris", type: "circle", source: "pris", "source-layer": "buildings", layout: { visibility: "none" }, paint: { "circle-radius": dotR, "circle-color": P.ln, "circle-opacity": dotO, "circle-stroke-color": P.halo, "circle-stroke-width": 0.5, "circle-pitch-alignment": "map" } });
      addL({ id: "fun", type: "circle", source: "fun", layout: { visibility: "none" }, paint: { "circle-radius": dotR, "circle-color": funCol(), "circle-opacity": dotO, "circle-pitch-alignment": "map" } });
      addL({ id: "mort", type: "circle", source: "mort", layout: { visibility: "none" }, paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 1.4, 3, 1.9, 6, 3.2, 10, 5], "circle-color": P.role[0], "circle-opacity": 0.9, "circle-stroke-color": P.halo, "circle-stroke-width": 0.6, "circle-pitch-alignment": "map" } });
      addL({ id: "usmdi", type: "fill", source: "usmdi",""")
sub("""function visX() { const on = (k) => !!S[k] || !!(STORY.f && SHOWPTS === k); vis("fe", on("fe")); vis("labs", on("labs")); vis("usmdi", on("usmdi")); vis("usmdi-ln", on("usmdi")); }""",
    """function funCol() { return ["match", ["get", "k"], 0, P.sch[2], 1, P.role[2], 2, P.sch[1], P.sch[2]]; }
function homCol() { const r = P.seq, m = ["match", ["get", "b"]]; for (let i = 0; i < 6; i++) m.push(i, r[Math.min(r.length - 1, i)]); m.push(r[0]); return m; }
let HOM = null, HOMWAIT = null;
function loadHom() {
  if (HOM || HOMWAIT) return;
  HOMWAIT = fetch(new URL("death_investigation_areas.json", location.href)).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then((j) => { HOM = j.meta; map.getSource("hom").setData(j.geo); const el = document.getElementById("homNote"); if (el) el.textContent = ""; })
    .catch((e) => { HOMWAIT = null; const el = document.getElementById("homNote"); if (el) el.textContent = " The file could not be loaded (" + (e && e.message || e) + ")."; });
}
function homHtml(p) { const m = (HOM || {})[p.k] || {}; return '<b>' + esc(p.n) + '</b><br><span class="mute">' + esc(m.c || "") + ' · ' + esc(m.l || "") + '</span><br><b>' + esc(String(p.v)) + '</b> ' + esc(m.u || "") + (p.y ? ' · ' + esc(String(p.y)) : '') + '<br><span class="mute">' + esc(m.m || "") + '<br>Bands are set within each country. Source: ' + esc(((m.src || [])[0] || [])[0] || "see Homicide Worldwide") + '</span>'; }
function kHtml(id, p) { const ks = D.xk[id] || []; return '<b>' + esc(p.n || "No name in the file") + '</b><br><span class="mute">' + esc(ks[p.k] || "") + '</span>'; }
function bHtml(kind, p) { return '<b>' + esc(p.name || kind + " (no name in the file)") + '</b><br><span class="mute">' + kind + '</span>'; }
function visX() { const sp = String(SHOWPTS || "").split(","), on = (k) => !!S[k] || !!(STORY.f && sp.indexOf(k) >= 0); vis("fe", on("fe")); vis("labs", on("labs")); vis("usmdi", on("usmdi")); vis("usmdi-ln", on("usmdi"));
  ["fun", "mort", "pol", "pris"].forEach((k) => vis(k, on(k))); vis("hom", on("hom")); vis("hom-ln", on("hom")); if (on("hom")) loadHom(); }""")
sub("""  if (map.getLayer("fe")) { map.setPaintProperty("fe", "circle-color", P.sch[1]);""", """  if (map.getLayer("fun")) { map.setPaintProperty("fun", "circle-color", funCol()); map.setPaintProperty("mort", "circle-color", P.role[0]); map.setPaintProperty("mort", "circle-stroke-color", P.halo); map.setPaintProperty("pol", "circle-color", P.role[1]);
    map.setPaintProperty("pris", "circle-color", P.ln); map.setPaintProperty("pris", "circle-stroke-color", P.halo); map.setPaintProperty("hom", "fill-color", homCol()); map.setPaintProperty("hom-ln", "line-color", P.halo); }
  if (map.getLayer("fe")) { map.setPaintProperty("fe", "circle-color", P.sch[1]);""")
sub("""const S = { flows: true, players: true, schools: false, fe: false, labs: false, usmdi: false,""", """const S = { flows: true, players: true, schools: false, fe: false, labs: false, usmdi: false, fun: false, mort: false, pol: false, pris: false, hom: false,""")
sub("""Accredited forensic laboratories <span class="n" style="margin-left:auto">""", """Forensic laboratories <span class="n" style="margin-left:auto">""")
sub("""Every forensic laboratory and crime scene unit accredited by one body, the ANSI National Accreditation Board. Other countries\\' accrediting bodies are not included. Hover or click for the name and the kinds of work covered.</div>';""",
    """Three lists: every forensic laboratory and crime scene unit accredited by the ANSI National Accreditation Board, every member of the European Network of Forensic Science Institutes, and the forensic laboratories in Wikidata. Other accrediting bodies are not included. Hover or click for the name and the list it comes from.</div>' +
    '<div class="desc" style="margin-top:8px"><b>Layers to pair with the ones above.</b> Switch on two or three together, for example police stations, homicide by area and forensic laboratories, to see where there is much policing and killing and little examination.</div>' +
    '<label class="chk"><input type="checkbox" data-lay="hom"' + (S.hom ? " checked" : "") + '><span class="sw" style="background:' + P.seq[3] + '"></span>Homicide by area <span class="n" style="margin-left:auto">""" + format(HOM_N, ",") + """</span></label>' +
    '<div class="desc">The latest homicide figure for each county, district or region, for the """ + str(HOM_C) + """ countries where the Homicide Worldwide map has figures below the national level. Some countries publish counts and some publish rates, so the shading bands are set within each country, darker for more: compare areas inside one country, not across borders. Hover an area for the figure, the year and the source.<span id="homNote"></span></div>' +
    '<label class="chk"><input type="checkbox" data-lay="pol"' + (S.pol ? " checked" : "") + '><span class="sw dot" style="background:' + P.role[1] + '"></span>Police stations worldwide <span class="n" style="margin-left:auto">tiles</span></label>' +
    '<div class="desc">Every police station in the building files used across this site. Zoom in to separate them.</div>' +
    '<label class="chk"><input type="checkbox" data-lay="pris"' + (S.pris ? " checked" : "") + '><span class="sw dot" style="background:' + P.ln + ';box-shadow:0 0 0 1px ' + P.halo + '"></span>Prisons worldwide <span class="n" style="margin-left:auto">tiles</span></label>' +
    '<div class="desc">Every prison in the same building files.</div>' +
    '<label class="chk"><input type="checkbox" data-lay="fun"' + (S.fun ? " checked" : "") + '><span class="sw dot" style="background:' + P.sch[2] + '"></span>Funeral directors, funeral halls and crematoria <span class="n" style="margin-left:auto">' + D.xl.fun.length.toLocaleString("en") + '</span></label>' +
    '<div class="desc">Everything OpenStreetMap volunteers have mapped under those three headings. <span class="dleg" style="display:inline-flex"><span><i class="sw" style="background:' + P.sch[2] + '"></i>Funeral director</span><span><i class="sw" style="background:' + P.role[2] + '"></i>Funeral hall</span><span><i class="sw" style="background:' + P.sch[1] + '"></i>Crematorium</span></span></div>' +
    '<label class="chk"><input type="checkbox" data-lay="mort"' + (S.mort ? " checked" : "") + '><span class="sw dot" style="background:' + P.role[0] + ';box-shadow:0 0 0 1px ' + P.halo + '"></span>Mortuaries and death examination offices <span class="n" style="margin-left:auto">' + D.xl.mort.length.toLocaleString("en") + '</span></label>' +
    '<div class="desc">Every mortuary in OpenStreetMap, and the coroners, medical examiners, forensic medicine institutes and morgues in Wikidata. No complete list exists for any country.</div>';""")
sub("""const hoverable = ["players", "arcs-hit", "ex", "ex-story", "arcs-now", "dots", "ba", "schools", "labs", "fe", "usmdi"];""", """const hoverable = ["players", "arcs-hit", "ex", "ex-story", "arcs-now", "dots", "ba", "schools", "labs", "fe", "usmdi", "mort", "fun", "pris", "pol", "hom"];""")
sub("""    else if (f.layer.id === "fe") tip(feHtml(p), oe.clientX, oe.clientY);""", """    else if (f.layer.id === "fe") tip(feHtml(p), oe.clientX, oe.clientY);
    else if (f.layer.id === "fun" || f.layer.id === "mort") tip(kHtml(f.layer.id, p), oe.clientX, oe.clientY);
    else if (f.layer.id === "pol") tip(bHtml("Police station", p), oe.clientX, oe.clientY);
    else if (f.layer.id === "pris") tip(bHtml("Prison", p), oe.clientX, oe.clientY);
    else if (f.layer.id === "hom") tip(homHtml(p), oe.clientX, oe.clientY);""")
sub("""function labHtml(p) { const a = String(p.h || "").split("|"); return '<b>' + esc(p.n) + '</b><br><span class="mute">' + esc(a[0] || "") + '</span><br>' + esc(a[1] || "") + (a[3] ? ' · ' + esc(a[3]) : '') + (a[2] ? '<br>Covers: ' + esc(a[2]) : '') + '<br><span class="mute">Source: ANAB directory</span>'; }""",
    """function labHtml(p) { const a = String(p.h || "").split("|"), anab = !!a[3]; return '<b>' + esc(p.n) + '</b><br><span class="mute">' + esc(a[0] || "") + '</span><br>' + esc(a[1] || "") + (a[3] ? ' · ' + esc(a[3]) : '') + (a[2] ? '<br>Covers: ' + esc(a[2]) : '') + (anab ? '<br><span class="mute">Source: ANAB directory</span>' : ''); }""")
# ---------------------------------------------------------------- the diagram of positions, under the basemap box
DIAG = 'flowchart TD\n  WHO["<b>World Health Organization</b><br/>sets the death certificate and its codes"]\n  UN["<b>UN human rights office</b><br/>sets the standard for examining deaths"]\n  GOV["<b>National or state government</b><br/>ministries of health, justice and interior"]\n  REG["<b>Civil registrar</b><br/>registers births and deaths"]\n  POL["<b>Police</b><br/>first at the scene, decide if a death is suspicious"]\n  PROS["<b>Prosecutor or investigating judge</b><br/>orders the examination in many countries"]\n  DOC["<b>The dead person\'s own doctor</b><br/>certifies deaths that look natural"]\n  COR["<b>Coroner, medical examiner or sheriff-coroner</b><br/>rules on cause and manner of death"]\n  FP["<b>Forensic pathologist</b><br/>opens and examines the body"]\n  LAB["<b>Forensic laboratory analyst</b><br/>tests drugs, DNA, hair and bullets"]\n  FD["<b>Funeral director</b><br/>embalms, buries or cremates"]\n  CRT["<b>Court</b><br/>convicts or acquits"]\n  WHO --> GOV\n  UN --> GOV\n  GOV --> POL\n  GOV --> PROS\n  GOV --> REG\n  POL --> COR\n  PROS --> COR\n  COR --> FP\n  COR --> LAB\n  COR --> FD\n  DOC --> REG\n  COR --> REG\n  FP --> CRT\n  LAB --> CRT\n  PROS --> CRT'
sub('''<div id="tr" class="card"><button id="toggleTr" class="tog" type="button" title="Pull the basemap box up or down">−</button><div class="body" id="trBody"></div></div>''',
    '''<div id="tr" class="card"><button id="toggleTr" class="tog" type="button" title="Pull the basemap box up or down">−</button><div class="body" id="trBody"></div></div>
  <div id="pos" class="card"><button id="togglePos" class="tog" type="button" title="Show or hide the diagram">−</button><div class="pos-h">Who Does What When Someone Dies</div><div class="body"><div id="posBody"></div><div class="pos-n">The usual order of authority, from the bodies that set the rules down to the people who handle each death. Arrows run from the one who directs to the one directed, or from the one who reports to the one who receives the report. The arrangement differs from country to country. Click the diagram to enlarge it.</div></div></div>''')
sub("#tr.min .body{display:none}", "#tr.min .body{display:none}\n#pos{padding:9px 12px 8px;flex:0 0 auto;max-height:46vh;overflow:auto}\n#pos .pos-h{font-size:10.3px;letter-spacing:.9px;text-transform:uppercase;color:var(--accent-hi);padding-right:30px;line-height:1.5}\n#pos.min .body{display:none}\n#posBody{cursor:zoom-in}\n#posBig{position:fixed!important;left:50%!important;top:50%!important;right:auto!important;bottom:auto!important;transform:translate(-50%,-50%)!important;width:min(1150px,94vw);max-height:92vh;overflow:auto;z-index:5000;padding:14px 18px;box-sizing:border-box;cursor:zoom-out;box-shadow:0 0 0 100vmax rgba(0,0,0,.6)}\n#posBig svg{display:block;width:100%;height:auto;max-width:100%}\n#posBig .pos-h{font-size:11.5px;letter-spacing:.9px;text-transform:uppercase;color:var(--accent-hi);margin-bottom:8px}\n#posBody{margin-top:6px}\n#posBody svg{display:block;width:100%;max-width:100%;height:auto}\n#posBody ul{margin:4px 0 0 16px;padding:0;font-size:12px;line-height:1.45}\n#pos .pos-n{font-size:10.8px;line-height:1.4;opacity:.72;margin-top:5px}")
sub('''  $("#toggleTr").addEventListener("click", () => { const k = $("#tr"); k.classList.toggle("min"); $("#toggleTr").textContent = k.classList.contains("min") ? "+" : "−"; });''',
    '''  $("#toggleTr").addEventListener("click", () => { const k = $("#tr"); k.classList.toggle("min"); $("#toggleTr").textContent = k.classList.contains("min") ? "+" : "−"; });
  initPositions();''')
sub('''function buildTr() {''', '''/* ---------- the diagram of positions: a Mermaid flowchart under the basemap box ---------- */
const POS_SRC = ''' + json.dumps(DIAG) + ''';
let posN = 0;
function posFallback() {
  const rows = POS_SRC.split("\\n").map((l) => l.match(/\\["<b>(.*?)<\\/b><br\\/>(.*?)"\\]/)).filter(Boolean);
  $("#posBody").innerHTML = "<ul>" + rows.map((m) => "<li><b>" + m[1] + ":</b> " + m[2] + "</li>").join("") + "</ul>";
}
async function drawPositions() {
  if (!window.mermaid) return posFallback();
  try {
    const cs = getComputedStyle($("#pos")), acc = (getComputedStyle(document.body).getPropertyValue("--accent-hi") || cs.color).trim() || cs.color;
    window.mermaid.initialize({ startOnLoad: false, securityLevel: "loose", theme: "base", flowchart: { useMaxWidth: true, htmlLabels: true, nodeSpacing: 14, rankSpacing: 24, padding: 7, curve: "basis" },
      themeVariables: { fontFamily: cs.fontFamily, fontSize: "13px", primaryColor: "rgba(127,127,127,0.10)", primaryTextColor: cs.color, primaryBorderColor: acc, lineColor: acc, background: "transparent", mainBkg: "rgba(127,127,127,0.10)", nodeBorder: acc, textColor: cs.color } });
    const r = await window.mermaid.render("posSvg" + (++posN), POS_SRC);
    $("#posBody").innerHTML = r.svg;
  } catch (e) { console.warn("[positions] diagram not drawn:", e && e.message || e); posFallback(); }
}
function initPositions() {
  const box = $("#pos"), btn = $("#togglePos");
  const setMin = (m) => { box.classList.toggle("min", m); btn.textContent = m ? "+" : "−"; };
  setMin(window.innerHeight < 780 || window.innerWidth < 1000);
  btn.addEventListener("click", () => setMin(!box.classList.contains("min")));
  const closeBig = () => { const o = $("#posBig"); if (o) o.remove(); };
  $("#posBody").addEventListener("click", () => {
    closeBig(); const o = document.createElement("div"); o.id = "posBig"; o.className = "card";
    o.innerHTML = '<div class="pos-h">Who Does What When Someone Dies</div>' + $("#posBody").innerHTML.replace(/posSvg[0-9]+/g, "posSvgBig"); o.addEventListener("click", closeBig); document.body.appendChild(o);
  });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeBig(); });
  posFallback();
  const sc = document.createElement("script"); sc.src = "https://unpkg.com/mermaid@11.4.1/dist/mermaid.min.js"; sc.onload = drawPositions; document.head.appendChild(sc);
  document.addEventListener("change", (e) => { if (e.target && e.target.name === "basemap") { setTimeout(drawPositions, 700); setTimeout(drawPositions, 2500); } });
}
function buildTr() {''')
sub("<title>The Business of Belief</title>", "<title>" + PG.TITLE + "</title>")
sub("<h1>The Business of Belief</h1>", "<h1>" + PG.TITLE + "</h1>")
a = h.index('  <p class="lede">'); b = h.index("</p>", a) + 4
h = h[:a] + '  <p class="lede">' + PG.LEDE + "</p>" + h[b:]
a = h.index('<div id="story" class="card scroll">') + len('<div id="story" class="card scroll">'); b = h.index('</div>\n<button id="storyClose"')
h = h[:a] + PG.ABOUT % PN + "\n" + h[b:]
a = h.index('<div id="info" class="card scroll">') + len('<div id="info" class="card scroll">'); b = h.index('</div>\n<button id="infoClose"')
h = h[:a] + PG.METHOD % PN + "\n" + h[b:]
a = h.index("window.RELIGION_DATA = "); b = h.index("\n", a)
h = h[:a] + "window.DEATH_DATA = " + json.dumps(DATA_OUT, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";" + h[b:]
sub("const D = window.RELIGION_DATA;", "const D = window.DEATH_DATA;")
a = h.index('window.PLATE_IMG = "data:image/webp;base64,') + len('window.PLATE_IMG = "data:image/webp;base64,'); b = h.index('"', a)
h = h[:a] + base64.b64encode(open(HERE + "plate.webp", "rb").read()).decode() + h[b:]
sub("""/* The Business of Belief: who runs organised religion, who holds its money, what governments use it for.""", """/* Natural Causes: who decides how a person died, and how often nobody does.""")
LINE = """It starts with the deaths that are never registered, then follows the chain: the doctors who examine the dead, whom they answer to, who signs the certificate, and the laboratories."""
for old_ in ["""It starts with what every major religion has in common and how that was built, then works down: who commands, how governments enforce it, what they get back, where the money goes, and what happens to the member.""",
             """It starts with a short overview, then works down: how governments enforce belief and choose the leaders, what those in power get back, where the money goes, and what happens to the member."""]:
    if old_ in h: h = h.replace(old_, LINE)
    else: print("  (not in template: " + old_[:50] + ")")
sub("The major organisations in organised religion, good or bad, and the courts, inquiries and researchers the story rests on, each in its headquarters city.",
    "The bodies that count, examine and certify deaths, the laboratories named in the story, and the inquiries, courts and researchers it rests on, each in its home city.")
sub("Being on this map says only that this body is a significant part of organised religion, or of the record about it, not that it has done anything wrong.",
    "Being on this map says only that this body is part of the system that examines deaths, or of the record about it, not that it has done anything wrong.")
sub("Ticked, the map hides the smaller bodies that are here only because the story names them, such as a single ministry or a local campaign group, and leaves every large one.",
    "Ticked, the map hides the smaller bodies that are here only because the story names them, such as a single county office or one laboratory, and leaves every large one.")
sub("""Show only the bodies most responsible <span""", """Show only the largest bodies <span""")
sub("""Bodies that direct a very large membership from one centre, hold a government\\'s power over a religion, link such bodies across borders, or pay and lobby for their aims, whether or not the story names them.""",
    """The United Nations agencies that count deaths and set the standard for examining them, and the national police forces, coroners and laboratories with the widest reach.""")
sub("""The Story, From the Top of the System Down</div>""", """The Story, Link by Link</div>""")
sub("""<span class="sw dot" style="background:' + P.sch[0] + '"></span>Deaths on migration routes <span""", """<span class="sw dot" style="background:' + P.sch[1] + ';box-shadow:0 0 0 1px ' + P.halo + '"></span>Deaths on migration routes <span""")
sub("""    map.getCanvas().style.cursor = fs.length ? "pointer" : "";""", """    const rk = (x) => ({ players: 0, ex: 1, "ex-story": 1, schools: 2, labs: 2, fe: 2, mort: 2, fun: 2, pris: 2, pol: 2, usmdi: 9, hom: 9 }[x.layer.id] ?? 3); fs.sort((x, y) => rk(x) - rk(y));
    map.getCanvas().style.cursor = fs.length ? "pointer" : "";""")
sub("""<div class="hp-h">Owns, controls or funds</div>""", """<div class="hp-h">Reviewed, ruled on or runs</div>""")
sub("""<div class="hp-h">Owned, controlled or funded by</div>""", """<div class="hp-h">Reviewed, ruled on or run by</div>""")
sub("map = window.religionMapGL = BM.maplibre;", "map = window.deathMapGL = BM.maplibre;")
sub("window.religionMap = {", "window.deathMap = {")
sub("""  while (x2 - x1 > 180) x2 -= 360; while (x2 - x1 < -180) x2 += 360;
  const dx = x2 - x1, dy = y2 - y1, d = Math.hypot(dx, dy);""", """  const dx = x2 - x1, dy = y2 - y1, d = Math.hypot(dx, dy);""")
# dead code from the template's own data layer is removed, so none of its wording stays in this file
m = re.search(r"  if \(D\.ba && D\.ba\.n\) h \+= .*?</div>';\n", h, flags=re.S); assert m; h = h[:m.start()] + h[m.end():]
m = re.search(r"(else )?if \(f\.layer\.id === \"ba\"\) tip\(.*?oe\.clientX, oe\.clientY\);\s*", h, flags=re.S); assert m; h = h[:m.start()] + h[m.end():]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
# ---------------------------------------------------------------- round 6: layers on from the start, flat map first, boxes that shrink when closed, reading aloud
sub("""const S = { flows: true, players: true, schools: false, fe: false, labs: false, usmdi: false, fun: false, mort: false, pol: false, pris: false, hom: false,""",
    """const S = { flows: true, players: true, schools: false, fe: true, labs: true, usmdi: false, fun: true, mort: false, pol: true, pris: true, hom: false,""")
sub("""on = (k) => !!S[k] || !!(STORY.f && sp.indexOf(k) >= 0);""", """on = (k) => STORY.f ? sp.indexOf(k) >= 0 : !!S[k];""")
sub("""let map = null, ready = false, proj = "globe";""", """let map = null, ready = false, proj = "mercator";""")
sub("""{ initial: "hell", projection: "globe", plate""", """{ initial: "hell", projection: "mercator", plate""")
sub("""<button type="button" class="btn on" data-proj="globe">Globe</button><button type="button" class="btn" data-proj="mercator">Flat map</button>""",
    """<button type="button" class="btn" data-proj="globe">Globe</button><button type="button" class="btn on" data-proj="mercator">Flat map</button>""")
sub("""#pos.min .body{display:none}""", """#pos.min .body{display:none}
#pos.min{align-self:flex-end;width:auto;max-width:100%;padding:6px 10px;overflow:visible}
#pos.min .pos-h{padding-right:34px;white-space:nowrap}
#legBox.min{align-self:flex-end;width:auto;padding:6px 10px}
#legBox.min .bh{gap:12px;margin:0}
#rd{position:fixed;z-index:880;top:12px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:8px;padding:6px 8px}
#rd #rdBtn{font:inherit;font-size:13px;background:none;border:1px solid var(--line);color:var(--ink);border-radius:5px;padding:5px 11px;cursor:pointer;white-space:nowrap}
#rd #rdBtn.on{background:var(--accent);border-color:var(--accent-hi);color:#fff}
#rd .seg{display:flex;gap:6px;margin:0}
#rd .seg .btn{font-size:12px;padding:4px 9px}
#rd.none{display:none}
@media (max-width:1180px){#rd{top:58px}}
@media (max-width:820px){#rd{top:auto;bottom:74px}}""")
sub("""<div id="rcol">""", """<div id="rd" class="card"><button type="button" id="rdBtn" title="Read the story aloud, one chapter and slide after another">&#128266;&nbsp; Read aloud</button><span class="seg"><button type="button" class="btn on" data-rd="f">Female</button><button type="button" class="btn" data-rd="m">Male</button></span></div>
<div id="rcol">""")
sub("""  chapBox("intro"); drawTL(); TL.free = false; fitFlow(f);""", """  chapBox("intro"); drawTL(); TL.free = false; fitFlow(f); if (RD.on) setTimeout(rdSpeak, 0);""")
sub("""  TL.seg = k; const s = STORY.steps[k]; lastPaint = "";""", """  TL.seg = k; const s = STORY.steps[k]; lastPaint = ""; if (RD.on) setTimeout(rdSpeak, 0);""")
sub("""  pauseTL(); clearTimeout(STORY.timer); try { map.stop(); } catch (e) {}""", """  if (RD.on) rdStop(); pauseTL(); clearTimeout(STORY.timer); try { map.stop(); } catch (e) {}""")
sub("""function init() {
  addLayers();""", open(os.path.join(HERE, "readaloud.js"), encoding="utf-8").read() + """
function init() {
  setTimeout(() => { try { freeFlat(); } catch (e) {} }, 400);
  addLayers();""")
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h), "bytes")
js = h[h.index("const D = window.DEATH_DATA;"):]
for w in ["religio", "worship", "church", "belief", "faith", "clergy", "bishop", "pray", "congregation", "accused", "OpenStreetMap", "exchange"]:
    hits = [m.start() for m in re.finditer(w, js, flags=re.I)]
    if hits: print("left in code:", w, len(hits), "|", js[max(0, hits[0] - 90):hits[0] + 110].replace("\n", " "))
head = h[:h.index("window.PLATE_IMG")]
for w in ["religio", "worship", "church", "Belief", "faith"]:
    hits = [m.start() for m in re.finditer(w, head, flags=re.I)]
    if hits: print("left in head:", w, len(hits), "|", head[max(0, hits[0] - 90):hits[0] + 110].replace("\n", " "))
