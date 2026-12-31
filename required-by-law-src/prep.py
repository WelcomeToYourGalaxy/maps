# -*- coding: utf-8 -*-
"""Builds data/series.json: the world data that shades the map on each slide.
Run from the repository root's required-by-law-src folder:  python3 prep.py <repo dir>/
Sources: series already built for this site's other story maps (read out of their pages), the World Bank API, Our World in Data,
the CIA World Factbook open-data mirror, UNCTAD files kept in data/, and Wikipedia tables (the vote on the UN declaration)."""
import json, re, sys, os, csv, io, collections
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; sys.path.insert(0, HERE)
import wp
REPO = sys.argv[1] if len(sys.argv) > 1 else HERE + "../"

def page_data(fn):
    h = open(REPO + fn, encoding="utf-8").read(); m = re.search(r"window\.([A-Z_]+_DATA) = ", h); a = m.end(); b = h.index("\n", a)
    return json.loads(h[a:b].rstrip(";"))
base = page_data("stock_market.html")
CTY = base["cty"]; ISO = {v["iso"]: n for n, v in CTY.items()}
S = {}

# ---------------------------------------------------------------- series lifted from the site's other maps
def lift(fn, k, **over):
    s = dict(page_data(fn)["series"][k]); s.pop("code", None)
    s["v"] = {i: v for i, v in s["v"].items() if i in ISO}
    s.update(over); return s
def ordinal(s, labs, shift, invert):
    """a V-Dem style score: values become 0-based places in labs; invert=True shades the first label darkest"""
    s = dict(s); s["v"] = {i: [int(round(v[0])) - shift, v[1]] for i, v in s["v"].items()}
    for k in ("cat", "mc", "cats", "breaks", "fmt", "unit"): s.pop(k, None)
    s["labs"] = labs; s["invert"] = invert; return s
pol = page_data("police_corruption.html")["series"]
for k, new in (("just", "just"), ("exbribe", "exbribe"), ("jucomp", "jucomp")):
    s = dict(pol[k]); s["v"] = {i: v for i, v in s["v"].items() if i in ISO}
    S[new] = ordinal(s, s["cats"], 1, False)       # first label is the best state, so the last is shaded darkest
S["wjp23"] = lift("police_corruption.html", "wjp23")
leg = page_data("legislature.html")["series"]["wealth"]
S["wealth"] = {"label": leg["label"], "src": leg["src"], "srcname": leg["srcname"], "none": leg["none"], "labs": leg["labs"], "invert": True,
               "v": {i: [int(round(v[0])), v[1]] for i, v in leg["v"].items() if i in ISO}}
S["lm"] = lift("real_estate.html", "lm")
S["ctl"] = lift("offshore.html", "ctl"); S["fsi"] = lift("offshore.html", "fsi"); S["sp"] = lift("offshore.html", "sp"); S["flag"] = lift("offshore.html", "flag")
S["mcap"] = lift("finance.html", "mcap"); S["oop"] = lift("insurance.html", "oop")
ip = page_data("intellectual_property.html")["series"]["upov"]
S["upov"] = {"label": ip["label"], "src": ip["src"], "srcname": ip["srcname"], "none": ip["none"], "labs": ip["cats"], "cols": ["#a9bfa0", "#4c7a55"],
             "v": {i: [int(v[0]) if isinstance(v[0], int) and v[0] < 2 else 0, v[1]] for i, v in ip["v"].items() if i in ISO}}
print("upov raw values", sorted({v[0] for v in ip["v"].values()}), ip.get("cb"))

# ---------------------------------------------------------------- World Bank
def wbser(ind, label, breaks, srcname, unit="", fmt=None, source=None, invert=False, none=None, dec=2):
    d = wp.wb(ind, source); v = {i: [round(x[0], dec), x[1]] for i, x in d.items() if i in ISO}
    s = {"label": label, "unit": unit, "breaks": breaks, "src": "https://data.worldbank.org/indicator/" + ind, "srcname": srcname, "v": v}
    if fmt: s["fmt"] = fmt
    if invert: s["invert"] = True
    if none: s["none"] = none
    return s
DB = "https://archive.doingbusiness.org/en/data/exploretopics/protecting-minority-investors"
S["suits"] = wbser("PROT.MINOR.INV.EASE.SHARE.LGL.XD.010.DB1519", "How easily shareholders can sue a company's directors, from 0 to 10", [4, 6, 8],
                   "World Bank, Doing Business 2020, protecting minority investors: ease of shareholder suits index", fmt="int", source=1, dec=0)
