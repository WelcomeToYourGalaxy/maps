#!/usr/bin/env python3
"""Build the two data files the page loads on demand for its wider layers.

    python3 watched-ground-src/extra/prep_extra.py

Inputs (all in extra/raw unless noted):
  eff_border_2026-09-26.xlsx          EFF, U.S.-Mexico Border Surveillance Data (CC BY 3.0), every sheet except the changelog
  banfacialrecognition_pins.json      Fight for the Future's Ban Facial Recognition map, pins as embedded in the page
                                      (title, category, place, coordinates and the links in each description; their prose is not copied)
  ca_data_broker_registry.csv         California Privacy Protection Agency, data broker registry (registry.csv)
  ca_geocoded.json                    positions for those brokers (US Census geocoder, then OpenStreetMap Nominatim)
  unodc_police_counts.csv / _rate.csv UNODC Criminal Justice Personnel, police personnel, total, every year
  aclu_ccops_2024-11.json             the 26 jurisdictions named on the ACLU's map image of adopted CCOPS laws (21 Nov 2024),
                                      placed at the town centre by OpenStreetMap Nominatim
  us_border_zone_100mi.json           made by border_zone.py
  border_zones_world.json             made by border_zones_world.py (other countries' legal border strips, and OSM border zones)
  other_registries.json               made by brokers_other.py (Vermont, Texas, Oregon and California AG data broker registries)
  ranger_station_overpass_2023-11-25.kml   the user's Overpass Turbo export of amenity=ranger_station
  ../../wars_militaries_weapons.data.json  (repo root) military sites already compiled for the wars map
  AI_Global_Surveillance_Index_09Mar2022.xlsx   Steven Feldstein, AI & Big Data Global Surveillance Index, 2022 update
                                      (Mendeley Data, doi 10.17632/gjhf5y4xjp.4, CC BY 4.0), both sheets, every column
  ne_50m_admin_0_countries.geojson    Natural Earth, for the country shading (downloaded to /tmp/src if missing)

Outputs (repo root): watched_ground_extra.json.gz, watched_ground_military.json.gz
"""
import csv, gzip, json, re, sys, datetime, pathlib, urllib.request
import xml.etree.ElementTree as ET
import openpyxl

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / "raw"
ROOT = HERE.parent.parent

def r5(x):
    return round(float(x), 5)

