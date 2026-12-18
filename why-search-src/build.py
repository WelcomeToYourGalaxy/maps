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
    need(s, ["id", "number", "domain", "title"], w)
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
        need(r, ["id", "band", "tone", "legality", "reason", "how_it_works", "cases", "signs"], rw)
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
            need(c, ["name", "year", "country", "place", "place_precision", "level", "branch", "actor_type",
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

# ------------------------------------------------------------------ page (bare list; Round 2 builds the map)
BAND = {1: "Ordinary", 2: "Strategic but legal", 3: "Legal but harmful", 4: "Illegal", 5: "Speculative"}
E = html.escape
out = []
for d, sits in domains:
    out.append(f'<section><h2>{E(d["letter"])}. {E(d["name"])}</h2><ol start="{d["first"]}">')
    for s in sits:
        terms = " ".join([s["title"]] + s.get("search_phrases", [])).lower()
        if s.get("status") != "built":
            out.append(f'<li class="sit stub" data-q="{E(terms)}">{E(s["title"])}</li>')
            continue
        body = [f'<p class="sum">{E(s["plain_summary"])}</p>']
        for b in (1, 2, 3, 4, 5):
            rs = [r for r in s["reasons"] if r["band"] == b]
            if not rs: continue
            body.append(f'<h4 class="b{b}">{b}. {BAND[b]}</h4>')
            for r in rs:
                cs = "".join(
                    f'<li><b>{E(c["name"])}</b> ({c["year"]}, {E(c["place"])}, {E(c["country"])}). {E(c["what_happened"])} '
                    f'<i>Outcome: {E(c["outcome"])}</i> <a href="{E(c["source_url"])}" target="_blank" rel="noopener">{E(c["source_title"])}</a></li>'
                    for c in r["cases"])
                ro = ("<p class='ro'>What would confirm or rule it out: " + E("; ".join(r["rules_out"])) + "</p>") if r.get("rules_out") else ""
                body.append(f'<div class="r"><p><b>{E(r["reason"])}</b> {E(r["how_it_works"])}</p><ul>{cs}</ul>'
                            f'<p class="signs">Signs: {E("; ".join(r["signs"]))}</p>{ro}</div>')
        out.append(f'<li class="sit built" data-q="{E(terms)}"><details><summary>{E(s["title"])}</summary>{"".join(body)}</details></li>')
    out.append("</ol></section>")

n_built = sum(1 for s in all_sits if s.get("status") == "built")
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Why search (draft list)</title>
<style>
body{{font:16px/1.5 Georgia,serif;background:#f3efe6;color:#2f2a24;margin:0;padding:1rem 1.2rem;max-width:60rem}}
h1{{font-weight:normal;margin:.2rem 0}} h2{{font-size:1.1rem;border-bottom:1px solid #b9ad97;margin-top:1.6rem}}
input{{font:inherit;padding:.4rem .6rem;width:100%;max-width:30rem;border:1px solid #8c7f6a;background:#fbf9f4}}
.stub{{color:#7a6f60}} summary{{cursor:pointer;font-weight:bold;color:#3d4f3a}}
.r{{border-left:3px solid #b9ad97;padding-left:.7rem;margin:.6rem 0}} .signs,.ro{{font-size:.9rem;color:#5a5044}}
h4{{margin:.8rem 0 .2rem}} .b1{{color:#5b6b52}} .b2{{color:#4f6474}} .b3{{color:#7a5c48}} .b4{{color:#7b3f3a}} .b5{{color:#5e5470}}
a{{color:#3d5a6c}} .hide{{display:none}}
</style></head><body>
<h1>Why search</h1><p>Draft list: {len(all_sits)} situations, {n_built} built. The map version comes next.</p>
<input id="q" type="search" placeholder="Type what you see, e.g. company buying houses">
{"".join(out)}
<script>
document.getElementById('q').addEventListener('input',function(e){{
 var w=e.target.value.toLowerCase().split(/\\s+/).filter(Boolean);
 document.querySelectorAll('.sit').forEach(function(li){{var t=li.dataset.q;li.classList.toggle('hide',w.length&&!w.every(function(x){{return t.indexOf(x)>=0}}))}});
}});
</script>
</body></html>
"""
open(OUT, "w", encoding="utf-8").write(page)
print(f"OK: {len(all_sits)} situations ({n_built} built), {len(rids)} reasons, {len(records)} records files -> {OUT}")