S["suits"]["src"] = DB
S["dirliab"] = wbser("PROT.MINOR.INV.IC.PRIN.EXT.DIR.LGL.010.XD", "How far directors can be held liable to shareholders for self-dealing, from 0 to 10", [3, 5, 8],
                     "World Bank, Doing Business 2020, protecting minority investors: extent of director liability index", fmt="int", source=1, dec=0)
S["dirliab"]["src"] = DB
S["minrent"] = wbser("NY.GDP.MINR.RT.ZS", "Income from mining of metals and minerals, as a share of national income (GDP)", [0.5, 2, 5, 10], "World Bank, mineral rents (NY.GDP.MINR.RT.ZS)", unit="%")
S["oilrent"] = wbser("NY.GDP.PETR.RT.ZS", "Income from oil, as a share of national income (GDP)", [1, 5, 15, 30], "World Bank, oil rents (NY.GDP.PETR.RT.ZS)", unit="%")
S["water"] = wbser("SH.H2O.SMDW.ZS", "People with safely managed drinking water, per cent", [25, 50, 75, 95], "World Bank, from the WHO and UNICEF Joint Monitoring Programme (SH.H2O.SMDW.ZS)", unit="%", invert=True, dec=1)
S["poison"] = wbser("SH.STA.POIS.P5", "Deaths from unintentional poisoning, for every 100,000 people", [0.5, 1, 2], "World Bank, from the World Health Organization (SH.STA.POIS.P5)", fmt="d1")

# ---------------------------------------------------------------- Our World in Data
def owid(slug):
    t = wp.get("https://ourworldindata.org/grapher/%s.csv?v=1&csvType=full&useColumnShortNames=true" % slug, wait=1.0)
    rows = list(csv.reader(io.StringIO(t))); head = rows[0]; out = {}
    for r in rows[1:]:
        if len(r) < 4 or not r[1] or r[3] == "": continue
        iso, y = r[1], int(r[2])
        try: val = float(r[3])
        except ValueError: continue
        if iso in ISO and (iso not in out or y > out[iso][1]): out[iso] = [val, y]
    return out, head
d, head = owid("prison-population-rate"); print("owid prison", head, len(d), d.get("USA"))
S["prison"] = {"label": "People in prison, for every 100,000 people", "unit": "", "fmt": "int", "breaks": [100, 200, 400], "src": "https://ourworldindata.org/grapher/prison-population-rate",
               "srcname": "World Prison Brief and UN Office on Drugs and Crime, via Our World in Data", "v": {i: [round(v[0]), v[1]] for i, v in d.items()}}
d, head = owid("cocoa-bean-production"); print("owid cocoa", head, len(d), d.get("CIV"))
S["cocoa"] = {"label": "Cocoa beans grown in a year, tonnes", "unit": "", "fmt": "num", "breaks": [10000, 100000, 500000], "src": "https://ourworldindata.org/grapher/cocoa-bean-production",
              "srcname": "Food and Agriculture Organization of the United Nations, via Our World in Data", "none": "No cocoa crop reported", "v": {i: [round(v[0]), v[1]] for i, v in d.items() if v[0] > 0}}

# ---------------------------------------------------------------- UNCTAD (files kept from the first build)
iia = json.load(open(HERE + "data/iia.json")); isds = json.load(open(HERE + "data/isds.json"))["by"]
S["iia"] = {"label": "Investment treaties signed", "unit": "", "breaks": [10, 40, 80], "fmt": "int", "src": "https://investmentpolicy.unctad.org/international-investment-agreements",
            "srcname": "UNCTAD, International Investment Agreements Navigator", "v": {i: [int(v[0]), v[1]] for i, v in iia["v"].items() if i in ISO and v[0] > 0}}
S["isds"] = {"label": "Times sued by foreign investors under a treaty", "unit": "", "breaks": [5, 15, 30], "fmt": "int", "src": "https://investmentpolicy.unctad.org/investment-dispute-settlement",
             "srcname": "UNCTAD, Investment Dispute Settlement Navigator, data to 31 December 2023", "none": "No known claim", "v": {i: [int(v["n"]), 2023] for i, v in isds.items() if i in ISO and v.get("n", 0) > 0}}
S["home"] = {"label": "Claims brought against other countries by this country's investors", "unit": "", "breaks": [5, 20, 60], "fmt": "int", "src": "https://investmentpolicy.unctad.org/investment-dispute-settlement",
             "srcname": "UNCTAD, Investment Dispute Settlement Navigator, data to 31 December 2023", "none": "No known claim by its investors", "v": {i: [int(v["home"]), 2023] for i, v in isds.items() if i in ISO and v.get("home", 0) > 0}}