# ---------------- EFF border surveillance ----------------
def eff():
    wb = openpyxl.load_workbook(RAW / "eff_border_2026-09-26.xlsx", read_only=True, data_only=True)
    kinds = ["Surveillance tower", "Proposed tower", "Tower since removed", "Aerostat (tethered radar or camera balloon)",
             "Plate reader at a checkpoint or port of entry", "Covert plate reader", "Face recognition at a port of entry", "Plate reader since removed"]
    rows = []
    def links(vals):
        out = []
        for v in vals:
            if isinstance(v, str) and v.startswith("http") and v not in out:
                out.append(v.strip())
        return out
    def sheet(name):
        ws = wb[name]
        it = [r for r in ws.iter_rows(values_only=True) if any(v not in (None, "") for v in r)]
        return it[0], it[1:]
    h, body = sheet("Towers")
    for r in body:
        r = tuple(r) + (None,) * 30
        if r[12] is None or r[13] is None: continue
        rows.append([r5(r[13]), r5(r[12]), 0, r[0], r[2] or "", r[3] or "", r[10] or "", ", ".join(x for x in (r[9], r[6], r[4]) if x), links(r[14:23])])
    h, body = sheet("Removed Towers")
    for r in body:
        r = tuple(r) + (None,) * 30
        if r[13] is None or r[14] is None: continue
        rows.append([r5(r[14]), r5(r[13]), 2, r[1], r[3] or "", r[4] or "", r[11] or "", ", ".join(x for x in (r[10], r[7], r[5]) if x), links(r[15:24])])
    h, body = sheet("Projected Towers CTSEIST")
    for i, r in enumerate(body):
        if r[7] is None or r[8] is None: continue
        rows.append([r5(r[8]), r5(r[7]), 1, "Proposed %d" % (i + 1), r[2] or "", r[1] or "", "", ", ".join(x for x in (r[6], r[3]) if x), links(r[9:13])])
    h, body = sheet("Aerostats")
    for r in body:
        r = tuple(r) + (None,) * 30
        if r[6] is None or r[7] is None: continue
        note = "; ".join(str(x) for x in (r[4], ("last seen on ADS-B Exchange %s" % r[9].date().isoformat()) if hasattr(r[9], "date") else None) if x)
        rows.append([r5(r[7]), r5(r[6]), 3, r[0], r[5] or "", r[1] or "", "", note, links(r[8:13])])
    h, body = sheet("Checkpoints and LPOEs ALPR")
    for r in body:
        r = tuple(r) + (None,) * 30
        if r[6] is None or r[7] is None: continue
        rows.append([r5(r[7]), r5(r[6]), 4, r[0], r[8] or "", (r[2] or "") + (" (" + r[3] + ")" if r[3] else ""), r[1] or "", "; ".join(str(x) for x in (r[5] and "traffic " + r[5], r[9]) if x), links(r[10:12])])
    h, body = sheet("Covert ALPR")
    for r in body:
        r = tuple(r) + (None,) * 12
        if r[3] is None or r[4] is None: continue
        rows.append([r5(r[4]), r5(r[3]), 5, r[0], r[7] or "", "Hidden in a " + (r[1] or "").lower() if r[1] else "", "", "; ".join(str(x) for x in (r[2] and "watches " + r[2].lower() + " traffic", r[8]) if x), links(r[5:6])])
    h, body = sheet("LPOE Face Recognition")
    for r in body:
        r = tuple(r) + (None,) * 30
        if r[1] is None or r[2] is None: continue
        rows.append([r5(r[2]), r5(r[1]), 6, r[0], (r[3] or "").replace("Port or Entry", "Port of Entry"), "", "Customs and Border Protection", ", ".join(x for x in (r[4], r[5]) if x), links(r[6:7])])
    h, body = sheet("Removed ALPR")
    for r in [h] + body:
        r = tuple(r) + (None,) * 12
        if r[3] is None or r[4] is None: continue
        rows.append([r5(r[4]), r5(r[3]), 7, r[0], r[7] or "", (r[1] or ""), "", "; ".join(str(x) for x in (r[2], r[6]) if x), links(r[5:6])])
    return {"kinds": kinds, "rows": rows, "updated": "26 September 2026"}

# ---------------- Ban Facial Recognition map ----------------
def facerec():
    pins = json.load(open(RAW / "banfacialrecognition_pins.json"))
    order = ["Bans", "Other Laws/State", "Other Laws/Local", "In Use/Airports", "In Use/State Police", "In Use/Local Police", "In Use/Other", "In Use/Clearview", "Amazon Ring"]
    names = {"Bans": "Ban passed", "Other Laws/State": "Other state law", "Other Laws/Local": "Other local law or bill",
             "In Use/Airports": "In use: airport", "In Use/State Police": "In use: state police", "In Use/Local Police": "In use: local police",
             "In Use/Other": "In use: other agency", "In Use/Clearview": "Used Clearview AI", "Amazon Ring": "Ring partnership"}
    rows = []
    for t, cat, addr, lat, lon, links, pid in pins:
        if lat is None or lon is None or cat not in order: continue
        rows.append([r5(lon), r5(lat), order.index(cat), t, addr or "", links])
    return {"cats": [names[c] for c in order], "rows": rows}

