# Prepares the round-3 data: cremation rates, Fatal Encounters points, ANAB-accredited forensic laboratories, US state death-investigation systems.
# Usage: python3 prep2.py RAW_DIR MAPS_REPO   (writes data/extra.json)
import json, csv, sys, os, re, html, zipfile, io, time, urllib.request, urllib.parse, collections
RAW = sys.argv[1]; REPO = sys.argv[2]; OUT = os.path.dirname(os.path.abspath(__file__)) + "/data/"
h = open(REPO + "religion.html", encoding="utf-8").read(); a = h.index("window.RELIGION_DATA = ") + len("window.RELIGION_DATA = ")
CTY = json.loads(h[a:h.index("\n", a)].rstrip(";"))["cty"]; N2I = {n.upper(): v["iso"] for n, v in CTY.items()}
ALIAS = {"USA": "United States", "UNITED STATES OF AMERICA": "United States", "REPUBLIC OF IRELAND": "Ireland", "SOUTH KOREA": "Korea, Rep.", "KOREA, REPUBLIC OF": "Korea, Rep.", "RUSSIAN FEDERATION": "Russia", "THE NETHERLANDS": "Netherlands", "BRUNEI DARUSSALAM": "Brunei", "GREAT BRITAIN": "United Kingdom", "UK": "United Kingdom", "REPUBLIC OF KOREA": "Korea, Rep.", "TRINIDAD & TOBAGO": "Trinidad and Tobago", "SLOVAK REPUBLIC": "Slovakia", "EIRE": "Ireland", "BRITISH ISLANDS": "United Kingdom", "PEOPLE'S REPUBLIC OF CHINA": "China"}
def iso(name):
    n = name.strip().upper(); n = ALIAS.get(n, n).upper(); return N2I.get(n)
# ---- 1. cremation rates (Cremation Society, International Statistics 2022)
t = open(RAW + "cremation2022.html", errors="ignore").read()
rows = [[html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)] for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S)]
crem = {}; miss = []; allrows = []
num = lambda s: float(s.replace("*", "").replace(",", "")) if re.match(r"^\*?[\d.,]+$", s or "") else None
for r in rows:
    if len(r) < 8 or r[0].startswith(("Rearrange", "*")): continue
    v22, v21 = num(r[4]), num(r[7]); v, y = (v22, 2022) if v22 is not None else (v21, 2021)
    if v is None: continue
    allrows.append((r[0], v, y)); i = iso(r[0])
    if i: crem[i] = [round(v, 2), y]
    else: miss.append(r[0])
print("cremation rows with a rate", len(allrows), "mapped", len(crem), "unmapped", miss)
print(sorted(allrows, key=lambda x: -x[1])[:12]); print({k: crem.get(k) for k in ["USA", "GBR", "JPN", "SWE", "ITA", "FRA", "DEU", "IRL", "CHN", "IND"]})
# ---- 2. Fatal Encounters
fe = []; r = list(csv.DictReader(open(RAW + "fe.csv", encoding="utf-8", errors="replace"))); dk = [x for x in r[0] if "Date of injury" in x][0]
force = collections.Counter(); yrs = collections.Counter()
for x in r:
    try: la = float(x["Latitude"]); lo = float(x["Longitude"])
    except Exception: continue
    if not (-90 <= la <= 90 and -180 <= lo <= 180): continue
    f = x["Highest level of force"].strip(); force[f] += 1; yrs[x[dk][-4:]] += 1
    fe.append([round(lo, 3), round(la, 3), x["Name"].strip()[:48], "|".join([x[dk].strip(), (x["Location of death (city)"].strip() + ", " + x["State"].strip()).strip(", "), f, x["Agency or agencies involved"].strip()[:70]])])
print("FE", len(fe), force.most_common(6), min(yrs), max(yrs))
# ---- 3. ANAB forensic accreditations
labs = []
d = json.load(open(RAW + "anab_ISO_IEC_17025_2017_.json")); i2 = json.load(open(RAW + "anab_ISO_IEC_17020_2012_.json"))
recs = [x for x in d if "Forensic Testing" in (x.get("categories") or {}) or "Forensic Calibration" in (x.get("categories") or {})] + [x for x in i2 if "Forensic Inspection" in (x.get("categories") or {})]
z = zipfile.ZipFile(RAW + "zcta.zip"); zc = {}
for ln in io.TextIOWrapper(z.open(z.namelist()[0]), encoding="utf-8").read().split("\n")[1:]:
    p = ln.split("\t")
    if len(p) > 6: zc[p[0].strip()] = (float(p[-1]), float(p[-2]))
