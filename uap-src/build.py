# -*- coding: utf-8 -*-
"""Builds ../uap.html, the raw map. Run: python3 build.py [out.html]
The basemap and pmtiles code is copied from ../intellectual_property.html, which carries the shared version."""
import gzip, json, os, re, sys, base64
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; sys.path.insert(0, HERE)
import entries as X
rd = lambda p: open(p, encoding="utf-8").read()
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE + "../uap.html"
TITLE = "Nothing to See Here"
LEDE = "The entire UFO industry on one map. It covers the government offices, secret programmes, armed forces, scientists, volunteers, companies, media and public figures of 71 countries, and every sighting report that can be placed."
scripts = re.findall(r"<script>.*?</script>", rd(HERE + "../intellectual_property.html"), flags=re.S)
def one(mark):
    m = [s for s in scripts if mark in s]; assert len(m) == 1, (mark, len(m)); return m[0]
libs = [one("var pmtiles="), one("window.CulpritsBasemaps = {")]
plate = '<script>window.PLATE_IMG = "data:image/webp;base64,' + base64.b64encode(open(HERE + "plate.webp", "rb").read()).decode() + '";</script>'
U = json.load(open(HERE + "data/ufosint_counts.json")); PRE = json.load(open(HERE + "data/pre1900.json"))
WAR = json.load(open(HERE + "data/wargov.json"))               # cases in the files published at war.gov, from wargov.py
for c in WAR["at"]: assert -90 < c[0] < 90 and c[0] and c[3] and c[4] and c[7] and all(d[1].startswith("https://") for d in c[7]), c[3]
kinds = {k[0] for k in X.KINDS}; roles = {r[0] for r in X.ROLES}
for q in X.E:
    assert q["t"] in kinds and set(q["role"]) <= roles and q["src"], q["k"]
    assert -90 < q["lat"] < 90 and -180 < q["lng"] < 180 and (q["z"] is None or q["a"] is None or q["z"] >= q["a"]), q["k"]
    for l in q["files"] + q["src"]: assert l[1].startswith("http"), (q["k"], l)
assert len({q["k"] for q in X.E}) == len(X.E)
assert len({q["c"] for q in X.E} - {"International"}) == int(re.search(r"of (\d+) countries", LEDE).group(1))
assert {c[0] for c in json.load(open(HERE + "data/official.json"))} == {q["c"] for q in X.E if q["t"] == "gov"}, "run official.py"
LATE = json.load(open(HERE + "data/recent.json"))             # April 2023 on, from recent.py
PL = json.load(open(HERE + "data/places.json")); MAPPED = PL["drawn"]; BD = json.load(open(HERE + "data/border.json"))
pack = lambda o: base64.b64encode(gzip.compress(json.dumps(o, separators=(",", ":")).encode(), 9, mtime=0)).decode()
old = sum(v for y, v in U["entries_by_year"].items() if int(y) < 1900)
RT = json.load(open(HERE + "data/rates.json")); RT["by"] = json.load(open(HERE + "data/ratesby.json"))   # the same reports counted by kind
# hidden programmes that studied reports. The rest hid something else, such as a spy balloon.
STUDY = ["aawsap", "robertson", "inst22", "condign", "fswp", "prato"]; assert set(STUDY) <= {q["k"] for q in X.E}
import levels, parents, prose, where, figures, checked, latest; levels.add(X.E); where.add(X.E, json.load(open(HERE + "data/centres.json"))); parents.add(X.E); prose.add(X.E); figures.add(X.E); checked.add(X.E); latest.add(X.E)
import scores; scores.add(X.E)
import connect, sorts; TIES = connect.links(X.E); TY = json.load(open(HERE + "data/types.json")); USO = json.load(open(HERE + "data/uso.json"))
for r in USO["at"]: assert r[6] in "ioub" and r[7] and r[8] in USO["src"] and (r[3] is None or (-90 < r[3] < 90 and -180 <= r[4] <= 180)), r
import hand
for s_, i, *_, t in hand.add(): {"pre": PRE, "uso": USO["at"], "war": WAR["at"]}[s_][i].append(" ".join(sorted(t)))      # the types each of these was sorted into
MORE = len(PRE) + sum(r[8] == "b" for r in USO["at"]); MOREAT = len(PRE) + sum(r[8] == "b" and r[3] is not None for r in USO["at"]) - len(hand.TWICE)
for q in X.E:
    if q.get("tx"): q["d"] = ""          # the box shows tx