# ---------------- California data broker registry ----------------
def brokers():
    r = list(csv.reader(open(RAW / "ca_data_broker_registry.csv", encoding="utf-8-sig", errors="replace")))
    h, body = r[0], r[1:]
    geo = json.load(open(RAW / "ca_geocoded.json"))
    # every yes/no question the registry asks, in the registry's own order, shortened
    short = {
        "minors": "collects personal information of minors",
        "account logins": "collects account logins or numbers with security codes",
        "government‑issued": "collects government ID numbers",
        "citizenship": "collects citizenship or immigration status",
        "union": "collects union membership",
        "sexual orientation": "collects sexual orientation",
        "gender identity": "collects gender identity",
        "biometric": "collects biometric data",
        "precise geolocation": "collects precise geolocation",
        "reproductive": "collects reproductive health care data",
        "foreign actor": "shared or sold data to a foreign actor in the past year",
        "federal government": "shared or sold data to the federal government in the past year",
        "other state governments": "shared or sold data to other state governments in the past year",
        "law enforcement": "shared or sold data to law enforcement in the past year (not under subpoena or court order)",
        "GenAI": "shared or sold data to a developer of a generative AI system in the past year",
    }
    qcols = []
    for i, col in enumerate(h):
        for k, lab in short.items():
            if k.lower() in col.lower() and ("collects" in col.lower() or "shared or sold" in col.lower()) and not col.lower().startswith("if "):
                qcols.append((i, lab)); break
    labels = [q[1] for q in qcols]
    def yes(v): return v.strip().lower().startswith("y")
    rows = []
    for x in body:
        g = geo.get(x[0])
        if not g: continue
        flags = [j for j, (i, lab) in enumerate(qcols) if i < len(x) and yes(x[i])]
        addr = ", ".join(v.strip().replace("\n", " ") for v in (x[6], x[7], x[8], x[9]) if v.strip())
        rows.append([r5(g[1]), r5(g[0]), 0 if g[2] == "address" else 1, x[1].strip(), x[2].strip(), x[3].strip(), addr, x[10].strip().title(), flags, x[11].strip(), x[0], [0], []])
    # the other state registries (Vermont, Texas, Oregon, California's earlier Attorney General registry), from the
    # Privacy Rights Clearinghouse / EFF compilation of April 2025 (made by brokers_other.py)
    o = json.load(open(RAW / "other_registries.json"))
    byid = {r[10]: r for r in rows}
    for c in o["companies"]:
        if c["ca"] and c["ca"] in byid:
            r = byid[c["ca"]]
            r[11] = sorted(set(r[11]) | set(c["regs"]) | {0}); r[12] = c["flags"]
            continue
        if not c.get("ll"): continue
        addr = ", ".join(v for v in (c["street"], c["city"], " ".join(x for x in (c["state"], c["zip"]) if x)) if v)
        rows.append([r5(c["ll"][1]), r5(c["ll"][0]), 0 if c["ll"][2] == "address" else 1, c["name"], "", c["web"], addr, c["country"], [], c["optout"], "", c["regs"], c["flags"]])
    return {"flags": labels, "rows": rows, "registry": "California Privacy Protection Agency data broker registry",
            "registries": o["registries"], "pflags": o["flags"], "other_source": o["source"]}

# ---------------- police per person (UNODC) ----------------
def police():
    def load(f):
        out = {}
        for x in csv.DictReader(open(RAW / f, encoding="utf-8-sig")):
            if not x["value"]: continue
            out.setdefault(x["iso3_code"], {})[int(x["year"])] = (float(x["value"]), x["country"])
        return out
    C, Rt = load("unodc_police_counts.csv"), load("unodc_police_rate.csv")
    res = {}
    for iso, ys in Rt.items():
        y = max(ys)
        rate, name = ys[y]
        cnt = C.get(iso, {}).get(y, (None, None))[0]
        series = [[yy, round(ys[yy][0], 1)] for yy in sorted(ys)]
        res[iso] = [name, y, round(rate, 1), int(cnt) if cnt is not None else None, series]
    return res