cache_f = RAW + "geocache.json"; cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
def geo(q):
    if q in cache: return cache[q]
    try:
        req = urllib.request.Request("https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "json", "limit": 1}), headers={"User-Agent": "wtyg-maps-build/1.0 (static map build)"})
        j = json.load(urllib.request.urlopen(req, timeout=30)); cache[q] = [float(j[0]["lon"]), float(j[0]["lat"])] if j else None
    except Exception as e: print("geo fail", q, e); return None
    json.dump(cache, open(cache_f, "w")); time.sleep(1.1); return cache[q]
nog = []
for x in recs:
    cats = x["categories"]; kind = "Forensic inspection" if "Forensic Inspection" in cats else "Forensic testing"
    disc = sorted({c for k in cats for c in cats[k]}); ll = None
    if x["country"] == "USA" and (x.get("zip") or "")[:5] in zc: lo, la = zc[x["zip"][:5]]; ll = [lo, la]
    if not ll: ll = geo(", ".join([p for p in [x["city"], x["state"], x["country"]] if p]))
    if not ll and x["city"]: ll = geo(", ".join([p for p in [x["city"].split(",")[0].split("(")[0].strip(), x["country"]] if p]))
    if not ll and x["state"]: ll = geo(", ".join([x["state"], x["country"]]))
    if not ll:   # six places the geocoder would not answer for; city coordinates entered by hand
        MAN = {"Tijuana": [-117.04, 32.51], "Puebla": [-98.2, 19.04], "Penang": [100.33, 5.41], "Seoul": [126.91, 37.56], "Casablanca": [-7.59, 33.57], "Muscat": [58.41, 23.59]}
        ll = next((v for k_, v in MAN.items() if k_ in (x["city"] + " " + x["state"])), None)
    if not ll: nog.append(x["name"]); continue
    labs.append([round(ll[0], 3), round(ll[1], 3), x["name"][:90], "|".join([", ".join([p for p in [x["city"], x["state"], x["country"]] if p]), kind, ", ".join(disc)[:160], x["accreditation_standard"]])])
bc = collections.Counter(x["country"] for x in recs)
print("labs", len(recs), "placed", len(labs), "not placed", nog, bc.most_common(8))
# ---- 4. US states and their death investigation systems (CDC COMEC)
topo = json.load(open(RAW + "states.json")); sc, tr = topo["transform"]["scale"], topo["transform"]["translate"]
def arc(i):
    a_ = topo["arcs"][~i if i < 0 else i]; x = y = 0; out = []
    for dx, dy in a_: x += dx; y += dy; out.append([round(x * sc[0] + tr[0], 2), round(y * sc[1] + tr[1], 2)])
    return out[::-1] if i < 0 else out
def ring(arcs):
    out = []
    for i in arcs:
        seg = arc(i); out += seg if not out else seg[1:]
    ded = [out[0]]
    for p in out[1:]:
        if p != ded[-1]: ded.append(p)
    return ded
sys_ = dict(l.strip().split("|") for l in open(RAW + "mdi_states.txt") if l.strip())
desc = dict(l.rstrip("\n").split("|") for l in open(RAW + "mdi_desc.txt") if l.strip())
feats = []
for g in topo["objects"]["states"]["geometries"]:
    nm = g["properties"]["name"]
    if nm not in sys_: continue
    polys = [g["arcs"]] if g["type"] == "Polygon" else g["arcs"]
    coords = [[ring(r_) for r_ in poly] for poly in polys]; coords = [[r_ for r_ in poly if len(r_) >= 4] for poly in coords]; coords = [p for p in coords if p]
    feats.append({"type": "Feature", "properties": {"n": nm, "t": sys_[nm], "d": desc[nm]}, "geometry": {"type": "MultiPolygon", "coordinates": coords}})
print("states", len(feats), collections.Counter(f["properties"]["t"] for f in feats))
json.dump({"crem": crem, "crem_rows": len(allrows), "fe": fe, "fe_force": dict(force), "fe_years": [min(yrs), max(yrs)], "labs": labs, "labs_total": len(recs), "labs_country": dict(bc), "usmdi": {"type": "FeatureCollection", "features": feats}}, open(OUT + "extra.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("wrote", os.path.getsize(OUT + "extra.json"))