# ---------------------------------------------------------------- CIA World Factbook: the legal system of each country
ALIAS = {"Korea, South": "Korea, Rep.", "Korea, North": "Korea, DPR", "Turkey (Turkiye)": "Turkiye", "Turkey": "Turkiye", "Czechia": "Czech Republic", "Congo, Democratic Republic of the": "Congo, Dem. Rep.",
         "Congo, Republic of the": "Congo, Rep.", "Burma": "Myanmar", "Bahamas, The": "Bahamas", "Gambia, The": "Gambia", "Saint Kitts and Nevis": "St. Kitts and Nevis", "Saint Lucia": "St. Lucia",
         "Saint Vincent and the Grenadines": "St. Vincent and the Grenadines", "Micronesia, Federated States of": "Micronesia", "Holy See (Vatican City)": "Vatican City", "Holy See": "Vatican City", "Turkey (Türkiye)": "Turkiye", "Türkiye": "Turkiye"}
LEGAL = ["Civil law", "Civil law with religious or customary law", "Common law", "Common law with religious or customary law", "Civil and common law mixed", "Religious law, or another system"]
def legal_class(t):
    t = t.lower(); first = t.split(";")[0]
    civ = "civil" in first or "roman-dutch" in first or "napoleonic" in first; com = "common law" in first or "common-law" in first
    rel = "islamic" in t or "sharia" in t or "religious" in t or "customary" in t or "canon" in t
    if civ and com: return 4
    if civ: return 1 if rel else 0
    if com: return 3 if rel else 2
    return 5
fb = json.load(open(REPO + "legislature-src/data/factbook_gov.json")); v = {}; tip = {}; miss = []
for path, (name, _) in fb.items():
    nm = ALIAS.get(name, name)
    if nm not in CTY: continue
    try: d = json.loads(wp.get("https://raw.githubusercontent.com/factbook/factbook.json/master/" + path, wait=0.15))
    except Exception as ex: miss.append(name); continue
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>|&nbsp;", " ", d.get("Government", {}).get("Legal system", {}).get("text", ""))).strip()
    if not t: miss.append(name); continue
    iso = CTY[nm]["iso"]; v[iso] = [legal_class(t), 2026]; tip[iso] = "The Factbook's wording: " + (t[:170] + ("…" if len(t) > 170 else ""))
print("legal systems", len(v), "missing", miss)
S["legal"] = {"label": "The kind of legal system", "src": "https://github.com/factbook/factbook.json", "srcname": "CIA World Factbook, \"Legal system\" field (2026 edition, open-data mirror), grouped for this map",
              "labs": LEGAL, "cols": ["#6f8f6a", "#a9bfa0", "#8c3f3f", "#c49a92", "#7b6a93", "#8a8f80"], "none": "Not classified", "v": v, "tip": tip}

# ---------------------------------------------------------------- hand-typed sets, each from the source named
def setser(label, labs, cols, groups, src, srcname, none, yr=""):
    v = {}
    for gi, names in enumerate(groups):
        for n in names:
            assert n in CTY, n; v[CTY[n]["iso"]] = [gi, yr]
    return {"label": label, "labs": labs, "cols": cols, "src": src, "srcname": srcname, "none": none, "v": v}
S["recov"] = wbser("RESLV.ISV.RCOV.RT", "What creditors recover when a company goes bankrupt, cents on the dollar", [20, 40, 60, 80],
                   "World Bank, Doing Business 2020, resolving insolvency: recovery rate", fmt="int", source=1, invert=True, dec=0)
S["recov"]["src"] = "https://archive.doingbusiness.org/en/data/exploretopics/resolving-insolvency"
S["ndns"] = wbser("IC.BUS.NDNS.ZS", "New limited liability companies registered in a year, for every 1,000 people of working age", [1, 3, 8, 15],
                  "World Bank, Entrepreneurship Database (IC.BUS.NDNS.ZS)", fmt="d1", dec=1)

# International Labour Organization: share of employees who belong to a trade union
t = wp.get("https://rplumber.ilo.org/data/indicator/?id=ILR_TUMT_NOC_RT_A&format=.csv", wait=1.0); d = {}
for r in list(csv.reader(io.StringIO(t)))[1:]:
    if len(r) < 5 or not r[4]: continue
    iso, y = r[0], int(r[3][:4])
    if iso in ISO and (iso not in d or y > d[iso][1]): d[iso] = [round(float(r[4]), 1), y]