# ---------------- police per person below country level ----------------
# United States: sworn officers of state and local governments, by state. US Census Bureau, Annual Survey of Public
#   Employment & Payroll 2023 (state and local file), row "Police Protection - Persons with Power of Arrest",
#   full-time equivalent employment, March 2023; divided here by the Bureau's 1 July 2023 population estimate
#   (NST-EST2024-ALLDATA). Federal officers are not in it.
# Canada: Statistics Canada table 35-10-0076-01, "Police officers per 100,000 population" and "Total number of
#   police officers", every year the table has, by province and territory.
US_ABBR = {"AL":"Alabama","AK":"Alaska","AZ":"Arizona","AR":"Arkansas","CA":"California","CO":"Colorado","CT":"Connecticut","DE":"Delaware","DC":"District of Columbia",
 "FL":"Florida","GA":"Georgia","HI":"Hawaii","ID":"Idaho","IL":"Illinois","IN":"Indiana","IA":"Iowa","KS":"Kansas","KY":"Kentucky","LA":"Louisiana","ME":"Maine","MD":"Maryland",
 "MA":"Massachusetts","MI":"Michigan","MN":"Minnesota","MS":"Mississippi","MO":"Missouri","MT":"Montana","NE":"Nebraska","NV":"Nevada","NH":"New Hampshire","NJ":"New Jersey",
 "NM":"New Mexico","NY":"New York","NC":"North Carolina","ND":"North Dakota","OH":"Ohio","OK":"Oklahoma","OR":"Oregon","PA":"Pennsylvania","RI":"Rhode Island","SC":"South Carolina",
 "SD":"South Dakota","TN":"Tennessee","TX":"Texas","UT":"Utah","VT":"Vermont","VA":"Virginia","WA":"Washington","WV":"West Virginia","WI":"Wisconsin","WY":"Wyoming"}
CA_CODE = {"Alberta":"AB","British Columbia":"BC","Manitoba":"MB","New Brunswick":"NB","Newfoundland and Labrador":"NL","Nova Scotia":"NS","Northwest Territories":"NT",
 "Nunavut":"NU","Ontario":"ON","Prince Edward Island":"PE","Quebec":"QC","Saskatchewan":"SK","Yukon":"YT"}

def police_sub():
    """{key: [name, country iso3, year, per 100,000, officers, source code, [[year, rate], ...], national rate]}"""
    import openpyxl, zipfile, io
    res = {}
    pop = {x["NAME"]: int(x["POPESTIMATE2023"]) for x in csv.DictReader(open(RAW / "us_census_NST-EST2024-ALLDATA.csv", encoding="utf-8-sig")) if x["SUMLEV"] in ("040", "010")}
    ws = openpyxl.load_workbook(RAW / "us_census_aspep_2023_state_and_local.xlsx", read_only=True).worksheets[0]
    us = {}
    for r in ws.iter_rows(values_only=True):
        if r[1] == "Police Protection - Persons with Power of Arrest" and r[0]:
            us[r[0]] = float(r[10])                    # full-time equivalent employment
    nat = round(us["US"] / pop["United States"] * 1e5, 1)
    for ab, name in US_ABBR.items():
        res["US-" + ab] = [name, "USA", 2023, round(us[ab] / pop[name] * 1e5, 1), int(round(us[ab])), "us", [], nat]
    z = zipfile.ZipFile(RAW / "statcan_35100076-eng.zip")
    rows = list(csv.DictReader(io.TextIOWrapper(z.open("35100076.csv"), encoding="utf-8-sig")))
    rate, cnt = {}, {}
    for x in rows:
        if not x["VALUE"]: continue
        if x["Statistics"] == "Police officers per 100,000 population": rate.setdefault(x["GEO"], {})[int(x["REF_DATE"])] = float(x["VALUE"])
        if x["Statistics"] == "Total number of police officers": cnt.setdefault(x["GEO"], {})[int(x["REF_DATE"])] = int(float(x["VALUE"]))
    cy = max(rate["Canada"]); cnat = rate["Canada"][cy]
    for name, code in CA_CODE.items():
        ys = rate[name]; y = max(ys)
        res["CA-" + code] = [name, "CAN", y, ys[y], cnt.get(name, {}).get(y), "ca", [[yy, ys[yy]] for yy in sorted(ys)], cnat if y == cy else None]
    return res

