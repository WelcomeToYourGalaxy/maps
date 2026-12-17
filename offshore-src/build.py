# -*- coding: utf-8 -*-
"""Builds offshore.html (Legally Elsewhere) on the shared story-map engine, taken from real_estate.html.
Run:  python3 build.py [out.html]   (paths below are those of the build machine and need adjusting)"""
import json, re, sys, os, base64, io, math, collections, html as H
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import common as C, story_a, story_b, story_c, orgs as OG, records as RC, essays as ES
import pycountry

REPO = "/home/claude/maps/"; TEMPLATE = REPO + "real_estate.html"
DATA = HERE + "data/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out/offshore.html"
BUILT = "16 December 2026"; BUILT_ISO = "2026-12-16"
TITLE = "Legally Elsewhere"
LEDE = "How money, companies, ships and people are placed in another country on paper, who sells the service, who uses it and who pays for it."

h = open(TEMPLATE, encoding="utf-8").read()
a = h.index("window.REALESTATE_DATA = ") + len("window.REALESTATE_DATA = "); b = h.index("</script>", a)
old = json.loads(h[a:b].strip().rstrip(";"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in old["cty"].items()}
TERR = [("Jersey", "JEY", "eu"), ("Guernsey", "GGY", "eu"), ("Isle of Man", "IMN", "eu"), ("Gibraltar", "GIB", "eu"), ("Cayman Islands", "CYM", "la"),
        ("British Virgin Islands", "VGB", "la"), ("Bermuda", "BMU", "na"), ("Anguilla", "AIA", "la"), ("Montserrat", "MSR", "la"), ("Turks and Caicos Islands", "TCA", "la"),
        ("Curaçao", "CUW", "la"), ("Aruba", "ABW", "la"), ("Puerto Rico", "PRI", "la"), ("Cook Islands", "COK", "oc"), ("Niue", "NIU", "oc"), ("Macao", "MAC", "ea"),
        ("Guam", "GUM", "oc"), ("American Samoa", "ASM", "oc"), ("US Virgin Islands", "VIR", "la")]
for n, i, r in TERR:
    assert n not in CTY, n
    CTY[n] = {"iso": i, "r": r, "flows": [], "players": [], "ex": []}
ISO2NAME = {v["iso"]: n for n, v in CTY.items()}
REG = old["regions"]; CEN = dict(old["cen"])
CEN.update({"GIB": [-5.35, 36.14], "MCO": [7.42, 43.74], "NRU": [166.93, -0.53], "XKX": [20.9, 42.6]})
ALIAS = {"Saint Kitts and Nevis": "St. Kitts and Nevis", "Saint Lucia": "St. Lucia", "Türkiye": "Turkiye", "Turkey": "Turkiye", "South Korea": "Korea, Rep.", "Curacao": "Curaçao"}
def cn(n):
    n = ALIAS.get(n, n); assert n in CTY, "country not in map: " + n; return n
def iso(n): return CTY[cn(n)]["iso"]

# ---------------------------------------------------------------- country series
RAW = json.load(open(DATA + "series_raw.json"))
SOTJ, ATL = C.SOTJ, "https://atlas-offshore.world/"
def keep(d): return {k: v for k, v in d.items() if k in CEN and not k.startswith("_")}
SER = {}
SER["offw"] = {"label": "Financial wealth residents hold offshore, per cent of the country's yearly output", "unit": "%", "breaks": [5, 15, 40], "src": ATL + "dataset/offshore-financial",
               "srcname": "EU Tax Observatory, Atlas of the Offshore World: offshore financial wealth, 2023", "v": {k: [v[0], v[1]] for k, v in keep(RAW["offw"]).items()},
               "tip": {k: "%s billion dollars" % format(v[2], ",.1f") for k, v in keep(RAW["offw"]).items()}}
SER["loss_usd"] = {"label": "Tax lost to offshore each year, billion US dollars", "unit": "", "fmt": "d1", "breaks": [0.5, 5, 20], "src": SOTJ, "srcname": "Tax Justice Network, The State of Tax Justice 2026, table A3 (2023 data at 2025 prices)",
                   "v": {k: [round(v[0] / 1000, 1), v[1]] for k, v in keep(RAW["loss_usd"]).items()}}
SER["loss_h"] = {"label": "Tax lost to offshore each year, as a share of government health spending", "unit": "%", "breaks": [5, 20, 60], "src": SOTJ, "srcname": "Tax Justice Network, The State of Tax Justice 2026, table A3 (2023 data)",
                 "v": {k: [v[0], v[1]] for k, v in keep(RAW["loss_h"]).items()}, "tip": {k: "%s million dollars a year" % format(RAW["loss_usd"][k][0], ",.0f") for k in keep(RAW["loss_h"]) if k in RAW["loss_usd"]}}
SER["caused"] = {"label": "Tax losses caused in other countries each year, billion US dollars", "unit": "", "fmt": "d1", "breaks": [1, 10, 40], "src": SOTJ, "srcname": "Tax Justice Network, The State of Tax Justice 2026, table A3 (2023 data at 2025 prices)",
                 "v": {k: [round(v[0] / 1000, 1), v[1]] for k, v in keep(RAW["caused"]).items()},
                 "tip": {k: "%s per cent of the world total" % RAW["caused_share"][k] for k in keep(RAW["caused"]) if k in RAW["caused_share"]}, "none": "No losses caused, or no figure"}
for k in ("JPN", "CAN"):
    SER["caused"]["tip"][k] += "; the report warns that most of this is profit its own companies record at home"
FS = keep(RAW["fsi"])
SER["fsi"] = {"label": "Secrecy score, 0 to 100", "unit": "", "fmt": "int", "breaks": [50, 60, 70], "src": C.FSI, "srcname": "Tax Justice Network, Financial Secrecy Index (update of 23 June 2026)",
              "v": {k: [v[0], v[1]] for k, v in FS.items()}, "tip": {k: "rank %d of 141; %s per cent of the world's offshore financial services" % (v[2], ("%.2f" % v[3])) for k, v in FS.items()}, "none": "Not scored"}
ctl = {("XKX" if k == "KOS" else k): v for k, v in RAW["ctl"].items()}
SER["ctl"] = {"label": "Company tax lost to profit shifting, as a share of company tax collected", "unit": "%", "breaks": [4, 8, 20], "src": ATL + "dataset/global-profit",
              "srcname": "EU Tax Observatory, Atlas of the Offshore World: global profit shifting, 2023", "v": keep(ctl), "none": "A low-tax centre, or no figure",
              "tip": {k: "%s billion dollars of profit shifted out" % RAW["ps"][k] for k in keep(ctl) if k in RAW["ps"]}}
SER["sp"] = {"label": "Profit shifted in from other countries, billion US dollars", "unit": "", "fmt": "d1", "breaks": [5, 30, 90], "src": ATL + "dataset/global-profit",
             "srcname": "EU Tax Observatory, Atlas of the Offshore World: global profit shifting, 2023", "v": {k: [v, 2023] for k, v in keep(RAW["sp"]).items()}, "none": "Not one of the 41 centres in the estimate"}
SER["att"] = {"label": "Foreign households' financial wealth managed here, billion US dollars", "unit": "", "fmt": "int", "breaks": [200, 1000, 2500], "src": ATL + "dataset/offshore-financial",
              "srcname": "EU Tax Observatory, Atlas of the Offshore World: offshore financial wealth, 2023", "v": {k: [v, 2023] for k, v in keep(RAW["att"]).items()}, "none": "Not one of the centres in the estimate"}
SER["flag"] = {"label": "Share of the world merchant fleet registered under this flag", "unit": "%", "breaks": [0.5, 2, 10], "src": C.UNCTADFLEET, "srcname": "UNCTAD, Merchant fleet by flag of registration, 1 January 2026 (carrying capacity)",
               "v": {k: [v[0], v[1]] for k, v in keep(RAW["flag"]).items()}, "tip": {k: "%s thousand tonnes of carrying capacity" % format(v[2], ",") for k, v in keep(RAW["flag"]).items()}}
SER["icij_o"] = {"label": "Owners, directors and shareholders named in the leaked files, by home country", "unit": "", "fmt": "num", "breaks": [500, 5000, 20000], "src": C.ICIJDB,
                 "srcname": "ICIJ, Offshore Leaks Database (data file of 7 December 2026)", "v": keep(RAW["icij_o"]), "none": "None in the files"}
SER["icij_i"] = {"label": "Intermediaries named in the leaked files, by country", "unit": "", "fmt": "num", "breaks": [50, 500, 2000], "src": C.ICIJDB,
                 "srcname": "ICIJ, Offshore Leaks Database (data file of 7 December 2026)", "v": keep(RAW["icij_i"]), "none": "None in the files"}
for k in ("icij_o", "icij_i"):
    for i2 in SER[k]["v"]: SER[k]["v"][i2] = [SER[k]["v"][i2][0], 2021]
CBI_ON = [("Antigua and Barbuda", "since 2013"), ("Dominica", "since 1993"), ("Grenada", "since 2013"), ("St. Kitts and Nevis", "since 1984, the oldest scheme"), ("St. Lucia", "since 2015"),
          ("Vanuatu", ""), ("Turkiye", "for property worth 400,000 dollars"), ("Egypt", ""), ("Jordan", ""), ("Cambodia", ""), ("North Macedonia", ""), ("Nauru", "since 2024")]
CBI_OFF = [("Cyprus", "closed in November 2020"), ("Moldova", "closed in 2020"), ("Bulgaria", "closed in 2022"), ("Montenegro", "closed at the end of 2022"), ("Malta", "closed in July 2025")]
SER["cbi"] = {"label": "Sale of citizenship", "unit": "", "cat": 1, "cats": ["Scheme closed since 2020", "Sells citizenship"], "breaks": [0.5], "src": C.W + "Immigrant_investor_programs", "srcname": "Wikipedia, Immigrant investor programs",
              "v": {**{iso(n): [1, 2025] for n, _ in CBI_ON}, **{iso(n): [0, 2025] for n, _ in CBI_OFF}}, "tip": {iso(n): t for n, t in CBI_ON + CBI_OFF if t}, "none": "Does not sell citizenship outright"}
EUL = ["American Samoa", "Anguilla", "Fiji", "Guam", "Palau", "Panama", "Russia", "Samoa", "Trinidad and Tobago", "US Virgin Islands", "Vanuatu"]
TOP10 = sorted(FS.items(), key=lambda z: z[1][2])[:10]
assert [ISO2NAME.get(k, k) for k, _ in TOP10] == ["United States", "Switzerland", "Singapore", "Hong Kong", "United Arab Emirates", "Germany", "Luxembourg", "Netherlands", "Japan", "Guernsey"]
SER["eubl"] = {"label": "The European Union's list of tax havens, and the first ten on the secrecy ranking", "unit": "", "cat": 1, "cats": ["First ten on the secrecy ranking: none is listed", "On the European Union list, October 2025"], "breaks": [0.5],
               "src": "https://www.consilium.europa.eu/en/policies/eu-list-of-non-cooperative-jurisdictions/", "srcname": "Council of the European Union; Tax Justice Network, Financial Secrecy Index 2026",
               "v": {**{k: [0, 2026] for k, _ in TOP10}, **{iso(n): [1, 2025] for n in EUL}}, "tip": {k: "secrecy rank %d" % v[2] for k, v in TOP10}, "none": "Neither"}
UNV = ["Australia", "Canada", "Israel", "Japan", "New Zealand", "Korea, Rep.", "United Kingdom", "United States"]
SER["unvote"] = {"label": "Vote on the terms for negotiating a United Nations tax convention, August 2024", "unit": "", "cat": 1, "cats": ["", "Voted against"], "breaks": [0.5],
                 "src": "https://taxjustice.net/press/world-losing-half-a-trillion-to-tax-abuse-largely-due-to-8-countries-blocking-un-tax-reform-annual-report-finds/", "srcname": "Tax Justice Network, press release of 19 November 2024",
                 "v": {iso(n): [1, 2024] for n in UNV}, "none": "Voted in favour (110 countries) or abstained (44)"}
for k, s in SER.items():
    for i2 in s["v"]: assert i2 in CEN, (k, i2)

# ---------------------------------------------------------------- figures quoted in the story, checked against the data
def near(x, y, tol=0.06): return abs(x - y) <= tol * max(abs(y), 1e-9) + 0.051
V = lambda k, n: SER[k]["v"][iso(n)][0]
checks = [(V("offw", "Kuwait"), 142.1), (V("offw", "Jordan"), 139.6), (V("offw", "Greece"), 80.7), (V("offw", "United Kingdom"), 39.4), (V("offw", "France"), 22.1), (V("offw", "United States"), 8.5),
          (V("loss_usd", "United States"), 64.8), (V("loss_usd", "United Kingdom"), 54.7), (V("loss_usd", "China"), 48.1), (V("loss_usd", "Germany"), 35.6), (V("loss_usd", "India"), 34.2), (V("loss_usd", "France"), 32.9),
          (V("caused", "Singapore"), 68.0), (V("caused", "Switzerland"), 62.9), (V("caused", "Hong Kong"), 60.9), (V("caused", "Ireland"), 47.5), (V("caused", "Cayman Islands"), 18.4), (V("caused", "United Arab Emirates"), 18.0),
          (V("caused", "Luxembourg"), 14.5), (V("caused", "Netherlands"), 11.5), (V("fsi", "United States"), 69), (V("fsi", "United Kingdom"), 44), (V("fsi", "United Arab Emirates"), 79), (V("fsi", "Antigua and Barbuda"), 79),
          (V("fsi", "Guatemala"), 78), (V("fsi", "Jersey"), 63), (V("fsi", "Mauritius"), 68), (min(v[0] for v in SER["fsi"]["v"].values()), 25),
          (V("ctl", "Germany"), 33.5), (V("ctl", "Greece"), 36.3), (V("ctl", "France"), 24.8), (V("ctl", "United Kingdom"), 22.6), (V("ctl", "United States"), 7.5),
          (V("sp", "Ireland"), 183.8), (V("sp", "Netherlands"), 164.3), (V("sp", "Singapore"), 132.4), (V("sp", "Switzerland"), 103.0), (V("sp", "Luxembourg"), 97.5), (V("sp", "Hong Kong"), 95.0),
          (V("sp", "Bermuda"), 34.1), (V("sp", "British Virgin Islands"), 31.9), (V("sp", "Cayman Islands"), 25.0), (V("sp", "Belgium"), 33.4), (V("sp", "Puerto Rico"), 33.1),
          (V("att", "Switzerland"), 2978.9), (V("att", "United Kingdom"), 2610.6), (V("att", "Hong Kong"), 2604.8), (V("att", "Singapore"), 1386.0), (V("att", "United States"), 1308.3), (V("att", "Luxembourg"), 589.6),
          (V("flag", "Liberia"), 17.66), (V("flag", "Panama"), 13.83), (V("flag", "Marshall Islands"), 12.56), (V("flag", "Greece"), 2.04),
          (V("loss_h", "Congo, Dem. Rep."), 199.6), (V("loss_h", "Bangladesh"), 161.4), (V("loss_h", "Nigeria"), 120.3), (V("loss_h", "India"), 68),
          (V("icij_o", "China"), 41598), (V("icij_o", "Hong Kong"), 34690), (V("icij_o", "United States"), 31672), (V("icij_o", "United Kingdom"), 28594), (V("icij_o", "Taiwan"), 21046), (V("icij_o", "Russia"), 12830),
          (V("icij_i", "Hong Kong"), 4911), (V("icij_i", "United Kingdom"), 2111), (V("icij_i", "United States"), 1550), (V("icij_i", "Switzerland"), 1340), (V("icij_i", "Taiwan"), 1324), (V("icij_i", "Singapore"), 1322)]
for got, want in checks: assert near(got, want, 0.01), (got, want)
assert V("flag", "United States") < 1 and V("flag", "United Kingdom") < 1
assert 2.0 <= V("loss_h", "United States") < 3.0, V("loss_h", "United States")
assert 90 < V("loss_h", "Philippines") < 95 and 90 < V("loss_h", "Laos") < 95 and 70 < V("loss_h", "Honduras") < 78 and 70 < V("loss_h", "Vietnam") < 76
assert 95 < V("loss_h", "Cameroon") < 98 and 94 < V("loss_h", "Sudan") < 97
assert abs(V("flag", "Liberia") + V("flag", "Panama") + V("flag", "Marshall Islands") - 44.05) < 0.1

# ---------------------------------------------------------------- the rings: where leaked entities were registered
A = json.load(open(DATA + "icij_agg.json"))
M = collections.Counter()
for k, v in A["ej"].items():
    nm = A["ejn"][k] or "Not recorded"
    nm = {"British Anguilla": "Anguilla", "Cayman": "Cayman Islands", "State of Delaware": "Delaware", "Undetermined": "Not recorded"}.get(nm, nm)
    M[nm] += v
assert A["n"] == 814344 and A["no"] == 771314 and A["ni"] == 26768
assert (M["Bahamas"], M["British Virgin Islands"], M["Malta"], M["Saint Kitts and Nevis"], M["Aruba"], M["Panama"], M["Niue"]) == (209713, 172390, 83939, 70617, 49050, 48692, 9611)
HLL = json.load(open(DATA + "haven_ll.json"))
EXTRA = {"Nevada": (-119.77, 39.16), "Wyoming": (-104.82, 41.14), "Delaware": (-75.52, 39.16), "Labuan": (115.24, 5.28), "Niue": (-169.92, -19.06), "Saint Kitts and Nevis": (-62.72, 17.30),
         "Bahamas": (-77.34, 25.05), "Dubai": (55.27, 25.20), "Ras Al Khaimah": (55.94, 25.79), "Jersey": (-2.10, 49.19), "Hong Kong": (114.17, 22.30), "Cayman Islands": (-81.38, 19.29),
         "British Virgin Islands": (-64.62, 18.43), "Bermuda": (-64.78, 32.29), "Isle of Man": (-4.48, 54.15), "Guernsey": (-2.54, 49.46), "Anguilla": (-63.06, 18.22), "Cook Islands": (-159.78, -21.21),
         "Saint Lucia": (-60.99, 14.01), "Saint Vincent and the Grenadines": (-61.23, 13.16), "South Dakota": (-100.35, 44.37), "Florida": (-84.28, 30.44), "New York": (-74.0, 40.71), "Texas": (-97.74, 30.27),
         "Washington": (-122.9, 47.04), "District of Columbia": (-77.04, 38.90), "State of Delaware": (-75.52, 39.16), "Turks and Caicos Islands": (-71.14, 21.46), "US Virgin Islands": (-64.93, 18.34),
         "Gibraltar": (-5.35, 36.14), "Liechtenstein": (9.52, 47.14), "Macao": (113.54, 22.20), "Curaçao": (-68.93, 12.11), "Aruba": (-70.03, 12.52), "Netherlands Antilles": (-68.93, 12.15),
         "Monaco": (7.42, 43.74), "Marshall Islands": (171.38, 7.09), "Nauru": (166.93, -0.53), "Brunei": (114.94, 4.94), "United States Of America": (-77.04, 38.90), "Viet Nam": (105.85, 21.03), "Turks And Caicos Islands": (-71.14, 21.46)}
def jll(n):
    if n in EXTRA: return EXTRA[n]
    if n in HLL: return (HLL[n][1], HLL[n][0])
    n2 = ALIAS.get(n, n)
    if n2 in CTY and CTY[n2]["iso"] in CEN: return tuple(CEN[CTY[n2]["iso"]])
    try:
        c = pycountry.countries.lookup(n)
        if c.alpha_3 in CEN: return tuple(CEN[c.alpha_3])
    except LookupError: pass
    return None
RINGS, norings = [], []
for n, v in M.most_common():
    if n == "Not recorded": continue
    ll = jll(n)
    if not ll: norings.append((n, v)); continue
    RINGS.append([round(ll[0], 3), round(ll[1], 3), v, n, "place of registration"])
print("rings", len(RINGS), "of", len(M) - 1, "not placed:", norings, "unrecorded", M["Not recorded"])

# ---------------------------------------------------------------- the directory
TYPES = OG.TYPES; TK = {t[0] for t in TYPES}
groups = collections.defaultdict(list)
for o in OG.O: groups[o[4]].append(o)
PLAYERS, PK = [], {}
for city, lst in groups.items():
    lng, lat = OG.CITY[city]
    n = len(lst)
    for j, (k, name, t, country, cty, url, d, top, sm) in enumerate(lst):
        assert t in TK, t; assert k not in PK, k
        if n == 1: x, y = lng, lat
        else:
            ring = 0; idx = j; cap = 6
            while idx >= cap: idx -= cap; ring += 1; cap = 6 * (ring + 1)
            rad = 0.045 * (ring + 1); ang = 2 * math.pi * idx / min(cap, n - (j - idx)) + ring * 0.5
            x = lng + rad * math.cos(ang) / max(0.3, math.cos(math.radians(lat))); y = lat + rad * math.sin(ang)
        c = cn(country)
        p = {"k": k, "n": name, "t": t, "c": c, "city": city.replace(" BIS", ""), "url": url, "cite": "", "d": d, "sm": sm, "top": top, "own": [], "prec": "city", "links": [], "flows": [],
             "lat": round(y, 4), "lng": round(x, 4), "r": CTY[c]["r"]}
        PLAYERS.append(p); PK[k] = p
order = {o[0]: i for i, o in enumerate(OG.O)}
PLAYERS.sort(key=lambda p: order[p["k"]])

# ---------------------------------------------------------------- the records
EX, EXI = [], {}
for (rid, n, country, place, y, status, inside, d, cite, url, org, who) in RC.R:
    ll = C.P[place] if isinstance(place, str) else place
    assert rid not in EXI, rid; assert org is None or org in PK, org
    EXI[rid] = len(EX)
    EX.append({"id": rid, "n": n, "c": cn(country), "lat": ll[1], "lng": ll[0], "y": y, "status": status, "d": d, "inside": inside, "cite": cite, "url": url, "org": org, "who": who})

# ---------------------------------------------------------------- the story
PARTS = [
 {"t": "Elsewhere: What Offshore Is", "d": "A building with 18,857 companies, the five papers that make an owner disappear, the places that sell them and how the trade was built."},
 {"t": "The Corporate Route: Profit Without a Country", "d": "How a multinational chooses where its profit appears, where a trillion dollars a year lands, the race to cut tax rates and the way out of poorer countries."},
 {"t": "The Private Route: Fortunes That Vanish", "d": "Who owns hidden wealth, the banks that kept it, trusts no court can reach, passports for sale, and art, jets and property."},
 {"t": "The Criminal Route: Stolen and Laundered Money", "d": "Rulers who robbed their treasuries, the laundromats, bribes and sanctions, and the lawyers, banks and accountants who build it all."},
 {"t": "Everything Else That Went Offshore", "d": "Ships under bought flags, gambling sites and coin exchanges, funds and insurers, factory zones, prisons and camps."},
 {"t": "Who Pays, and Why It Stays Open", "d": "The bill for everyone else, what the centres themselves get, who writes the rules and what happens to those who tell."},
 {"t": "The Whole Machine", "d": "Every chapter in one view, and the bodies that carry the most weight."},
]
FLOWS = story_a.FLOWS + story_b.FLOWS + story_c.FLOWS
REGLL = {r["k"]: r["ll"] for r in REG}
NOTE_W = "This slide shades no country, because it explains a rule that applies everywhere. The numbers are a worked example made to show the rule; they describe no real person or firm."
nslides = nreg = nwork = ndata = 0
used_ser, used_ex, used_pl = set(), set(), set()
for f in FLOWS:
    f["cty"] = {}; exs = []
    lngs, lats = [], []
    for st in f["steps"]:
        nslides += 1; nreg += st["reg"]; nwork += st["w"]
        st["pl"] = [k for k in st["pl"]]
        for k in st["pl"]:
            assert k in PK, (f["id"], k); used_pl.add(k)
            if f["id"] not in PK[k]["flows"]: PK[k]["flows"].append(f["id"])
        st["ex"] = [EXI[e] for e in st["ex"]] if all(e in EXI for e in st["ex"]) else (_ for _ in ()).throw(AssertionError((f["id"], st["ex"])))
        for e in st["ex"]:
            used_ex.add(e)
            if e not in exs: exs.append(e)
        st["add"] = {cn(k): v for k, v in st["add"].items()}
        for k, v in st["add"].items(): f["cty"][k] = v
        if st["data"]:
            ndata += 1; k = st["data"]["k"]; assert k in SER, k; used_ser.add(k)
            if st["m"] is None:
                only = st["data"].get("only")
                st["m"] = ("Every " + ("African " if only == "af" else "") + "country and territory with a published figure is shaded, in the bands shown in the key; those left clear have no published figure. Nothing the source publishes is left out. Hover over a country for its figure and the year it is for. Source: " + SER[k]["srcname"] + "."
                           if not SER[k].get("cat") else "The countries are shaded in the two classes shown in the key. Hover over a country for the detail. Source: " + SER[k]["srcname"] + ".")
                if st.get("rings"): st["m"] += " The rings are the places where the entities in the leaked files were registered, sized by their number; hover over a ring for the count."
        elif st["w"] and st["m"] is None: st["m"] = NOTE_W
        elif st["m"] is None:
            bits = []
            if st["add"]: bits.append("the countries the slide names are shaded")
            if st["pins"]: bits.append("each labelled point is a place the text names")
            if st["arcs"]: bits.append("the lines join places the text links, in the direction the text describes")
            if st["pl"]: bits.append("the ringed organisations are those the text names")
            st["m"] = "On this slide " + "; ".join(bits) + ". Nothing else is drawn." if bits else "Nothing is shaded on this slide."
        if not st["data"] and not st["w"]:
            for p in st["pins"]: lngs.append(p[0]); lats.append(p[1])
    f["ex"] = exs
    f["regs"] = sorted({CTY[c]["r"] for c in f["cty"]})
    if lngs: f["bb"] = [round(min(lngs) - 4, 2), round(max(min(lats) - 4, -60), 2), round(max(lngs) + 4, 2), round(min(max(lats) + 4, 75), 2)]
    else: f["bb"] = [-170, -55, 180, 75]
    for c, role in f["cty"].items(): CTY[c]["flows"].append([f["id"], role])
for p in PLAYERS: CTY[p["c"]]["players"].append(p["k"])
for i2, e in enumerate(EX): CTY[e["c"]]["ex"].append(i2)
unused_ex = [e["id"] for i2, e in enumerate(EX) if i2 not in used_ex]
print("chapters", len(FLOWS), "slides", nslides, "regional", nreg, "worked", nwork, "data", ndata, "players", len(PLAYERS), "records", len(EX), "unused records", unused_ex)
print("series used", sorted(used_ser), "unused", sorted(set(SER) - used_ser))
print("players not named in a slide:", len([p for p in PLAYERS if not p["flows"]]))

# words that must not appear, and a check on first person
ALLTEXT = " ".join([f["sum"] + " " + f["bridge"] + " " + f["rec"] + " " + f["kick"] + " " + " ".join(s["t"] + " " + s["cap"] for s in f["steps"]) for f in FLOWS] + [e["html"] for e in ES.ESSAYS] + [e["d"] + " " + e["inside"] for e in EX] + [p["d"] for p in PLAYERS])
PLAIN = re.sub(r"<[^>]+>", " ", ALLTEXT)
for bad in ["middlem", " dearer", " dear ", "spiral", " I ", " my ", " our ", " we ", "—", "Welcome to Your Galaxy", "genuinely", "straightforward"]:
    assert bad not in PLAIN, "banned: " + bad
NWORDS = len(PLAIN.split())

# ---------------------------------------------------------------- pages
ntop = sum(p["top"] for p in PLAYERS); nsm = sum(p["sm"] for p in PLAYERS)
bytype = collections.Counter(p["t"] for p in PLAYERS); toptype = collections.Counter(p["t"] for p in PLAYERS if p["top"])
byreg = collections.Counter(p["r"] for p in PLAYERS); REGNAME = {r["k"]: r["n"] for r in REG}
pct = lambda x, n: "%d per cent" % round(100.0 * x / n)
top10fsi = [ISO2NAME[k] for k, _ in TOP10]
EIGHT = ["Singapore", "Ireland", "Switzerland", "Hong Kong", "United Arab Emirates", "Cayman Islands", "Netherlands", "Luxembourg"]
pc = {p["c"] for p in PLAYERS}
cov_fsi = [n for n in top10fsi if n in pc]; cov_eight = [n for n in EIGHT if n in pc]
print("coverage: fsi top ten with a body", len(cov_fsi), [n for n in top10fsi if n not in pc], "| eight profit centres", len(cov_eight), [n for n in EIGHT if n not in pc])
PARTDESC = ["Part 1 says what offshore is: one building with 18,857 companies, the five legal papers every structure is built from, the places that sell them and how the trade grew.",
            "Part 2 is the corporate route: how a multinational chooses where its profit appears, where that profit lands, the race to cut tax rates and the way out of poorer countries.",
            "Part 3 is the private route: who owns hidden wealth, trusts that no court can reach, passports for sale, and art, jets, yachts and property.",
            "Part 4 is the criminal route: stolen public money, the laundromats, bribes and sanctions, and the firms that build the structures.",
            "Part 5 covers the other trades that moved offshore: ship registers, gambling, coin exchanges, funds, insurers, factory zones, prisons and camps.",
            "Part 6 is who pays, what the centres themselves get, why the system is still open and what happened to the people who exposed it.",
            "The last chapter puts the whole machine in one view and ends on the bodies that carry the most weight."]
ABOUT = """
<h2>About This Map</h2>

<p class="big">Offshore means being treated by the law as located in one country while the people, the work and the money are in another. This map shows how that is arranged, where it is sold, who uses it and who pays for it.</p>

<p>It is written for a reader who has never been taught any of this. Each working part, such as the shell company, the trust, the tax treaty and the flag of convenience, is explained with small numbers at the point in the story where it is first used. Tax is the best-known use of offshore, and the map covers it in full, but it also covers the other things that have been placed offshore: stolen and laundered money, ships, gambling sites, coin exchanges, funds, insurers, citizenship, factory zones and prisoners.</p>

<p>The map is about offshore as a system: who sells it, who builds it, who uses it and who decides the rules. It does not rate individual companies and it gives no tax or investment advice.</p>


<h3>One Story in %(nparts)d Parts</h3>

<p>The story has %(nch)d chapters and %(nsl)d slides. %(parts)s</p>

<p>To follow the story in order, press Play the story. You can also pick any chapter from the list on the left. Each chapter opens with a box holding a one-line recap of the chapter before, the new chapter's introduction and a passage on what its slides show and why each matters. The box fades as the slides begin, and each slide's text appears in the panel on the right.</p>

<p>The buttons along the bottom play or pause, move one slide forward or back, switch chapters, change the reading speed and show or hide the slide text. Pressing <i>On the map</i> at the top of a slide leaves only the note saying what the map is drawing, and <i>Show the slide text</i> brings the text back. Words with a dotted underline are defined when you hover over them. Any box can be closed with its ×.</p>

<p>Slides marked <i>Regional Example</i> show one country's case of a wider pattern. There are %(nreg)d of them. Slides that compare countries shade every country and territory the source reports on, in the bands shown in the key, and hovering over a country gives its figure and year.</p>


<h3>Hearing the Story Read Aloud</h3>

<p>The <i>Read aloud</i> control at the top of the screen reads each chapter introduction and each slide in turn, and moves to the next when it finishes. With an essay from the reference library open, it reads the essay instead, and returns to the story when the essay is closed. <i>Female</i> and <i>Male</i> choose the voice. The voices are the ones built into the reader's own browser and device, so they differ from one computer or phone to another, and a device with only one English voice will use it for both. Pressing the control again stops the reading.</p>


<h3>What Is Drawn on Each Slide, and Why</h3>

<p>Every slide has a note headed <i>On the map</i>. It says which countries, organisations, lines and points are drawn and why. A slide draws only what its own text or source names. Where a source gives a figure for every country, every country it covers is shaded. Where a slide explains a general rule with a worked example, nothing is shaded and the note says so. The organisations a slide names are ringed. Lines between places never cross the Pacific edge of the map.</p>


<h3>The Points: Three Layers</h3>

<p><b>The directory</b> has %(npl)d organisations with descriptions. It holds the regulators, registers and promotional bodies of the largest offshore centres, the governments that stand behind them, the largest offshore law firms, company formation firms, accounting firms and private banks, the companies whose arrangements the story examines, the ship registers, the bodies that write the rules, and the researchers, journalists and inspectors whose work is cited. Being in the directory means an organisation is a significant part of the system or of the record about it. The Method box says how much of the system the directory covers.</p>

<p><b>The rings</b> are the %(nrings)d countries, territories and American states in which the %(nent)s companies, trusts and foundations in the public database of offshore leaks were registered, each sized by the number registered there. They appear in Chapter 2 and can be switched on at any time.</p>

<p><b>The diamonds</b> are the %(nex)d documented records, each at the place it concerns.</p>

<p>The key can switch each kind on and off. <i>Show only the largest of each kind</i> hides %(nsm)d smaller bodies. <i>Show only the bodies with the most weight</i> leaves the %(ntop)d bodies of the closing slide. The rings are on when the map opens and can be switched off here. Place names are switched on and off in the basemap box on the right, below the choice of basemap and of globe or flat map.</p>


<h3>The Index, the Story and the Reference Library</h3>

<p>The Index sits below the search box. It lists every organisation in the directory, every country named in the story and every documented record, in alphabetical order. Beneath it is the story, chapter by chapter. The Reference Library of %(ness)d long essays has its own box at the lower left of the screen. The essays are not a second telling of the story. Each takes one criticism of the offshore system, such as who it is built for, what it does to poorer countries or why reform has failed, and gathers the whole case for it from across the chapters into one piece of continuous reading.</p>


<h3>How to Read It</h3>

<p>Countries are shaded only while a story slide is playing. On slides that use a full dataset, a country left clear has no published figure. On other slides, a country that is not named is simply not part of that slide's source. Clicking any country at any time opens a card with every figure the map's datasets publish for it.</p>

<p>The %(nex)d documented records inside the chapters are the evidence for the claims. Each opens with one line on what it shows, then the detail, then a link to the source so that a reader can check the original.</p>

<p class="mute">The Method section explains what counts as a chapter, how slides are sourced, where the data comes from, how much of the system is mapped and what is not covered.</p>
""" % {"nparts": len(PARTS), "nch": len(FLOWS), "nsl": nslides, "parts": " ".join(PARTDESC), "nreg": nreg, "npl": len(PLAYERS), "nrings": len(RINGS), "nent": format(A["n"], ","), "nex": len(EX), "nsm": nsm, "ntop": ntop, "ness": len(ES.ESSAYS)}

rows_type = "".join("<tr><td>%s</td><td>%d</td><td>%d</td></tr>" % (H.escape(t[1]), bytype[t[0]], toptype[t[0]]) for t in TYPES)
rows_reg = "".join("<tr><td>%s</td><td>%d (%s)</td></tr>" % (REGNAME[k], v, pct(v, len(PLAYERS))) for k, v in byreg.most_common())
SERLIST = [("offw", "the atlas's file gives the amount in dollars and the country's output; the map divides one by the other"), ("loss_usd", ""), ("loss_h", ""), ("caused", "Japan and Canada carry the report's own warning that most of the amount is profit their own companies record at home"),
           ("fsi", "read from the index's public table"), ("ctl", "the file's world, OECD and rest-of-world totals are not countries and are not drawn"), ("sp", ""), ("att", ""), ("flag", "the file's world and regional totals are not drawn"),
           ("icij_o", "counted for this map from the database's file of officers"), ("icij_i", "counted for this map from the database's file of intermediaries"), ("cbi", "a list, not a measurement"), ("eubl", "a list, not a measurement"), ("unvote", "a list, not a measurement")]
li_ser = "".join("<li><b>%s</b> (%s): %d countries and territories%s.</li>" % (H.escape(SER[k]["label"]), H.escape(SER[k]["srcname"]), len(SER[k]["v"]), ("; " + t) if t else "") for k, t in SERLIST)
METHOD = """
<h2>What the Map Shows</h2>

<p>The map has four layers: the story, the directory of organisations, the rings showing where leaked offshore entities were registered, and the documented records, which appear inside the story as evidence and can be opened on their own. The map was built on %(built)s.</p>


<h2>What Counts as a Chapter</h2>

<p>Each chapter either explains one working part of the offshore system or sets out one use of it or one criticism of it. The order runs from what offshore is, through the three groups that use it most and the other trades that have moved offshore, to who pays and why it has not been closed. A single scandal, fine or failed firm does not make a chapter. A case appears only as a slide marked <i>Regional Example</i>, and only where it shows a mechanism the chapter has already explained. There are %(nreg)d such slides.</p>


<h2>How Slides Are Sourced</h2>

<p>Every slide that states a fact names one source, linked beneath it, and each chapter lists further reading. Official publications are used wherever they exist: the United States Government Accountability Office, Department of Justice and Financial Crimes Enforcement Network, the European Commission and the Court of Justice of the European Union, the European Court of Human Rights, UNCTAD, the World Bank and the African Union's panel on illicit financial flows. Research comes from the EU Tax Observatory, the Tax Justice Network, the American Economic Review (Alstadsæter, Johannesen and Zucman), the Tax Foundation and Transparency International. Reporting comes from the International Consortium of Investigative Journalists and the Organized Crime and Corruption Reporting Project, and trade union figures from the International Transport Workers' Federation.</p>

<p><b>Figures from campaigning research groups.</b> The yearly tax loss of 583 billion dollars, the losses by country and the secrecy scores come from the Tax Justice Network, which campaigns for reform. Its estimates are built from official statistics collected by the OECD and its method is published, but the figures are estimates and other researchers reach different totals. The EU Tax Observatory's separate estimate of profit shifting is used alongside it. Where the two differ in method, the slide says which is being quoted.</p>

<p><b>Figures taken at one remove.</b> The number of businesses at 1209 North Orange Street, Google's 2017 transfer, the size of the Luxembourg leak, the Danske Bank, Russian and Azerbaijani laundering totals, the 1MDB and Purdue amounts, the Transparency International list of 2004 and the count of ships under sanctions are quoted from Wikipedia articles and news reports as cited on each record, which in turn cite court filings, company accounts and official reports.</p>

<p><b>Worked examples.</b> %(nwork)d slides use round numbers: the island's registration fees, the shell company and the flat, the hired director, the coffee company's three subsidiaries, the dividend and the treaty, and the layering of a bribe. These are arithmetic made to show a rule. They describe no real person or firm, and each slide's note says so. One further slide draws a made-up structure across four real places to show how the parts are stacked, and its note says so.</p>

<p><b>Statements from general knowledge.</b> Some statements carry no separate link because they are widely documented: the early company laws of New Jersey and Delaware, the Liechtenstein and Luxembourg laws of the 1920s and the British court case of 1929; that the British Virgin Islands has about 30,000 residents and several hundred thousand active companies; that the Isle of Man aircraft register holds more than a thousand aircraft; the penalties paid by Credit Suisse, Julius Baer, Siemens and Glencore; the sums returned to the Philippines from the Marcos accounts; the terms of the world minimum tax of 2021; the membership of the European Union's list of tax havens after its review of October 2025 and of the anti-laundering blacklist in 2026; the collapse of the Cypriot banks in 2013 and the history of Nauru's bank licences; the convictions of Lionel Messi and Cristiano Ronaldo; the cases of Ján Kuciak and Rudolf Elmer; the offshore camps of Australia and the British and Italian schemes; and that value added tax is charged in more than 170 countries. Readers who rely on any of these should check them against a primary source.</p>


<h2>The Country Data</h2>

<p>%(ndata)d slides shade countries from a dataset or list. All were taken from the publishers' public services between 15 and 16 December 2026. For each country the latest year published is used and is shown on hover. Nothing a source publishes for a country or territory was left out; a few very small territories that the map's base layer does not draw as a shape cannot be shaded, and their figures are on their cards where one exists.</p>

<ul>%(li_ser)s</ul>

<p>The Tax Justice Network's loss figures are at 2025 prices and describe 2023. Its corporate figures for single countries are not scaled up; the world total of 583 billion dollars is, by a factor of 1.173, to cover multinationals missing from the OECD's statistics, so the country figures add to less than the world total. Shares of the world total are the report's own.</p>


<h2>The Rings: The Offshore Leaks Database</h2>

<p>The database of the International Consortium of Investigative Journalists was downloaded in full on 15 December 2026 (data file dated 7 December 2026). It held %(nent)s entities, %(noff)s officers and %(nint)s intermediaries from five leaks: the Offshore Leaks, the Panama Papers, the Bahamas Leaks, the Paradise Papers and the Pandora Papers. For this map the entities were counted by their recorded jurisdiction, with the database's several spellings of the same place added together, and the officers and intermediaries by the country codes attached to them. %(nunrec)s entities have no recorded jurisdiction and are not drawn.</p>

<p>The counts describe the leaks and not the world. The Bahamas, Malta, Barbados and Aruba rank high because their whole company registers are in the data. The British Virgin Islands, Panama, Samoa, the Seychelles and Niue rank high because they were the places most used by the law firms whose files leaked. Malta's first place among officers' home countries has the same cause. Each ring is placed at the centre or capital of the jurisdiction, not at any address.</p>


<h2>The Directory, and How Much of the System It Covers</h2>

<p>Each organisation is placed in its head-office city and is accurate to the city, not the building. Where several share a city they are set a fixed short distance apart, the same at every zoom, so that each can be selected. A few bodies whose head office is elsewhere are placed with the industry they serve, and their cards say so. The descriptions, website addresses and cities are from general knowledge of these bodies, except where a description gives a figure, which is from the source named in the story.</p>

<table class="cov">
<tr><th>Kind</th><th>In the directory</th><th>Counted among the bodies with most weight</th></tr>
%(rows_type)s
<tr><td><b>All</b></td><td><b>%(npl)d</b></td><td><b>%(ntop)d (%(toppct)s)</b></td></tr>
</table>

<p><b>What can be stated as a percentage.</b> The Financial Secrecy Index of June 2026 names the ten largest suppliers of financial secrecy: %(top10)s. %(nfsi)d of the ten (%(fsipct)s) have at least one public body or firm headquartered there in the directory%(fsimiss)s. The State of Tax Justice 2026 names the eight places that receive 84 per cent of shifted profit; %(neight)d of the eight (%(eightpct)s) have at least one body in the directory. The three ship registers that hold 44 per cent of the world fleet are all in the directory, as are all four of the large accounting firms. By head office, the directory is distributed as follows.</p>

<table class="cov">
<tr><th>Region</th><th>Organisations</th></tr>
%(rows_reg)s
</table>

<p><b>What cannot.</b> No percentage is given for the share of offshore law firms, company formation firms or private banks that is mapped, because there is no public count of them: the trade is defined by not being listed. The leaked database alone names %(nint)s intermediaries, and the directory holds the few dozen most often named in the leaks and in penalties. The directory under-represents the firms of Hong Kong, Singapore and Dubai, which publish least.</p>

<p>The %(ntop)d bodies of the closing slide are a judgement, not a ranking: the regulators and registers of the centres that rank highest on the two measures above, the ministries of the states that stand behind them, the four accounting firms, the offshore law firms and formation firms most often named as the largest, the largest private banks, and the bodies that write the rules.</p>


<h2>What Is Not Covered</h2>

<table class="cov">
<tr><th>Subject and what the story covers</th><th>Depth</th></tr>
<tr><td><b>How offshore structures work</b><div class="mute">The shell company, hired directors and shareholders, bearer shares, the trust, the foundation and the stacking of them across countries. Missing: limited partnerships and protected cell companies in detail, private trust companies, insurance wrappers, and the accounting and reporting rules that apply to each.</div></td><td>Broad, one slide each</td></tr>
<tr><td><b>The centres</b><div class="mute">Secrecy scores for 141 places, the speciality of about twenty, the British and American networks, and the history in outline. Missing: a profile of each centre, the Dutch Caribbean, the Gulf beyond Dubai, Labuan and the Pacific centres in detail, and how each centre's own budget depends on the trade.</div></td><td>World data plus two networks</td></tr>
<tr><td><b>Company tax</b><div class="mute">Transfer prices, royalties and loans, Apple, Google, Luxembourg, Ireland, the receiving countries, the fall in tax rates, inversions, the minimum tax and treaties. Missing: the technical rules on transfer pricing, hybrid instruments, tax breaks for patents, the taxation of digital services, and national anti-avoidance rules. The map of intellectual property covers patents held offshore.</div></td><td>Moderate</td></tr>
<tr><td><b>Private wealth</b><div class="mute">Who owns it, where it is kept, Swiss banking cases, automatic reporting, American and Cook Islands trusts, citizenship sales, freeports, jets, yachts and property in seven places. Missing: family offices, life insurance used as a wrapper, gold and digital coins as stores of hidden wealth, residence schemes as distinct from citizenship, and inheritance and wealth tax rules by country. The map of real estate covers laundering through property.</div></td><td>Moderate</td></tr>
<tr><td><b>Crime and corruption</b><div class="mute">Thefts by heads of state, 1MDB, Angola, aid, the laundering networks, bank penalties, corporate bribery, the shadow fleet and Dubai. Missing: drug and arms trafficking in detail, trade-based laundering, cash and hawala networks, terrorist financing, and the recovery of stolen assets country by country.</div></td><td>Narrow by case</td></tr>
<tr><td><b>The builders</b><div class="mute">Mossack Fonseca, the four accounting firms, the main banks and the location of intermediaries in the leaks. Missing: a count of law firms and formation agents by centre, the regulation of each profession by country, and the revolving door between firms and governments beyond the examples given.</div></td><td>Moderate</td></tr>
<tr><td><b>Other trades</b><div class="mute">Ship registers and their costs, online gambling, coin exchanges, internet sales, Cayman funds, captive insurers, funds that sue poor countries, special economic zones, one private city, and offshore detention. Missing: fishing fleets and illegal fishing, shipbreaking, aircraft leasing, reinsurance, securitisation in detail, data centres and offshore servers, clinical trials and waste sent abroad. The maps of insurance and of the financial system cover reinsurance and securitisation more fully.</div></td><td>Broad, one slide each</td></tr>
<tr><td><b>Who pays and why it persists</b><div class="mute">Losses by country, the shift of tax to wages and spending, concentration of gains, the finance curse, the blacklists, the United Nations negotiation, registers of owners, lobbying, and the treatment of sources and journalists. Missing: country by country accounts of political donations and lobbying spending by the offshore industry, and the positions of each government in the negotiations.</div></td><td>Moderate</td></tr>
</table>

<p>Many of the measured examples are from the United States, Britain and the European Union. That reflects where courts, regulators and journalists have published the most, not where offshore is most used. For most centres there is no public record of who owns the companies registered there, which is the subject of the map.</p>
""" % {"built": BUILT, "nreg": nreg, "nwork": nwork, "ndata": ndata, "li_ser": li_ser, "nent": format(A["n"], ","), "noff": format(A["no"], ","), "nint": format(A["ni"], ","), "nunrec": format(M["Not recorded"], ","),
       "rows_type": rows_type, "npl": len(PLAYERS), "ntop": ntop, "toppct": pct(ntop, len(PLAYERS)), "top10": ", ".join(top10fsi[:-1]) + " and " + top10fsi[-1],
       "nfsi": len(cov_fsi), "fsipct": pct(len(cov_fsi), 10), "fsimiss": (("; the exception is " if len(cov_fsi) == 9 else "; the exceptions are ") + " and ".join(n for n in top10fsi if n not in pc)) if len(cov_fsi) < 10 else "",
       "neight": len(cov_eight), "eightpct": pct(len(cov_eight), 8), "rows_reg": rows_reg}

# ---------------------------------------------------------------- the atlas plate, lettered for this map
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
pa = h.index('window.PLATE_IMG = "data:image/webp;base64,') + len('window.PLATE_IMG = "data:image/webp;base64,'); pb = h.index('"', pa)
src = Image.open(io.BytesIO(base64.b64decode(h[pa:pb]))).convert("RGBA")
x0, y0, x1, y1 = 27, 997, 196, 1112
p = np.array(src).astype(np.float32)
lcol = p[y0:y1, x0:x0 + 6, :3].mean(axis=1); rcol = p[y0:y1, x1 - 6:x1, :3].mean(axis=1)
blur = lambda c: np.array(Image.fromarray(c.astype(np.uint8)[:, None, :]).filter(ImageFilter.GaussianBlur(4)))[:, 0, :].astype(np.float32)
lcol, rcol = blur(lcol), blur(rcol)
t = np.linspace(0, 1, x1 - x0)[None, :, None]
fill = lcol[:, None, :] * (1 - t) + rcol[:, None, :] * t
fill += np.random.default_rng(7).normal(0, 2.2, fill.shape)
p[y0:y1, x0:x1, :3] = np.clip(fill, 0, 255)
img = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8), "RGBA"); d = ImageDraw.Draw(img)
ink = (78, 60, 37, 255)
def font(sz):
    f = ImageFont.truetype(REPO + "stock-market-src/cinzel.ttf", sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
cx = (24 + 198) / 2
def centred(text, f, y, sp):
    w = sum(d.textlength(c, font=f) for c in text) + sp * (len(text) - 1); x = cx - w / 2
    assert w < (x1 - x0) - 6, (text, w)
    for c in text: d.text((x, y), c, font=f, fill=ink); x += d.textlength(c, font=f) + sp
centred("LEGALLY", font(19), 1017, 2.6)
d.line([(cx - 52, 1052), (cx + 52, 1052)], fill=ink, width=2)
centred("ELSEWHERE", font(16), 1064, 1.2)
buf = io.BytesIO(); img.save(buf, "WEBP", quality=90, method=6)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(HERE + "plate.webp", "wb").write(buf.getvalue())
bg = Image.new("RGBA", img.size, (20, 30, 30, 255)); bg.alpha_composite(img); bg.convert("RGB").crop((0, 960, 260, 1140)).resize((520, 360)).save("/tmp/check_cart.png")
h = h[:pa] + base64.b64encode(buf.getvalue()).decode() + h[pb:]

# ---------------------------------------------------------------- the starfield behind the map
import random as _rnd
_r = _rnd.Random(11)
_sv = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000" viewBox="0 0 1600 1000"><rect width="1600" height="1000" fill="#040a12"/>']
for _i in range(340):
    _x, _y = round(_r.uniform(0, 1600), 1), round(_r.uniform(0, 1000), 1)
    _rr = round(_r.choice([0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.3, 1.6]) * (1.5 if _r.random() < 0.05 else 1), 2)
    _o = round(_r.uniform(0.18, 0.5) + (0.3 if _rr > 1.2 else 0), 2)
    _c = _r.choice(["#e9eef4", "#e9eef4", "#dfe8f2", "#f0ece2", "#cdd9e6"])
    _sv.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>' % (_x, _y, _rr, _c, min(_o, 0.82)))
_sv.append("</svg>")
STARS = "data:image/svg+xml;base64," + base64.b64encode("".join(_sv).encode()).decode()

# ---------------------------------------------------------------- assemble
DATA_OUT = {"meta": {"built": BUILT_ISO, "title": TITLE}, "types": TYPES, "regions": REG, "parts": PARTS, "flows": FLOWS, "players": PLAYERS, "ex": EX, "cty": CTY, "gloss": RC.GLOSS, "cen": CEN,
            "series": SER, "storyser": sorted(used_ser), "pts": [], "ptk": [], "pow": None, "ba": {"pts": RINGS, "total": len(RINGS)}, "essays": ES.ESSAYS, "dg": []}
a = h.index("window.REALESTATE_DATA = "); b = h.index("</script>", a)
h = h[:a] + "window.OFFSHORE_DATA = " + json.dumps(DATA_OUT, ensure_ascii=False, separators=(",", ":")) + ";\n" + h[b:]

def rep(old_s, new_s, count=1):
    global h
    assert h.count(old_s) >= 1, "not found: " + old_s[:90]
    if count: assert h.count(old_s) == count, (h.count(old_s), old_s[:90])
    h = h.replace(old_s, new_s)
def resub(pat, new_s, flags=re.S):
    global h
    h2, n = re.subn(pat, lambda m: new_s, h, count=1, flags=flags); assert n == 1, pat[:80]; h = h2

rep("<title>The House Always Wins</title>", "<title>" + TITLE + "</title>")
rep("<h1>The House Always Wins</h1>", "<h1>" + TITLE + "</h1>")
resub(r'<p class="lede">.*?</p>', '<p class="lede">' + LEDE + "</p>")
resub(r'(?<=<div id="story" class="card scroll">).*?(?=</div>\s*<button id="storyClose")', ABOUT)
resub(r'(?<=<div id="info" class="card scroll">).*?(?=</div>\s*<button id="infoClose")', METHOD)
# engine
resub(r"/\* The House Always Wins:.*?\*/", "/* Legally Elsewhere: what offshore is, who sells it, who uses it and who pays for it.\n   Built on the shared story-map engine. The map is organised by flows: chapters that play as a story on the map.\n   Players (the major bodies, and the bodies whose findings the story rests on) sit at their head-office cities; the records are evidence inside the flows. */")
rep("const D = window.REALESTATE_DATA;", "const D = window.OFFSHORE_DATA;")
rep('vis("ba", !!S.ba || !!(STORY.f && STORY.f.id === "grab"));', 'vis("ba", !!S.ba || !!(STORY.f && TL.seg >= 0 && STORY.steps[TL.seg] && STORY.steps[TL.seg].rings));')
rep('if (s.data && s.data.k === "lm") vis("ba", true); else vis("ba", !!S.ba || STORY.f.id === "grab");', 'vis("ba", !!S.ba || !!s.rings); if (map.getLayer("ba") && map.getLayer("pins")) map.moveLayer("ba", "pins");')
rep('["get", "c"], 200, 2, 10000, 3.5, 100000, 7, 1000000, 13, 10000000, 24]', '["get", "c"], 1, 3, 100, 5, 1000, 8, 10000, 13, 50000, 20, 210000, 30]')
resub(r"Large land deals, from Land Matrix <span", "Where leaked offshore entities were registered <span")
resub(r"Every concluded deal of 200 hectares or more in the Land Matrix database that has a recorded location, as a ring sized by its area\. They appear on their own in Chapter \d+\. Hover for the investor, the area and the purpose\.",
      "Each ring is a country, territory or American state named as the place of registration in the public database of offshore leaks, sized by the number of companies, trusts and foundations registered there. They appear on their own in Chapter 2. Hover for the count.")
rep("""Number(p.c).toLocaleString("en") + ' hectares · ' + esc(p.d) + '<br>Source: Land Matrix</span>'""", """Number(p.c).toLocaleString("en") + ' entities in the leaked files were registered here<br>Source: ICIJ, Offshore Leaks Database</span>'""")
resub(r"The largest organisations in real estate, good or bad, and the regulators, auditors and researchers the story rests on, each in its headquarters city\.", "The largest bodies in the offshore system, and the researchers, journalists and inspectors the story rests on, each in its head-office city.")
resub(r"The largest owners, developers, agents, listing sites and lenders, the central banks of the ten largest property markets, and the bodies that set or lobby on the rules\.",
      "The regulators and registers of the largest centres, the states behind them, the four accounting firms, the largest offshore law firms, formation firms and private banks, and the bodies that write the rules.")
resub(r"Ticked, the map hides the smaller bodies, such as a single regulator, a trade association, a research group or a mid-sized firm, and leaves every large one\.",
      "Ticked, the map hides the smaller bodies, such as a promotional body, a mid-sized firm or a research group, and leaves every large one.")
resub(r"Each essay takes one of the main criticisms made of the property industry", "Each essay takes one of the main criticisms made of the offshore system")
rep("""ser.cats.map((c, i) => '<span>""", """ser.cats.map((c, i) => !c ? "" : '<span>""")
resub(r"Property bodies: <a href=\"https://www\.wikidata\.org/\" target=\"_blank\" rel=\"noopener\">Wikidata</a> \(CC0\) · Land deals: <a href=\"https://landmatrix\.org/\" target=\"_blank\" rel=\"noopener\">Land Matrix</a> \(CC BY 4\.0\)", "")
h = h.replace(" property bodies from Wikidata · ", " ").replace(" land deals from Land Matrix", "").replace("Property companies and housing bodies, from Wikidata", "Points")
# ---- rings on by default
rep("""One story in ' + PARTS.length + ' parts. It starts with what a roof now costs and who is shut out, then shows why the price only goes up, who collects, who wrote the rules that way and what is kept out of sight. Click a chapter to start there.""",
    """One story in ' + PARTS.length + ' parts. It starts with what offshore is and how it is built, then follows the companies, the fortunes and the criminals that use it, the other trades that moved there, and who pays for it. Click a chapter to start there.""")
rep('esc(ser.none || "Not in the study")', 'esc(ser.none || "No figure published")')
rep("S = { flows: true, players: true, schools: true, ex: false, off: {}",
    "S = { flows: true, players: true, schools: true, ba: true, ex: false, off: {}")

# ---- the place-names switch moves from the key into the basemap box
rep("""h += '<label class="chk"><input type="checkbox" id="tNames"' + (NAMES ? " checked" : "") + '><span class="sw" style="background:transparent"></span>Place names on the map</label>' +
    '<div class="desc">Untick to hide country, city and sea names on every basemap.</div>';
  $("#legBody").innerHTML = h;""", """$("#legBody").innerHTML = h;""")
rep("""  $("#tNames").addEventListener("change", (e) => { NAMES = e.target.checked; if (NAMES) BM.set(BM.current()); else applyNames(); });
  $$("#legBody .fc")""", """  $$("#legBody .fc")""")
rep("""'<div class="psec">View</div><div class="seg"><button type="button" class="btn on" data-proj="globe">Globe</button><button type="button" class="btn" data-proj="mercator">Flat map</button></div>';""",
    """'<div class="psec">View</div><div class="seg"><button type="button" class="btn on" data-proj="globe">Globe</button><button type="button" class="btn" data-proj="mercator">Flat map</button></div>' +
    '<label class="chk" style="margin-top:12px"><input type="checkbox" id="tNames"' + (NAMES ? " checked" : "") + '><span class="sw" style="background:transparent"></span>Place names on the map</label>' +
    '<div class="desc">Untick to hide country, city and sea names on every basemap.</div>';
  $("#tNames").addEventListener("change", (e) => { NAMES = e.target.checked; if (NAMES) BM.set(BM.current()); else applyNames(); });""")

# ---- no expanding ring in open water: it is drawn only where the camera sits on a named place
rep("""map.getSource("pulse").setData(FC(s.data || s.net || s.w ? [] : [ptF(s.ll)]));""",
    """const atPlace = !s.pins.length || s.pins.some((p) => Math.abs(p[0] - s.ll[0]) < 1.2 && Math.abs(p[1] - s.ll[1]) < 1.2);
  map.getSource("pulse").setData(FC(s.data || s.net || s.w || !atPlace ? [] : [ptF(s.ll)]));""")

# ---- with the slide text hidden, the note on what is drawn stays, and each box opens the other
rep("""if (TL.textOff) { el.innerHTML = '<button type="button" class="btn" id="slideOpen" style="width:100%">Show the slide text</button>'; el.classList.add("on"); el.classList.add("mini");""",
    """if (TL.textOff) { el.innerHTML = (s && s.m ? '<div class="sl-h"><span>Chapter ' + (f.i + 1) + ' · slide ' + (k + 1) + ' of ' + n + '</span></div><div class="sl-m" style="margin-top:4px;border-top:0;padding-top:0"><b>On the map.</b> ' + esc(s.m) + '</div>' : '') + '<button type="button" class="btn" id="slideOpen" style="width:100%;margin-top:8px">Show the slide text</button>'; el.classList.add("on"); el.classList.add("mini");""")
rep("""'</span><button type="button" class="tog" id="slideX" title="Hide the slide text">&times;</button></div>'""",
    """'</span><button type="button" class="tog" id="slideMini" title="Show only the note on what the map is drawing">On the map</button><button type="button" class="tog" id="slideX" title="Hide the slide text">&times;</button></div>'""")
rep("""$("#slideX").addEventListener("click", () => { TL.textOff = true; const b = $("#tlText"); if (b) b.classList.add("off"); showSlide(TL.seg); });""",
    """$("#slideX").addEventListener("click", () => { TL.textOff = true; const b = $("#tlText"); if (b) b.classList.add("off"); showSlide(TL.seg); });
  $("#slideMini").addEventListener("click", () => { TL.textOff = true; const b = $("#tlText"); if (b) b.classList.add("off"); showSlide(TL.seg); });""")

# ---- read aloud follows an open essay, and returns to the story when it is closed
rep("""function rdText() {
  const f = STORY.f; if (!f) return "";""",
    """function rdEssay() {
  const sel = S.sel; if (!sel || sel[0] !== "m" || !$("#det").classList.contains("open")) return null;
  return ESSAYS.find((x) => x.id === sel[1]) || null;
}
function rdText() {
  const m = rdEssay(); if (m) return "Reference library. " + m.title + ". " + rdPlain(m.kick) + " " + rdPlain(m.html);
  const f = STORY.f; if (!f) return "";""")
rep("""function rdNext() {
  const f = STORY.f; if (!RD.on || !f) return;""",
    """function rdNext() {
  if (rdEssay()) { rdStop(); return; }
  const f = STORY.f; if (!RD.on || !f) return;""")
rep("""    if (!STORY.f) openFlow(FLOWS[0].id, true, false); else rdSpeak();""",
    """    if (rdEssay()) rdSpeak(); else if (!STORY.f) openFlow(FLOWS[0].id, true, false); else rdSpeak();""")
rep("""  show('<div class="hp">' + h + '</div>', ["m", id]);
  map.getSource("plinks").setData(FC([]));""",
    """  show('<div class="hp">' + h + '</div>', ["m", id]);
  map.getSource("plinks").setData(FC([]));
  if (RD.on) setTimeout(rdSpeak, 120);""")
rep("""function closeDet() { $("#det").classList.remove("open"); S.sel = null;""",
    """function closeDet() { const wasEssay = !!rdEssay(); $("#det").classList.remove("open"); S.sel = null;
  if (wasEssay && RD.on) { if (STORY.f) setTimeout(rdSpeak, 120); else rdStop(); }""")

# ---- the library box
rep("""'<div class="desc"><b style="font-weight:400;color:#f0ece4">Not part of the story, and not needed to follow it.</b> Each essay""",
    """'<div class="desc">Each essay""")

# ---- stars behind the globe and the flat map
rep("#map{position:absolute;inset:0;background:#040a12}", "#map{position:absolute;inset:0;background:#040a12 url(\"" + STARS + "\") center/cover no-repeat}")
rep("#rcol:has(#slide.mini){width:230px}", "#rcol:has(#slide.mini){width:min(340px,calc(100vw - 24px))}")

h = re.sub(r"Property companies, developers, property trusts, housing associations and cooperatives, mortgage banks and estate agencies recorded in Wikidata, each at its own location or headquarters\. Zoom in to separate them and hover for the name, kind and country\. Wikidata records some countries in far more detail than others\.", "", h)
h = h.replace("Unnamed property body", "Unnamed").replace("'Source: Wikidata</span>'", "'</span>'")
rep('"circle-color": P.ln, "circle-opacity": 0.16,\n             "circle-stroke-color": P.ln, "circle-stroke-width": 0.9, "circle-stroke-opacity": 0.75,', '"circle-color": P.ln, "circle-opacity": 0.3,\n             "circle-stroke-color": "#ffffff", "circle-stroke-width": 1.5, "circle-stroke-opacity": 0.95,')
rep('map.setPaintProperty("ba", "circle-stroke-color", P.ln);', 'map.setPaintProperty("ba", "circle-stroke-color", "#ffffff");')
left = [m for m in re.findall(r"real estate|property industry|Land Matrix|House Always|REALESTATE|housing bodies", h[h.rindex("<script>"):])]
print("left-over template words in engine:", collections.Counter(left))
open(OUT, "w", encoding="utf-8").write(h)
print("written", OUT, len(h), "bytes;", NWORDS, "words of text")