data = {"ties": TIES, "tiek": connect.KINDS, "types": sorts.add(TY), "typeg": sorts.GROUPS, "sorted": [TY["sorted"], TY["drawn"]], "uso": USO, "official": json.load(open(HERE + "data/official.json")), "start": 1933, "study": STUDY, "kinds": X.KINDS, "roles": X.ROLES, "levels": levels.LEVELS, "e": X.E, "pre": PRE, "war": WAR, "money": X.MONEY, "people": X.PEOPLE,
        "stats": {"area": RT["area"], "entries": U["entries"] + LATE["nuforc"] + LATE["geipan"] + WAR["n"] - WAR["near"] + MORE - len(hand.TWICE), "mapped": MAPPED + LATE["n"] + WAR["n"] - WAR["near"] + MOREAT, "open": len({q["c"] for q in X.E if q["t"] == "gov"})}}
n = lambda v: format(v, ",")
method = rd(HERE + "method.html")
BOD = [q for q in X.E if q["t"] != "per"]
for a, b in {"BUILT": "2 January 2027", "TIES": n(len(TIES)), "SORTED": n(TY["sorted"]), "DRAWN": n(TY["drawn"]), "SORTP": str(round(TY["sorted"] / TY["drawn"] * 100)), "BODIES": str(len(BOD)), "HAVEN": str(sum(bool(q["ppl"]) for q in BOD)), "NOYEAR": str(sum(q["a"] is None for q in BOD)), "ENTRIES": n(U["entries"]), "MAPPED": n(MAPPED), "NOPOS": n(U["entries"] - MAPPED), **{k.upper(): n(v) for k, v in PL.items() if k not in ("drawn", "why")}, **{"B" + str(i): n(BD[k][2]) for i, k in enumerate(["MEX USA border", "MEX MEX border", "MEX USA all", "MEX MEX all", "CAN USA border", "CAN CAN border", "CAN USA all", "CAN CAN all"])}, **{"AT" + c.upper(): str(sum(q["at"] == c for q in X.E)) for c in "bhvcn"}, "WARN": str(WAR["n"]), "WARF": str(WAR["files"]), "WARD": str(WAR["near"]), "JUDGED": str(RT["judged"]), "SHARED": n(RT["shared"]), "NUF": n(LATE["nuforc"]), "GEI": n(LATE["geipan"]), "LATE": n(LATE["n"]), "CASHN": str(sum(q["cash"] is not None for q in X.E)), "SIZEN": str(sum(q["sz"] is not None for q in X.E)), "COUNTRIES": str(len({q["c"] for q in X.E} - {"International"})), "OLD": n(old), "PRE": n(len(PRE)), "AREA": n(RT["area"]), "USED": n(RT["reports"]), "SEA": n(RT["sea"]), "DROP": n(RT["dropped"]), "RATE": str(round(RT["perM"][0])), "CONN": str(round(RT["connected"] * 100))}.items(): method = method.replace("@@" + a + "@@", b)
h = rd(HERE + "page.html"); assert "@@" not in method
for a, b in {"TITLE": TITLE, "LEDE": LEDE, "METHOD": method, "APP": rd(HERE + "app.js"), "DATA": json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"), "RATES": pack(RT), "LATE": pack(LATE["at"]), "LIBS": plate + "\n" + "\n".join(libs)}.items():
    h = h.replace("@@" + a + "@@", b)
open(OUT, "w", encoding="utf-8").write(h); print("wrote", OUT, round(len(h) / 1e6, 2), "MB,", len(X.E), "entries")
