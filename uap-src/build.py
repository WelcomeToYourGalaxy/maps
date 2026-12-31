# -*- coding: utf-8 -*-
"""Builds uap.html (Nothing to See Here) on the shared story-map engine, taken from intellectual_property.html.
Run:  python3 build.py [out.html]      (prep.py remakes data/ufosint_counts.json when UFOSINT publishes a new release)"""
import json, re, sys, os, base64, math
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; DATA = HERE + "data/"
sys.path.insert(0, HERE)
import common as S, story_a, story_b, orgs as OG, records as RC, pages as PG

REPO = os.environ.get("MAPS_REPO", HERE + "../"); TEMPLATE = REPO + "intellectual_property.html"
OUT = sys.argv[1] if len(sys.argv) > 1 else REPO + "uap.html"
BUILT = "31 December 2026"

h = open(TEMPLATE, encoding="utf-8").read()
a = h.index("window.IP_DATA = ") + len("window.IP_DATA = "); b = h.index("\n", a)
old = json.loads(h[a:b].rstrip(";"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in old["cty"].items()}
ISO2NAME = {v["iso"]: n for n, v in CTY.items()}
REG = old["regions"]; CEN = old["cen"]

# ---------------------------------------------------------------- the sighting reports (UFOSINT; the circles are tiles in the culprits-tiles-more repo)
UF = json.load(open(DATA + "ufosint_counts.json")); PRE = json.load(open(DATA + "pre1900.json"))
RAW = UF["raw"]; ACTIVE = ["USA", "FRA", "CHL", "URY", "ARG", "PER", "CHN"]
assert UF["entries"] == 702572 and UF["mapped"] == 493845 and round(UF["placedays"], -3) == 323000 and sum(UF["government_files"].values()) == 23895
assert sorted(RAW, key=lambda k: -RAW[k])[:4] == ["USA", "CAN", "GBR", "FRA"] and len(PRE) == 106
UF_ABROAD = 1 - sum(RAW[i] for i in ACTIVE if i != "USA") / sum(v for k, v in RAW.items() if k != "USA"); assert round(UF_ABROAD * 100) == 86
UF_NOOFF = sum(1 for k, v in RAW.items() if v >= 100 and k not in ACTIVE); assert UF_NOOFF == 58
assert UF["placedays_by_year"]["2012"] == 14644 and UF["placedays_by_year"]["1990"] == 1488

# ---------------------------------------------------------------- country series (compiled from the sources named in Method)
OFFICE = {  # iso: [category, short note]
 "USA": [0, "All-domain Anomaly Resolution Office, Department of Defense, formed 2022"], "FRA": [0, "GEIPAN, inside the space agency CNES, since 1977"],
 "CHL": [0, "SEFAA, formerly CEFAA, under the civil aviation directorate of the Air Force"], "URY": [0, "Air Force commission (CRIDOVNI)"],
 "ARG": [0, "Air Force Aerospace Identification Centre, created 2019"], "PER": [0, "Air Force department (DIFAA), revived 2013; present activity not confirmed"],
 "CHN": [0, "a task force of the armed forces, as reported by Canada's science adviser; no figures published"],
 "JPN": [1, "defence ministry directive of 2020 to record and analyse; no public office"], "ITA": [1, "Air Force investigates; findings shared with two private groups"],
 "NZL": [1, "the aviation authority and the defence force accept reports"],
 "GBR": [2, "Ministry of Defence desk, 1950 to 2009"], "AUS": [2, "Air Force investigations, 1950 to 1996"], "CAN": [2, "research council files, 1967 to 1995; earlier projects 1950 to 1954"],
 "RUS": [2, "Soviet programme of 1978, dissolved with the Soviet Union"], "BRA": [2, "Air Force operation of 1977; files passed to the National Archives since 2008"], "SWE": [2, "military investigation of 1946 and 1947"],
 "DEU": [3, "no government body; reports go to a citizens' group"], "MEX": [3, "no dedicated official agency"],
}
RUNBY = {"USA": 0, "CHL": 0, "URY": 0, "ARG": 0, "PER": 0, "CHN": 0, "JPN": 0, "ITA": 0, "GBR": 0, "AUS": 0, "RUS": 0, "BRA": 0, "SWE": 0, "FRA": 1, "CAN": 1, "NZL": 2}
for i in list(OFFICE) + list(RUNBY): assert i in ISO2NAME, i
assert set(RUNBY) == {i for i, v in OFFICE.items() if v[0] < 3}
SER = {
 "office": {"label": "Government office for reports of unidentified objects", "cat": True, "noyr": True, "cb": [0, 1, 2, 4],
            "cats": ["Office studying reports today", "Reports accepted, no office publishing findings", "Programme closed", "No official body, by an official account"],
            "none": "Not found in the sources used", "src": S.SKY, "srcname": "compiled from the Sky Canada Project report (2025) and the other sources listed in Method",
            "v": {i: [v[0], ""] for i, v in OFFICE.items()}, "tip": {i: v[1] for i, v in OFFICE.items()}},
 "reps": {"label": "Entries in the UFOSINT database placed in the country", "unit": "", "fmt": "num", "noyr": True, "breaks": [100, 1000, 10000, 100000], "none": "No entry placed here", "src": S.UFOSINT, "srcname": "UFOSINT public database, release 0.17, placed by coordinates",
           "v": {i: [v, ""] for i, v in RAW.items() if i in ISO2NAME}, "tip": {i: format(UF["placedays_by_country"].get(i, 0), ",") + " separate places and days" for i in RAW if i in ISO2NAME}},
 "runby": {"label": "Who runs, or ran, the official work", "cat": True, "noyr": True, "cb": [0, 3, 2],
           "cats": ["Armed forces or defence ministry", "Civilian science or space agency", "Aviation authority and defence force together"],
           "none": "No official body found in the sources used", "src": S.SKY, "srcname": "compiled from the Sky Canada Project report (2025) and the other sources listed in Method",
           "v": {i: [v, ""] for i, v in RUNBY.items()}, "tip": {i: OFFICE[i][1] for i in RUNBY}},
}
cnt = lambda d, f: sum(1 for v in d.values() if f(v))
N = dict(uf_n=format(UF["entries"], ","), uf_map=format(UF["mapped"], ","), uf_can=format(RAW["CAN"], ","), uf_gbr=format(RAW["GBR"], ","), uf_c=len(RAW), uf_nooff=UF_NOOFF, pre_n=len(PRE),
         office_n=len(OFFICE), office_active=cnt(OFFICE, lambda v: v[0] == 0), office_part=cnt(OFFICE, lambda v: v[0] == 1), office_closed=cnt(OFFICE, lambda v: v[0] == 2),
         run_n=len(RUNBY), run_mil=cnt(RUNBY, lambda v: v == 0), run_civ=cnt(RUNBY, lambda v: v == 1))
assert (N["office_active"], N["office_part"], N["office_closed"], N["run_mil"], N["run_civ"], N["run_n"]) == (7, 3, 6, 13, 2, 16), N
WORDS = {2: "two", 3: "three", 6: "six", 7: "seven", 13: "13", 16: "16"}
NT = dict(N); NT.update(office_active="Seven", office_part="three", office_closed="Six", run_mil="13", run_civ="two", run_n="16", top_n=str(sum(1 for o in OG.B if o["top"])))
TXT = ["title", "kick", "sum", "bridge", "out", "rec"]
def f(x): return x % NT if "%(" in x else x

# ---------------------------------------------------------------- the bodies
PLAY = [dict(o) for o in OG.B]
seen = {}
for q in PLAY:
    assert q["c"] in CTY, q["c"]
    q["own"] = []; q["prec"] = "city"; q["links"] = OG.LINKS.get(q["k"], []); q["flows"] = []; q["r"] = CTY[q["c"]]["r"]
    key = (round(q["lat"], 1), round(q["lng"], 1)); n = seen.get(key, 0); seen[key] = n + 1
    if n:  # bodies sharing a city are set a few kilometres apart, in a fixed pattern
        ang = n * 2.399963; rad = 0.035 * math.sqrt(n)
        q["lat"] = round(q["lat"] + rad * math.cos(ang), 4); q["lng"] = round(q["lng"] + rad * math.sin(ang) / max(0.3, math.cos(math.radians(q["lat"]))), 4)
PBY = {p["k"]: p for p in PLAY}; assert len(PBY) == len(PLAY)
for k, ls in OG.LINKS.items():
    for k2, _ in ls: assert k2 in PBY and k in PBY, (k, k2)
TK = {t[0] for t in OG.TYPES}
for p in PLAY: assert p["t"] in TK

# ---------------------------------------------------------------- records
EXK = list(RC.R.keys()); EX = []
for k in EXK:
    r_ = dict(RC.R[k]); r_["k"] = k
    assert r_["c"] in CTY, r_["c"]; assert (not r_["org"]) or r_["org"] in PBY, r_["org"]; EX.append(r_)
EXI = {k: i for i, k in enumerate(EXK)}

# ---------------------------------------------------------------- the diagram
DG = {"a": {"title": "From a Sighting to What the Public Is Told", "sub": "Where a report can go, what an office does with it, and what the public hears.",
 "nodes": [
  ["a_see", "A sighting", "Something a person could not identify", 1.5, 0],
  ["a_civ", "Volunteer centre", "Takes the report; cannot check radar", 0, 1], ["a_mil", "Military channel", "Sensors and files held by armed forces", 1.5, 1], ["a_none", "No channel", "Most countries; most witnesses", 3, 1],
  ["a_office", "The office", "A few staff, usually inside defence", 1.5, 2], ["a_class", "Classification", "The best recordings are secret", 3, 2],
  ["a_res", "Explained", "Satellites, balloons, drones, planets", 0, 3], ["a_arch", "Closed for lack of data", "Filed with no answer", 1.5, 3], ["a_anom", "Left unexplained", "A small share in every study", 3, 3],
  ["a_cong", "Legislature", "Orders reports; cut its own review board", 0, 4.25], ["a_contr", "Contractors and sellers", "Paid for unpublished work; sell the story", 1.5, 4.25], ["a_story", "False stories", "Planted by armed forces; sold by promoters", 3, 4.25],
  ["a_public", "What the public is told", "Late, selected and mixed with invention", 1.5, 5.5]],
 "edges": [["a_see", "a_civ"], ["a_see", "a_mil"], ["a_see", "a_none"], ["a_mil", "a_office"], ["a_mil", "a_class"], ["a_office", "a_res"], ["a_office", "a_arch"], ["a_office", "a_anom"],
           ["a_cong", "a_public"], ["a_contr", "a_public"], ["a_story", "a_public"]],
 "bands": [[3.8, "Around the office"]]}}
DGN = {n[0] for n in DG["a"]["nodes"]}

# ---------------------------------------------------------------- the story
def nice(c): return c
def join(xs): xs = list(xs); return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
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
        s = dict(s); s["t"] = f(s["t"]).replace("<br><br>", "\n\n"); assert "%(" not in s["t"] and "<" not in s["t"], s["cap"]
        if s["note"]: s["note"] = f(s["note"])
        for c in s["add"]: assert c in CTY, c
        for k in s["pl"]: assert k in PBY, k
        for k in s["dg"]: assert k in DGN, k
        used_pl.update(s["pl"]); exi = [EXI[k] for k in s["ex"]]; used_ex.update(s["ex"])
        if s["data"]: regs.update(r["k"] for r in REG)
        else:
            if not s["w"]: xs.append(s["ll"][0]); ys.append(s["ll"][1]); regs.add(region_of(s["ll"]))
            for p in s["pins"]: xs.append(p[0]); ys.append(p[1])
            for c in s["add"]: regs.add(CTY[c]["r"])
        assert s["note"], s["cap"]
        assert bool(s["reg"]) == s["t"].startswith("Regional Example: ") == s["cap"].startswith("Regional Example: "), s["cap"]
        steps.append({"cap": s["cap"], "t": s["t"], "y": s["y"], "p": s["p"], "ll": s["ll"], "z": s["z"], "w": s["w"], "data": s["data"], "add": s["add"], "pins": s["pins"], "arcs": s["arcs"],
                      "pl": s["pl"], "ex": exi, "src": s["src"], "dg": s["dg"], "m": s["note"], "reg": s["reg"], "top": s["top"], "nosrc": False, "net": None, "plt": None, "an": [], "nopin": bool(s["pins"]), "pts": s["pts"]})
        for c, r in s["add"].items(): fcty[c] = r
        for k in s["pl"]:
            if k not in fpl: fpl.append(k)
        for i in exi:
            if i not in fex: fex.append(i)
    bb = [min(xs), min(ys), max(xs), max(ys)] if xs else [-170, -50, 170, 70]
    order = [r["k"] for r in REG]
    FLOWS.append({"id": fl["id"], "part": fl["part"], "scope": fl["scope"], "title": fl["title"], "kick": fl["kick"], "sum": fl["sum"], "bridge": fl["bridge"], "rec": fl["rec"], "out": fl["out"],
                  "steps": steps, "roles": fl["roles"], "src": fl["src"], "dgc": "a", "players": fpl, "ex": fex, "cty": fcty, "regs": [k for k in order if k in regs], "bb": bb})
    for k in fpl: PBY[k]["flows"].append(fl["id"])
    for c, r in fcty.items(): CTY[c]["flows"].append([fl["id"], r])
assert used_ex == set(EXK), ("records not used in any slide", set(EXK) - used_ex)
print("bodies not named in any slide:", sorted(set(PBY) - used_pl))
for p in PLAY: CTY[p["c"]]["players"].append(p["k"])
for i, r_ in enumerate(EX): CTY[r_["c"]]["ex"].append(i)

PARTS = [
 {"t": "The Sky and the Desk", "d": "What people report, which governments study the reports, and how small their offices are."},
 {"t": "How the Offices Were Built", "d": "The seven programmes that closed, the American policy of debunking, and the offices started since."},
 {"t": "The Secrecy", "d": "What is classified, the reports that came late, the 2023 disclosure act and the files released in 2026."},
 {"t": "The False Stories", "d": "Stories planted by the armed forces, stories sold by promoters, and why most witnesses say nothing."},
 {"t": "The Money", "d": "The 2007 contract, the officials who moved into television and publishing, and the office that examines its own department."},
 {"t": "The Whole Apparatus", "d": "The system in one view, and the bodies with the most influence over it."},
]
assert max(x["part"] for x in FLOWS) == len(PARTS) - 1
DATA_OUT = {"meta": {"built": "2026-12-31", "title": PG.TITLE}, "types": OG.TYPES, "regions": REG, "parts": PARTS, "flows": FLOWS, "players": PLAY, "ex": EX, "cty": CTY, "gloss": RC.GLOSS, "cen": CEN,
            "series": SER, "pts": [], "ptk": [], "pow": {"total": UF["mapped"], "file": "x"}, "pre": PRE, "essays": [], "dg": DG}
nslides = sum(len(x["steps"]) for x in FLOWS)
words = sum(len(re.sub(r"<[^>]+>", " ", x["sum"] + " " + x["bridge"]).split()) + sum(len(s["t"].split()) for s in x["steps"]) for x in FLOWS)
print(len(PARTS), "parts", len(FLOWS), "chapters", nslides, "slides", len(PLAY), "bodies", len(EX), "records", words, "story words")
alltext = json.dumps(FLOWS, ensure_ascii=False) + PG.ABOUT + PG.METHOD + json.dumps(PLAY, ensure_ascii=False) + json.dumps(EX, ensure_ascii=False)
for bad in ["Welcome to Your Galaxy", " our ", "Our ", " we ", "We ", " us ", " I ", "middlem", "investigator", " he ", " his own ", "genuinely", "honestly"]:
    i = alltext.find(bad)
    if i >= 0: print("  CHECK WORD:", repr(bad), "|", alltext[max(0, i - 70):i + 50].replace("\n", " "))

# ---------------------------------------------------------------- the page
PN = dict(N); PN.update(parts=len(PARTS), chapters=len(FLOWS), slides=nslides, orgs=len(PLAY), recs=len(EX), built=BUILT, top=sum(1 for p in PLAY if p["top"]))
def sub(a, b, count=1):
    global h
    assert h.count(a) >= 1, "not found: " + a[:80]
    assert count == 0 or h.count(a) == count, ("count", h.count(a), a[:80])
    h = h.replace(a, b)
def rsub(pat, rep):
    global h
    h, n = re.subn(pat, lambda m: rep, h, count=1, flags=re.S); assert n == 1, "pattern not found: " + pat[:80]
sub("<title>The Right to Exclude</title>", "<title>" + PG.TITLE + "</title>")
sub("<h1>The Right to Exclude</h1>", "<h1>" + PG.TITLE + "</h1>")
a = h.index('  <p class="lede">'); b = h.index("</p>", a) + 4
h = h[:a] + '  <p class="lede">' + PG.LEDE + "</p>" + h[b:]
a = h.index('<div id="story" class="card scroll">') + len('<div id="story" class="card scroll">'); b = h.index('</div>\n<button id="storyClose"')
h = h[:a] + PG.ABOUT % PN + "\n" + h[b:]
a = h.index('<div id="info" class="card scroll">') + len('<div id="info" class="card scroll">'); b = h.index('</div>\n<button id="infoClose"')
h = h[:a] + PG.METHOD % PN + "\n" + h[b:]
a = h.index("window.IP_DATA = "); b = h.index("\n", a)
h = h[:a] + "window.UAP_DATA = " + json.dumps(DATA_OUT, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";" + h[b:]
sub("const D = window.IP_DATA;", "const D = window.UAP_DATA;")
a = h.index('window.PLATE_IMG = "data:image/webp;base64,') + len('window.PLATE_IMG = "data:image/webp;base64,'); b = h.index('"', a)
h = h[:a] + base64.b64encode(open(HERE + "plate.webp", "rb").read()).decode() + h[b:]
sub("/* The Right to Exclude: how intellectual property works, who writes the rules, who collects and who is kept out.", "/* Nothing to See Here: the offices, laws, contractors and stories built around unidentified objects.")
# the dot layer becomes the sighting reports: UFOSINT's entries as vector tiles, summed by square and year in the wide views and single spots from zoom 6
i = h.index("      map.addSource(\"schools\", {"); j = h.index("    } catch (e) { console.warn(\"schools layer unavailable\"", i)
h = h[:i] + """      UFO.forEach(([id, file, z0, z1]) => {
        map.addSource(id, { type: "vector", url: "pmtiles://" + UFO_AT + "tiles/" + file + ".pmtiles", attribution: 'Sightings: <a href="https://ufosint.com/" target="_blank" rel="noopener">UFOSINT</a>, from UFOCAT, UPDB, UFO-search and Capella' });
        addL({ id: id, type: "circle", source: id, "source-layer": "ufo_sightings", minzoom: z0, maxzoom: z1,
          paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, ["+", 0.7, ["*", 0.5, ["log10", UFN]]], 3, ["+", 1.0, ["*", 0.8, ["log10", UFN]]], 6, ["+", 1.6, ["*", 1.2, ["log10", UFN]]], 10, ["+", 2.8, ["*", 1.8, ["log10", UFN]]]],
                   "circle-color": P.sch[1], "circle-opacity": ["interpolate", ["linear"], ["zoom"], 0, 0.5, 4, 0.55, 7, 0.7, 10, 0.8], "circle-pitch-alignment": "map" } });
      });
""" + h[j:]
sub("""  if (map.getLayer("schools")) map.setPaintProperty("schools", "circle-color", P.sch[0]);""", """  UFO.forEach(([id]) => { if (map.getLayer(id)) map.setPaintProperty(id, "circle-color", P.sch[1]); });
  if (map.getLayer("pre")) { map.setPaintProperty("pre", "circle-color", P.sch[2]); map.setPaintProperty("pre", "circle-stroke-color", P.halo); }""")
sub("""function vis(id, on) { if""", """const UFO = [["schools", "ufo_sightings", 0, 2], ["schools2", "ufo_sightings_z2", 2, 4], ["schools4", "ufo_sightings_z4", 4, 6], ["schools6", "ufo_sightings_z6", 6, 24]];
const UFO_AT = "https://welcometoyourgalaxy.github.io/culprits-tiles-more/", UFN = ["coalesce", ["get", "n"], 1], PRE = D.pre || [];
const isUfo = (id) => UFO.some((u) => u[0] === id);
function vis(id, on) { if (id === "schools") { UFO.forEach((u) => { if (map.getLayer(u[0])) map.setLayoutProperty(u[0], "visibility", on ? "visible" : "none"); }); return; } if""")
sub("""  addL({ id: "ba", type: "circle", source: "ba",""", """  map.addSource("pre", { type: "geojson", data: { type: "FeatureCollection", features: PRE.map((p, i) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { i: i } })) } });
  addL({ id: "pre", type: "circle", source: "pre", layout: { visibility: "none" }, paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 3, 4, 4.4, 8, 6], "circle-color": P.sch[2], "circle-opacity": 0.92, "circle-stroke-color": P.halo, "circle-stroke-width": 1, "circle-pitch-alignment": "map" } });
  addL({ id: "ba", type: "circle", source: "ba",""")
a = h.index("function schoolHtml(p) {"); b = h.index("\n}\n", a) + 3
h = h[:a] + """function ufoSum(fs) {
  const seen = new Set(); let n = 0, lo = 9999, hi = 0; const ids = [];
  fs.filter((f) => isUfo(f.layer.id)).forEach((f) => { const p = f.properties, k = f.layer.id + "|" + p.y + "|" + (p.ids || f.geometry.coordinates.map((c) => c.toFixed(2)).join()); if (seen.has(k)) return; seen.add(k);
    n += +p.n || 1; if (+p.y > 0) { lo = Math.min(lo, +p.y); hi = Math.max(hi, +p.y); } if (p.ids) ids.push(...String(p.ids).split(",").filter(Boolean)); });
  return { n: n, yr: hi ? (lo === hi ? String(lo) : lo + " to " + hi) : "undated", ids: Array.from(new Set(ids)) };
}
function ufoHtml(fs) {
  const u = ufoSum(fs);
  return '<b>' + u.n.toLocaleString("en") + (u.n === 1 ? ' sighting report' : ' sighting reports') + ' here</b><br>' + esc(u.yr) + '<br><span class="mute">Source: UFOSINT. ' + (u.ids.length ? 'Click to read them.' : 'Zoom in to separate them.') + '</span>';
}
const yearOf = (y) => y < 0 ? "about " + (-y).toLocaleString("en") + " BCE" : "year " + y;
const PRE_ALT = ["", "ordinary explanation very unlikely", "ordinary explanation unlikely", "ordinary explanation possible", "ordinary explanation likely", "ordinary explanation very likely"];
const PRE_TR = ["", "highly dubious", "questionable", "uncertain", "credible", "well documented"];
function preHtml(i) { const p = PRE[i]; return '<b>' + esc(p[3]) + '</b><br>' + esc(yearOf(p[2])) + '<br><span class="mute">Account from before 1900. Click to read it.</span>'; }
function showPlain(html) { S.sel = null; $("#detBody").innerHTML = '<div class="hp">' + html + '</div>'; $("#det").classList.add("open"); $("#det").scrollTop = 0; navDraw(); }
function openPre(i) {
  const p = PRE[i]; if (!p) return;
  showPlain('<div class="hp-k">Account from before 1900</div><h3>' + esc(p[3]) + '</h3><div class="hp-sub">' + esc(yearOf(p[2])) + ' · ' + (p[8] ? 'first-hand account' : 'later retelling or interpretation') + '</div><div class="hp-desc">' + esc(p[4]) + '</div>' +
    '<div class="hp-h">Possible ordinary explanation</div><div class="hp-desc">' + esc(p[5]) + '</div><div class="hp-desc"><span class="mute">Rated in the archive: source ' + PRE_TR[p[7]] + '; ' + PRE_ALT[p[6]] + '.</span></div>' +
    '<div class="hp-src">' + p[9].map((u) => '<a href="' + esc(u) + '" target="_blank" rel="noopener">' + esc(host(u)) + '</a>').join(" · ") + '</div>');
}
const UFO_PC = {};
function ufoPiece(id) {
  let x = 0x811C9DC5; for (const c of new TextEncoder().encode(String(id))) x = Math.imul(x ^ c, 0x01000193) >>> 0;
  const hh = (x % 256).toString(16).padStart(2, "0");
  if (!UFO_PC[hh]) UFO_PC[hh] = fetch(UFO_AT + "ufosint/pieces/" + hh + ".json.gz").then((r) => { if (!r.ok) throw new Error(r.status); return new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).json(); }).catch((e) => { delete UFO_PC[hh]; throw e; });
  return UFO_PC[hh].then((o) => (o[id] || {}).properties);
}
let UFO_T = 0;
function openUfo(ids, from) {
  const t = ++UFO_T, STEP = 5, end = Math.min(ids.length, from + STEP);
  const head = '<div class="hp-k">Sighting reports · UFOSINT</div><h3>' + ids.length.toLocaleString("en") + (ids.length === 1 ? ' report' : ' reports') + ' at this spot</h3>';
  showPlain(head + '<div class="desc">Reading the records.</div>');
  Promise.all(ids.slice(from, end).map((id) => ufoPiece(id).catch(() => null))).then((rs) => {
    if (t !== UFO_T || !$("#det").classList.contains("open")) return;
    const ok = rs.filter(Boolean);
    let b = '<div class="desc">What people reported, as the source catalogues give it. The same event can be listed more than once.</div>';
    if (!ok.length) b += '<div class="hp-desc">The records could not be read just now.</div>';
    ok.forEach((r) => { const f = [["Shape", r.standardized_shape || r.shape], ["Colour", r.color], ["Duration", r.duration_seconds ? (r.duration_seconds >= 120 ? Math.round(r.duration_seconds / 60) + " minutes" : r.duration_seconds + " seconds") : ""], ["Listed by", [r.source_database, r.upstream_source].filter(Boolean).join(", from ")]].filter((x) => x[1]);
      b += '<div class="hp-h">' + esc(String(r.date_event || r.date_event_raw || "No date").replace("T", ", ")) + ' · ' + esc(r.location_raw_text || r.location_city || "place not named") + '</div><div class="hp-desc">' + f.map((x) => esc(x[0]) + ': ' + esc(x[1])).join("<br>") + (r.location_geocode_src ? '<br><span class="mute">Placed at the town, not the exact spot.</span>' : '') + '</div>'; });
    if (ids.length > STEP) b += '<div class="desc">Reports ' + (from + 1) + ' to ' + end + ' of ' + ids.length.toLocaleString("en") + '</div><div class="btnrow">' + (from ? '<button type="button" class="btn" id="ufoP">Previous</button> ' : '') + (end < ids.length ? '<button type="button" class="btn" id="ufoN">Next</button>' : '') + '</div>';
    showPlain(head + b);
    if ($("#ufoP")) $("#ufoP").addEventListener("click", () => openUfo(ids, Math.max(0, from - STEP))); if ($("#ufoN")) $("#ufoN").addEventListener("click", () => openUfo(ids, end));
  });
}
""" + h[b:]
sub("""vis("ex", S.ex); vis("schools", S.schools);""", """vis("ex", S.ex); vis("schools", STORY.f ? !!SHOWPTS : S.schools); vis("pre", !!S.pre);""")
sub("""function enterSeg(k, ms) {
  TL.seg = k; const s = STORY.steps[k]; lastPaint = "";""", """let SHOWPTS = 0;
function enterSeg(k, ms) {
  TL.seg = k; const s = STORY.steps[k]; lastPaint = ""; SHOWPTS = s.pts || 0; vis("schools", !!SHOWPTS);""")
sub(""""arcs-now", "dots", "ba", "schools"];""", """"arcs-now", "dots", "ba", "pre", "schools", "schools2", "schools4", "schools6"];""")
sub("""else if (f.layer.id === "schools") tip(schoolHtml(p), oe.clientX, oe.clientY);""", """else if (isUfo(f.layer.id)) tip(ufoHtml(fs), oe.clientX, oe.clientY);
    else if (f.layer.id === "pre") tip(preHtml(p.i), oe.clientX, oe.clientY);""")
sub("""    const c = map.queryRenderedFeatures(e.point, { layers: ["cty-fill"] });
    if (c.length) { const nm""", """    const us = map.queryRenderedFeatures(e.point, { layers: ["pre"].concat(UFO.map((u) => u[0])).filter((l) => map.getLayer(l) && map.getLayoutProperty(l, "visibility") !== "none") });
    if (us.length) { if (us[0].layer.id === "pre") return openPre(us[0].properties.i); const u = ufoSum(us); if (u.ids.length) return openUfo(u.ids, 0); }
    const c = map.queryRenderedFeatures(e.point, { layers: ["cty-fill"] });
    if (c.length) { const nm""")
# labels are set again once the camera has settled, until no label from an earlier slide is left in the tiles
sub("""  map.getSource("pins").setData(FC(pins));""", """  const setPins = () => map.getSource("pins").setData(FC(pins)), names = new Set(pins.map((f) => f.properties.n)); setPins();
  let tries = 0; clearTimeout(TL.pinT);
  const again = () => { if (!STORY.f || STORY.steps[TL.seg] !== s || TL.phase === "intro") return;
    if (!map.isMoving()) { const old = map.querySourceFeatures("pins").some((f) => !names.has(f.properties.n)); if (old || !tries) { setPins(); tries++; } else return; }
    if (tries < 12) TL.pinT = setTimeout(again, 600); };
  TL.pinT = setTimeout(again, 600);""")
# the "On the map" box: narrow when opened during the story, and only as wide as its title when folded
sub("body.story-on.leg-view #legBox{display:flex}", """body.story-on.leg-view #legBox{display:flex}
body.story-on.leg-view #rcol:has(#slide){width:min(356px,calc(100vw - 24px))}
#legBox.min{align-self:flex-end;width:auto!important;padding:6px 10px}
#legBox.min .bh{gap:12px;margin:0}""")
# wording
sub("""'<br>' + esc(ESSAYS.length + " long essays" + (GIGA ? " · " + GIGA.total.toLocaleString("en") + " bodies from Wikidata" : ""));""",
    """'<br>' + esc(GIGA.total.toLocaleString("en") + " mapped sighting reports, year 19 to 2023");""")
sub("Find a chapter, an essay, an organisation, a country or a record", "Find a chapter, an organisation, a country or a record")
rsub(r"It starts with the working parts of intellectual property.*?Click a chapter to start there\.", PG.STORYDESC + " Click a chapter to start there.")
ls = h.split("\n"); n0 = len(ls)
ls = [l for l in ls if not l.startswith("""  h += '<div class="psec">Reference Library: '""") and not l.startswith("  h += ESSAYS.map(")]
assert n0 - len(ls) == 2, n0 - len(ls); h = "\n".join(ls)
rsub(r"The largest and most central bodies in intellectual property, and the public bodies, researchers and campaigners the story rests on, each in its headquarters city\.",
     "The government offices, closed programmes, defence bodies, legislatures, science bodies, civilian centres, companies and advocacy groups in the story, each in its home city.")
rsub(r"The treaty bodies, the trade office behind the yearly watch list.*?patent applications\.</div>'", "The active offices, the bodies that hold the sensors and the files, the legislature and adviser with the largest role, the largest closed programmes and civilian centres, and the two companies through which public money and former officials passed.</div>'")
sub("Ticked, the map hides the smaller bodies, such as a regional office, a single collecting society or a campaign group, and leaves every large one.", "Ticked, the map hides the smaller bodies, such as a single committee, a regional group or one company, and leaves every large one.")
sub("""style="background:' + P.sch[0] + '"></span>Offices, societies and other bodies, from Wikidata <span""", """style="background:' + P.sch[1] + '"></span>Sighting reports worldwide, from UFOSINT <span""")
rsub(r"Patent offices, intellectual property organisations, copyright collecting societies.*?in far more detail than others\.</div>';", "Every sighting in the public UFOSINT database that has a position, up to 2023. Wide views add up the reports in each square. Zoom in to separate them, then click a circle to read its reports. The same event can appear more than once, because UFOSINT combines several catalogues.</div>' +\n    '<label class=\"chk\"><input type=\"checkbox\" data-lay=\"pre\"' + (S.pre ? ' checked' : '') + '><span class=\"sw dot\" style=\"background:' + P.sch[2] + '\"></span>Accounts from before 1900 <span class=\"n\" style=\"margin-left:auto\">' + PRE.length + '</span></label>' +\n    '<div class=\"desc\">Historical accounts from about 8000 BCE to 1897, each with a possible ordinary explanation and a rating of its source. Click a point to read it.</div>';")
sub("Being on this map says only that this body is a significant part of the intellectual property system, or of the record about it.", "Being on this map says only that this body is part of the subject, or of the record about it.")
for bad in ["patent", "Patent", "intellectual property", "Wikidata", "royalt", "essay", "IP_DATA"]:
    for m in re.finditer(bad, h):
        ctx = h[max(0, m.start() - 60):m.start() + 60].replace("\n", " ")
        if "UAP_DATA" in h[max(0, m.start() - 200000):m.start()][-30:]: continue
        print("  LEFTOVER:", bad, "|", ctx); break
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, round(len(h.encode("utf-8")) / 1e6, 2), "MB")
