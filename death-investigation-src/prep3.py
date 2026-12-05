# -*- coding: utf-8 -*-
"""Round-5 data. Reads the downloads in RAW and writes data/extra2.json (embedded in the page) and
../death_investigation_areas.json (homicide by area, loaded only when its layer is switched on).
Run: python3 prep3.py RAW_DIR HOMICIDE_UPLOAD_DIR TEMPLATE_HTML"""
import json, csv, re, sys, os, html, glob, subprocess, urllib.parse, urllib.request, time
RAW, HOM, TPL = sys.argv[1].rstrip("/") + "/", sys.argv[2].rstrip("/") + "/", sys.argv[3]
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
out = {}
h = open(TPL, encoding="utf-8").read(); a = h.index("window.RELIGION_DATA = ") + 23; old = json.loads(h[a:h.index("\n", a)].rstrip(";"))
NAME2ISO = {n: v["iso"] for n, v in old["cty"].items()}; ISOS = set(NAME2ISO.values())

# ---- OpenStreetMap, through the QLever planet endpoint: funeral directors, funeral halls, crematoria, mortuaries
def osm(fn):
    rows = []
    for r in csv.reader(open(RAW + fn, encoding="utf-8"), delimiter="\t", quotechar=None):
        if len(r) < 3 or not r[0].startswith("<"): continue
        m = re.search(r"POINT\(([-0-9.eE]+) ([-0-9.eE]+)\)", r[2])
        if not m: continue
        nm = r[1].strip(); nm = re.sub(r'^"(.*)"(@[\w-]+)?$', r"\1", nm).replace('\\"', '"')
        rows.append([round(float(m.group(1)), 4), round(float(m.group(2)), 4), nm[:90]])
    return rows
fun = []
for fn, kind in [("osm_funeral.tsv", 0), ("osm_fhall.tsv", 1), ("osm_crem.tsv", 2)]:
    rs = osm(fn); print(fn, len(rs)); fun += [[r[0], r[1], r[2], kind] for r in rs]
out["fun"] = fun; out["fun_kinds"] = ["Funeral director", "Funeral hall", "Crematorium"]
out["fun_n"] = [sum(1 for f in fun if f[3] == k) for k in range(3)]
mort = osm("osm_mort.tsv"); print("mortuaries", len(mort))

# ---- Wikidata search hits with coordinates
DEATH = ["medical examiner", "coroner", "forensic medicine", "legal medicine", "medicina legal", "Rechtsmedizin", "médecine légale", "medicina forense", "Instituto de Medicina Legal", "судебно-медицинской экспертизы", "morgue"]
LABT = ["forensic science laboratory", "forensic institute", "forensic laboratory", "crime laboratory", "Forensic Science Service"]
seen = {}; 
for r in csv.reader(open(RAW + "wd_hits.tsv", encoding="utf-8"), delimiter="\t", quotechar=None):
    if len(r) < 4: continue
    q = r[1].strip("<>").rsplit("/", 1)[-1]; m = re.search(r"Point\(([-0-9.eE]+) ([-0-9.eE]+)\)", r[3])
    if not m: continue
    nm = re.sub(r'^"(.*)"(@[\w-]+)?$', r"\1", r[2].strip())
    if re.fullmatch(r"Q\d+", nm): nm = ""
    grp = "d" if r[0] in DEATH else "l"
    if q in seen and seen[q][3] == "d": continue
    seen[q] = [round(float(m.group(1)), 4), round(float(m.group(2)), 4), nm[:90], grp, q]
wd_d = [v for v in seen.values() if v[3] == "d"]; wd_l = [v for v in seen.values() if v[3] == "l"]
print("wikidata death offices", len(wd_d), "labs", len(wd_l))
out["off"] = [[m_[0], m_[1], m_[2], 0] for m_ in mort] + [[v[0], v[1], v[2], 1] for v in wd_d]
out["off_kinds"] = ["Mortuary (OpenStreetMap)", "Coroner, medical examiner, forensic medicine institute or morgue (Wikidata)"]
out["off_n"] = [len(mort), len(wd_d)]

# ---- ENFSI members, placed at their city through Wikidata
eh = open(RAW + "enfsi.html", encoding="utf-8").read(); i0 = eh.index("Memberlist"); i1 = eh.find("Honorary members", i0 + 20)
seg = eh[i0:] if i1 < 0 else eh[i0:]
enf = []; cur = None
for m in re.finditer(r"<h3>(.*?)</h3>|<a href=\"(https://enfsi\.eu/member/[^\"]+)\">(.*?)</a>", seg, flags=re.S):
    if m.group(1) is not None: cur = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
    elif cur: enf.append([cur, html.unescape(re.sub(r"<[^>]+>", "", m.group(3))).strip(), m.group(2)])
print("enfsi", len(enf), len({e[0] for e in enf}))
cache = json.load(open(RAW + "geo_enfsi.json")) if os.path.exists(RAW + "geo_enfsi.json") else {}
def wd(q):
    u = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "WTYG-maps-research/1.0 (welcometoyourgalaxy.com)"}), timeout=60))["results"]["bindings"]
