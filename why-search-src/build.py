# -*- coding: utf-8 -*-
"""Validates the Why search library and records, then writes ../why_search.html.
Run:  python3 build.py        (from any folder; paths are relative to this file)
Exit code 1 and a list of problems if anything fails the Standing brief rules."""
import json, os, sys, glob, re, html, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "library")
REC = os.path.join(HERE, "records")
OUT = os.path.join(os.path.dirname(HERE), "why_search.html")

LEVELS = {"international", "national", "state-province", "county-district", "city-municipal", "school-special district", "not government"}
BRANCHES = {"legislative", "executive", "judicial", "agency-regulator", "police-prosecution", "military-intelligence", "not government"}
TONES = {"positive", "neutral", "negative"}
LEGALITY = {"legal", "grey", "illegal", "unproven"}
PRECISION = {"address", "city", "region", "country"}
SOURCE_TYPES = {"court", "regulator", "government", "study", "investigative report",
                "news report", "company filing", "law firm summary", "fact check"}
FLOW_WHAT = {"money", "ownership", "land", "goods", "people", "influence", "data"}
ISO3 = re.compile(r"^[A-Z]{3}$")

problems = []
def bad(where, msg): problems.append(f"{where}: {msg}")

def need(obj, keys, where):
    for k in keys:
        if k not in obj or obj[k] in (None, "", []):
            bad(where, f"missing {k}")

def coord(lat, lon, where):
    if not isinstance(lat, (int, float)) or not isinstance(lon, (int, float)) or not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
        bad(where, f"bad coordinates {lat},{lon}")

meta = json.load(open(os.path.join(LIB, "_meta.json"), encoding="utf-8"))
domains = []
for d in meta["domains"]:
    f = json.load(open(os.path.join(LIB, d["file"]), encoding="utf-8"))
    if f["domain"] != d["letter"]:
        bad(d["file"], "domain letter does not match _meta.json")
    domains.append((d, f["situations"]))

ids, numbers, rids = set(), set(), set()
all_sits = [s for _, sits in domains for s in sits]
for s in all_sits:
    w = s.get("id", "?")
    need(s, ["id", "number", "domain", "title", "question"], w)
    if s["id"] in ids: bad(w, "duplicate situation id")
    if s["number"] in numbers: bad(w, "duplicate number")
    ids.add(s["id"]); numbers.add(s["number"])
for s in all_sits:
    w = s["id"]
    for r in s.get("related", []):
        if r not in ids: bad(w, f"related id {r} not in library")
    if s.get("status") != "built":
        continue
    need(s, ["plain_summary", "search_phrases", "actors", "typical_branches", "typical_levels", "reasons"], w)
    if len(s.get("search_phrases", [])) < 15: bad(w, "fewer than 15 search phrases")
    for b in s.get("typical_branches", []):
        if b not in BRANCHES: bad(w, f"unknown branch {b}")
    for l in s.get("typical_levels", []):
        if l not in LEVELS: bad(w, f"unknown level {l}")
    for r in s.get("reasons", []):
        rw = r.get("id", w + "-?")
        need(r, ["id", "band", "tone", "legality", "short", "reason", "how_it_works", "cases", "signs"], rw)
        if len(r.get("short", "")) > 80: bad(rw, "short label is over 80 characters")
        if r.get("id") in rids: bad(rw, "duplicate reason id")
        rids.add(r.get("id"))
        if r.get("band") not in (1, 2, 3, 4, 5): bad(rw, "band must be 1-5")
        if r.get("tone") not in TONES: bad(rw, f"unknown tone {r.get('tone')}")
        if r.get("legality") not in LEGALITY: bad(rw, f"unknown legality {r.get('legality')}")
        if r.get("band") == 5 and not r.get("rules_out"): bad(rw, "band 5 needs rules_out")
        for lc in r.get("legality_by_country", []):
            need(lc, ["country", "status", "source_url"], rw + " legality_by_country")
            if not ISO3.match(lc.get("country", "")): bad(rw, "legality_by_country country must be ISO3")
        if not any(c.get("source_url") for c in r.get("cases", [])): bad(rw, "no case with a source_url")
        for i, c in enumerate(r.get("cases", [])):
            cw = f"{rw} case {i+1}"
            # year may be null when the source page carries no date
            need(c, ["name", "country", "place", "place_precision", "level", "branch", "actor_type",
                     "what_happened", "outcome", "source_title", "source_url", "source_type", "accessed"], cw)
            if not ISO3.match(str(c.get("country", ""))): bad(cw, "country must be ISO3")
            if c.get("level") not in LEVELS: bad(cw, f"unknown level {c.get('level')}")
            if c.get("branch") not in BRANCHES: bad(cw, f"unknown branch {c.get('branch')}")
            if c.get("place_precision") not in PRECISION: bad(cw, f"unknown place_precision {c.get('place_precision')}")
            if c.get("source_type") not in SOURCE_TYPES: bad(cw, f"unknown source_type {c.get('source_type')}")
            coord(c.get("lat"), c.get("lon"), cw)
            for j, f in enumerate(c.get("flows", [])):
                fw = f"{cw} flow {j+1}"
                need(f, ["from_place", "to_place", "what_moved", "amount", "source_url"], fw)
                if f.get("what_moved") not in FLOW_WHAT: bad(fw, f"unknown what_moved {f.get('what_moved')}")
                coord(f.get("from_lat"), f.get("from_lon"), fw); coord(f.get("to_lat"), f.get("to_lon"), fw)

