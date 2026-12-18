# -*- coding: utf-8 -*-
"""Builds financial_system.html (Other People's Money) on the shared story-map engine, taken from religion.html.
Run:  python3 build.py   (paths below are those of the build machine and need adjusting)"""
import json, re, sys, os, base64, math
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import story as S, orgs as OG, records as RC, pages as PG, nodes as ND, essays as ES
import geonamescache

REPO = "/home/claude/maps/"
TEMPLATE = REPO + "religion.html"
OUT = HERE + "out/financial_system.html"
BUILT = "17 December 2026"

base = json.load(open(HERE + "data/base.json"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in base["cty"].items()}
ISO2NAME = {v["iso"]: n for n, v in CTY.items()}
REG = base["regions"]; CEN = base["cen"]
def region_of(ll):
    best, bd = None, 1e9
    for r in REG:
        d = ((ll[0] - r["ll"][0]) ** 2 + (ll[1] - r["ll"][1]) ** 2) ** .5
        if d < bd: best, bd = r["k"], d
    return best

# ---------------------------------------------------------------- country series
wb = json.load(open(HERE + "data/wb2.json"))
WBI = "https://data.worldbank.org/indicator/"
def wbser(k, label, unit, breaks, fmt=None):
    v = {i: [round(x[0], 2), x[1]] for i, x in wb[k]["v"].items() if i in ISO2NAME}
    s = {"label": label, "unit": unit, "breaks": breaks, "src": WBI + wb[k]["ind"], "srcname": "World Bank (" + wb[k]["ind"] + ")", "v": v}
    if fmt: s["fmt"] = fmt
    return s
SER = {
 "bankassets": wbser("bankassets", "Assets of banks, per cent of GDP", "%", [30, 60, 100]),
 "mcap": wbser("mcap", "Value of listed companies, per cent of GDP", "%", [25, 50, 100]),
 "nim": wbser("nim", "Bank net interest margin, per cent", "%", [2, 3.5, 5]),
 "insassets": wbser("insassets", "Assets of insurance companies, per cent of GDP", "%", [5, 20, 50]),
 "pension": wbser("pension", "Assets of pension funds, per cent of GDP", "%", [5, 20, 50]),
 "conc5": wbser("conc5", "Share of bank assets held by the five largest banks, per cent", "%", [60, 75, 90]),
 "credit": wbser("credit", "Domestic credit to the private sector, per cent of GDP", "%", [30, 60, 100]),
 "spread": wbser("spread", "Lending rate minus deposit rate, percentage points", "", [3, 5, 8]),
 "remcost": wbser("remcost", "Average cost of sending money to this country, per cent of the sum sent", "%", [3, 6, 9]),
 "acct": wbser("acct", "Adults with an account, per cent", "%", [40, 60, 80]),
}
_c, _b = wb["credit"]["v"], wb["bankcredit"]["v"]
SER["bankshare"] = {"label": "Share of lending to households and businesses that comes from banks, per cent", "unit": "%", "breaks": [50, 80, 95], "invert": True,
                    "src": WBI + "FD.AST.PRVT.GD.ZS", "srcname": "World Bank (FD.AST.PRVT.GD.ZS divided by FS.AST.PRVT.GD.ZS)",
                    "v": {i: [round(min(100.0, 100 * _b[i][0] / _c[i][0]), 1), _b[i][1]] for i in _b if i in _c and i in ISO2NAME and _c[i][0] > 0 and _b[i][1] == _c[i][1]}}
SER["acct"]["invert"] = True
extra = json.load(open(REPO + "central-bank-src/out/extra.json"))
cr = {i: sum(1 for e in v.get("crises", []) if not e.get("border")) for i, v in extra.items() if i in ISO2NAME}
SER["crises"] = {"label": "Systemic banking crises, 1970 to 2025", "unit": "", "fmt": "int", "breaks": [1, 2, 3], "labs": ["None listed", "One", "Two", "Three or more"], "none": "Not shown",
                 "src": "https://www.imf.org/en/Publications/WP", "srcname": "Laeven and Valencia, Systemic Banking Crises Database, 1970 to 2025 (International Monetary Fund)", "v": {i: [cr.get(i, 0), 2025] for i in ISO2NAME}}
def cnt(k, f): return sum(1 for v in SER[k]["v"].values() if f(v[0]))
def fv(rate, n=480, pay=200): m = rate / 12; return pay * ((1 + m) ** n - 1) / m
f0, f1 = fv(0.05), fv(0.035)
def rnd(x): return format(int(round(x, -3)), ",")
N = dict(bankassets_n=len(SER["bankassets"]["v"]), bankassets_100=cnt("bankassets", lambda x: x >= 100), mcap_n=len(SER["mcap"]["v"]), mcap_hi=cnt("mcap", lambda x: x >= 100),
         nim_n=len(SER["nim"]["v"]), nim_hi=cnt("nim", lambda x: x >= 5), insassets_n=len(SER["insassets"]["v"]), pension_n=len(SER["pension"]["v"]), pension_hi=cnt("pension", lambda x: x >= 50),
         conc5_n=len(SER["conc5"]["v"]), conc5_75=cnt("conc5", lambda x: x >= 75), conc5_90=cnt("conc5", lambda x: x >= 90),
         credit_n=len(SER["credit"]["v"]), credit_100=cnt("credit", lambda x: x >= 100), credit_low=cnt("credit", lambda x: x < 30),
         spread_n=len(SER["spread"]["v"]), spread_hi=cnt("spread", lambda x: x >= 8), remcost_n=len(SER["remcost"]["v"]), remcost_hi=cnt("remcost", lambda x: x >= 6),
         acct_n=len(SER["acct"]["v"]), acct_40=cnt("acct", lambda x: x < 40),
         bankshare_n=len(SER["bankshare"]["v"]), bankshare_hi=cnt("bankshare", lambda x: x >= 95), bankshare_usa=str(round(SER["bankshare"]["v"]["USA"][0])), conc5_can=str(round(SER["conc5"]["v"]["CAN"][0])),
         crises_n=cnt("crises", lambda x: x >= 1), crises_multi=cnt("crises", lambda x: x >= 2), crises_total=sum(v[0] for v in SER["crises"]["v"].values()),
         fee_none=rnd(f0), fee_some=rnd(f1), fee_gap=rnd(f0 - f1), fee_pct=str(round(100 * (f0 - f1) / f0)),
         pen_drop=str(round(100 * (1 - fv(0.04) / fv(0.05)))))
print("counts", N)
V = lambda k, i: SER[k]["v"][i][0]
assert V("mcap", "USA") >= 100, V("mcap", "USA")
assert 17 <= int(N["pen_drop"]) <= 24, N["pen_drop"]

# ---------------------------------------------------------------- organisations
gc = geonamescache.GeonamesCache(); CITIES = gc.get_cities(); GCC = gc.get_countries()
def city_ll(name, cc):
    best = None
    for c in CITIES.values():
        if c["countrycode"] != cc: continue
        if c["name"] == name or name in c.get("alternatenames", []):
            if c["name"] == name and (best is None or best[2] != name or c["population"] > best[3]): best = (c["latitude"], c["longitude"], c["name"], c["population"])
            elif best is None or (best[2] != name and c["population"] > best[3]): best = (c["latitude"], c["longitude"], c["name"], c["population"])
    return best
for p in OG.O:
    if p["k"] == "sp": p["d"] = p["d"].replace("It also half-owns the S&P 500 and Dow Jones indexes.", "It also owns most of the company behind the S&P 500 and Dow Jones indexes.")
    if p["k"] == "citi": p["d"] = p["d"].replace("A New York bank with branches or licences in more countries than any other American bank.", "A New York bank with one of the widest international networks of any bank.")
GEO2 = json.load(open(HERE + "data/geo2.json")); GEO1 = json.load(open(HERE + "data/geo.json"))
PLAY = []; missing = []; seen_ll = {}; HOW = {"osm": 0, "hand": 0, "wd": 0}
for p in OG.O:
    assert p["c"] in CTY, p["c"]
    q = dict(k=p["k"], n=p["n"], t=p["t"], c=p["c"], city=p["city"], url=p["url"], cite=p["cite"], d=p["d"], sm=p["sm"], own=[], prec="city", links=OG.LINKS.get(p["k"], []), flows=[])
    g2, g1 = GEO2.get(p["k"], {}), GEO1.get(p["k"], {})
    if p["t"] == "gsib" and p["ll"]: la, ln = p["ll"]; q["prec"] = "address"
    elif g2.get("ll"): la, ln = g2["ll"]; q["prec"] = "address"; HOW[g2.get("type") == "manual" and "hand" or "osm"] += 1
    elif g1.get("ll") and g1.get("how", "").startswith("wikidata"): la, ln = g1["ll"]; q["prec"] = "address"; HOW["wd"] += 1
    elif p["ll"]: la, ln = p["ll"]
    else:
        f = city_ll(p["city"], p["cc"])
        if not f: missing.append((p["k"], p["city"], p["cc"])); continue
        la, ln = f[0], f[1]
    # bodies in the same building or city centre are set a few dozen metres apart, so each can be clicked once zoomed in; the offset never changes with zoom
    key = (round(la, 4), round(ln, 4)); n = seen_ll.get(key, 0); seen_ll[key] = n + 1
    if n: th = n * 2.39996; r = 0.0004 * math.sqrt(n); la, ln = la + r * math.sin(th), ln + r * math.cos(th) / math.cos(math.radians(la))
    q["lat"], q["lng"] = round(la, 5), round(ln, 5)
    PLAY.append(q)
assert not missing, missing
N_DIR = len(PLAY)
# secrecy jurisdictions: every one the Financial Secrecy Index 2025 ranks
TERR = {"AIA": ["Anguilla", -63.05, 18.22, "United Kingdom"], "CUW": ["Curaçao", -68.93, 12.11, "Netherlands"], "TCA": ["Turks and Caicos Islands", -71.14, 21.46, "United Kingdom"], "PRI": ["Puerto Rico", -66.11, 18.47, "United States"],
        "GGY": ["Guernsey", -2.54, 49.46, "United Kingdom"], "CYM": ["Cayman Islands", -81.38, 19.29, "United Kingdom"], "COK": ["Cook Islands", -159.78, -21.21, "New Zealand"], "VGB": ["British Virgin Islands", -64.62, 18.43, "United Kingdom"],
        "BMU": ["Bermuda", -64.78, 32.29, "United Kingdom"], "MSR": ["Montserrat", -62.21, 16.74, "United Kingdom"], "VIR": ["US Virgin Islands", -64.93, 18.34, "United States"], "GUM": ["Guam", 144.75, 13.47, "United States"],
        "HKG": ["Hong Kong", 114.17, 22.32, "China"], "GIB": ["Gibraltar", -5.35, 36.14, "United Kingdom"], "ASM": ["American Samoa", -170.70, -14.28, "United States"], "IMN": ["Isle of Man", -4.48, 54.15, "United Kingdom"],
        "ABW": ["Aruba", -70.03, 12.52, "Netherlands"], "MAC": ["Macao", 113.54, 22.20, "China"], "JEY": ["Jersey", -2.11, 49.19, "United Kingdom"]}
OFWHOM = {"United Kingdom": "the United Kingdom", "Netherlands": "the Kingdom of the Netherlands", "United States": "the United States", "China": "China", "New Zealand": "New Zealand"}
I3 = {v["iso3"]: v for v in GCC.values()}
NICE = {"Korea, Rep.": "South Korea", "Turkiye": "Turkey", "Russia": "Russia", "Czech Republic": "Czechia"}
fsi = sorted([(v["fsi"]["rank"], i, v["fsi"]) for i, v in extra.items() if v.get("fsi")])
NF = len(fsi); nterr = 0
for rank, i, f in fsi:
    if i in ISO2NAME:
        c = ISO2NAME[i]; nm = NICE.get(c, c); g = I3.get(i); ll = None
        if g and g.get("capital"):
            x = city_ll(g["capital"], g["iso"])
            if x: ll = [x[1], x[0]]
        if not ll: ll = CEN[i]
        city = g["capital"] if g and g.get("capital") else nm; tail = ""
    else:
        assert i in TERR, i
        nm, ln, la, c = TERR[i]; ll = [ln, la]; city = nm; nterr += 1
        tail = " It is a territory of " + OFWHOM[c] + ", not a sovereign state."
    d = (nm + " ranks " + str(rank) + " of " + str(NF) + " on the Tax Justice Network's Financial Secrecy Index 2025, with a secrecy score of " + str(round(f["score"])) + " out of 100. "
         "The score measures how far its laws and practices let money be held without the owner being known. The rank also weighs how much of the world's cross-border financial business it handles." + tail)
    PLAY.append(dict(k="fsi_" + i.lower(), n=nm + " (secrecy rank " + str(rank) + ")", t="haven", c=c, city=city, lat=round(ll[1], 4), lng=round(ll[0], 4), url="https://fsi.taxjustice.net/", cite="Tax Justice Network, Financial Secrecy Index 2025",
                     d=d, sm=0, own=[], prec="city", links=[], flows=[]))
for q in PLAY: q["r"] = region_of([q["lng"], q["lat"]])
TOP = ["jpm", "citi", "bofa", "gs", "ms", "wfc", "bny", "statestreet", "icbc", "abc", "boc", "ccb", "bocom", "bnp", "ca", "bpce", "socgen", "mufg", "smfg", "mizuho", "hsbc", "barclays", "stanchart", "rbc", "td", "deutsche", "ubs", "ing", "santander",
       "tch", "cls", "cme", "dtcc", "iceclearcredit", "occ", "euroclear", "clearstream", "lch", "swift", "sp", "moodys", "fitch", "deloitte", "pwc", "ey", "kpmg", "blackrock", "vanguard", "fidelity"]
GSIBK = [p["k"] for p in OG.O if p["t"] == "gsib"]
def expand(pl): return GSIBK if pl == ["__gsib__"] else TOP if pl == ["__top__"] else pl
for q in PLAY:
    if q["k"] in TOP: q["top"] = 1
PBY = {p["k"]: p for p in PLAY}
assert len(PBY) == len(PLAY), "duplicate organisation key"
for k, ls in OG.LINKS.items():
    for k2, _ in ls: assert k2 in PBY and k in PBY, (k, k2)
TK = {t[0] for t in OG.TYPES}
for p in PLAY: assert p["t"] in TK, p["t"]
assert sum(1 for p in PLAY if p["t"] == "gsib") == 29
N.update(n_reg=sum(1 for p in PLAY if p["t"] == "reg"), n_haven=NF, n_terr=nterr, n_dir=N_DIR)

# ---------------------------------------------------------------- records
STAT = {"research": "study", "press": "reported", "company": "filing", "reference": "reported", "court": "ruling", "official": "official"}
EXK = list(RC.R.keys()); EX = []
for k in EXK:
    e = dict(RC.R[k]); assert e["c"] in CTY, e["c"]; assert (not e["org"]) or e["org"] in PBY, e["org"]; e["status"] = STAT[e["status"]]; EX.append(e)
EXI = {k: i for i, k in enumerate(EXK)}

# ---------------------------------------------------------------- the story
TXT = ["title", "kick", "sum", "bridge", "out", "rec"]
def f(x): return x % N if "%(" in x else x
BAD = ["dearer", " our ", "Our ", "investigat", " I ", " my ", "My ", " me ", "middlemen", "in the middle", "village", "website", "Welcome to Your Galaxy", "Chapter 9 goes"]
def nice(c): return NICE.get(c, c)
def join(xs): xs = list(xs); return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
NIDX = {n["id"]: i for i, n in enumerate(ND.NODES)}; NBY = {n["id"]: n for n in ND.NODES}
FLOWS = []; used_ex = set(); ndata = 0; nreg = 0; last_node = -1
LOOK_ACROSS = ("what", "misconduct", "power", "whole")  # chapters that look across the layers instead of walking down them
for fl in S.FLOWS:
    fl = dict(fl)
    for k in TXT: fl[k] = f(fl[k])
    for bad in BAD: assert bad not in " ".join(fl[k] for k in TXT), (bad, fl["title"])
    steps = []; xs, ys = [], []; fcty = {}; fpl = []; fex = []; regs = set()
    for s_ in fl["steps"]:
        s_ = dict(s_); s_["t"] = f(s_["t"]); s_["note"] = f(s_["note"]) if s_["note"] else s_["note"]; s_["pl"] = expand(s_["pl"])
        for bad in BAD: assert bad not in " " + s_["t"] + " ", (bad, s_["cap"])
        for c in s_["add"]: assert c in CTY, c
        for k in s_["pl"]: assert k in PBY, k
        for d in s_["dg"]: assert d in NIDX and not NBY[d].get("ext"), d
        if s_["dg"] and fl["id"] not in LOOK_ACROSS:
            assert NIDX[s_["dg"][0]] >= last_node, ("the story must walk the diagram downwards", s_["cap"]); last_node = NIDX[s_["dg"][0]]
        if s_["data"] and not s_["pl"] and s_["dg"]: s_["pl"] = [k for k in (GSIBK if s_["dg"][0] == "gsib" else NBY[s_["dg"][0]]["o"]) if k in PBY]
        exi = [EXI[k] for k in s_["ex"]]; used_ex.update(s_["ex"])
        ser = SER[s_["data"]["k"]] if s_["data"] else None
        if ser:
            ndata += 1
            m = s_["note"] or ("Every country with a published figure is shaded, in four bands shown in the key; countries left clear have no published figure. Nothing is left out. Hovering over a country shows its figure and the year it is for. Source: " + ser["srcname"] + ".")
            if s_["data"]["k"] == "crises": m = "Every country is shaded by the number of systemic banking crises the database lists for it between 1970 and 2025, leaving aside episodes the authors mark as borderline. The palest tone means none is listed. Source: " + ser["srcname"] + "."
            regs.update(r["k"] for r in REG)
            if s_["pl"]: m += " Highlighted circles: " + ("the five banks named in the text" if s_["data"]["k"] == "conc5" else NBY[s_["dg"][0]].get("hl", "the " + NBY[s_["dg"][0]]["n"].lower() + " in the directory")) + ", each at its headquarters; other organisations are hidden."
        else:
            bits = []
            for ri, role in enumerate(fl["roles"]):
                cs = [nice(c) for c, r in s_["add"].items() if r == ri]
                if cs: bits.append(role + ": " + join(cs) + ".")
            if s_["an"]: bits.append("Lines: " + "; ".join(a_ + " to " + b_ for a_, b_ in s_["an"]) + ".")
            if s_["pins"]: bits.append("Labelled points: " + ", ".join(p[2] for p in s_["pins"]) + ".")
            if s_["pl"] and not s_["note"]: bits.append("Highlighted circles: the organisations named in this slide, each at its headquarters; every other organisation is dimmed.")
            if exi: bits.append("Diamond: where the documented record behind this slide is placed.")
            bits.append(s_["note"] or "Only places named in this slide or its source are drawn; earlier lines in the chapter stay on, fainter.")
            m = " ".join(bits)
            for a_ in s_["arcs"]:
                assert abs(a_[0][0] - a_[1][0]) < 180, ("line would cross the Pacific edge", s_["cap"])
                for pt in a_: xs.append(pt[0]); ys.append(pt[1])
            for p in s_["pins"]: xs.append(p[0]); ys.append(p[1])
            for k in s_["pl"]: xs.append(PBY[k]["lng"]); ys.append(PBY[k]["lat"])
            if not s_["pl"] and not s_["w"]: xs.append(s_["ll"][0]); ys.append(s_["ll"][1])
            for c in s_["add"]: regs.add(CTY[c]["r"])
            for k in s_["pl"]: regs.add(PBY[k]["r"])
        if s_["reg"]: nreg += 1
        steps.append({"y": s_["y"], "p": s_["p"], "ll": s_["ll"], "z": s_["z"], "cap": s_["cap"], "t": s_["t"], "w": s_["w"], "nosrc": False, "reg": s_["reg"], "m": m, "plt": None,
                      "add": {} if s_["data"] else s_["add"], "arcs": s_["arcs"], "an": s_["an"], "pins": s_["pins"], "pl": s_["pl"], "ex": exi, "src": s_["src"], "net": None, "data": s_["data"], "dg": s_["dg"], **({"top": True} if s_.get("top") else {})})
        assert bool(s_["reg"]) == s_["t"].startswith("Regional Example: ") == s_["cap"].startswith("Regional Example: "), s_["cap"]
        for c, r in s_["add"].items(): fcty[c] = r
        for k in s_["pl"]:
            if k not in fpl: fpl.append(k)
        for i in exi:
            if i not in fex: fex.append(i)
    bb = [min(xs), min(ys), max(xs), max(ys)] if xs else [-170, -50, 170, 70]
    if not xs: regs.update(r["k"] for r in REG)
    order = [r["k"] for r in REG]
    FLOWS.append({"id": fl["id"], "part": fl["part"], "scope": fl["scope"], "title": fl["title"], "kick": fl["kick"], "sum": fl["sum"], "out": fl["out"], "roles": fl["roles"], "steps": steps,
                  "players": fpl, "src": fl["src"], "rec": fl["rec"], "bridge": fl["bridge"], "cty": fcty, "ex": fex, "bb": bb, "regs": [k for k in order if k in regs]})
    for k in fpl: PBY[k]["flows"].append(fl["id"])
    for c, r in fcty.items(): CTY[c]["flows"].append([fl["id"], r])
ESS_CASES = {k for e_ in ES.E for k in e_["cases"]}
assert used_ex | ESS_CASES == set(EXK), ("records used nowhere", set(EXK) - used_ex - ESS_CASES)
for p in PLAY: CTY[p["c"]]["players"].append(p["k"])
for i, e in enumerate(EX): CTY[e["c"]]["ex"].append(i)
ids = [x["id"] for x in FLOWS]; assert len(ids) == len(set(ids))
unused = [p["k"] for p in PLAY if p["t"] not in ("haven", "sm") and not p["flows"]]
print("organisations in no slide:", len(unused), unused)

# ---------------------------------------------------------------- the diagram and the essays
first = {}
for fi, fl in enumerate(FLOWS):
    for k, st_ in enumerate(fl["steps"]):
        for j, d in enumerate(st_["dg"]):
            if d not in first or (j == 0 and first[d][2] > 0): first[d] = (fl["id"], k, j)
DGN = []
for n in ND.NODES:
    o = GSIBK if n["id"] == "gsib" else [k for k in n["o"] if k in PBY]
    assert n.get("ext") or n.get("out") or n["id"] in first, ("diagram node with no slide", n["id"])
    if n["id"] == "exch": o = [p["k"] for p in PLAY if p["t"] == "sm"]
    DGN.append({"id": n["id"], "t": n["t"], "n": n["n"], "s": n["s"], "ext": n.get("ext", ""), "out": bool(n.get("out")), "o": o, "go": list(first[n["id"]][:2]) if n["id"] in first else None})
DG = {"tiers": ND.TIERS, "nodes": DGN, "edges": ND.EDGES}
MECHS = []
for e_ in ES.E:
    for k in e_["cases"]: assert k in EXI, k
    for k in e_["ents"]: assert k in PBY, k
    for bad in BAD: assert bad not in " " + e_["summary"] + " " + e_["why"] + " ", (bad, e_["id"])
    cs = [EXI[k] for k in e_["cases"]]
    ch = [fl["id"] for fl in FLOWS if set(fl["ex"]) & set(cs)]
    MECHS.append(dict(id=e_["id"], title=e_["title"], scale=e_["scale"], summary=e_["summary"], why=e_["why"], cases=cs, ents=e_["ents"], ch=ch))
assert len(MECHS) == 13
DATA = {"meta": {"built": "2026-12-15", "title": PG.TITLE}, "types": OG.TYPES, "regions": REG, "parts": S.PARTS, "flows": FLOWS, "players": PLAY, "ex": EX,
        "cty": CTY, "gloss": RC.GLOSS, "cen": CEN, "series": SER, "dg": DG, "mechs": MECHS}
# ---------------------------------------------------------------- the dots: financial institutions from Wikidata (an item under two classes is drawn once, under the first class in this order)
KN = [["central", "central bank"], ["csd", "central securities depository"], ["clearing", "clearing house"], ["exchange", "stock exchange or trading venue"], ["futures", "futures exchange"], ["depins", "deposit insurance scheme"],
      ["regulator", "financial regulatory agency"], ["rating", "credit rating agency"], ["creditbureau", "credit bureau"], ["insurer", "insurance company"], ["pension", "pension fund"], ["sovfund", "sovereign wealth fund"],
      ["devbank", "development bank"], ["creditunion", "credit union"], ["invbank", "investment bank"], ["hedge", "hedge fund"], ["pe", "private equity firm"], ["asset", "asset management company"], ["broker", "brokerage firm"],
      ["crypto", "cryptocurrency exchange"], ["payproc", "payment service provider"], ["paysys", "payment system"], ["trust", "trust company"], ["invest", "investment company"], ["bank", "bank"], ["finserv", "financial services company"]]
PTS = []; kc = []; seen = set()
for ki, (fn, lab) in enumerate(KN):
    n0 = len(PTS)
    wdf = HERE + "data/wd/" + fn + ".json"
    if not os.path.exists(wdf): wdf = REPO + "finance-src/data/wd/" + fn + ".json"   # the fifteen classes downloaded for finance.html
    for x in json.load(open(wdf)):
        q = x["i"]["value"].rsplit("/", 1)[-1]; m = re.match(r"Point\(([-\d.eE]+) ([-\d.eE]+)\)", x["c"]["value"])
        if q in seen or not m: continue
        seen.add(q); nm = x.get("iLabel", {}).get("value", ""); nm = "" if re.fullmatch(r"Q\d+", nm) else nm
        PTS.append([round(float(m.group(1)), 4), round(float(m.group(2)), 4), nm, ki, x.get("ccLabel", {}).get("value", "")])
    kc.append(len(PTS) - n0)
DATA["pts"] = PTS; DATA["ptk"] = [k[1] for k in KN]; DATA["pow"] = {"total": len(PTS), "file": ""}
N.update(pts_total=format(len(PTS), ","), n_kinds=len(KN), pts_kinds="; ".join(lab + " " + format(n, ",") for (fn, lab), n in sorted(zip(KN, kc), key=lambda z: -z[1])))
print("dots", len(PTS), dict(zip([k[0] for k in KN], kc)))
nslides = sum(len(x["steps"]) for x in FLOWS)
words = sum(len(re.sub(r"<[^>]+>", " ", x["sum"] + " " + x["bridge"] + " " + x["out"]).split()) + sum(len(s["t"].split()) for s in x["steps"]) for x in FLOWS)
print(len(S.PARTS), "parts", len(FLOWS), "chapters", nslides, "slides", len(PLAY), "organisations", len(EX), "records", len(SER), "country series", words, "story words")
_prose = re.sub(r'https?://[^"]+', "", json.dumps(FLOWS, ensure_ascii=False))  # the word list is for the prose, not for source addresses
for bad in BAD + ["%("]:
    assert bad not in _prose, bad
    assert bad == "%(" or bad not in " " + PG.ABOUT + PG.METHOD + PG.LEDE + " ", bad

# ---------------------------------------------------------------- the page
h = open(TEMPLATE, encoding="utf-8").read()
PN = dict(N); PN.update(n_tiers=len(ND.TIERS), n_nodes=len(ND.NODES), n_ext=sum(1 for n in ND.NODES if n.get("ext")), n_essays=len(MECHS), n_records=len(EX), n_wd=HOW["wd"], n_hand=HOW["hand"], n_cityonly=sum(1 for p in PLAY if p["prec"] == "city" and p["t"] != "haven"), parts=len(S.PARTS), chapters=len(FLOWS), slides=nslides, orgs=len(PLAY), small=sum(1 for p in PLAY if p["sm"]), built=BUILT, n_data_slides=ndata, n_reg_slides=nreg)
def sub(a, b, count=1):
    global h
    assert h.count(a) >= 1, "not found: " + a[:70]
    assert count == 0 or h.count(a) == count, ("count", h.count(a), a[:70])
    h = h.replace(a, b)
sub("""map.addSource("schools", { type: "vector", url: "pmtiles://" + new URL(GIGA.file, location.href).href, attribution: 'Places of worship © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors' });""",
    """map.addSource("schools", { type: "geojson", data: { type: "FeatureCollection", features: D.pts.map((p) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { n: p[2], r: D.ptk[p[3]], d: p[4] } })) }, attribution: 'Financial institutions: <a href="https://www.wikidata.org/" target="_blank" rel="noopener">Wikidata</a> (CC0)' });""")
sub("""addL({ id: "schools", type: "circle", source: "schools", "source-layer": "pow",
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 0.55, 3, 0.7, 5, 1.0, 7, 1.5, 9, 2.3, 13, 4],""", """addL({ id: "schools", type: "circle", source: "schools",
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 1, 1.1, 4, 1.7, 7, 2.5, 9, 3.3, 13, 5],""")
sub(""" + " places of worship from OpenStreetMap")""", """ + " financial institutions from Wikidata")""")
sub("""Places of worship, from OpenStreetMap <span""", """Financial institutions, from Wikidata <span""")
sub("""Every church, mosque, temple, synagogue and shrine that OpenStreetMap volunteers have mapped, apart from those tagged as schools or town halls. Zoom in to separate them and hover for the name and religion. Remember the first chapter while you look: each dot is a collection point.""",
    """Banks, insurers, exchanges, brokers, funds, depositories, clearing houses, payment systems and regulators recorded in Wikidata, each at its own location or headquarters. Zoom in to separate them and hover for the name, kind and country.""")
sub("""esc(p.n || "Unnamed place of worship")""", """esc(p.n || "Unnamed institution")""")
sub("""'Source: OpenStreetMap contributors</span>'""", """'Source: Wikidata</span>'""")
sub("<title>The Business of Belief</title>", "<title>" + PG.TITLE + "</title>")
sub("<h1>The Business of Belief</h1>", "<h1>" + PG.TITLE + "</h1>")
a = h.index('  <p class="lede">'); b = h.index("</p>", a) + 4
h = h[:a] + '  <p class="lede">' + PG.LEDE + "</p>" + h[b:]
a = h.index('<div id="story" class="card scroll">') + len('<div id="story" class="card scroll">'); b = h.index('</div>\n<button id="storyClose"')
h = h[:a] + PG.ABOUT % PN + "\n" + h[b:]
a = h.index('<div id="info" class="card scroll">') + len('<div id="info" class="card scroll">'); b = h.index('</div>\n<button id="infoClose"')
h = h[:a] + PG.METHOD % PN + "\n" + h[b:]
a = h.index("window.RELIGION_DATA = "); b = h.index("\n", a)
h = h[:a] + "window.FINSYS_DATA = " + json.dumps(DATA, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";" + h[b:]
sub("const D = window.RELIGION_DATA;", "const D = window.FINSYS_DATA;")
a = h.index('window.PLATE_IMG = "data:image/webp;base64,') + len('window.PLATE_IMG = "data:image/webp;base64,'); b = h.index('"', a)
if len(sys.argv) > 1 and sys.argv[1] == "plate0":
    open(HERE + "plate0.webp", "wb").write(base64.b64decode(h[a:b])); print("wrote plate0.webp"); sys.exit()
h = h[:a] + base64.b64encode(open(HERE + "plate.webp", "rb").read()).decode() + h[b:]
sub("""/* The Business of Belief: who runs organised religion, who holds its money, what governments use it for.""", """/* Other People's Money: how the financial system is built, how money moves through it, who runs it and what it charges.""")
sub("The major organisations in organised religion, good or bad, and the courts, inquiries and researchers the story rests on, each in its headquarters city.",
    "The major organisations in the financial system, good or bad, each at its headquarters address, and every jurisdiction ranked by the Financial Secrecy Index, at its capital.")
sub("Each is its own point at every zoom; where several share a city they sit in a small ring around it.", "Each stays at its own location at every zoom; bodies in the same building sit a few metres apart and separate when zoomed in.")
sub("Show only the bodies most responsible <span", "Narrow to the core of the system <span")
sub("""Bodies that direct a very large membership from one centre, hold a government\\'s power over a religion, link such bodies across borders, or pay and lobby for their aims, whether or not the story names them.""",
    """A filter on the organisations above. Ticked, it leaves only those that official lists and published rankings place at the centre: the 29 banks designated too big to fail, the payment and settlement utilities the United States has designated, the two international depositories, LCH, Swift, the three large rating agencies, the four audit networks and the three largest asset managers.""")
sub("""Ticked, the map hides the smaller bodies that are here only because the story names them, such as a single ministry or a local campaign group, and leaves every large one.""",
    """Ticked, the map hides the smaller bodies, such as a second-tier rating agency or a trade association, and leaves every large one.""")
sub('''<div class="desc">Ticked, the map hides the smaller bodies, such as''', '''<div class="desc" style="margin:0 0 4px 22px">A second filter on the organisations above. Ticked, the map hides the smaller bodies, such as''')
sub("""It starts with a short overview, then works down: how governments enforce belief and choose the leaders, what those in power get back, where the money goes, and what happens to the member.""",
    """It walks down the hierarchy shown in the diagram below, one body at a time, from the committees that write the rules to the public at the bottom.""")
sub("the dashes run the way money, authority or people move.", "the dashes run the way money, orders or securities move.")
sub("Being on this map says only that this body is a significant part of organised religion, or of the record about it, not that it has done anything wrong.",
    "Being on this map says only that this body is a significant part of the financial system, not that it has done anything wrong.")
sub("map = window.religionMapGL = BM.maplibre;", "map = window.finsysMapGL = BM.maplibre;")
sub("window.religionMap = {", "window.finsysMap = {")
sub("""CulpritsBasemaps.create("map", { initial: "hell",""", """CulpritsBasemaps.create("map", { initial: "atlas",""")
# lines between places never wrap across the Pacific edge of the map
sub("""  while (x2 - x1 > 180) x2 -= 360; while (x2 - x1 < -180) x2 += 360;
  const dx = x2 - x1, dy = y2 - y1, d = Math.hypot(dx, dy);""", """  const dx = x2 - x1, dy = y2 - y1, d = Math.hypot(dx, dy);""")
# a legend with its own labels (used for counts)
sub("""  const b = ser.breaks, lab = (x) => fmtv(x, ser), out = [];
  for (let i = 0; i <= b.length; i++) out.push('<span><i class="sw" style="background:' + binCol(i, ser) + '"></i>' + (i === 0 ? "under " + lab(b[0]) : i === b.length ? lab(b[i - 1]) + " or more" : lab(b[i - 1]) + " to " + lab(b[i])) + '</span>');
  return '<div class="dleg">' + out.join("") + '<span><i class="sw" style="background:transparent;border:1px solid var(--line)"></i>No figure published</span></div>';""",
    """  const b = ser.breaks, lab = (x) => fmtv(x, ser), out = [];
  for (let i = 0; i <= b.length; i++) out.push('<span><i class="sw" style="background:' + binCol(i, ser) + '"></i>' + (ser.labs ? esc(ser.labs[i]) : i === 0 ? "under " + lab(b[0]) : i === b.length ? lab(b[i - 1]) + " or more" : lab(b[i - 1]) + " to " + lab(b[i])) + '</span>');
  return '<div class="dleg">' + out.join("") + (ser.labs ? '' : '<span><i class="sw" style="background:transparent;border:1px solid var(--line)"></i>No figure published</span>') + '</div>';""")
exec(open(HERE + "engine_patch.py", encoding="utf-8").read())
# the engine's layer of accused clergy is not used here: drop its legend entry and tooltip
_n = len(h); h = "\n".join(l for l in h.split("\n") if not ('data-lay="ba"' in l or "BishopAccountability.org, read on" in l or 'f.layer.id === "ba"' in l)); assert len(h) < _n
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h), "bytes")
js = h[h.index("const D = window.FINSYS_DATA;"):]
for w in ["religio", "worship", "church", "belief", "faith", "bishop", "abuse"]:
    hits = [m.start() for m in re.finditer(w, js, flags=re.I)]
    if hits: print("left in code:", w, len(hits), "|", js[max(0, hits[0] - 70):hits[0] + 70].replace("\n", " "))
pre = h[:h.index("window.FINSYS_DATA")]
pre = re.sub(r'window\.PLATE_IMG = "[^"]*"', "", pre)
for w in ["religio", "worship", "church", "belief", "faith", "bishop"]:
    hits = [m.start() for m in re.finditer(w, pre, flags=re.I)]
    if hits: print("left before data:", w, len(hits), "|", pre[max(0, hits[0] - 70):hits[0] + 70].replace("\n", " "))