CFIX = {"Bosnia-Herzegovina": "Bosnia and Herzegovina", "Czech Republic": "Czech Republic", "The Netherlands": "Netherlands", "Republic of North Macedonia": "North Macedonia", "Republic of Moldova": "Moldova", "Slovak Republic": "Slovakia", "Russian Federation": "Russia", "Türkiye": "Turkey", "UK": "United Kingdom"}
for c, nm, u in enf:
    city = nm.rsplit(",", 1)[-1].strip() if "," in nm else ""
    city = re.sub(r"\s*\(.*?\)", "", city)
    k = c + "|" + city
    if k in cache or not city: continue
    cc = CFIX.get(c, c)
    try:
        rs = wd('SELECT ?xy ?pop WHERE { ?c rdfs:label "%s"@en ; wdt:P625 ?xy ; wdt:P17 ?k . ?k rdfs:label "%s"@en . OPTIONAL { ?c wdt:P1082 ?pop } } ORDER BY DESC(?pop) LIMIT 1' % (city.replace('"', ""), cc))
        m = re.search(r"Point\(([-0-9.]+) ([-0-9.]+)\)", rs[0]["xy"]["value"]) if rs else None
        cache[k] = [round(float(m.group(1)), 3), round(float(m.group(2)), 3)] if m else None
    except Exception as e: print("  geocode failed", k, e); cache[k] = None
    time.sleep(1.2)
json.dump(cache, open(RAW + "geo_enfsi.json", "w"))
# members whose page entry names no city Wikidata could match: placed by hand at the city of their headquarters
HAND = {"Instituti i Policisë Shkencore": [19.82, 41.33], "Forensic Sciences Institute of the French Gendamerie": [2.07, 49.04], "Forensic-Criminalistic Department (FCD)": [44.79, 41.72],
        "Forensic Science Service under the Police Department": [25.28, 54.69], "Malta Police Forensic Science Laboratory": [14.51, 35.89], "Institute of Forensic Research (IFR)": [19.94, 50.06],
        "Forensic Science Laboratory, Portugal": [-9.14, 38.72], "Forensic and Judicial Expertise Centre": [28.86, 47.01], "Zurich Forensic Science Institute": [8.54, 47.38],
        "National Scientific Centre": [36.23, 49.99], "The Ukrainian scientific and research Institute": [30.52, 50.45], "Eurofins Forensic Services": [-0.33, 51.42]}
labs2 = []; miss = []
for c, nm, u in enf:
    city = re.sub(r"\s*\(.*?\)", "", nm.rsplit(",", 1)[-1].strip()) if "," in nm else ""
    xy = cache.get(c + "|" + city) or next((v for k, v in HAND.items() if nm.startswith(k)), None)
    if xy: labs2.append([xy[0], xy[1], nm, c + "|ENFSI member"])
    else: miss.append(c + ": " + nm)
print("enfsi placed", len(labs2), "not placed", miss)
out["enfsi"] = labs2; out["enfsi_total"] = len(enf); out["enfsi_countries"] = len({e[0] for e in enf}); out["enfsi_miss"] = miss
out["wdlabs"] = [[v[0], v[1], v[2] or "No English name in Wikidata", "|Wikidata"] for v in wd_l]

# ---- country series
import openpyxl
ws = openpyxl.load_workbook(RAW + "wjp.xlsx", read_only=True)["WJP ROL Index 2025 Scores"]; rows = list(ws.iter_rows(values_only=True))
codes = next(r for r in rows if r[0] == "Country Code")
def wjp(prefix):
    r = next(r for r in rows if str(r[0]).startswith(prefix)); return {codes[i]: [round(float(r[i]), 2), 2025] for i in range(1, len(r)) if codes[i] in ISOS and r[i] is not None}
out["wjp85"] = wjp("8.5 "); out["wjp23"] = wjp("2.3 "); out["wjp21"] = wjp("2.1 "); out["wjp81"] = wjp("8.1 ")
out["wjp_labels"] = {p: str(next(r for r in rows if str(r[0]).startswith(p + " "))[0]) for p in ["8.5", "2.3", "2.1", "8.1"]}
print("wjp", len(out["wjp85"]), out["wjp_labels"])
ve = {}
for r in csv.DictReader(open(RAW + "vdem_exec.csv", encoding="utf-8")):
    if r["code"] in ISOS and r["corr_exec_vdem__estimate_best"] not in ("", None):
        y = int(r["year"]); 
        if r["code"] not in ve or y > ve[r["code"]][1]: ve[r["code"]] = [round(float(r["corr_exec_vdem__estimate_best"]), 2), y]
out["vexec"] = ve; print("vdem exec", len(ve), max(v[1] for v in ve.values()))
# police killings: the Wikipedia list, as read on the build date (raw3/wp_police.csv)
WPN = {"Czechia": "Czech Republic", "Democratic Republic of the Congo": "Congo, Dem. Rep.", "Bahamas": "Bahamas, The", "Egypt": "Egypt, Arab Rep.", "Iran": "Iran, Islamic Rep.", "Syria": "Syrian Arab Republic", "Venezuela": "Venezuela, RB", "Saint Lucia": "St. Lucia", "Saint Vincent and the Grenadines": "St. Vincent and the Grenadines", "Hong Kong": "Hong Kong SAR, China", "Taiwan": "Taiwan"}
pk = {}; pkrows = []; nomap = []
for r in csv.DictReader(open(RAW + "wp_police.csv", encoding="utf-8")):
    n = WPN.get(r["country"], r["country"]); pkrows.append(r)
    iso = NAME2ISO.get(n) or NAME2ISO.get(r["country"])
    if not iso: nomap.append(r["country"]); continue
    pk[iso] = [float(r["rate"]), r["year"], r["count"]]
out["pkill"] = pk; out["pkill_rows"] = len(pkrows); print("police killings", len(pk), "not on the map:", nomap)
json.dump(out, open(HERE + "data/extra2.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("extra2.json", os.path.getsize(HERE + "data/extra2.json"))