def regions(keys):
    p = pathlib.Path("/tmp/src/ne_50m_admin_1_states_provinces.geojson")
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/" + p.name, p)
    from shapely.geometry import shape, mapping
    def rnd(c):
        if isinstance(c[0], (int, float)): return [round(c[0], 2), round(c[1], 2)]
        return [rnd(v) for v in c]
    feats = []
    for f in json.load(open(p))["features"]:
        k = f["properties"].get("iso_3166_2")
        if k not in keys: continue
        gm = mapping(shape(f["geometry"]).simplify(0.02, preserve_topology=True))
        feats.append({"type": "Feature", "properties": {"k": k}, "geometry": {"type": gm["type"], "coordinates": rnd(gm["coordinates"])}})
    missing = sorted(set(keys) - {f["properties"]["k"] for f in feats})
    assert not missing, missing
    return feats


# UNODC codes with no country of their own in Natural Earth: the UK reports by jurisdiction, so those are drawn from
# Natural Earth's map units (England and Wales together); Kosovo is KOS there; Central Iraq is shaded on Iraq.
UNITS = {"GBR_E_W": ("ENG", "WLS"), "GBR_S": ("SCT",), "GBR_NI": ("NIR",), "XKX": ("KOS",), "IRQ_C": ("IRQ",),
         "PSE_GAZA": ("GAZ",), "PSE_WB": ("WEB",)}      # the index scores Gaza and the West Bank separately

# ---------------- AI & Big Data Global Surveillance Index (Feldstein, 2022) ----------------
def ne_download():
    d = pathlib.Path("/tmp/src"); d.mkdir(parents=True, exist_ok=True)
    for f in ("ne_50m_admin_0_map_units.geojson", "ne_50m_admin_0_countries.geojson"):
        if not (d / f).exists():
            urllib.request.urlretrieve("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/" + f, d / f)

# Names the workbook spells differently from Natural Earth. The United States row of the first sheet reads
# "UnitElectoral Democracy States of AmeriClosed Autocracy" in the published file (a find-and-replace of the
# regime codes ED and CA ran over the country column); it is the United States.
AIGS_ALIAS = {"burma/myanmar": "MMR", "unitelectoral democracy states of americlosed autocracy": "USA",
              "palestine/gaza": "PSE_GAZA", "palestine/west bank": "PSE_WB"}
AIGS_NAME = {"USA": "United States of America"}

