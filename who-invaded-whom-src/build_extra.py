"""Builds extra.json for who_invaded_whom.html: battles (DBpedia + Wikidata), the wars list moved from wars_militaries_weapons.html, and pirate attacks 1993-2020.
Inputs are the query results saved in ../ext (see README). Run: python3 build_extra.py"""
import json, re, os, csv, io, collections, urllib.parse
here = os.path.dirname(os.path.abspath(__file__)); ext = os.path.join(here, "..", "ext")
J = lambda n: json.load(open(os.path.join(ext, n)))
def year_of(s):
    s = str(s).strip(); m = re.match(r"^(-?)0*(\d{1,4})-\d\d-\d\d", s)
    if m: return -int(m.group(2)) if m.group(1) else int(m.group(2))
    return None
def year_text(s):
    s = str(s); bc = re.search(r"\b(BC|BCE)\b", s)
    m = re.search(r"\b(\d{3,4})\b", s) or (re.search(r"\b(\d{1,4})\b", s) if bc else None)
    if not m: return None
    y = int(m.group(1));
    if y > 2026: return None
    return -y if bc else y
res_name = lambda u: urllib.parse.unquote(u.rsplit("/", 1)[1]).replace("_", " ")
# ---- DBpedia
B = {}
for r in J("d_core.json"):
    if r["b"] in B: continue
    try: lat, lng = float(r["lat"]), float(r["lng"])
    except ValueError: continue
    B[r["b"]] = {"lat": lat, "lng": lng, "name": r.get("l") or res_name(r["b"]), "wiki": res_name(r["b"]), "ys": [], "res": None, "war": [], "sides": [], "src": 1}
for r in J("d_date.json"):
    y = year_of(r["date"])
    if y is not None and r["b"] in B: B[r["b"]]["ys"].append(y)
for r in J("d_pdate.json"):
    b = B.get(r["b"])
    if b is not None and not b["ys"]:
        y = year_of(r["pd"]);
        if y is None: y = year_text(r["pd"])
        if y is not None: b.setdefault("ys2", []).append(y)
for r in J("d_res.json"):
    b = B.get(r["b"])
    if b is not None and b["res"] is None and not r["res"].startswith("http"): b["res"] = r["res"][:140]
for r in J("d_part.json"):
    b = B.get(r["b"])
    if b is not None: b["war"].append(r.get("wl") or res_name(r["w"]))
for r in J("d_comb.json"):
    b = B.get(r["b"])
    if b is not None:
        c = res_name(r["c"]) if r["c"].startswith("http://dbpedia.org/resource/") else r["c"]
        c = re.sub(r"\s+", " ", c).strip()
        if c and len(c) < 80 and c not in b["sides"]: b["sides"].append(c)
# ---- Wikidata
W = {}
for r in J("battles.json")["results"]["bindings"]:
    q = r["b"]["value"]; m = re.match(r"Point\(([-\d.eE]+) ([-\d.eE]+)\)", r["coord"]["value"])
    if not m: continue
    w = W.setdefault(q, {"lat": float(m.group(2)), "lng": float(m.group(1)), "name": None, "wiki": None, "ys": [], "war": [], "res": None, "sides": [], "src": 2})
    if "l" in r: w["name"] = r["l"]["value"]
    if "art" in r: w["wiki"] = urllib.parse.unquote(r["art"]["value"].rsplit("/", 1)[1]).replace("_", " ")
    for k in ("date", "start", "end"):
        if k in r:
            y = year_of(r[k]["value"])
            if y is not None: w["ys"].append(y)
    if "wl" in r and r["wl"]["value"] not in w["war"]: w["war"].append(r["wl"]["value"])
by_wiki = {b["wiki"]: b for b in B.values()}
# DBpedia's result, sides and parent war for conflicts it has no coordinates for (Wikidata supplies the place)
AX = {}
def ax(u): return AX.setdefault(res_name(u), {"res": None, "war": [], "sides": []})
for r in J("a_res.json"):
    x = ax(r["b"])
    if x["res"] is None and not r["res"].startswith("http"): x["res"] = r["res"][:140]
for r in J("a_part.json"):
    x = ax(r["b"]); w = r.get("wl") or res_name(r["w"])
    if w not in x["war"]: x["war"].append(w)
for r in J("a_comb.json"):
    c = res_name(r["c"]) if r["c"].startswith("http://dbpedia.org/resource/") else r["c"]; c = re.sub(r"\s+", " ", c).strip(); x = ax(r["b"])
    if c and len(c) < 80 and c not in x["sides"]: x["sides"].append(c)