S["union"] = {"label": "Employees who belong to a trade union, per cent", "unit": "%", "breaks": [10, 20, 40], "invert": True, "src": "https://ilostat.ilo.org/topics/union-membership/",
              "srcname": "International Labour Organization, ILOSTAT, trade union density rate (latest year for each country)", "v": d}
print("union", len(d), d.get("USA"), d.get("SWE"), d.get("FRA"), d.get("DEU"), d.get("IND"))

# board seats for workers: the table in Wikipedia's article, read on 30 December 2026 (kept in data/wikipedia_board_representation.json)
S["codet"] = setser("Does the law give workers seats on company boards?", ["Yes, in private companies above a set size", "Only in state-owned companies", "No general law"], ["#4c7a55", "#a9bfa0", "#8c3f3f"],
    [["Austria", "Croatia", "Denmark", "Finland", "France", "Germany", "Hungary", "Luxembourg", "Netherlands", "Norway", "Slovakia", "Slovenia", "Sweden"],
     ["Czech Republic", "Greece", "Ireland", "Poland", "Israel"],
     ["Belgium", "Bulgaria", "Cyprus", "Estonia", "Italy", "Latvia", "Lithuania", "Malta", "Portugal", "Romania", "Spain", "Switzerland", "United Kingdom", "Australia", "Canada", "New Zealand", "United States", "Chile", "Japan", "Korea, Rep.", "Turkiye"]],
    "https://en.wikipedia.org/wiki/Worker_representation_on_corporate_boards_of_directors", "Wikipedia, Worker representation on corporate boards of directors, table of laws by country (read 30 December 2026)", "Not in the comparison", 2026)