def aigs():
    ne_download()
    G = json.load(open("/tmp/src/ne_50m_admin_0_countries.geojson"))
    names = {}
    for f in G["features"]:
        pr = f["properties"]
        iso = pr["ISO_A3"] if pr["ISO_A3"] not in (None, "-99") else pr["ADM0_A3"]
        for k in ("NAME", "NAME_LONG", "ADMIN", "BRK_NAME", "FORMAL_EN", "NAME_EN"):
            if pr.get(k): names[pr[k].lower()] = iso
    def iso_of(n):
        k = str(n).strip().lower()
        return AIGS_ALIAS.get(k) or names.get(k)
    def num(v, nd=3):
        return None if v is None or v == "" else round(float(v), nd)
    def flag(v):
        return 1 if v not in (None, "") else 0
    wb = openpyxl.load_workbook(RAW / "AI_Global_Surveillance_Index_09Mar2022.xlsx", read_only=True, data_only=True)
    a, d, nomap = {}, {}, []
    rows = list(wb["AIGS 2022"].iter_rows(values_only=True))
    assert [str(x) for x in rows[0][:23]] == ["Country", "Region", "V-Dem Electoral Democracy Index 2021", "V-Dem Regime Type 2021",
        "Feldstein Digital Repression Index 2021", "Freedom on the Net 2021 Status", "Freedom on the Net 2021 Score", "Military Expenditures (USD) 2018",
        "Military Expenditures Ranking (2018)", "Member of Belt & Road Initiative", "China ODI Rank (EIU)", "Safe City System", "Facial Recognition System",
        "Smart Policing", "Social Media Surveillance", "China Tech", "US Tech", "Other Countries", "Company 1", "Company 2", "Company 3", "Company 4", "Company 5"], rows[0]
    for r in rows[1:]:
        if not r[0]: continue
        iso = iso_of(r[0])
        name = AIGS_NAME.get(iso, str(r[0]).strip())
        comp = [str(c).strip() for c in r[18:] if c not in (None, "")]      # Company 1 to 5 and the unnamed columns after them
        rec = [name, r[1], num(r[2]), r[3], num(r[4]), (r[5] or ""), num(r[6], 0), num(r[7], 1), num(r[8], 0), flag(r[9]), num(r[10], 0),
               flag(r[11]), flag(r[12]), flag(r[13]), flag(r[14]), flag(r[15]), flag(r[16]), (str(r[17]).strip() if r[17] else ""), comp]
        if iso: a[iso] = rec
        else: nomap.append(name)
    name2 = [n for n in wb.sheetnames if n != "AIGS 2022"][0]
    rows = list(wb[name2].iter_rows(values_only=True))
    assert [str(x) for x in rows[0][:16]] == ["Country", "Region", "Year", "v2x_polyarchy", "v2x_libdem", "v2x_regime", "Digital Repression Index 2021",
        "Gov SM surveillance v2smgovsmmon", "Gov disinfo v2smgovdom", "Pol party disinfo v2smpardom", "Gov filtering v2smgovfilprc",
        "Gov internet shutdowns v2smgovshut", "Gov SM Shutdown v2smgovsm", "Gov SM censorship v2smgovsmcenprc", "Arrests online users (v2smarrest)", "AIGS?"], rows[0]
    for r in rows[1:]:
        if not r[0]: continue
        iso = iso_of(r[0])
        rec = [str(r[0]).strip(), r[1], r[2], num(r[3]), num(r[4]), r[5], num(r[6]), [num(v) for v in r[7:15]], flag(r[15])]
        if iso: d[iso] = rec
        else: nomap.append(rec[0]); d["_" + rec[0]] = rec     # scored by the index but with no shape to draw (Zanzibar)
    return {"aigs": a, "dri": d, "notdrawn": nomap}

def countries(isos):
    ne_download()
    p = pathlib.Path("/tmp/src/ne_50m_admin_0_map_units.geojson")
    from shapely.geometry import shape, mapping
    from shapely.ops import unary_union
    G = json.load(open(p))
    want = {}
    for iso in isos:
        for gu in UNITS.get(iso, ()): want.setdefault(gu, []).append(iso)
    parts = {}
    for f in G["features"]:
        gu = f["properties"].get("GU_A3")
        for iso in want.get(gu, []):
            parts.setdefault(iso, []).append(shape(f["geometry"]))
    G2 = json.load(open(pathlib.Path("/tmp/src/ne_50m_admin_0_countries.geojson")))
    G2["features"] = [f for f in G2["features"]] + [{"type": "Feature", "properties": {"ISO_A3": iso, "_u": 1}, "geometry": mapping(unary_union(gs))} for iso, gs in parts.items()]
    G = G2
    feats = []
    def rnd(c):
        if isinstance(c[0], (int, float)): return [round(c[0], 2), round(c[1], 2)]
        return [rnd(v) for v in c]
    for f in G["features"]:
        pr = f["properties"]
        iso = pr.get("ISO_A3") if pr.get("ISO_A3") not in (None, "-99") else pr.get("ADM0_A3")
        if iso not in isos: continue
        if iso == "IRQ" and "IRQ_C" in isos and "IRQ" not in isos and not pr.get("_u"): continue
        g = shape(f["geometry"]).simplify(0.03, preserve_topology=True)
        gm = mapping(g)
        feats.append({"type": "Feature", "properties": {"iso": iso}, "geometry": {"type": gm["type"], "coordinates": rnd(gm["coordinates"])}})
    return feats