added = merged = noname = 0
for q, w in W.items():
    if w["wiki"] and w["wiki"] in by_wiki:
        b = by_wiki[w["wiki"]]; b["src"] = 3; merged += 1
        if not b["ys"] and w["ys"]: b["ys"] = w["ys"]
        for x in w["war"]:
            if x not in b["war"]: b["war"].append(x)
        continue
    if not w["name"]: w["name"] = w["wiki"]
    if not w["name"]: noname += 1; continue
    x = AX.get(w["wiki"] or "")
    if x:
        w["res"] = x["res"]; w["sides"] = x["sides"]; w["src"] = 3
        for n in x["war"]:
            if n not in w["war"]: w["war"].append(n)
    B["wd:" + q] = w; added += 1
rows = []; nodate = 0
for b in B.values():
    ys = b["ys"] or b.get("ys2") or []
    if not ys: nodate += 1; continue
    if not (-90 <= b["lat"] <= 90 and -180 <= b["lng"] <= 180): continue
    y0, y1 = min(ys), max(ys)
    if y1 - y0 > 150: y1 = y0
    war = [x for i, x in enumerate(b["war"]) if x and b["war"].index(x) == i][:3]
    rows.append([round(b["lng"], 2), round(b["lat"], 2), y0, y1, b["name"], "; ".join(war), b["res"] or "", " / ".join(b["sides"][:6]), "" if b["wiki"] == b["name"] else (b["wiki"] or 0), b["src"]])
rows.sort(key=lambda r: (r[2], r[4]))
print("battles: dbpedia", len(by_wiki), "wikidata", len(W), "in both", merged, "wikidata only", added, "no date (left out)", nodate, "no name", noname, "kept", len(rows))
# ---- wars list, as it stood on wars_militaries_weapons.html
src = open(os.path.join(ext, "wars_line.txt"), encoding="utf8").read()
WJ = json.loads(src[src.index("{"):src.rindex("}") + 1])
wars = []
for w in WJ["wars"]:
    y0 = int(float(w["y0"])) if w.get("y0") not in (None, "") else None
    y1 = int(float(w["y1"])) if w.get("y1") not in (None, "") else None
    wars.append({"n": w["n"], "u": w.get("url"), "date": w.get("date"), "y0": y0, "y1": y1, "deaths": w.get("deaths"), "dlo": w.get("dlo"), "dhi": w.get("dhi"), "share": w.get("share"), "comb": w.get("comb"), "loc": w.get("loc"), "ext": w.get("ext"), "refs": w.get("refs"), "lat": w.get("lat"), "lon": w.get("lon"), "dotHow": w.get("dotHow"), "rangeHow": w.get("rangeHow"), "iso": w.get("iso")})
print("wars", len(wars), "read", WJ.get("read"))
# ---- pirate attacks
pir = []
p = os.path.join(ext, "pir", "data", "csv", "pirate_attacks.csv")
for r in csv.DictReader(io.open(p, encoding="utf8")):
    try: lng, lat = float(r["longitude"]), float(r["latitude"])
    except ValueError: continue
    y = int(r["date"][:4]); t = {"Attempted": 1, "Boarding": 2, "Boarded": 2, "Hijacked": 3}.get(r.get("attack_type", ""), 0)
    pir.append([round(lng, 2), round(lat, 2), r["date"], t, r.get("vessel_name") if r.get("vessel_name") not in ("NA", None) else "", r.get("vessel_type") if r.get("vessel_type") not in ("NA", None) else "", ("" if r.get("location_description") in ("NA", None) else r["location_description"])[:120], ("" if r.get("attack_description") in ("NA", None) else r["attack_description"])[:420], r.get("nearest_country", "")])
pir.sort(key=lambda r: r[2])
print("pirate attacks", len(pir), collections.Counter(r[3] for r in pir))
# round eighty-three: repairs to what the sources give, kept in mvaudit/source_fixes.py so a rebuild carries them
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "mvaudit"))
import source_fixes
print("battle years repaired:", source_fixes.fix_battles(rows, setyears=lambda r, a, b: (r.__setitem__(2, a), r.__setitem__(3, b))))

out = {"pop": J("pop_world.json"), "battlesNoDate": nodate, "battles": rows, "wars": wars, "warsRead": WJ.get("read"), "pirates": pir}
s = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
open(os.path.join(here, "extra.json"), "w", encoding="utf8").write(s); print("extra.json", round(len(s.encode()) / 1e6, 2), "MB")