# the vote on the UN Declaration on the Rights of Indigenous Peoples, 13 September 2007: the lists in Wikipedia's article, which cites the UN press release GA/10612
t = json.load(open(HERE + "data/wikipedia_undrip.json"))["parse"]["wikitext"]["*"]
def vlist(tag):
    m = re.search(r"\{\{" + tag + r"\}\}\s*\|\s*\d+\s*\|(.*?)<ref", t, flags=re.S); assert m, tag
    return [x.strip() for x in re.split(r",\s*(?:and\s+)?|\s+and\s+(?=[A-Z][a-z]+<|[A-Z][a-z ]+$)", re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", m.group(1))) if x.strip()]
UNA = dict(ALIAS); UNA.update({"Russian Federation": "Russia", "Côte d'Ivoire": "Cote d'Ivoire", "São Tomé and Príncipe": "Sao Tome and Principe", "United Republic of Tanzania": "Tanzania", "Swaziland": "Eswatini", "Cape Verde": "Cabo Verde",
    "Democratic Republic of the Congo": "Congo, Dem. Rep.", "Congo": "Congo, Rep.", "Republic of the Congo": "Congo, Rep.", "Democratic People's Republic of Korea": "Korea, DPR", "North Korea": "Korea, DPR", "Republic of Korea": "Korea, Rep.", "South Korea": "Korea, Rep.",
    "Brunei Darussalam": "Brunei", "Lao People's Democratic Republic": "Laos", "Syrian Arab Republic": "Syria", "Viet Nam": "Vietnam", "Republic of Moldova": "Moldova", "The former Yugoslav Republic of Macedonia": "North Macedonia", "Macedonia": "North Macedonia",
    "Iran (Islamic Republic of)": "Iran", "Micronesia (Federated States of)": "Micronesia", "Federated States of Micronesia": "Micronesia", "Bolivia (Plurinational State of)": "Bolivia", "Venezuela (Bolivarian Republic of)": "Venezuela", "Timor-Leste": "Timor-Leste", "East Timor": "Timor-Leste",
    "Czechia": "Czech Republic", "United States": "United States", "United States of America": "United States", "Bahamas": "Bahamas", "Burma": "Myanmar", "Libyan Arab Jamahiriya": "Libya", "Saint Lucia": "St. Lucia", "Saint Vincent and the Grenadines": "St. Vincent and the Grenadines", "Saint Kitts and Nevis": "St. Kitts and Nevis"})
groups = []; unm = []
for tag in ("no\\|Reject", "maybe\\|Abstain", "yes\\|Approve", "tba\\|Absent"):
    try: names = vlist(tag)
    except AssertionError: names = None
    groups.append(names)
if groups[2] is None:
    m = re.search(r"\|143\s*\|(.*?)<ref", t, flags=re.S); assert m
    groups[2] = [x.strip() for x in re.split(r",\s*(?:and\s+)?", re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", m.group(1))) if x.strip()]
print("UN vote lists", [len(g) for g in groups])
v = {}
for gi, names in enumerate(groups):
    for n in names:
        nm = UNA.get(n, n)
        if nm not in CTY: unm.append(n); continue
        v[CTY[nm]["iso"]] = [gi, 2007]
print("vote names not on the map:", unm)
S["undrip"] = {"label": "Vote on the UN Declaration on the Rights of Indigenous Peoples, 13 September 2007", "labs": ["Voted against", "Abstained", "Voted for", "Absent from the vote"], "cols": ["#8c2f39", "#c79a94", "#8fa58a", "#c9c5b8"],
               "src": "https://en.wikipedia.org/wiki/Declaration_on_the_Rights_of_Indigenous_Peoples", "srcname": "United Nations press release GA/10612, as listed in Wikipedia, Declaration on the Rights of Indigenous Peoples", "none": "Not a member of the United Nations in 2007, or not matched", "v": v}
json.dump(S, open(HERE + "data/series.json", "w"), ensure_ascii=False)
print({k: len(s["v"]) for k, s in S.items()})

# ---------------------------------------------------------------- round 4: measures for the slides added on land, labour, chemicals, loans, sales and secrecy
S = json.load(open(HERE + "data/series.json"))
S["crises"] = lift("finance.html", "crises"); S["extdebt"] = lift("finance.html", "extdebt"); S["imfcond"] = lift("finance.html", "imfcond")
S["icij_o"] = lift("offshore.html", "icij_o"); S["own"] = lift("real_estate.html", "own"); S["wjp85"] = lift("police_corruption.html", "wjp85")
s3 = page_data("intellectual_property.html")["series"]["s301"]; order = sorted({v[0] for v in s3["v"].values()})
print("s301 raw", order, s3["cats"], s3.get("cb"))
S["s301"] = {"label": s3["label"], "src": s3["src"], "srcname": s3["srcname"], "none": "Not listed", "labs": s3["cats"], "cols": ["#c9b3ad", "#b98a84", "#9c4f4c", "#6e2730"],
             "v": {i: [v[0], ""] for i, v in s3["v"].items() if i in ISO}}
S["rents"] = wbser("NY.GDP.TOTL.RT.ZS", "Income from oil, gas, coal, minerals and forests, as a share of national income (GDP)", [1, 5, 10, 20], "World Bank, total natural resources rents (NY.GDP.TOTL.RT.ZS)", unit="%")
def owidser(slug, label, breaks, srcname, dec=1, **k):
    d, head = owid(slug); print("owid", slug, head, len(d))
    s = {"label": label, "unit": "", "breaks": breaks, "src": "https://ourworldindata.org/grapher/" + slug, "srcname": srcname + ", via Our World in Data", "v": {i: [round(v[0], dec), v[1]] for i, v in d.items()}}; s.update(k); return s
S["pest"] = owidser("pesticide-use-per-hectare-of-cropland", "Pesticide used on each hectare of cropland, kilograms a year", [1, 3, 6, 12], "Food and Agriculture Organization of the United Nations", fmt="d1")
S["migr"] = owidser("migrant-stock-share", "People born in another country, per cent of the population", [3, 10, 25, 50], "United Nations, International Migrant Stock", unit="%")
rows = list(csv.reader(io.StringIO(wp.get("https://ourworldindata.org/grapher/european-overseas-colonies-and-their-colonizers.csv?v=1&csvType=full&useColumnShortNames=true"))))[1:]
last = {}
for r in rows:
    if r[1] in ISO and r[3] and not r[3].startswith("z") : last.setdefault(r[1], collections.Counter())[r[3]] += 1
print("colony categories", collections.Counter(c for x in last.values() for c in x), len(last))
COL = ["United Kingdom", "France", "Spain", "Portugal"]
S["colony"] = {"label": "The European power that held the country as an overseas colony for longest, 1462 to today", "labs": ["Britain", "France", "Spain", "Portugal", "Germany, the Netherlands, Belgium or Italy"],
               "cols": ["#8c3f3f", "#7b6a93", "#6f8f6a", "#5f7f8c", "#b59a92"], "none": "Not held as an overseas colony by these powers", "src": "https://ourworldindata.org/grapher/european-overseas-colonies-and-their-colonizers",
               "srcname": "Becker, Colonial Dates Dataset, via Our World in Data", "v": {i: [COL.index(c.most_common(1)[0][0]) if c.most_common(1)[0][0] in COL else 4, ""] for i, c in last.items()}}
json.dump(S, open(HERE + "data/series.json", "w"), ensure_ascii=False)