# ---------------- ranger stations (user's Overpass export) ----------------
def rangers():
    ns = {"k": "http://www.opengis.net/kml/2.2"}
    t = ET.parse(RAW / "ranger_station_overpass_2023-11-25.kml")
    rows = []
    for pm in t.getroot().iter("{http://www.opengis.net/kml/2.2}Placemark"):
        d = {e.get("name"): (e.findtext("k:value", default="", namespaces=ns) or "") for e in pm.iter("{http://www.opengis.net/kml/2.2}Data")}
        c = pm.findtext(".//k:coordinates", default="", namespaces=ns).strip()
        if not c: continue
        lon, lat = [float(v) for v in c.split(",")[:2]]
        if d.get("disused") == "yes" or d.get("disused:amenity"): status = "disused"
        else: status = ""
        place = ", ".join(v for v in (d.get("addr:city"), d.get("addr:state")) if v)
        rows.append([r5(lon), r5(lat), d.get("name", ""), d.get("operator", ""), place, status, d.get("@id", "")])
    return {"rows": rows, "updated": "25 November 2023"}

# ---------------- military sites (from the wars map) ----------------
def military():
    d = json.load(open(ROOT / "wars_militaries_weapons.data.json"))
    kinds = [("k_bases", "Army bases, barracks, garrisons, armouries and depots"), ("k_air", "Air bases and military airfields"),
             ("k_naval", "Naval bases and stations"), ("k_ranges", "Firing ranges and training areas"),
             ("k_schools", "Military academies, schools and hospitals"), ("k_nuclear", "Nuclear test and missile launch sites"),
             ("k_other", "Other places filed as military")]
    rows = []
    for ki, (k, lab) in enumerate(kinds):
        v = d["rows"][k]
        for i in range(len(v["lat"])):
            la, lo = v["lat"][i], v["lon"][i]
            if la is None or lo is None: continue
            rows.append([round(lo, 4), round(la, 4), ki, v["name"][i] or "", v["text"][i] or "", v["key"][i] or "", v["y0"][i], v["y1"][i], 1 if v["ring"][i] == "1" else 0])
    return {"kinds": [k[1] for k in kinds], "rows": rows, "made": d.get("made", "")}

def main():
    pol = police()
    psub = police_sub()
    ai = aigs()
    out = {
        "made": datetime.date.today().isoformat(),
        "border": eff(), "facerec": facerec(), "brokers": brokers(), "rangers": rangers(),
        "police": pol, "polsub": psub, "regions": regions(set(psub)), "aigs": ai, "countries": countries(set(pol) | set(ai["aigs"]) | {k for k in ai["dri"] if not k.startswith("_")}),
        "ccops": json.load(open(RAW / "aclu_ccops_2024-11.json")),    # the 26 jurisdictions on the ACLU's map of adopted CCOPS laws
        "zone": json.load(open(RAW / "us_border_zone_100mi.json")),
        "zones": json.load(open(RAW / "border_zones_world.json")),    # made by border_zones_world.py
    }
    b = json.dumps(out, ensure_ascii=False, separators=(",", ":")).encode("utf8")
    (ROOT / "watched_ground_extra.json.gz").write_bytes(gzip.compress(b, 9))
    m = json.dumps(military(), ensure_ascii=False, separators=(",", ":")).encode("utf8")
    (ROOT / "watched_ground_military.json.gz").write_bytes(gzip.compress(m, 9))
    print("extra %.0f KB (raw %.0f KB) | military %.0f KB (raw %.0f KB)" % ((ROOT / "watched_ground_extra.json.gz").stat().st_size / 1e3, len(b) / 1e3,
          (ROOT / "watched_ground_military.json.gz").stat().st_size / 1e3, len(m) / 1e3))
    for k in ("border", "facerec", "brokers", "rangers"):
        print(k, len(out[k]["rows"]))
    print("AI surveillance index", len(ai["aigs"]), "| digital repression", len(ai["dri"]), "| no shape", ai["notdrawn"])
    print("police below country level", len(psub), "| shapes", len(out["regions"]))
    print("police countries", len(pol), "shapes", len(out["countries"]), "| brokers flags", out["brokers"]["flags"])

if __name__ == "__main__":
    main()