# records
records = {}
for p in sorted(glob.glob(os.path.join(REC, "*.json"))):
    r = json.load(open(p, encoding="utf-8"))
    w = os.path.basename(p)
    need(r, ["country", "name", "records"], w)
    if w != r.get("country", "") + ".json": bad(w, "file name must match country")
    for x in r.get("records", []):
        need(x, ["id", "title", "what_it_shows", "url", "level", "situations"], w + " " + x.get("id", "?"))
        for sid in x.get("situations", []):
            if sid not in ids: bad(w, f"record {x.get('id')} names unknown situation {sid}")
    records[r["country"]] = r
case_countries = {c["country"] for s in all_sits if s.get("status") == "built" for r in s["reasons"] for c in r["cases"]}
missing = sorted(case_countries - set(records))
if missing:
    print("note: no records file yet for " + ", ".join(missing))

if problems:
    print(f"FAILED: {len(problems)} problem(s)")
    for p in problems: print("  - " + p)
    sys.exit(1)

# ------------------------------------------------------------------ page
# The page is page.html with four parts dropped in: the title, the shared basemap module
# (taken from ../finance.html at build time, so this tool follows the other maps), search.js and the data.
TITLE = meta.get("public_name") or "Why search"
fin = open(os.path.join(os.path.dirname(HERE), "finance.html"), encoding="utf-8").read()
a = fin.index("/* Culprits basemaps"); b = fin.index("</script>", fin.index("window.CulpritsBasemaps =", a))
basemaps = fin[a:b].strip()
assert "function create(" in basemaps and basemaps.endswith("})();"), "basemap module not found in finance.html"

def slim(s):
    if s.get("status") != "built":
        return {"id": s["id"], "number": s["number"], "domain": s["domain"], "title": s["title"], "question": s["question"], "status": "stub", "search_phrases": s.get("search_phrases") or []}
    keep = ("id", "number", "domain", "title", "question", "status", "plain_summary", "search_phrases", "actors", "typical_branches", "typical_levels", "reasons", "related")
    return {k: s[k] for k in keep if k in s}
data = {
    "title": TITLE,
    "bands": meta["bands"], "domains": meta["domains"], "levels": meta["levels"], "branches": meta["branches"],
    "sits": [slim(s) for s in all_sits],
    "records": {k: {"name": v["name"], "records": v["records"], "notes": v.get("notes", "")} for k, v in records.items()},
    "countries": json.load(open(os.path.join(HERE, "countries.json"), encoding="utf-8")),
}
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
page = open(os.path.join(HERE, "page.html"), encoding="utf-8").read()
for key, val in (("__TITLE__", html.escape(TITLE)), ("__BASEMAPS__", basemaps),
                 ("__SEARCH__", open(os.path.join(HERE, "search.js"), encoding="utf-8").read()), ("__DATA__", blob)):
    assert key in page, key
    page = page.replace(key, val)
open(OUT, "w", encoding="utf-8").write(page)
n_built = sum(1 for s in all_sits if s.get("status") == "built")
print(f"OK: {len(all_sits)} situations ({n_built} built), {len(rids)} reasons, {len(records)} records files -> {OUT}")
