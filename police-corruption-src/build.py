# -*- coding: utf-8 -*-
"""Builds police_corruption.html (Standard Procedure) on the shared story-map engine, taken from religion.html.
Run:  python3 build.py [out.html]"""
import json, re, sys, os, base64
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"; DATA = HERE + "data/"
sys.path.insert(0, HERE)
import common as S, s0, s1, s2, s3, orgs as OG, records as RC, pages as PG

REPO = os.environ.get("MAPS_REPO", HERE + "../"); TEMPLATE = REPO + "religion.html"
OUT = sys.argv[1] if len(sys.argv) > 1 else REPO + "police_corruption.html"
BUILT = "1 January 2027"

h = open(TEMPLATE, encoding="utf-8").read()
a = h.index("window.RELIGION_DATA = ") + len("window.RELIGION_DATA = "); b = h.index("\n", a)
old = json.loads(h[a:b].rstrip(";"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in old["cty"].items()}
ISO2NAME = {v["iso"]: n for n, v in CTY.items()}
REG = old["regions"]; CEN = old["cen"]

# ---------------------------------------------------------------- country series
raw = json.load(open(DATA + "series.json")); LY = json.load(open(DATA + "layers.json"))
SER = {}
SER["bribe"] = {"label": "People in contact with the police who paid a bribe, per cent", "unit": "%", "fmt": "int", "breaks": [10, 30, 50], "src": S.AB112,
                "srcname": "Afrobarometer 2024/2025 and Transparency International, Global Corruption Barometer regional editions, 2016 to 2021",
                "v": {i: [v[0], v[1]] for i, v in raw["bribe"].items() if i in ISO2NAME}, "tip": {i: "source: " + v[2] for i, v in raw["bribe"].items() if i in ISO2NAME}}
SER["wjp23"] = {"label": "Police and military do not use office for private gain, score out of 100 (lower is more corrupt)", "unit": "", "fmt": "int", "breaks": [33, 50, 67], "invert": True, "src": S.WJP,
                "srcname": "World Justice Project, Rule of Law Index 2025, sub-factor 2.3", "v": {i: [int(round(v[0] * 100)), v[1]] for i, v in raw["wjp23"].items() if i in ISO2NAME}}
SER["pkill"] = {"label": "People killed by police, for every 10 million people", "unit": "", "fmt": "d1", "breaks": [5, 30, 100], "src": S.WP_POL,
                "srcname": "Wikipedia, List of countries with annual rates and counts for killings by law enforcement officers",
                "v": {i: [round(v[0], 1), v[1]] for i, v in raw["pkill"].items() if i in ISO2NAME}, "tip": {i: v[2] + " people killed" for i, v in raw["pkill"].items() if i in ISO2NAME}}
SER["sea"] = {"label": "Influence of criminal actors inside the state, score from 1 to 10", "unit": "", "fmt": "d1", "breaks": [4, 6, 8], "src": S.GITOC,
              "srcname": "Global Initiative Against Transnational Organized Crime, Global Organized Crime Index 2025, state-embedded actors", "v": {i: [v[0], v[1]] for i, v in raw["sea"].items() if i in ISO2NAME}}
raw2 = json.load(open(DATA + "series2.json"))
SER["polcor"] = {"label": "People who say most or all police are corrupt, per cent", "unit": "%", "fmt": "int", "breaks": [10, 33, 50], "src": S.AB112,
                 "srcname": "Afrobarometer 2024/2025 and Transparency International, Global Corruption Barometer country cards, 2019 to 2021",
                 "v": {i: [v[0], v[1]] for i, v in raw2["polcor"].items() if i in ISO2NAME}, "tip": {i: "source: " + v[2] for i, v in raw2["polcor"].items() if i in ISO2NAME}}
raw5 = json.load(open(DATA + "series5.json"))
SER["polrate"] = {"label": "Police officers per 100,000 people", "unit": "", "fmt": "int", "breaks": [150, 300, 450], "src": S.WP_POLNUM,
                  "srcname": "List of countries and dependencies by number of police officers, citing national police bodies, Eurostat and the United Nations",
                  "v": {i: [v[0], v[1]] for i, v in raw5["polrate"].items() if i in ISO2NAME}, "tip": {i: v[2] for i, v in raw5["polrate"].items() if i in ISO2NAME}}
SER["solved"] = {"label": "People convicted for every ten homicide victims, by region", "unit": "", "fmt": "int", "breaks": [2, 3, 4], "cat": True, "mc": True, "src": S.GSH,
                 "cats": ["Europe: about 8 convicted for every 10 victims", "Asia: about 6", "Americas: fewer than 2"], "none": "No regional figure published",
                 "srcname": "UNODC, Global Study on Homicide 2023 (regional figures for 2021)",
                 "v": {i: [v[0], v[1]] for i, v in raw2["solved"].items() if i in ISO2NAME}, "tip": {i: "regional figure for " + v[2] + ", not a figure for this country" for i, v in raw2["solved"].items() if i in ISO2NAME}}
raw3 = json.load(open(DATA + "series3.json"))
VDEM = "https://www.v-dem.net/data/the-v-dem-dataset/"
def keep(d): return {i: [v[0], v[1]] for i, v in d.items() if i in ISO2NAME}
SER["wjp81"] = {"label": "Criminal investigation system is effective, score out of 100 (lower is worse)", "unit": "", "fmt": "int", "breaks": [33, 50, 67], "invert": True, "src": S.WJP,
                "srcname": "World Justice Project, Rule of Law Index 2025, sub-factor 8.1", "v": keep(raw3["wjp81"])}
SER["wjp85"] = {"label": "Criminal justice system is free of corruption, score out of 100 (lower is more corrupt)", "unit": "", "fmt": "int", "breaks": [33, 50, 67], "invert": True, "src": S.WJP,
                "srcname": "World Justice Project, Rule of Law Index 2025, sub-factor 8.5", "v": keep(raw3["wjp85"])}
def vdem(key, label, cats, var):
    return {"label": label, "unit": "", "fmt": "int", "breaks": [2, 3, 4, 5], "cat": True, "mc": True, "cats": cats, "none": "No score for 2025", "src": VDEM,
            "srcname": "V-Dem Institute, V-Dem Dataset version 16, expert scores for 2025: " + var, "v": keep(raw3[key])}
SER["tort"] = vdem("tort", "Torture by police and other state officials", ["Non-existent", "A few isolated cases", "Practised occasionally", "Practised frequently, and leaders are not working to prevent it", "Practised systematically, and approved by the leaders of government"], "v2cltort")
SER["theft"] = vdem("theft", "How often public employees take public funds or resources for personal or family use", ["Never or hardly ever", "Occasionally", "About half the time", "Often", "Constantly"], "v2exthftps")
SER["just"] = vdem("just", "Secure and effective access to justice (as scored for men)", ["Almost always observed", "Usually observed", "Inconsistently observed", "Usually not established or widely respected", "Non-existent"], "v2clacjstm")
SER["rspct"] = vdem("rspct", "Whether public officials apply the law rigorously and impartially", ["The law is generally fully respected by public officials", "Mostly respected; arbitrary or biased administration is limited", "Modestly respected; arbitrary or biased administration is moderate", "Weakly respected; arbitrary or biased administration is widespread", "Not respected; arbitrary or biased administration is rampant"], "v2clrspct")
SER["trnslw"] = vdem("trnslw", "Whether laws are clear and enforced in a predictable way", ["Very strong: laws are made and enforced in a non-arbitrary way", "Fairly strong", "Somewhat limited: enforcement is rather arbitrary in some parts of the country", "Severely limited: laws are more often than not made or enforced arbitrarily", "Almost non-existent: completely arbitrary"], "v2cltrnslw")
SER["excrpt"] = vdem("excrpt", "How routinely public employees grant favours in exchange for bribes", ["Never or hardly ever", "Scattered: a small minority, from time to time", "Sometimes: about half or fewer", "Common: a majority of public employees, regularly", "Extremely common: most public employees, almost all the time"], "v2excrptps")
# towns that depend on fines, by American state: [over 10 per cent of general revenue, over 20 per cent], Governing 2019
FINES = json.load(open(DATA + "fines_by_state.json")); ST = json.load(open(DATA + "us_states.json"))
assert sum(v[0] for v in FINES.values()) == 583 and sum(v[1] for v in FINES.values()) == 284 and len(FINES) == 33 and set(FINES) <= {x["p"] for x in ST}
SER["fines"] = {"label": "Towns, cities and counties that take more than a tenth of their budget from fines", "unit": "", "fmt": "int", "breaks": [5, 20, 50], "geo": "us", "src": S.GOV_STATES,
                "none": "None recorded, or no accounts found", "srcname": "Governing, Local Governments With High Fine Revenues, by State (2019)", "nm": {x["p"]: x["n"] for x in ST},
                "v": {k: [v[0], 2019] for k, v in FINES.items()}, "tip": {k: "%d of them take more than a fifth" % v[1] for k, v in FINES.items()}}
SER["harjrn"] = vdem("harjrn", "Harassment of journalists by governmental or other powerful actors", ["Journalists are never harassed", "Rarely, and those responsible would be punished", "Some who offend powerful actors are forced to stop", "Almost always harassed and eventually forced to stop", "No journalist dares to offend powerful actors"], "v2meharjrn")
SER["acjstw"] = vdem("acjstw", "Secure and effective access to justice for women", ["Almost always observed", "Usually observed", "Inconsistently observed", "Usually not established or widely respected", "Non-existent"], "v2clacjstw")
SER["csrep"] = vdem("csrep", "Whether the government represses civil society organisations", ["No", "Weakly", "Moderately", "Substantially", "Severely"], "v2csreprss")
SER["lginv"] = vdem("lginv", "How likely the legislature is to investigate illegal activity by the executive", ["Certain or nearly certain", "Likely", "As likely as not", "Unlikely", "Extremely unlikely"], "v2lginvstp")
SER["exbribe"] = vdem("exbribe", "How routinely heads of state, ministers or their agents grant favours for bribes", ["It never, or hardly ever, happens", "Occasionally, but it is not expected", "It happens but is unpredictable", "More often than not", "It is routine and expected"], "v2exbribe")
SER["juacc"] = vdem("juacc", "How often judges found responsible for serious misconduct are removed or disciplined", ["Always", "Usually", "About half of the time", "Seldom", "Never"], "v2juaccnt")
V = lambda k, i: SER[k]["v"][i][0]
def cnt(k, f): return sum(1 for v in SER[k]["v"].values() if f(v[0]))
# figures quoted in the text, checked against the data
assert [V("bribe", i) for i in ["LBR", "GIN", "VEN", "MEX", "THA", "IND", "IDN", "BGR", "TWN", "NGA", "KEN", "UGA", "TCD", "COG"]] == [75, 71, 62, 52, 47, 42, 41, 15, 67, 54, 54, 59, 65, 65]
eu = ["AUT", "BEL", "BGR", "HRV", "CYP", "DNK", "EST", "FIN", "FRA", "DEU", "GRC", "HUN", "IRL", "ITA", "LVA", "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE"]
assert max(V("bribe", i) for i in eu) == 15 and sum(1 for i in eu if V("bribe", i) <= 5) >= 20
for i in ["USA", "CAN", "RUS", "AUS", "SAU", "CZE"]: assert i not in SER["bribe"]["v"], i
over50 = sorted(ISO2NAME[i] for i, v in SER["bribe"]["v"].items() if v[0] > 50 and CTY[ISO2NAME[i]]["r"] == CTY["Kenya"]["r"])
assert [V("wjp23", i) for i in ["COD", "KHM", "CMR", "KEN", "UGA", "MEX", "NGA", "IND", "DNK", "FIN"]] == [20, 21, 25, 26, 26, 31, 35, 43, 97, 97]
PKC = lambda i: raw["pkill"][i][2]
assert [PKC(i) for i in ["VEN", "PHL", "BRA", "SLV", "USA", "GBR", "JPN"]] == ["5286", "6069+", "6602", "1087", "1096", "3", "2"]
for i in ["CHN", "RUS", "SAU"]: assert i not in SER["pkill"]["v"], i
assert V("pkill", "BRA") / V("pkill", "GBR") > 600
assert [V("sea", i) for i in ["RUS", "TUR", "SAU", "BRA", "NGA", "IDN", "PHL", "ZAF", "MEX", "IND", "CHN", "USA", "GBR"]] == [9, 9, 9, 8.5, 8, 8, 8, 8, 7.5, 7, 7, 4.5, 3]
assert [V("polcor", i) for i in ["SLE", "CMR", "NGA", "VEN", "MEX", "ARG", "IND", "THA", "FIN", "SWE", "DEU"]] == [73, 70, 70, 82, 69, 44, 46, 37, 2, 2, 3]
for i in ["USA", "CAN", "GBR", "RUS", "AUS"]: assert i not in SER["polcor"]["v"], i
assert [V("solved", i) for i in ["FRA", "IND", "BRA", "USA", "JPN"]] == [1, 2, 3, 3, 2] and "NGA" not in SER["solved"]["v"] and "AUS" not in SER["solved"]["v"]
assert [V("wjp81", i) for i in ["VEN", "SLV", "ECU", "MEX", "RUS", "IND", "NGA", "USA", "GBR", "SGP"]] == [9, 12, 18, 19, 19, 26, 40, 65, 67, 77]
assert [V("wjp85", i) for i in ["KHM", "BOL", "MEX", "NGA", "IND", "RUS", "USA", "GBR"]] == [16, 18, 28, 37, 46, 46, 76, 86]
assert [V("tort", i) for i in ["EGY", "VEN", "MEX", "RUS", "CHN", "PHL", "PAK", "THA", "NGA", "IND", "BGD", "USA", "GBR", "DEU"]] == [5, 5, 4, 4, 4, 4, 4, 4, 4, 3, 3, 2, 2, 1]
assert [V("theft", i) for i in ["VEN", "IND", "NGA", "ZAF", "RUS", "USA", "GBR"]] == [5, 4, 4, 4, 4, 1, 1] and [V("just", i) for i in ["RUS", "TUR", "VEN", "MEX", "IND", "USA", "DEU"]] == [4, 4, 4, 3, 3, 2, 1]
del SER["solved"]
SETTLE = LY["settle"]; ENF = LY["enf"]; FEP = LY["fe"]
CASF = json.load(open(DATA + "cases.json")); CASES = CASF["cases"]
st_tot = sum(s[3] for s in SETTLE); SM = {s[2]: s[3] for s in SETTLE}
assert len(SETTLE) == 29 and round(st_tot / 1e9, 2) == 2.98 and round(SM["New York"] / 1e9, 1) == 1.7 and round(SM["Chicago"] / 1e6) == 468 and round(SM["Los Angeles"] / 1e6) == 304
assert len(FEP) == 31496 and len(ENF) == 73
N = dict(bribe_n=len(SER["bribe"]["v"]), bribe_30=cnt("bribe", lambda x: x >= 30), bribe_50=cnt("bribe", lambda x: x >= 50), wjp_n=len(SER["wjp23"]["v"]), wjp_low=cnt("wjp23", lambda x: x < 50),
         pk_rows=raw["pkill_rows"], sea_n=len(SER["sea"]["v"]), sea_6=cnt("sea", lambda x: x >= 6), sea_8=cnt("sea", lambda x: x >= 8),
         fe_n=format(len(FEP), ","), enf_n=len(ENF), settle_n=len(SETTLE), settle_total="2.98 billion",
         polcor_n=len(SER["polcor"]["v"]), polcor_33=cnt("polcor", lambda x: x >= 33), polcor_50=cnt("polcor", lambda x: x >= 50), enf_c=len({e[3] for e in ENF}))
N.update(polrate_n=len(SER["polrate"]["v"]), polrate_400=cnt("polrate", lambda x: x >= 400), polrate_100=cnt("polrate", lambda x: x < 100))
assert [V("polrate", i) for i in ["RUS", "DEU", "CHN", "USA", "GBR", "IND", "MLI", "NER"]] == [525, 349, 258, 242, 238, 155, 38, 42]
N.update(wjp81_low=cnt("wjp81", lambda x: x < 50), wjp85_low=cnt("wjp85", lambda x: x < 50), vd_n=len(SER["tort"]["v"]), tort_hi=cnt("tort", lambda x: x >= 4), tort_sys=cnt("tort", lambda x: x == 5),
         tort_occ=cnt("tort", lambda x: x == 3), theft_hi=cnt("theft", lambda x: x >= 4), just_lo=cnt("just", lambda x: x >= 4), just_mid=cnt("just", lambda x: x == 3))
N.update(cas_n=format(len(CASES), ","), cas_2000=format(sum(1 for c in CASES if c[3] >= 2000), ","), cas_old=format(sum(1 for c in CASES if 0 < c[3] < 2000), ","), cas_und=format(sum(1 for c in CASES if not c[3]), ","),
         cas_c=len({c[4] for c in CASES if c[4]}), cas_art=format(CASF["n_articles"], ","), cas_en=format(CASF["n_en"], ","), cas_ol=CASF["n_ol"], cas_olonly=CASF["n_ol_only"], cas_olkept=sum(1 for c in CASES if len(c) > 7 and c[7][0] != "book"), cas_plread=CASF["nplread"], cas_book=CASF["nbook"], cas_read=CASF["nread"],
         cas_prec=format(sum(c[6] for c in CASES), ","), cas_cen=sum(1 for c in CASES if not c[6]), cas_drop=sum(CASF["dropped"].values()), cas_dloose=CASF["dropped"]["loose"] + CASF["dropped"]["notcase"] + CASF["dropped"]["protest"] + CASF["dropped"]["person"] + CASF["dropped"]["list"], cas_dtopic=CASF["dropped"]["topic"], cas_dnoplace=CASF["dropped"]["noplace"])
N.update(fines_n=583, fines_20=284, r7_placed=CASF["round7"]["placed"], r7_moved=CASF["round7"]["moved"], r7_dropped=len(CASF["round7"]["dropped"])); assert N["cas_cen"] == 0
N["lginv_n"] = len(SER["lginv"]["v"])
for kk in ["juacc", "rspct", "trnslw", "excrpt", "harjrn", "acjstw", "csrep", "lginv", "exbribe"]: N[kk + "_hi"] = cnt(kk, lambda x: x >= 4)
assert N["polcor_n"] == 96 and N["wjp81_low"] == 99, N
assert N["bribe_n"] == 105 and N["bribe_30"] == 44 and N["wjp_n"] == 142 and N["wjp_low"] == 52 and N["pk_rows"] == 65 and N["sea_n"] == 193 and N["sea_6"] == 118 and N["sea_8"] == 61, N
print("counts", N, "| over half in Africa:", over50)
TXT = ["title", "kick", "sum", "bridge", "out", "rec"]
def f(x): return x % N if "%(" in x else x

# ---------------------------------------------------------------- the bodies
PLAY = []
for o in OG.B:
    q = dict(o); q.pop("src", None); PLAY.append(q)
for q in PLAY:
    assert q["c"] in CTY, q["c"]
    q["own"] = []; q["prec"] = "city"; q["links"] = OG.LINKS.get(q["k"], []); q["flows"] = []; q["r"] = CTY[q["c"]]["r"]
PBY = {p["k"]: p for p in PLAY}; assert len(PBY) == len(PLAY)
for k in OG.TOP: PBY[k]["top"] = 1
for k, ls in OG.LINKS.items():
    for k2, _ in ls: assert k2 in PBY and k in PBY, (k, k2)
TK = {t[0] for t in OG.TYPES}
for p in PLAY: assert p["t"] in TK

# ---------------------------------------------------------------- records
EXK = list(RC.R.keys()); EX = []
for k in EXK:
    r_ = dict(RC.R[k])
    for kk in ("n", "d", "inside"): r_[kk] = r_[kk] % N if "%(" in r_[kk] else r_[kk]
    assert r_["c"] in CTY, r_["c"]; assert (not r_["org"]) or r_["org"] in PBY, r_["org"]; EX.append(r_)
EXI = {k: i for i, k in enumerate(EXK)}

# ---------------------------------------------------------------- the story
def nice(c): return {"Turkiye": "Türkiye", "Korea, Rep.": "South Korea", "Czech Republic": "Czechia", "Congo, Rep.": "Congo-Brazzaville"}.get(c, c)
def join(xs): xs = list(xs); return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def region_of(ll):
    best, bd = None, 1e9
    for r in REG:
        d = ((ll[0] - r["ll"][0]) ** 2 + (ll[1] - r["ll"][1]) ** 2) ** .5
        if d < bd: best, bd = r["k"], d
    return best
PINLOG = []; FLOWS = []; used_ex = set(); used_pl = set()
for fl in S.FLOWS:
    fl = dict(fl)
    for k in TXT: fl[k] = f(fl[k])
    steps = []; xs, ys = [], []; fcty = {}; fpl = []; fex = []; regs = set()
    for s in fl["steps"]:
        s = dict(s); s["t"] = re.sub(r"</?b>", "", f(s["t"]).replace("<br><br>", "\n\n")); assert "%(" not in s["t"] and "<" not in s["t"], s["cap"]
        if s["note"]: s["note"] = f(s["note"])
        for c in s["add"]: assert c in CTY, c
        for k in s["pl"]: assert k in PBY, k
        used_pl.update(s["pl"]); exi = [EXI[k] for k in s["ex"]]; used_ex.update(s["ex"])
        ser = SER[s["data"]["k"]] if s["data"] else None
        if ser:
            m = s["note"] or ("Every country with a published figure is shaded, in four bands shown in the key, using the most recent year the source gives; countries left clear have no figure. Nothing is left out. Each figure is also written on its country, and hovering shows the year. Source: " + ser["srcname"] + ".")
            regs.update(r["k"] for r in REG)
        else:
            bits = []
            for ri, role in enumerate(fl["roles"]):
                cs = [nice(c) for c, r in s["add"].items() if r == ri]
                if cs and not s["note"]: bits.append(role + ": " + join(cs) + ".")
            if s["pins"] and not s["note"]: bits.append("Labelled points: " + ", ".join(p[2] for p in s["pins"]) + ".")
            if s["pl"] and not s["note"]: bits.append("Ringed circles: the bodies named in this slide, each at its headquarters.")
            if exi and not s["note"]: bits.append("Diamonds: where the documented records behind this slide are placed.")
            bits.append(s["note"] or "Only places named in this slide's source are drawn.")
            m = " ".join(bits)
            if not s["w"]:
                xs.append(s["ll"][0]); ys.append(s["ll"][1]); regs.add(region_of(s["ll"]))
            for p in s["pins"]: xs.append(p[0]); ys.append(p[1])
            for c in s["add"]: regs.add(CTY[c]["r"])
        pins = []
        for p in s["pins"]:
            k = p[3] if len(p) > 3 else None
            if k: assert k in s["ex"], (s["cap"], k)
            else:
                near = sorted((((RC.R[x]["lng"] - p[0]) * 0.8) ** 2 + (RC.R[x]["lat"] - p[1]) ** 2, x) for x in s["ex"])
                if near and near[0][0] < 0.36: k = near[0][1]; PINLOG.append((s["cap"][:34], p[2][:60], k, [x for d_, x in near if d_ < 0.36]))
                elif len(s["ex"]) == 1: k = s["ex"][0]   # the one record behind every figure on the slide
            pins.append([p[0], p[1], p[2]] + ([EXI[k]] if k else []))
        fnu = [next((u for t_, u in S.FNLINK if t_ in x), None) for x in s.get("fn", [])]; assert all(fnu), s.get("fn")
        steps.append({"y": s["y"], "p": s["p"], "ll": s["ll"], "z": s["z"], "cap": s["cap"], "t": s["t"], "w": s["w"], "nosrc": False, "reg": s["reg"], "m": m, "plt": None,
                      "add": s["add"], "arcs": s["arcs"], "an": s["an"], "pins": pins, "fnu": fnu, "pl": [] if s["data"] else s["pl"], "fn": s.get("fn", []), "pts": s.get("pts", 0), "ex": exi, "src": s["src"], "net": None, "data": s["data"]})
        assert bool(s["reg"]) == s["t"].startswith("Regional Example: ") == s["cap"].startswith("Regional Example: "), s["cap"]
        for c, r in s["add"].items(): fcty[c] = r
        for k in s["pl"]:
            if k not in fpl: fpl.append(k)
        for i in exi:
            if i not in fex: fex.append(i)
    bb = [min(xs), min(ys), max(xs), max(ys)] if xs else [-170, -50, 170, 70]
    if not steps: regs.update(r["k"] for r in REG)
    order = [r["k"] for r in REG]
    FLOWS.append({"id": fl["id"], "part": fl["part"], "scope": fl["scope"], "title": fl["title"], "kick": fl["kick"], "sum": fl["sum"], "out": fl["out"], "roles": fl["roles"], "steps": steps,
                  "players": fpl, "src": fl["src"], "rec": fl["rec"], "bridge": fl["bridge"], "cty": fcty, "ex": fex, "bb": bb, "regs": [k for k in order if k in regs]})
    for k in fpl: PBY[k]["flows"].append(fl["id"])
    for c, r in fcty.items(): CTY[c]["flows"].append([fl["id"], r])
assert used_ex == set(EXK), ("records not used in any slide", set(EXK) - used_ex, set(used_ex) - set(EXK))
assert used_pl == set(PBY), ("bodies not named in any slide", set(PBY) - used_pl)
for p in PLAY: CTY[p["c"]]["players"].append(p["k"])
for i, r_ in enumerate(EX): CTY[r_["c"]]["ex"].append(i)
ids = [x["id"] for x in FLOWS]; assert len(ids) == len(set(ids))

mx = max(s[3] for s in SETTLE)
PTS = [[s[0], s[1], s[2], "%d|%d" % (s[3], s[4]), round((s[3] / mx) ** 0.5, 3)] for s in SETTLE]
DATA_OUT = {"meta": {"built": "2027-01-01", "title": PG.TITLE}, "types": OG.TYPES, "regions": REG, "parts": None, "flows": FLOWS, "players": PLAY, "ex": EX,
            "cty": CTY, "gloss": RC.GLOSS, "cen": CEN, "series": SER, "ust": ST, "xl": {"fe": FEP, "enf": ENF, "cas": CASES}, "pts": PTS, "pow": {"total": len(PTS), "file": ""}}
PARTS = [
 {"t": "How Policing Is Organised", "d": "From the international bodies that cannot arrest anyone, down through the national level and the designs forces were built on, to the single force, the private guard and the officer on the street."},
 {"t": "What the Police Have Become", "d": "What the public says about its police, the largest proved cases in every region, and how much crime is solved."},
 {"t": "The Money", "d": "Bribes country by country, property taken without a charge, towns that live on fines, and officers who sell what they seize."},
 {"t": "The Evidence", "d": "Lying under oath, planted drugs and weapons, forced confessions, and records that were rewritten."},
 {"t": "The Violence", "d": "Killings by police, officers who use the job to rape, stalk and spy, and police units that work as organised crime."},
 {"t": "The Wall", "d": "The code of silence, and who pays when wrongdoing is proved."},
 {"t": "The Whole Chain", "d": "Everything in the story, in one view."},
]
DATA_OUT["parts"] = PARTS
assert max(x["part"] for x in FLOWS) == len(PARTS) - 1
nslides = sum(len(x["steps"]) for x in FLOWS)
words = sum(len(re.sub(r"<[^>]+>", " ", x["sum"] + " " + x["bridge"]).split()) + sum(len(s["t"].split()) for s in x["steps"]) for x in FLOWS)
print(len(PARTS), "parts", len(FLOWS), "chapters", nslides, "slides", len(PLAY), "bodies", len(EX), "records", words, "story words")
alltext = json.dumps(FLOWS, ensure_ascii=False) + PG.ABOUT + PG.METHOD + json.dumps(PLAY, ensure_ascii=False) + json.dumps(EX, ensure_ascii=False)
for bad in ["dearer", "Welcome to Your Galaxy", " our ", "Our ", " we ", "We ", " us ", " I ", "middlem", "investigator", " he ", " his own "]:
    if bad in alltext.replace("%(", ""): print("  CHECK WORD:", repr(bad), "|", alltext[max(0, alltext.find(bad) - 70):alltext.find(bad) + 50].replace("\n", " "))

# ---------------------------------------------------------------- the page
PN = dict(N); PN.update(parts=len(PARTS), chapters=len(FLOWS), slides=nslides, orgs=len(PLAY), recs=len(EX), built=BUILT)
def sub(a, b, count=1):
    global h
    assert h.count(a) >= 1, "not found: " + a[:70]
    assert count == 0 or h.count(a) == count, ("count", h.count(a), a[:70])
    h = h.replace(a, b)
# the template's dot layer becomes the settlement circles
sub("""map.addSource("schools", { type: "vector", url: "pmtiles://" + new URL(GIGA.file, location.href).href, attribution: 'Places of worship © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors' });""",
    """map.addSource("schools", { type: "geojson", data: { type: "FeatureCollection", features: D.pts.map((p) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { n: p[2], h: p[3], s: p[4] } })) }, attribution: 'Settlements: <a href="https://github.com/fivethirtyeight/police-settlements" target="_blank" rel="noopener">FiveThirtyEight and The Marshall Project</a>' });""")
sub("""addL({ id: "schools", type: "circle", source: "schools", "source-layer": "pow",
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 0.55, 3, 0.7, 5, 1.0, 7, 1.5, 9, 2.3, 13, 4],
                 "circle-color": P.sch[0],
                 "circle-opacity": ["interpolate", ["linear"], ["zoom"], 0, 0.4, 4, 0.5, 7, 0.7, 10, 0.9], "circle-pitch-alignment": "map" } });""",
    """const xfc = (a) => ({ type: "FeatureCollection", features: a.map((p) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { n: p[2], h: p[3] } })) });
      map.addSource("fe", { type: "geojson", data: xfc(D.xl.fe), attribution: 'Police encounters: <a href="https://fatalencounters.org/" target="_blank" rel="noopener">Fatal Encounters</a>' });
      map.addSource("enf", { type: "geojson", data: { type: "FeatureCollection", features: D.xl.enf.map((p, i) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { i: i } })) } });
      const BT = "https://welcometoyourgalaxy.github.io/culprits-buildings/tiles/buildings/";
      map.addSource("pol", { type: "vector", url: "pmtiles://" + BT + "police_stations.pmtiles", attribution: "Police station buildings" });
      addL({ id: "pol", type: "circle", source: "pol", "source-layer": "buildings", layout: { visibility: "none" }, paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 0.9, 2, 1.15, 4, 1.6, 8, 2.6, 11, 3.8, 14, 5], "circle-color": P.sch[0], "circle-opacity": ["interpolate", ["linear"], ["zoom"], 0, 0.6, 4, 0.7, 7, 0.85, 10, 0.95], "circle-pitch-alignment": "map" } });
      addL({ id: "fe", type: "circle", source: "fe", layout: { visibility: "none" },
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 0.7, 3, 1.1, 5, 1.7, 7, 2.6, 10, 4.2], "circle-color": P.sch[1], "circle-opacity": ["interpolate", ["linear"], ["zoom"], 0, 0.35, 4, 0.45, 7, 0.7, 10, 0.9], "circle-pitch-alignment": "map" } });
      addL({ id: "enf", type: "circle", source: "enf", layout: { visibility: "none" },
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 2.6, 3, 3.4, 6, 4.8, 10, 6.5], "circle-color": P.sch[0], "circle-opacity": 0.88, "circle-stroke-color": P.halo, "circle-stroke-width": 0.8, "circle-pitch-alignment": "map" } });
      addL({ id: "schools", type: "circle", source: "schools",
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, ["+", 1.6, ["*", 9, ["get", "s"]]], 3, ["+", 2.6, ["*", 22, ["get", "s"]]], 6, ["+", 4, ["*", 40, ["get", "s"]]], 10, ["+", 6, ["*", 60, ["get", "s"]]]],
                 "circle-color": P.sch[1], "circle-opacity": 0.5, "circle-stroke-color": P.halo, "circle-stroke-width": 0.8, "circle-stroke-opacity": 0.8, "circle-pitch-alignment": "map" } });""")
sub("""if (map.getLayer("schools")) map.setPaintProperty("schools", "circle-color", P.sch[0]);""",
    """if (map.getLayer("fe")) { map.setPaintProperty("fe", "circle-color", P.sch[1]); map.setPaintProperty("enf", "circle-color", P.sch[0]); map.setPaintProperty("enf", "circle-stroke-color", P.halo); map.setPaintProperty("pol", "circle-color", P.sch[0]); }
  if (map.getLayer("schools")) { map.setPaintProperty("schools", "circle-color", P.sch[1]); map.setPaintProperty("schools", "circle-stroke-color", P.halo); }""")
a = h.index("function schoolHtml(p) {"); b = h.index("\n}\n", a) + 3
h = h[:a] + """function schoolHtml(p) {
  const a = String(p.h || "").split("|"), amt = +a[0] || 0, n = +a[1] || 0;
  const money = amt >= 1e9 ? (amt / 1e9).toFixed(2) + " billion dollars" : amt >= 1e6 ? (amt / 1e6).toFixed(1) + " million dollars" : Math.round(amt).toLocaleString("en") + " dollars";
  return '<b>' + esc(p.n) + '</b><br>Paid to settle police misconduct claims, 2010 to 2019: <b>' + money + '</b><br>Payments: ' + n.toLocaleString("en") + '<br><span class="mute">Source: FiveThirtyEight and The Marshall Project</span>';
}
function hasPts(k) { return String(SHOWPTS || "").split(",").indexOf(k) >= 0; }
function visX() { ["fe", "enf", "pol"].forEach((k) => vis(k, !!S[k] || !!(STORY.f && hasPts(k)))); }
function feHtml(p) { const a = String(p.h || "").split("|"); return '<b>' + esc(p.n || "Name not given") + '</b><br><span class="mute">' + esc(a[0] || "") + (a[1] ? ' · ' + esc(a[1]) : '') + '</span>' + (a[2] ? '<br>Highest force recorded: ' + esc(a[2]) : '') + (a[3] ? '<br>Agency: ' + esc(a[3]) : '') + '<br><span class="mute">Source: Fatal Encounters</span>'; }
const ENFST = { convicted: "Convicted", indicted: "Indicted", investigation: "Official inquiry or investigation", alleged: "Alleged", designated: "Named in official sanctions", acquitted: "Acquitted" };
function enfHtml(p) { const e = D.xl.enf[p.i]; if (!e) return ""; return '<b>' + esc(e[2]) + '</b><br><span class="mute">' + esc(e[3]) + (e[4] ? ' · ' + e[4] : '') + ' · ' + esc(ENFST[e[5]] || e[5] || "") + '</span><br>' + esc(e[6] || "") + '<br><span class="mute">Source: ' + esc(e[7] || "") + '</span>'; }
function bHtml(kind, p) { return '<b>' + esc(p.name || kind + " (no name in the file)") + '</b><br><span class="mute">' + kind + '</span>'; }
""" + h[b:]
sub("""function wireMap() {""", """function wireMap() {
  [["fe", feHtml], ["enf", enfHtml], ["schools", schoolHtml]].forEach(([id, fn]) => map.on("click", id, (e) => { const f = e.features && e.features[0]; if (f) setTimeout(() => tip(fn(f.properties), e.originalEvent.clientX, e.originalEvent.clientY), 30); }));""")
sub("""const S = { flows: true, players: true, schools: true,""", """const S = { flows: true, players: true, schools: true, fe: true, enf: true, pol: true,""")
sub("""vis("schools", S.schools);""", """vis("schools", S.schools || !!(STORY.f && hasPts("settle"))); visX();""")
sub("""function enterSeg(k, ms) {
  TL.seg = k; const s = STORY.steps[k]; lastPaint = "";""", """let SHOWPTS = false;
function enterSeg(k, ms) {
  TL.seg = k; const s = STORY.steps[k]; lastPaint = "";
  SHOWPTS = s.pts || false; vis("schools", S.schools || hasPts("settle")); visX();""")
sub(""" + " places of worship from OpenStreetMap")""", """ + " cities with published settlement totals")""")
sub("""Places of worship, from OpenStreetMap <span""", """Misconduct settlements, American cities <span""")
sub("""Every church, mosque, temple, synagogue and shrine that OpenStreetMap volunteers have mapped, apart from those tagged as schools or town halls. Zoom in to separate them and hover for the name and religion. Remember the first chapter while you look: each dot is a collection point.""",
    """One circle for each American city with published totals of what it paid to settle claims of police misconduct from 2010 to 2019, sized by the amount. Hover or click for the city, the amount and the number of payments.""")
sub("""  h += '<label class="chk"><input type="checkbox" data-lay="ex"'""", """  h += '<label class="chk"><input type="checkbox" data-lay="enf"' + (S.enf ? " checked" : "") + '><span class="sw dot" style="background:' + P.sch[0] + ';box-shadow:0 0 0 1px ' + P.halo + '"></span>Documented cases against police in the drug trade <span class="n" style="margin-left:auto">' + D.xl.enf.length.toLocaleString("en") + '</span></label>' +
    '<div class="desc">Cases in which police, customs, border or other enforcement officials were convicted, charged or named by an official inquiry in connection with the drug trade. Click a dot for the case, its status and the court record or official source.</div>' +
    '<label class="chk"><input type="checkbox" data-lay="fe"' + (S.fe ? " checked" : "") + '><span class="sw dot" style="background:' + P.sch[1] + '"></span>Deaths in police encounters, United States <span class="n" style="margin-left:auto">' + D.xl.fe.length.toLocaleString("en") + '</span></label>' +
    '<div class="desc">Every death during an encounter with police that Fatal Encounters recorded from 2000 to 2021, one dot each. It includes deaths in car chases and suicides during standoffs. Hover or click for the name, date, place and agency.</div>' +
    '<label class="chk"><input type="checkbox" data-lay="pol"' + (S.pol ? " checked" : "") + '><span class="sw dot" style="background:' + P.sch[0] + '"></span>Police stations worldwide <span class="n" style="margin-left:auto">tiles</span></label>' +
    '<div class="desc">Every police station in the building files used across this series. Zoom in to separate them.</div>';
  h += '<label class="chk"><input type="checkbox" data-lay="ex"'""")
sub("""const hoverable = ["players", "arcs-hit", "ex", "ex-story", "arcs-now", "dots", "ba", "schools"];""", """const hoverable = ["players", "arcs-hit", "ex", "ex-story", "arcs-now", "dots", "ba", "schools", "enf", "fe", "pol"];""")
sub("""    else if (f.layer.id === "schools") tip(schoolHtml(p), oe.clientX, oe.clientY);""", """    else if (f.layer.id === "schools") tip(schoolHtml(p), oe.clientX, oe.clientY);
    else if (f.layer.id === "fe") tip(feHtml(p), oe.clientX, oe.clientY);
    else if (f.layer.id === "enf") tip(enfHtml(p), oe.clientX, oe.clientY);
    else if (f.layer.id === "pol") tip(bHtml("Police station", p), oe.clientX, oe.clientY);""")
sub("""    map.getCanvas().style.cursor = fs.length ? "pointer" : "";""", """    const rk = (x) => ({ players: 0, ex: 1, "ex-story": 1, enf: 2, schools: 2, fe: 3, pol: 4 }[x.layer.id] ?? 3); fs.sort((x, y) => rk(x) - rk(y));
    map.getCanvas().style.cursor = fs.length ? "pointer" : "";""")
# each slide lights only the countries it names itself (the template keeps earlier slides' countries lit)
sub("""function litUpTo(k) { const lit = {}; for (let j = 0; j <= k; j++) if""", """function litUpTo(k) { const lit = {}; for (let j = Math.max(0, k); j <= k; j++) if""")
# the camera goes to the slide's own centre and zoom (the template's box-fitting misplaces slides with labelled points on the globe), and a slide with its own labels gets no extra place label
sub("""  if (x1 - x0 < 1 && y1 - y0 < 1) { moveCam({ center: s.ll, zoom: zc, padding: pad(), duration: ms }); return; }
  frameBox(x0, y0, x1, y1, s.ll, ms, zc);""", """  moveCam({ center: s.ll, zoom: zc, padding: pad(), duration: ms });""")
sub("""if (s.p && !s.w && !s.data && !s.net && !s.pins.some(""", """if (s.p && !s.w && !s.data && !s.net && !s.pins.length && !s.pins.some(""")
# a record without a link shows its citation alone
sub("""h += '<div class="hp-src">' + esc(e.cite) + ' — <a href="' + esc(e.url) + '" target="_blank" rel="noopener">' + esc(host(e.url)) + '</a></div>';""",
    """h += '<div class="hp-src">' + esc(e.cite) + (e.url ? ' — <a href="' + esc(e.url) + '" target="_blank" rel="noopener">' + esc(host(e.url)) + '</a>' : '') + '</div>';""")
# ---------------------------------------------------------------- title, text and wording
sub("<title>The Business of Belief</title>", "<title>" + PG.TITLE + "</title>")
sub("<h1>The Business of Belief</h1>", "<h1>" + PG.TITLE + "</h1>")
a = h.index('  <p class="lede">'); b = h.index("</p>", a) + 4
h = h[:a] + '  <p class="lede">' + PG.LEDE + "</p>" + h[b:]
a = h.index('<div id="story" class="card scroll">') + len('<div id="story" class="card scroll">'); b = h.index('</div>\n<button id="storyClose"')
h = h[:a] + PG.ABOUT % PN + "\n" + h[b:]
a = h.index('<div id="info" class="card scroll">') + len('<div id="info" class="card scroll">'); b = h.index('</div>\n<button id="infoClose"')
h = h[:a] + PG.METHOD % PN + "\n" + h[b:]
a = h.index("window.RELIGION_DATA = "); b = h.index("\n", a)
h = h[:a] + "window.POLICE_DATA = " + json.dumps(DATA_OUT, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";" + h[b:]
sub("const D = window.RELIGION_DATA;", "const D = window.POLICE_DATA;")
a = h.index('window.PLATE_IMG = "data:image/webp;base64,') + len('window.PLATE_IMG = "data:image/webp;base64,'); b = h.index('"', a)
h = h[:a] + base64.b64encode(open(HERE + "plate.webp", "rb").read()).decode() + h[b:]
sub("""/* The Business of Belief: who runs organised religion, who holds its money, what governments use it for.""", """/* Standard Procedure: police corruption behind the scenes, and how common each practice is.""")
LINE = """It starts with how policing is organised and how widespread police corruption is, then follows the money, the evidence, the violence and the wall of silence around them."""
for old_ in ["""It starts with what every major religion has in common and how that was built, then works down: who commands, how governments enforce it, what they get back, where the money goes, and what happens to the member.""",
             """It starts with a short overview, then works down: how governments enforce belief and choose the leaders, what those in power get back, where the money goes, and what happens to the member."""]:
    if old_ in h: h = h.replace(old_, LINE)
    else: print("  (not in template: " + old_[:50] + ")")
sub("The major organisations in organised religion, good or bad, and the courts, inquiries and researchers the story rests on, each in its headquarters city.",
    "The police forces and ministries named in the story, the international bodies that measure corruption, and the courts, inspectorates, researchers and news organisations the story rests on, each in its home city.")
sub("Being on this map says only that this body is a significant part of organised religion, or of the record about it, not that it has done anything wrong.",
    "Being on this map says only that this body is part of the subject, or of the record about it, not that it has done anything wrong.")
sub("Ticked, the map hides the smaller bodies that are here only because the story names them, such as a single ministry or a local campaign group, and leaves every large one.",
    "Ticked, the map hides the smaller bodies that are here only because the story names them, such as the police of a single town or one university, and leaves every large one.")
sub("""Show only the bodies most responsible <span""", """Show only the largest bodies <span""")
sub("""Bodies that direct a very large membership from one centre, hold a government\\'s power over a religion, link such bodies across borders, or pay and lobby for their aims, whether or not the story names them.""",
    """The international organisations, the national police forces and ministries, the largest city forces and the highest courts.""")
sub("""The Story, From the Top of the System Down</div>""", """The Story, Part by Part</div>""")
sub("""<div class="hp-h">Owns, controls or funds</div>""", """<div class="hp-h">Examines, inspects or runs</div>""")
sub("""<div class="hp-h">Owned, controlled or funded by</div>""", """<div class="hp-h">Examined, inspected or run by</div>""")
sub("map = window.religionMapGL = BM.maplibre;", "map = window.policeMapGL = BM.maplibre;")
sub("window.religionMap = {", "window.policeMap = {")
# dead code from the template's own data layer is removed, so none of its wording stays in this file
m = re.search(r"  if \(D\.ba && D\.ba\.n\) h \+= .*?</div>';\n", h, flags=re.S); assert m; h = h[:m.start()] + h[m.end():]
m = re.search(r"(else )?if \(f\.layer\.id === \"ba\"\) tip\(.*?oe\.clientX, oe\.clientY\);\s*", h, flags=re.S); assert m; h = h[:m.start()] + h[m.end():]
# ---------------------------------------------------------------- 26 December 2026: footnotes, category maps, stars, camera, panel width
sub(r"""<div class="sl-b">' + esc(s.t).replace(/\n\n/g, "<br><br>") + '</div>' +""",
    r"""<div class="sl-b">' + esc(s.t).replace(/\n\n/g, "<br><br>").replace(/\[(\d)\]/g, '<sup class="fnm">$1</sup>') + '</div>' +
    (s.fn && s.fn.length ? '<div class="sl-fn">' + s.fn.map((x, i) => '<sup>' + (i + 1) + '</sup> ' + esc(x) + ' <a href="' + s.fnu[i][0] + '" target="_blank" rel="noopener">' + s.fnu[i][1] + '</a>').join("<br>") + '</div>' : '') +""")
sub("""function binOf(v, ser) { if (ser.cat) return v ? 3 : 0;""", """const FNURL = """ + json.dumps(S.ROMMEL) + """;
function binOf(v, ser) { if (ser.mc) return Math.max(0, Math.min(4, v - 1)); if (ser.cat) return v ? 3 : 0;""")
sub("""binCol(i ? 3 : 0, ser) + '"></i>' + esc(c) + '</span>').join("") +""", """binCol(ser.mc ? i : (i ? 3 : 0), ser) + '"></i>' + esc(c) + '</span>').join("") +""")
sub("""(ser.cat ? ser.cats[v[0] ? 1 : 0] : esc(fmtv(v[0], ser)))""", """(ser.cat ? esc(ser.cats[ser.mc ? v[0] - 1 : (v[0] ? 1 : 0)]) : esc(fmtv(v[0], ser)))""")
sub("""const world = s.w || (s.data && !s.data.only) ||""", """const world = s.w || (s.data && !s.data.only && s.z < 1.5) ||""")
sub("""#map{position:absolute;inset:0;background:#040a12}""", """#stars{position:absolute;inset:0;width:100%;height:100%;background:#03040a;pointer-events:none}
#map{position:absolute;inset:0;background:transparent}
.sl-fn{margin-top:8px;padding-top:6px;border-top:1px solid var(--line);font-size:11.5px;line-height:1.45;color:var(--mute)}
.sl-fn a{color:inherit}
sup.fnm{font-size:.72em;line-height:0;margin-left:1px;opacity:.9}
.dleg span{white-space:normal}
#legBox.min{align-self:flex-end;width:auto;padding:6px 10px}
#legBox.min .bh{gap:12px;margin:0}""")
sub("""<div id="map"></div>""", """<canvas id="stars" aria-hidden="true"></canvas>
<div id="map"></div>""")
sub("""function wireMap() {""", """// Stars behind the map. Drawn once from a fixed seed, so they never jump.
function drawStars() {
  const el = document.getElementById("stars"); if (!el) return;
  const W = innerWidth, H = innerHeight, R = Math.min(window.devicePixelRatio || 1, 2);
  el.width = W * R; el.height = H * R; const g = el.getContext("2d"); g.scale(R, R);
  let q = 20261226; const rnd = () => { q = (Math.imul(q, 1664525) + 1013904223) >>> 0; return q / 4294967296; };
  for (let k = Math.round(W * H / 2100); k > 0; k--) {
    const x = rnd() * W, y = rnd() * H, m = Math.pow(rnd(), 5), c = rnd();
    g.globalAlpha = 0.22 + 0.4 * rnd() + 0.35 * m;
    g.fillStyle = c < .7 ? "#e9e7e2" : c < .9 ? "#c3cedf" : "#dccfd2";
    g.beginPath(); g.arc(x, y, 0.4 + 1.1 * m, 0, 7); g.fill();
  }
}
drawStars(); addEventListener("resize", drawStars);
function wireMap() {""")
# ---------------------------------------------------------------- 27 December 2026: country cards, record cards, reading aloud
sub("""    h += '<div class="hp-h">Chapters that reach here</div><div class="desc" style="margin-top:0">With the part this country plays in each. Click one to play the story from there.</div>';
    h += c.flows.map(([id, role]) => flowChip(id, FBY[id].roles[role] || "")).join("");
  } else h += '<div class="desc">No chapter of the story reaches here by name yet. That is a gap in the research, not a sign that nothing is happening.</div>';""", """  }""")
sub("""(e.inside ? '<div class="imp-box">' + esc(e.inside) + '</div>' : '')""", """''""")
sub("""<button id="playBig" type="button">""", """<div id="rd" class="card"><button type="button" id="rdBtn" title="Read the story aloud, one chapter and slide after another">&#128266;&nbsp; Read aloud</button><span class="seg"><button type="button" class="btn on" data-rd="f">Female</button><button type="button" class="btn" data-rd="m">Male</button></span></div>
<button id="playBig" type="button">""")
sub("""#stars{position:absolute;""", """#rd{position:fixed;z-index:880;top:12px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:8px;padding:6px 8px}
#rd #rdBtn{font:inherit;font-size:13px;background:none;border:1px solid var(--line);color:var(--ink);border-radius:5px;padding:5px 11px;cursor:pointer;white-space:nowrap}
#rd #rdBtn.on{background:var(--accent);border-color:var(--accent-hi);color:#fff}
#rd .seg{display:flex;gap:6px;margin:0}
#rd .seg .btn{font-size:12px;padding:4px 9px}
#rd.none{display:none}
@media (max-width:1180px){#rd{top:58px}}
@media (max-width:820px){#rd{top:auto;bottom:74px}}
#stars{position:absolute;""")
sub("""  chapBox("intro"); drawTL(); TL.free = false; fitFlow(f);""", """  chapBox("intro"); drawTL(); TL.free = false; fitFlow(f); if (RD.on) setTimeout(rdSpeak, 0);""")
sub("""  TL.seg = k; const s = STORY.steps[k]; lastPaint = "";
""", """  TL.seg = k; const s = STORY.steps[k]; lastPaint = ""; if (RD.on) setTimeout(rdSpeak, 0);
""")
sub("""function closeFlow() {
  pauseTL();""", """function closeFlow() {
  if (RD.on) rdStop(); pauseTL();""")
sub("""drawStars(); addEventListener("resize", drawStars);""", r"""drawStars(); addEventListener("resize", drawStars);
/* ---------- reading the story aloud, with the voices built into the reader's browser ---------- */
const RD = { on: false, sex: "f", tok: 0 };
const RD_F = /female|samantha|victoria|karen|moira|tessa|fiona|susan|hazel|zira|jenny|aria|sonia|libby|serena|allison|ava\b|kate|catherine|emma|amy|joanna|salli|kendra|kimberly|ivy|google us english|google uk english female|michelle|natasha|clara|veena|sara/i;
const RD_M = /\bmale\b|daniel|alex\b|fred|david|mark\b|george|guy\b|ryan|tom\b|oliver|aaron|arthur|james|brian|matthew|joey|justin|russell|thomas|google uk english male|gordon|rishi|lee\b|christopher|eric\b|roger|william/i;
function rdVoice() {
  const all = speechSynthesis.getVoices(), en = all.filter((v) => /^en/i.test(v.lang)), pool = en.length ? en : all;
  const want = RD.sex === "f" ? RD_F : RD_M, not = RD.sex === "f" ? RD_M : RD_F;
  return pool.find((v) => want.test(v.name) && !(RD.sex === "f" && /\bmale\b/i.test(v.name) && !/female/i.test(v.name))) || pool.find((v) => !not.test(v.name)) || pool[0] || null;
}
function rdPlain(h) { const t = document.createElement("div"); t.innerHTML = String(h || "").replace(/<br\s*\/?>/gi, " "); return t.textContent.replace(/\[\d\]/g, "").replace(/\s+/g, " ").trim(); }
function rdText() {
  const f = STORY.f; if (!f) return "";
  if (TL.phase === "intro" || TL.seg < 0) return "Chapter " + (f.i + 1) + ". " + f.title + ". " + rdPlain(f.sum);
  const s = STORY.steps[TL.seg]; return s ? rdPlain(esc(s.cap)) + ". " + rdPlain(esc(s.t)) : "";
}
function rdNext() {
  const f = STORY.f; if (!RD.on || !f) return;
  if (TL.phase === "intro" || TL.seg < 0) { if (f.steps.length) { hideChap(); showStep(0); return; } }
  else if (TL.seg + 1 < STORY.steps.length) { showStep(TL.seg + 1); return; }
  const nx = FLOWS[f.i + 1]; if (nx) openFlow(nx.id, true, false); else rdStop();
}
function rdSpeak() {
  if (!RD.on) return; const txt = rdText(); if (!txt) return;
  if (TL.playing) pauseTL();
  const tok = ++RD.tok; speechSynthesis.cancel();
  const parts = txt.replace(/([.!?:]["')\]]?)\s+(?=[A-Z"'(])/g, "$1\u0001").split("\u0001").filter((x) => x.trim()); const v = rdVoice(); let i = 0;
  const say = () => {
    if (tok !== RD.tok || !RD.on) return;
    if (i >= parts.length) { setTimeout(() => { if (tok === RD.tok) rdNext(); }, 700); return; }
    const u = new SpeechSynthesisUtterance(parts[i++].trim()); if (v) { u.voice = v; u.lang = v.lang; }
    u.rate = Math.max(0.8, Math.min(1.4, 0.98 * (STORY.speed || 1)));
    if (v && !(RD.sex === "f" ? RD_F : RD_M).test(v.name)) u.pitch = RD.sex === "f" ? 1.2 : 0.75;
    u.onend = say; u.onerror = (e) => { if (e.error !== "interrupted" && e.error !== "canceled") say(); };
    speechSynthesis.speak(u);
  };
  setTimeout(say, 350);
}
function rdStop() { RD.on = false; RD.tok++; try { speechSynthesis.cancel(); } catch (e) {} const b = $("#rdBtn"); if (b) { b.classList.remove("on"); b.innerHTML = "&#128266;&nbsp; Read aloud"; } }
function wireRD() {
  if (!("speechSynthesis" in window)) { $("#rd").classList.add("none"); return; }
  try { speechSynthesis.getVoices(); speechSynthesis.onvoiceschanged = () => {}; } catch (e) {}
  $("#rdBtn").addEventListener("click", () => {
    if (RD.on) { rdStop(); return; }
    RD.on = true; $("#rdBtn").classList.add("on"); $("#rdBtn").innerHTML = "&#9632;&nbsp; Stop reading";
    if (!STORY.f) openFlow(FLOWS[0].id, true, false); else rdSpeak();
  });
  $$("#rd [data-rd]").forEach((b) => b.addEventListener("click", () => { RD.sex = b.dataset.rd; $$("#rd [data-rd]").forEach((x) => x.classList.toggle("on", x === b)); if (RD.on) rdSpeak(); }));
  window.addEventListener("beforeunload", () => { try { speechSynthesis.cancel(); } catch (e) {} });
}
wireRD();""")
# ---------------------------------------------------------------- 27 December 2026: the layer of cases with a Wikipedia article
sub("""      addL({ id: "enf", type: "circle", source: "enf", layout: { visibility: "none" },""", """      map.addSource("cas", { type: "geojson", data: { type: "FeatureCollection", features: D.xl.cas.map((p, i) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { i: i, y: p[3] } })) }, attribution: 'Cases: <a href="https://en.wikipedia.org/wiki/Category:Police_misconduct" target="_blank" rel="noopener">Wikipedia</a>' });
      addL({ id: "cas", type: "circle", source: "cas", layout: { visibility: "none" },
        paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 0, 1.9, 3, 2.6, 6, 4, 10, 5.6], "circle-color": P.sch[1], "circle-opacity": ["case", [">=", ["get", "y"], 2000], 0.95, ["==", ["get", "y"], 0], 0.7, 0.5], "circle-stroke-color": P.halo, "circle-stroke-width": 0.6, "circle-pitch-alignment": "map" } });
      addL({ id: "enf", type: "circle", source: "enf", layout: { visibility: "none" },""")
sub("""function visX() { ["fe", "enf", "pol"]""", """function visX() { ["fe", "enf", "pol", "cas"]""")
sub("""schools: true, fe: true, enf: true, pol: true,""", """schools: true, fe: true, enf: true, pol: true, cas: true,""")
sub("""[["fe", feHtml], ["enf", enfHtml], ["schools", schoolHtml]]""", """[["fe", feHtml], ["enf", enfHtml], ["cas", casHtml], ["schools", schoolHtml]]""")
sub("""function bHtml(kind, p) {""", """function casHtml(p) { const e = D.xl.cas[p.i]; if (!e) return ""; return '<b>' + esc(e[2]) + '</b><br><span class="mute">' + (e[3] ? e[3] : "year not recorded") + (e[4] ? ' · ' + esc(e[4]) : '') + '</span>' + (e[5] ? '<br>' + esc(e[5]) : '') + (e[7] && e[7][0] === "book" ? '<br>Source: Michael Newton, Killer Cops: An Encyclopedia of Lawless Lawmen (1997)' : '<br><a href="https://' + (e[7] ? e[7][0] : "en") + '.wikipedia.org/wiki/' + encodeURIComponent((e[7] ? e[7][1] : e[2]).replace(/ /g, "_")) + '" target="_blank" rel="noopener">Wikipedia article' + (e[7] ? ' (no English version; language code ' + esc(e[7][0]) + ')' : '') + '</a>'); }
function bHtml(kind, p) {""")
sub(""""dots", "ba", "schools", "enf", "fe", "pol"];""", """"dots", "ba", "schools", "enf", "cas", "fe", "pol"];""")
sub("""    else if (f.layer.id === "enf") tip(enfHtml(p), oe.clientX, oe.clientY);""", """    else if (f.layer.id === "enf") tip(enfHtml(p), oe.clientX, oe.clientY);
    else if (f.layer.id === "cas") tip(casHtml(p), oe.clientX, oe.clientY);""")
sub("""map.setPaintProperty("enf", "circle-stroke-color", P.halo);""", """map.setPaintProperty("enf", "circle-stroke-color", P.halo); map.setPaintProperty("cas", "circle-color", P.sch[1]); map.setPaintProperty("cas", "circle-stroke-color", P.halo);""")
sub("""({ players: 0, ex: 1, "ex-story": 1, enf: 2, schools: 2, fe: 3, pol: 4 }""", """({ players: 0, ex: 1, "ex-story": 1, enf: 2, cas: 2, schools: 2, fe: 3, pol: 4 }""")
sub("""    '<label class="chk"><input type="checkbox" data-lay="fe"'""", """    '<label class="chk"><input type="checkbox" data-lay="cas"' + (S.cas ? " checked" : "") + '><span class="sw dot" style="background:' + P.sch[1] + ';box-shadow:0 0 0 1px ' + P.halo + '"></span>Police misconduct cases with a Wikipedia article <span class="n" style="margin-left:auto">' + D.xl.cas.length.toLocaleString("en") + '</span></label>' +
    '<div class="desc">Articles filed under the police misconduct category of Wikipedia and its sub-categories about police, in English and in 35 other language editions: killings, beatings, corruption cases, scandals and convicted officers. Protests, activists, organisations and wartime cases have been taken out. Each dot is at the town or building where the case happened. Brighter dots are cases since 2000. Click a dot to open the case. It is a list of what has a Wikipedia article, so it is far from a full count.</div>' +
    '<label class="chk"><input type="checkbox" data-lay="fe"'""")
# ---------------------------------------------------------------- 1 January 2027: place names switch, every icon opens its own write-up, bodies at their true places, American states shaded
sub("""data-proj="mercator">Flat map</button></div>';""", """data-proj="mercator">Flat map</button><button type="button" class="btn' + (NAMES.on ? " on" : "") + '" data-names aria-pressed="' + NAMES.on + '" title="Show or hide the names of places on the map">Place names</button></div>';
  $("#trBody [data-names]").addEventListener("click", (e) => { NAMES.on = !NAMES.on; e.currentTarget.classList.toggle("on", NAMES.on); e.currentTarget.setAttribute("aria-pressed", NAMES.on); namesVis(); });""")
sub("""let TOPSTEP = false;""", """let TOPSTEP = false;
// the basemap's own names of places: hidden and brought back by the button beside Flat map, on whichever basemap is showing
const NAMES = { on: true, hid: new Set() };
function namesVis(newBase) {
  const mine = new Set(MINE);
  if (newBase) NAMES.hid.forEach((id) => { if (!/^outline-places-/.test(id)) NAMES.hid.delete(id); });
  if (NAMES.on) { NAMES.hid.forEach((id) => vis(id, true)); NAMES.hid.clear(); return; }
  map.getStyle().layers.forEach((l) => { if (mine.has(l.id) || !(l.type === "symbol" || l.id === "labels" || l.id === "outline-places-dot")) return;
    if ((l.layout || {}).visibility !== "none") { NAMES.hid.add(l.id); vis(l.id, false); } });
}""")
sub("""    if (ready) { restyle(); buildKey(); buildLeg(); if (STORY.f)""", """    if (ready && !NAMES.on) namesVis(true);
    if (ready) { restyle(); buildKey(); buildLeg(); if (STORY.f)""")
# true positions: no fanning
a_ = h.index("  const groups = {};\n  vis.forEach((p) => { const key = p.city"); b_ = h.index("  return FC(out);\n}\nfunction setPlayers()")
h = h[:a_] + """  const out = vis.map((p) => ptF([p.lng, p.lat], { k: p.k, n: p.n, t: p.t, c: typeCol(p.t), fp: p.t === "fp" || p.t === "mill" ? 1 : 0 }));
""" + h[b_:]
sub("""  const z = map.getZoom();
  const vis = PLAY.filter(""", """  const vis = PLAY.filter(""")
sub("""  let fanT = 0; map.on("zoom", () => { const t = performance.now(); if (t - fanT > 90) { fanT = t; setPlayers(); } }); map.on("zoomend", setPlayers);
""", "")
sub("""Each is its own point at every zoom; where several share a city they sit in a small ring around it.""", """Each is drawn at its own headquarters, so several in one city can overlap until you zoom in; click one and the card lists the others at that spot.""")
sub("""(p.prec === "address" ? "at its headquarters" : "in its headquarters city")""", """"at its headquarters, as generally known\"""")
sub("""the largest city forces and the highest courts.</div>""", """and the largest city forces.</div>""")
# American states
sub("""  addL({ id: "cty-line", type: "line", source: "bounds",""", """  map.addSource("ust", { type: "geojson", data: FC((D.ust || []).map((s) => ({ type: "Feature", properties: { p: s.p, n: s.n }, geometry: { type: "MultiPolygon", coordinates: s.g } }))) });
  addL({ id: "st-fill", type: "fill", source: "ust", layout: { visibility: "none" }, paint: { "fill-color": "rgba(0,0,0,0)", "fill-opacity": 0.8 } });
  addL({ id: "st-line", type: "line", source: "ust", layout: { visibility: "none" }, paint: { "line-color": P.ln, "line-width": 0.7, "line-opacity": 0.55 } });
  addL({ id: "cty-line", type: "line", source: "bounds",""")
sub("""  const ser = SER[st.data.k]; STEPDATA.k = st.data.k; STEPDATA.only = st.data.only;
""", """  const ser = SER[st.data.k]; STEPDATA.k = st.data.k; STEPDATA.only = st.data.only;
  if (ser.geo === "us") {
    const m = ["match", ["get", "p"]]; Object.entries(ser.v).forEach(([k, vy]) => m.push(k, binCol(binOf(vy[0], ser), ser))); m.push("rgba(0,0,0,0)");
    map.setPaintProperty("st-fill", "fill-color", m); map.setPaintProperty("st-fill", "fill-opacity", Math.min(0.85, P.fo + 0.25)); map.setPaintProperty("st-line", "line-color", P.ln);
    vis("st-fill", true); vis("st-line", true);
    map.setPaintProperty("cty-fill", "fill-color", "rgba(0,0,0,0)"); map.setPaintProperty("cty-dim", "fill-opacity", 0);
    map.setFilter("cty-line", ["in", ["get", "iso3"], ["literal", []]]);
    map.getSource("vals").setData(FC(D.ust.filter((s) => ser.v[s.p]).map((s) => ptF(s.c, { t: fmtv(ser.v[s.p][0], ser) })))); return;
  }
  vis("st-fill", false); vis("st-line", false);
""")
sub("""function clearStepArt() {""", """function clearStepArt() { vis("st-fill", false); vis("st-line", false);""")
sub("""else { STEPDATA.k = null; map.getSource("vals").setData(FC([])); lightCountries(litUpTo(k), k);""", """else { STEPDATA.k = null; vis("st-fill", false); vis("st-line", false); map.getSource("vals").setData(FC([])); lightCountries(litUpTo(k), k);""")
sub("""</i>No figure published</span></div>';""", """</i>' + esc(ser.none || "No figure published") + '</span></div>';""")
sub("""        const c = map.queryRenderedFeatures(e.point, { layers: ["cty-fill"] }), oe = e.originalEvent;
        if (c.length) { const iso = c[0].properties.iso3, ser = SER[STEPDATA.k],""", """        const us = SER[STEPDATA.k].geo === "us", c = map.queryRenderedFeatures(e.point, { layers: [us ? "st-fill" : "cty-fill"] }), oe = e.originalEvent;
        if (c.length) { const iso = us ? c[0].properties.p : c[0].properties.iso3, ser = SER[STEPDATA.k],""")
# every icon opens its own write-up
sub("""properties: { n: p[2], h: p[3] } })) });
      map.addSource("fe\"""", """properties: { n: p[2], h: p[3] } })) });
      const xfi = (a) => { const r = xfc(a); r.features.forEach((f, i) => { f.properties.i = i; }); return r; };
      map.addSource("fe\"""")
sub("""data: xfc(D.xl.fe)""", """data: xfi(D.xl.fe)""")
sub("""features: D.pts.map((p) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { n: p[2], h: p[3], s: p[4] } }))""", """features: D.pts.map((p, i) => ({ type: "Feature", geometry: { type: "Point", coordinates: [p[0], p[1]] }, properties: { n: p[2], h: p[3], s: p[4], i: i } }))""")
sub("""  const pins = s.pins.map((p) => ptF([p[0], p[1]], { n: p[2] }));""", """  const pins = s.pins.map((p) => ptF([p[0], p[1]], p.length > 3 ? { n: p[2], i: p[3] } : { n: p[2] }));""")
sub("""function bHtml(kind, p) {""", """/* the write-up of one dot, and the list of what else is at the same spot */
const SPOT = { cas: "Police misconduct case", enf: "Case in the drug trade", fe: "Death in a police encounter", schools: "Misconduct settlements" };
const casUrl = (e) => 'https://' + (e[7] ? e[7][0] : "en") + '.wikipedia.org/wiki/' + encodeURIComponent((e[7] ? e[7][1] : e[2]).replace(/ /g, "_"));
const wikiKey = (u) => { try { return decodeURIComponent(String(u)).replace(/_/g, " ").toLowerCase(); } catch (x) { return String(u); } };
function spotRow(id) {
  const [l, v] = id.split(":"), i = +v;
  if (l === "players") return PBY[v] ? [PBY[v].n, TYPES[TYPE_I[PBY[v].t]][1]] : null;
  if (l === "ex") return EX[i] ? [EX[i].n, EX[i].y] : null;
  const e = l === "schools" ? D.pts[i] : D.xl[l][i]; if (!e) return null;
  return l === "fe" ? [e[2] || "Name not given", String(e[3] || "").split("|")[0]] : l === "schools" ? [e[2] + ": settlements", "2010 to 2019"] : [e[2], l === "cas" ? (e[3] || "") : (e[4] || "")];
}
function openSpot(id, also, fly) {
  const [l, v] = id.split(":"), i = +v;
  if (l === "players") openPlayer(v, false); else if (l === "ex") openExample(i, false);
  else {
    const e = l === "schools" ? D.pts[i] : D.xl[l][i]; if (!e) return;
    const cl = (c) => c ? (CTY[c] ? '<a href="#" data-cty="' + esc(c) + '">' + esc(c) + '</a>' : esc(c)) : "";
    let b = "";
    if (l === "cas") {
      const u = casUrl(e), rec = e[7] ? null : EX.find((x) => x.url && wikiKey(x.url) === wikiKey(u)), book = e[7] && e[7][0] === "book";
      b = '<h3>' + esc(e[2]) + '</h3><div class="hp-sub">' + [cl(e[4]), e[3] || "year not recorded"].filter(Boolean).join(" · ") + '</div>' + (e[5] && !rec ? '<div class="hp-desc">' + esc(e[5].charAt(0).toUpperCase() + e[5].slice(1)) + '</div>' : '') +
        (rec ? '<div class="hp-desc">' + rec.d + '</div><div class="hp-h">Record in the story</div><div class="rec stk" data-ex="' + rec.i + '"><div class="rh"><b>' + esc(rec.n) + '</b><span class="n">' + rec.y + '</span></div></div>' : '') +
        '<div class="hp-src">' + (book ? 'Michael Newton, Killer Cops: An Encyclopedia of Lawless Lawmen (1997)' : '<a href="' + esc(u) + '" target="_blank" rel="noopener">Read the full Wikipedia article</a>' + (e[7] ? ' (no English version; language code ' + esc(e[7][0]) + ')' : '')) + '</div>';
    } else if (l === "enf") b = '<h3>' + esc(e[2]) + '</h3><div class="hp-sub">' + [cl(e[3]), e[4], esc(ENFST[e[5]] || e[5] || "")].filter(Boolean).join(" · ") + '</div><div class="hp-desc">' + esc(e[6] || "") + '</div><div class="hp-src">' + esc(e[7] || "") + '</div>';
    else if (l === "fe") { const a = String(e[3] || "").split("|"); b = '<h3>' + esc(e[2] || "Name not given") + '</h3><div class="hp-sub">' + [cl("United States"), esc(a[1] || ""), esc(a[0] || "")].filter(Boolean).join(" · ") + '</div><div class="hp-desc">' + (a[2] ? 'Highest force recorded: ' + esc(a[2]) + '. ' : '') + (a[3] ? 'Agency: ' + esc(a[3]) + '.' : '') + '</div><div class="hp-src"><a href="https://fatalencounters.org/" target="_blank" rel="noopener">Fatal Encounters</a></div>'; }
    else b = '<h3>' + esc(e[2]) + '</h3><div class="hp-desc">' + schoolHtml({ n: e[2], h: e[3] }).replace(/^<b>.*?<\\/b><br>/, "").replace(/<br><span class="mute">.*$/, "") + '</div><div class="hp-src"><a href="https://github.com/fivethirtyeight/police-settlements" target="_blank" rel="noopener">FiveThirtyEight and The Marshall Project</a></div>';
    show('<div class="hp"><div class="hp-k">' + SPOT[l] + '</div>' + b + '</div>', ["x", id]);
    map.getSource("plinks").setData(FC([]));
  }
  const rows = (also || []).filter((x) => x !== id).map((x) => [x, spotRow(x)]).filter((x) => x[1]), hp = $("#detBody .hp");
  if (rows.length && hp) { const d = document.createElement("div"), all = [id].concat(rows.map((r) => r[0])), cap = 15;
    d.innerHTML = '<div class="hp-h">Also at this spot</div>' + rows.slice(0, cap).map(([x, r]) => '<div class="rec stk" data-spot="' + esc(x) + '"><div class="rh"><b>' + esc(r[0]) + '</b><span class="n">' + esc(r[1]) + '</span></div></div>').join("") + (rows.length > cap ? '<div class="sub">' + (rows.length - cap) + ' more. Zoom in to separate them.</div>' : '');
    hp.insertBefore(d, hp.querySelector(".hp-src")); $$("[data-spot]", d).forEach((a) => a.addEventListener("click", () => openSpot(a.dataset.spot, all))); }
}
// what is under the pointer, nearest first; at the same distance a labelled point, a record, a body, then the dots
function spotsAt(pt) {
  const ls = ["pins", "ex-story", "ex", "players", "enf", "cas", "schools", "fe"], rk = { pins: 0, "ex-story": 1, ex: 1, players: 2, enf: 3, cas: 3, schools: 4, fe: 5 }, R = 5, seen = new Set(), out = [];
  map.queryRenderedFeatures([[pt.x - R, pt.y - R], [pt.x + R, pt.y + R]], { layers: ls.filter((l) => map.getLayer(l) && map.getLayoutProperty(l, "visibility") !== "none") }).forEach((f) => {
    const l = f.layer.id, p = f.properties; if (l === "pins" && p.i == null) return;
    const id = (l === "pins" || l === "ex-story" ? "ex" : l) + ":" + (l === "players" ? p.k : p.i);
    const q = map.project(f.geometry.coordinates); out.push({ id, d: Math.round(Math.max(0, Math.hypot(q.x - pt.x, q.y - pt.y) - (l === "pins" || l === "ex-story" ? 5 : 0)) / 3), r: rk[l] });
  });
  out.sort((a, b) => a.d - b.d || a.r - b.r);
  return out.filter((x) => !seen.has(x.id) && seen.add(x.id)).map((x) => x.id);
}
function bHtml(kind, p) {""")
sub("""else if (s[0] === "e") openExample(s[1], false); }""", """else if (s[0] === "e") openExample(s[1], false); else if (s[0] === "x") openSpot(s[1]); }""")
sub("""const NAVNAME = { f: "chapter",""", """const NAVNAME = { x: "case", f: "chapter",""")
a_ = h.index("""  [["fe", feHtml], ["enf", enfHtml], ["cas", casHtml], ["schools", schoolHtml]].forEach("""); h = h[:a_] + h[h.index("\n", a_) + 1:]
a_ = h.index("""    const fs = map.queryRenderedFeatures(e.point, { layers: ["players", "ex-story", "ex", "arcs-hit"]"""); b_ = h.index("""    const c = map.queryRenderedFeatures(e.point, { layers: ["cty-fill"] });
    if (c.length) { const nm = ISO2NAME""", a_)
h = h[:a_] + """    tip(null);
    const at = spotsAt(e.point), q = e.point;
    // a label with no record of its own, such as a national figure, only repeats its words
    const pn = map.queryRenderedFeatures([[q.x - 4, q.y - 4], [q.x + 4, q.y + 4]], { layers: ["pins"] }).find((f) => f.properties.i == null);
    if (pn && !(at[0] || "").startsWith("ex:")) { tip('<b>' + esc(pn.properties.n) + '</b>', e.originalEvent.clientX, e.originalEvent.clientY); return; }
    if (at.length) return openSpot(at[0], at);
    const fs = map.queryRenderedFeatures(e.point, { layers: ["arcs-hit"].filter((l) => map.getLayoutProperty(l, "visibility") !== "none") });
    if (fs.length) return openFlow(fs[0].properties.f, true, true);
""" + h[b_:]
sub("""  const hoverable = ["players",""", """  const hoverable = ["pins", "players",""")
sub("""({ players: 0, ex: 1,""", """({ pins: 0, players: 0, ex: 1,""")
sub("""    if (f.layer.id === "players") tip(""", """    if (f.layer.id === "pins") tip('<b>' + esc(p.n) + '</b>' + (p.i != null ? '<br><span class="mute">Click for the case</span>' : ''), oe.clientX, oe.clientY);
    else if (f.layer.id === "players") tip(""")
sub("openPlayer, openCountry, openExample,", "openPlayer, openCountry, openExample, openSpot, spotsAt, NAMES,")
for p_ in PINLOG:
    if len(p_[3]) > 1: print("PIN", p_)

open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h), "bytes")
js = h[h.index("const D = window.POLICE_DATA;"):]
for w in ["religio", "worship", "church", "belief", "faith", "clergy", "bishop", "pray", "congregation", "accused", "OpenStreetMap"]:
    hits = [m.start() for m in re.finditer(w, js, flags=re.I)]
    if hits: print("left in code:", w, len(hits), "|", js[max(0, hits[0] - 90):hits[0] + 110].replace("\n", " "))
head = h[:h.index("window.PLATE_IMG")]
for w in ["religio", "worship", "church", "Belief", "faith"]:
    hits = [m.start() for m in re.finditer(w, head, flags=re.I)]
    if hits: print("left in head:", w, len(hits), "|", head[max(0, hits[0] - 90):hits[0] + 110].replace("\n", " "))
