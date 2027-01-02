# -*- coding: utf-8 -*-
"""Builds required_by_law.html (Required by Law) on the shared story-map engine, taken from stock_market.html.
Run:  python3 prep.py <repo dir>/ ; python3 verify.py ; python3 build.py <repo dir>/ <out file>"""
import json, re, sys, os, base64, collections, html as H
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, HERE)
import menu as MN, inst_a, inst_b, inst_c, inst_d, inst_e, inst_f, round8 as R8, grey as GY, story as S, orgs as OG, records as RC, pages as PG, engine as EN, borders as BD

REPO = sys.argv[1] if len(sys.argv) > 1 else HERE + "../"
OUT = sys.argv[2] if len(sys.argv) > 2 else REPO + "required_by_law.html"
TEMPLATE = REPO + "stock_market.html"
BUILT = "2 January 2027"

h = open(TEMPLATE, encoding="utf-8").read()
a = h.index("window.STOCK_DATA = ") + len("window.STOCK_DATA = "); b = h.index("\n", a)
old = json.loads(h[a:b].rstrip(";"))
CTY = {n: {"iso": v["iso"], "r": v["r"], "flows": [], "players": [], "ex": []} for n, v in old["cty"].items()}
# territories with law of their own that the older maps leave out: "@ Name | iso | region | lon,lat", then the opening paragraph and the particulars
TERR = {}
for part in ("\n" + open(HERE + "territories.txt", encoding="utf-8").read()).split("\n@ ")[1:]:
    head, body = part.split("\n", 1); n_, iso_, r_, ll_ = [x.strip() for x in head.split("|")]; assert n_ not in CTY and n_ not in TERR, n_
    TERR[n_] = ([x.strip() for x in body.strip().split("\n") if x.strip()], iso_, [float(x) for x in ll_.split(",")]); CTY[n_] = {"iso": iso_, "r": r_, "flows": [], "players": [], "ex": []}
ISO2NAME = {v["iso"]: n for n, v in CTY.items()}
REG = old["regions"]; CEN = old["cen"]
for t_ in TERR.values(): CEN[t_[1]] = t_[2]
for iso_, c_ in {"MCO": [7.42, 43.74], "NRU": [166.93, -0.53], "TUV": [179.2, -8.52], "VAT": [12.453, 41.903], "XKX": [20.9, 42.6]}.items(): CEN.setdefault(iso_, c_)   # too small for, or missing from, the older map
e = H.escape
SER = json.load(open(HERE + "data/series.json"))
WIKI = json.load(open(HERE + "data/wiki.json"))
iia = json.load(open(HERE + "data/iia.json")); isds = json.load(open(HERE + "data/isds.json"))["by"]

# ---------------------------------------------------------------- the single laws, which are the parts of the regimes. They have no page of their own (single_laws.txt keeps the page each once had)
M = MN.M
for m in M:   # the three offshore laws belong to the territories that passed them
    for k_, t_ in (("(British Virgin Islands)", "British Virgin Islands"), ("(Cayman Islands)", "Cayman Islands"), ("Trusts (Jersey) Law", "Jersey")):
        if k_ in m["n"]: m["c"] = t_
# places whose Wikipedia article has no coordinates in Wikidata: found in OpenStreetMap by the name or address of the building or site
MANUAL = {"International Union for the Protection of New Varieties of Plants": [6.1367, 46.2220], "Bisha mine": [37.5025, 15.5144],
          "Supreme Court of the Netherlands": [4.31621, 52.08297], "Des Moines Water Works": [-93.6476, 41.5683], "Siemens": [11.5755, 48.1442], "World Bank Group headquarters": [-77.0426, 38.8988],
          "Food and Agriculture Organization": [12.4887, 41.8828],
          "International Monetary Fund": [-77.0442, 38.8989], "U.S. Securities and Exchange Commission": [-77.0042, 38.8975], "Xolobeni": [30.0616, -31.1706]}
for m in M:
    if not m["flag"]: m["g"] = m["g"] or GY.GREY[m["n"]]; assert m["g"] in MN.GREYS, m["n"]
    assert m["c"] in CTY, m["c"]
    if m["ll"]: pass
    else:
        c = WIKI["place"].get(m["wpp"]) or MANUAL.get(m["wpp"]); assert c, ("no coordinates", m["n"], m["wpp"]); m["ll"] = c
    assert m["wp"] == "" or WIKI["art"].get(m["wp"]), ("article not confirmed", m["n"], m["wp"])
    assert m["wp"] or m["url"], ("no link", m["n"])
    m["ref"] = m["url"] or ("https://en.wikipedia.org/wiki/" + m["wp"].replace(" ", "_"))
    m["ref2"] = ("https://en.wikipedia.org/wiki/" + m["wp"].replace(" ", "_")) if (m["url"] and m["wp"]) else ""
import inspect
L = M; LAW = {m["n"]: m for m in L}; assert len(LAW) == len(L)
# ---------------------------------------------------------------- the regimes: "@ name | family | mark | reach | year", a line "= law" for each part (the first gives the place on the map), a line "+ person | law | role" for a person the laws do not bring with them, then one paragraph to a line
M = []; REGOF = {}
MARK = {"Q": "", "H": ""}
for part in re.split(r"(?m)^@ ", open(HERE + "regimes.txt", encoding="utf-8").read())[1:]:
    ls = [x.strip() for x in part.split("\n") if x.strip()]; nm_, fam_, mark_, k_, y_ = [x.strip() for x in ls[0].split("|")]
    parts_ = [x[1:].strip() for x in ls[1:] if x[0] == "="]; txt_ = [x for x in ls[1:] if x[0] not in "=+"]; more_ = [[y.strip() for y in x[1:].split("|")] for x in ls[1:] if x[0] == "+"]; assert parts_ and len(txt_) >= 5, nm_
    for p_ in parts_: assert p_ in LAW, (nm_, p_); assert p_ not in REGOF, ("in two regimes", p_); REGOF[p_] = nm_
    an_ = LAW[parts_[0]]; red_ = mark_ not in MARK; assert fam_ in MN.FAMK and k_ in "123" and (not red_ or all(t in MN.TESTS for t in mark_)), nm_
    M.append(dict(n=nm_, fam=fam_, flag=1 if red_ else 0, test=mark_ if red_ else "", y=int(y_), k=int(k_), place=an_["place"], c=an_["c"], ll=an_["ll"], laws=parts_, more=more_, t=txt_, ch=""))
IDX = {m["n"]: i for i, m in enumerate(M)}; assert len(IDX) == len(M)
OFFMAP = [m["n"] for m in L if m["n"] not in REGOF]; print("laws that belong to no regime:", OFFMAP)
LAWS = [m for m in L if m["n"] in REGOF]
FAMN = {f[0]: f[1] for f in MN.FAM}
CHT = {fl["id"]: fl["title"] for fl in S.FLOWS}
for fl in S.FLOWS:
    for s in fl["steps"]:
        for p in s["pins"]:
            if len(p) == 2:
                assert p[0] in REGOF, p[0]; r_ = M[IDX[REGOF[p[0]]]]; r_["ch"] = r_["ch"] or fl["id"]
# what the subject of the map looks like in each country: "@ Name", then a paragraph on each line
CW = {}; GRIPC = {}
for i_ in range(1, 6):
    for part in ("\n" + open(HERE + "countries_%d.txt" % i_, encoding="utf-8").read()).split("\n@ ")[1:]:
        nm_, body = part.split("\n", 1); nm_ = nm_.strip(); assert nm_ in CTY and nm_ not in CW, nm_
        CW[nm_] = [x.strip() for x in body.strip().split("\n") if x.strip()]
# the opening paragraph of each country's page: the whole of its law on this subject, before the particulars
FR = {}
for i_ in range(1, 6):
    for part in ("\n" + open(HERE + "frames_%d.txt" % i_, encoding="utf-8").read()).split("\n@ ")[1:]:
        nm_, body = part.split("\n", 1); nm_ = nm_.strip(); assert nm_ in CW and nm_ not in FR, nm_
        FR[nm_] = body.strip().replace("\n", " ")
assert len(FR) == len(CW), [n for n in CW if n not in FR]
for n_ in CW: CW[n_] = [FR[n_]] + CW[n_]
for n_, t_ in TERR.items(): CW[n_] = t_[0]
assert len(CW) == len(CTY), [n for n in CTY if n not in CW]
# the last paragraph of each page: what the figures mean for someone who lives there, and what a person can take hold of
for fn in ["grip_countries_%d.txt" % i_ for i_ in range(1, 6)] + ["grip_territories.txt"]:
    for part in ("\n" + open(HERE + fn, encoding="utf-8").read()).split("\n@ ")[1:]:
        nm_, body = part.split("\n", 1); nm_ = nm_.strip(); assert nm_ in CW and nm_ not in GRIPC, nm_
        GRIPC[nm_] = [x.strip() for x in body.strip().split("\n") if x.strip()]; CW[nm_] = CW[nm_] + GRIPC[nm_]
assert len(GRIPC) == len(CW), [n for n in CW if n not in GRIPC]

# ---------------------------------------------------------------- the people
OYN = {"Anthony M. Kennedy": "Anthony Kennedy", "David H. Souter": "David Souter", "Stephen G. Breyer": "Stephen Breyer", "William H. Rehnquist": "William Rehnquist", "John G. Roberts, Jr.": "John Roberts",
       "Samuel A. Alito, Jr.": "Samuel Alito", "Brett M. Kavanaugh": "Brett Kavanaugh", "William J. Brennan, Jr.": "William J. Brennan Jr.", "Byron R. White": "Byron White", "Harry A. Blackmun": "Harry Blackmun", "Lewis F. Powell, Jr.": "Lewis F. Powell Jr."}
CHIEF = {"William Rehnquist": (1986, 2005), "John Roberts": (2005, 2100), "Fred M. Vinson": (1946, 1953), "John Marshall": (1801, 1835), "Melville Fuller": (1888, 1910), "Morrison Waite": (1874, 1888)}
def jtitle(n, y): c = CHIEF.get(n); return "Chief Justice of the United States" if c and c[0] <= y <= c[1] else "Justice of the United States Supreme Court"
# rulings before 1955 and one read from the article's information box: the opinions themselves name the author and the dissenters
OLD = {"Johnson v. M'Intosh": (["John Marshall"], [], "wrote the opinion for a unanimous court"),
       "Santa Clara County v. Southern Pacific Railroad": (["John Marshall Harlan"], [], "wrote the court's opinion, which does not decide whether a corporation is a person"),
       "The Insular Cases (Downes v. Bidwell)": (["Henry Billings Brown"], ["Edward Douglass White", "George Shiras Jr.", "Joseph McKenna", "Horace Gray"], "announced the judgment and wrote the lead opinion"),
       "United States v. Reynolds (state secrets)": (["Fred M. Vinson"], ["Stanley F. Reed", "William O. Douglas", "Harold H. Burton", "Tom C. Clark", "Sherman Minton"], "wrote the majority opinion"),
       "Citizens United v. FEC": (["Anthony Kennedy"], ["John Roberts", "Antonin Scalia", "Samuel Alito", "Clarence Thomas"], "wrote the majority opinion")}
SCV = {}   # ruling -> (writers, others in the majority, vote)
for m in L:
    if not m["sc"]: continue
    assert m["flag"] == 1
    if m["n"] in OLD: w, j, role = OLD[m["n"]]; SCV[m["n"]] = (w, j, role, None)
    else:
        d = WIKI["sc"][m["n"]]; maj = [OYN.get(x, x) for x in d["maj"]]; w = [OYN.get(x, x) for x in d["wrote"]]; assert len(w) == 1, (m["n"], w)
        assert str(d["cite"].get("year")) == str(m["y"]), (m["n"], d["cite"]); assert len(maj) == d["mv"], (m["n"], maj, d["mv"])
        SCV[m["n"]] = (w, [x for x in maj if x not in w], "wrote the majority opinion" if d["nv"] else "wrote the opinion for a unanimous court", (d["mv"], d["nv"]))
        if d["cite"].get("volume") and d["cite"].get("page") and not m["url"]: m["ref2"] = m["ref"]; m["ref"] = "https://supreme.justia.com/cases/federal/us/%s/%s/" % (d["cite"]["volume"], d["cite"]["page"])
import people as PP
# people.py, past.py, who.py and places.py keep what they say about rules that were taken off (set_aside.md), so that a rule can be put back; it is passed over here
for n, extra in PP.MORE.items():
    if n not in LAW: continue
    m = LAW[n]; assert m["flag"], n; m["ppl"] = list(m["ppl"]) + list(extra)
import past as PA   # who is left off, and why
ALLP = set()
PEOPLE = collections.OrderedDict()
def addp(name, i, role): PEOPLE.setdefault(name, []).append([i, role])
# a person belongs to a regime when they stand behind one of its laws that is still at work (past.py says who is not) and the page of the regime names them
LEFT = collections.defaultdict(list)
for m in L:
    m["people"] = []
    if not m["flag"]: assert not m["ppl"], ("people are listed for laws marked red only", m["n"]); continue
    if m["n"] in SCV:
        w, j, role, vote = SCV[m["n"]]
        for n in w: m["people"].append((n, jtitle(n, m["y"]) + "; " + role))
        for n in j: m["people"].append((n, jtitle(n, m["y"]) + "; " + ("concurred in the judgment" if m["n"].startswith("The Insular") else "in the majority")))
    for n, r in m["ppl"]: m["people"].append((n, r))
    off = PA.OFF.get(m["n"], []); m["people"] = [] if off == "*" else [(n, r) for n, r in m["people"] if n not in off]
for i, g in enumerate(M):
    g["people"] = []; txt_ = " ".join(g["t"])
    for p_ in g["laws"]:
        for n, r in LAW[p_]["people"]:
            if n in txt_: g["people"].append(n); addp(n, i, [p_, LAW[p_]["y"], (r[0].upper() + r[1:]).rstrip(".")])
            else: LEFT[n].append(p_)
    for n, p_, r in g["more"]: assert p_ in g["laws"] and n in txt_, n; g["people"].append(n); addp(n, i, [p_, LAW[p_]["y"], r])   # people of a law that was not marked red by itself
    g["people"] = list(dict.fromkeys(g["people"]))
GONE = sorted(n for n in LEFT if n not in PEOPLE)
import who as WH
assert not set(R8.WHO) & set(WH.WHO), set(R8.WHO) & set(WH.WHO)
WH.WHO.update(R8.WHO)
miss = [n for n in PEOPLE if n not in WH.WHO]; assert not miss, ("no rundown for", miss)
PL = [{"n": n, "r": r, "w": WH.WHO[n], "s": r[0][1][2].split(";")[0]} for n, r in PEOPLE.items()]; PIDX = {p["n"]: i for i, p in enumerate(PL)}
PORDER = sorted(range(len(PL)), key=lambda i: (-len(PL[i]["r"]), PL[i]["n"].split()[-1]))
import places as PLC
PPTS = []
for src_, lab_, names in R8.places(PLC.P):
    ll_ = src_ if isinstance(src_, list) else (WIKI["place"].get(src_) or MANUAL.get(src_)); assert ll_, src_
    ids_ = [PIDX[n] for n in names.split("|") if n in PIDX]
    if not ids_: continue
    for i in ids_: assert "a" not in PL[i], PL[i]["n"]; PL[i]["a"] = lab_; PL[i]["pp"] = len(PPTS)
    PPTS.append([ll_[0], ll_[1], lab_, ids_])
assert all("a" in q for q in PL), [q["n"] for q in PL if "a" not in q]
# ---------------------------------------------------------------- the points: one for each place
sites = collections.OrderedDict()
for i, m in enumerate(M): sites.setdefault((round(m["ll"][0], 3), round(m["ll"][1], 3)), []).append(i)
def host(u): return re.sub(r"^www\.", "", re.sub(r"^https?://([^/]+).*$", r"\1", u))
def yr(m): return ("about " if m["n"] in ("Sovereign immunity", "The kafala sponsorship system", "Migrant workers tied to one employer") else "") + str(m["y"])
def tests(m): return " and ".join(MN.TESTS[x][0].lower() for x in m["test"])
def names_(l): return l[0] if len(l) == 1 else ", ".join(l[:-1]) + " and " + l[-1]
def cn(c): return {"Turkiye": "Türkiye"}.get(c, c)
def where(m): return m["place"] if m["place"] == m["c"] or m["c"] in m["place"] else m["place"] + ", " + cn(m["c"])
def link(t, ppl):
    t = e(t); hold = []
    for n in sorted(ppl, key=len, reverse=True):
        k = e(n); i = t.find(k); assert i >= 0, n
        hold.append('<a href="#" data-person="%d">%s</a>' % (PIDX[n], k)); t = t[:i] + "\x00%d\x01" % (len(hold) - 1) + t[i + len(k):]
    for i, x in enumerate(hold): t = t.replace("\x00%d\x01" % i, x)
    return t
def laws_(m):
    """the laws, rulings and treaties a regime is made of, oldest first, each with its reference"""
    o = []
    for p_ in sorted(m["laws"], key=lambda p: LAW[p]["y"]):
        q = LAW[p_]; o.append('<li><a href="' + e(q["ref"]) + '" target="_blank" rel="noopener">' + e(q["n"]) + '</a> <span>' + e(yr(q) + ", " + cn(q["c"])) + '</span></li>')
    return "".join(o)
def block(i):
    m = M[i]; done = set(); out = []
    for q in m["t"]:
        here = [n for n in m["people"] if n not in done and n in q]; done.update(here); out.append("<p>" + link(q, here) + "</p>")
    w_ = where(m); c_ = '<a href="#" data-country="' + e(m["c"]) + '">' + e(w_ if not w_.endswith(", " + cn(m["c"])) else cn(m["c"])) + '</a>'
    if w_.endswith(", " + cn(m["c"])): c_ = e(w_[:-len(cn(m["c"]))]) + c_
    return '<div class="lw' + (" red" if m["flag"] else "") + '"><h4>' + e(m["n"]) + '</h4><div class="lsub">' + e("Since " + yr(m) + " · on the map at ") + c_ + '</div><div class="wr">' + "".join(out) + '</div><div class="lr">' + \
        ("The laws, rulings and treaties this regime is made of" if len(m["laws"]) > 1 else "The law at its centre") + '<ul>' + laws_(m) + '</ul>' + \
        ('Part of the story in <a href="#" data-flow="' + m["ch"] + '">' + e(CHT[m["ch"]]) + '</a>' if m["ch"] else "") + '</div></div>'
def first(m): return re.split(r"(?<!\b[A-Z]\.)(?<!v\.)(?<=[.])\s+(?=[A-Z])", m["t"][0])[0]
PTS = []; SITEOF = {}
for si, (key, idxs) in enumerate(sites.items()):
    idxs = sorted(idxs, key=lambda i: (-M[i]["flag"], M[i]["y"])); n = len(idxs); nred = sum(M[i]["flag"] for i in idxs)
    for i in idxs: SITEOF[i] = si
    places = collections.Counter(M[i]["place"] for i in idxs).most_common(1)[0][0]
    label = M[idxs[0]]["n"] if n == 1 else places
    hov = "<b>" + e(label if n == 1 else places + ", " + cn(M[idxs[0]]["c"])) + "</b><br>" + ("" if n == 1 else '<span class="mute">' + str(n) + " legal regimes, " + str(nred) + " in red</span><br>") + \
          "".join('<span style="color:' + ("#f0b8b4" if M[i]["flag"] else "#c9cfc9") + '">' + ("● " if M[i]["flag"] else "○ ") + e(M[i]["n"]) + ' <span class="mute">' + str(M[i]["y"]) + '</span></span><br>' for i in idxs[:6]) + \
          ('<span class="mute">and ' + str(n - 6) + ' more</span><br>' if n > 6 else "")
    if n == 1: hov = "<b>" + e(label) + "</b><br><span class=\"mute\">" + e(yr(M[idxs[0]]) + " · " + where(M[idxs[0]])) + "</span><br>" + e(first(M[idxs[0]])) + "<br>"
    s = min(1.0, 0.3 + 0.16 * (n - 1))
    PTS.append([M[idxs[0]]["ll"][0], M[idxs[0]]["ll"][1], label if n == 1 else places + ", " + cn(M[idxs[0]]["c"]), hov, round(s, 2), idxs, 1 if nred else 0])
FAMCH = collections.defaultdict(set)
for m in M:
    if m["ch"]: FAMCH[m["fam"]].add(m["ch"])
MENU = {"fams": [{"k": f[0], "n": f[1], "d": f[2], "ch": sorted(FAMCH[f[0]]), "items": sorted([i for i, m in enumerate(M) if m["fam"] == f[0]], key=lambda i: (-M[i]["flag"], M[i]["y"]))} for f in MN.FAM],
        "inst": [{"n": m["n"], "y": m["y"], "f": m["flag"], "s": SITEOF[i], "c": m["ch"], "cy": m["c"], "k": m["k"], "cs": sorted({LAW[p]["c"] for p in m["laws"]}), "q": [[round(x, 3) for x in LAW[p]["ll"]] for p in m["laws"]], "h": block(i)} for i, m in enumerate(M)], "people": PL, "porder": PORDER}

# ---------------------------------------------------------------- counts used in the text
kc = collections.Counter(m["kind"] for m in LAWS); tc = collections.Counter(t for m in M for t in m["test"]); fc = collections.Counter(m["fam"] for m in M); fr = collections.Counter(m["fam"] for m in M if m["flag"])
nred = sum(m["flag"] for m in M); us_n = sum(1 for m in M if m["c"] == "United States")
def sv(k, iso, dec=None):
    v = SER[k]["v"][iso][0]
    if "labs" in SER[k]: return SER[k]["labs"][v]
    return ("%d" % round(v)) if dec is None else ("%.*f" % (dec, v))
lc = collections.Counter(v[0] for v in SER["legal"]["v"].values())
fam_big = max(MN.FAM, key=lambda f: fc[f[0]]); fam_red = max(MN.FAM, key=lambda f: fr[f[0]] / fc[f[0]])
top = iia["top"]; nm = lambda c: {"Turkiye": "Türkiye"}.get(c, c)
isds_n = sum(v.get("n", 0) for v in isds.values()); isds_c = sum(1 for v in isds.values() if v.get("n", 0) > 0)
cod = collections.Counter(v[0] for v in SER["codet"]["v"].values())
W2 = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen", 16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen", 20: "twenty"}
def words(n): return W2.get(n, str(n))
N = dict(cw_n=len(CW), terr_n=len(TERR), stat_n=len(CW) - len(TERR), laws=len(LAWS), lawcty=len({m["c"] for m in LAWS}), us_laws=sum(1 for m in LAWS if m["c"] == "United States"), inst=len(M), red=nred, grey=len(M) - nred, ctys=len({m["c"] for m in M}), sites=len(PTS), us_n=us_n, nonus_red=sum(1 for m in M if m["flag"] and m["c"] != "United States"),
         n_R=kc["R"], n_S=kc["S"], n_T=kc["T"], n_D=kc["D"], n_C=words(kc["C"]), t_A=tc["A"], t_B=tc["B"], t_C=tc["C"], t_D=tc["D"],
         legal_civ=lc[0] + lc[1], legal_com=lc[2] + lc[3], legal_mix=W2.get(lc[4], str(lc[4])).capitalize(),
         suits_usa=sv("suits", "USA"), suits_gbr=sv("suits", "GBR"), suits_deu=sv("suits", "DEU"), suits_bra=sv("suits", "BRA"), dl_usa=sv("dirliab", "USA"), dl_fra=sv("dirliab", "FRA"),
         mcap_usa=sv("mcap", "USA"), mcap_jpn=sv("mcap", "JPN"), mcap_deu=sv("mcap", "DEU"), codet_n=len(SER["codet"]["v"]), codet_yes=cod[0], codet_no=str(cod[2]).capitalize() if False else cod[2],
         just_ind=sv("just", "IND").lower(), recov_usa=sv("recov", "USA"), recov_gbr=sv("recov", "GBR"), flag_lbr=sv("flag", "LBR"), flag_usa=sv("flag", "USA"), recov_ind=sv("recov", "IND"), ndns_gbr=sv("ndns", "GBR", 1), ndns_deu=sv("ndns", "DEU", 1),
         min_cod=sv("minrent", "COD"), min_zmb=sv("minrent", "ZMB"), min_chl=sv("minrent", "CHL"), water_usa=sv("water", "USA"), water_ind=sv("water", "IND"), water_nga=sv("water", "NGA"),
         oil_irq=sv("oilrent", "IRQ"), oil_sau=sv("oilrent", "SAU"), oil_nga=sv("oilrent", "NGA"), un_usa=sv("union", "USA"), un_deu=sv("union", "DEU"), un_swe=sv("union", "SWE"),
         pris_usa=sv("prison", "USA"), pris_gbr=sv("prison", "GBR"), pris_ind=sv("prison", "IND"), upov_n=len(SER["upov"]["v"]), wealth_usa=sv("wealth", "USA").lower().replace("the wealthy hold", "they hold").replace("the wealthy have", "they have"),
         fsi_usa=sv("fsi", "USA"), fsi_che=sv("fsi", "CHE"), fsi_gbr=sv("fsi", "GBR"), lm_idn="%.1f" % (SER["lm"]["v"]["IDN"][0] / 1e6), lm_cod="%.1f" % (SER["lm"]["v"]["COD"][0] / 1e6), lm_bra="%.1f" % (SER["lm"]["v"]["BRA"][0] / 1e6),
         pest_bra=sv("pest", "BRA", 1), pest_fra=sv("pest", "FRA", 1), pest_ind=sv("pest", "IND", 1), mig_qat=sv("migr", "QAT"), mig_jpn=sv("migr", "JPN"), wjp85_gbr=sv("wjp85", "GBR"), wjp85_kor=sv("wjp85", "KOR"),
         own_usa=sv("own", "USA"), own_deu=sv("own", "DEU"), own_rou=sv("own", "ROU"), rent_rus=sv("rents", "RUS"), rent_zmb=sv("rents", "ZMB"), cond_arg=format(SER["imfcond"]["v"]["ARG"][0], ","), cond_gha=format(SER["imfcond"]["v"]["GHA"][0], ","),
         leak_chn=format(SER["icij_o"]["v"]["CHN"][0], ","), leak_gbr=format(SER["icij_o"]["v"]["GBR"][0], ","), leak_usa=format(SER["icij_o"]["v"]["USA"][0], ","),
         iia_n=format(iia["n"], ","), iia_force=format(iia["st"]["In force"], ","), iia_top="%s has signed the most, %d, followed by %s with %d and the %s with %d" % (nm(top[0][0]), top[0][1], nm(top[1][0]), top[1][1], nm(top[2][0]), top[2][1]),
         isds_n=format(isds_n, ","), isds_c=isds_c, isds_arg=isds["ARG"]["n"], isds_ven=isds["VEN"]["n"], isds_esp=isds["ESP"]["n"], isds_mex=isds["MEX"]["n"], isds_egy=isds["EGY"]["n"],
         home_usa=isds["USA"]["home"], home_nld=isds["NLD"]["home"], home_gbr=isds["GBR"]["home"], home_deu=isds["DEU"]["home"], cocoa_civ="%.1f" % (SER["cocoa"]["v"]["CIV"][0] / 1e6),
         ctl_deu=sv("ctl", "DEU"), ctl_fra=sv("ctl", "FRA"), ctl_gbr=sv("ctl", "GBR"), sp_irl=sv("sp", "IRL"), sp_nld=sv("sp", "NLD"), sp_sgp=sv("sp", "SGP"),
         fam_big=fam_big[1].lower() if not fam_big[1].startswith("Property") else "property", fam_big_n=fc[fam_big[0]], fam_red=fam_red[1].lower(), fam_red_n=fr[fam_red[0]], fam_red_t=fc[fam_red[0]],
         ppl=len(PL))
assert top[0][0] == "China"
print("counts", {k: v for k, v in N.items() if k in ("inst", "red", "grey", "ctys", "sites", "us_n", "nonus_red", "ppl", "laws", "lawcty", "us_laws", "t_A", "t_B", "t_C", "t_D", "legal_civ", "legal_com", "legal_mix", "fam_big", "fam_red", "codet_yes", "codet_no")})
TXT = ["title", "kick", "sum", "bridge", "out", "rec"]
def f(x): return x % N if "%(" in x else x

# ---------------------------------------------------------------- the bodies
PLAY = []
for o in OG.OTHER:
    q = dict(o); assert q["c"] in CTY, q["c"]
    q["own"] = []; q["prec"] = "address"; q["links"] = OG.LINKS.get(q["k"], []); q["flows"] = []; q["r"] = CTY[q["c"]]["r"]
    if not q.get("y"): q.pop("y", None)
    PLAY.append(q)
PBY = {p["k"]: p for p in PLAY}; assert len(PBY) == len(PLAY)
for k in OG.TOP: PBY[k]["top"] = 1
for k, ls in OG.LINKS.items():
    for k2, _ in ls: assert k2 in PBY and k in PBY, (k, k2)
TK = {t[0] for t in OG.TYPES}
for p in PLAY: assert p["t"] in TK

# ---------------------------------------------------------------- records
EXK = list(RC.R.keys()); EX = []
for k in EXK:
    r_ = dict(RC.R[k]); assert r_["c"] in CTY, r_["c"]; assert (not r_["org"]) or r_["org"] in PBY, r_["org"]; EX.append(r_)
EXI = {k: i for i, k in enumerate(EXK)}

# ---------------------------------------------------------------- the story
SERNOTE = "Every country the source covers is shaded, in the classes shown in the key above. %s Hover over a country for its figure. "
FLOWS = []; used_ex = set(); used_pl = set(); used_ser = set()
for fl in S.FLOWS:
    fl = dict(fl)
    for k in TXT: fl[k] = f(fl[k])
    steps = []; fpl = []; fex = []
    for s in fl["steps"]:
        s = dict(s); s["t"] = f(s["t"]); s["cap"] = f(s["cap"]); s["p"] = f(s["p"]); assert "%(" not in s["t"] + s["cap"] + s["p"]
        for k in s["pl"]: assert k in PBY, k
        used_pl.update(s["pl"]); exi = [EXI[k] for k in s["ex"]]; used_ex.update(s["ex"])
        pins = []
        for p in s["pins"]:
            if len(p) == 2: m = LAW[p[0]]; pins.append([m["ll"][0], m["ll"][1], p[1]])
            else: pins.append(list(p))
        ser = SER[s["data"]["k"]] if s["data"] else None
        if ser:
            used_ser.add(s["data"]["k"])
            bits = [SERNOTE % ("A country left clear is one the source has no figure for." if "labs" not in ser else "A country left clear is not in the source.")]
            if pins: bits.append("Labelled points: " + ", ".join(p[2] for p in pins) + ".")
            if s["an"]: bits.append("Line: " + "; ".join(a_ + " to " + b_ for a_, b_ in s["an"]) + ".")
            if s["pl"]: bits.append("Small buildings: the organisations named in this slide, each at its own address.")
            if exi: bits.append("Diamond: the documented record behind this slide.")
            bits.append("Red and grey dots: the legal regimes, each at the place where it took shape. Small figures: people behind the regimes this slide is about. Source of the shading: " + ser["srcname"] + ".")
            mnote = " ".join(bits)
        else: mnote = s["note"]; assert mnote
        for a_ in s["arcs"]: assert abs(a_[0][0] - a_[1][0]) < 180, s["cap"]
        steps.append({"y": s["y"], "p": s["p"], "ll": s["ll"], "z": s["z"], "cap": s["cap"], "t": s["t"], "w": s["w"], "nosrc": False, "reg": s["reg"], "m": mnote, "plt": None,
                      "sea": 0, "add": {}, "arcs": s["arcs"], "an": s["an"], "pins": pins, "pl": s["pl"], "ex": exi, "src": s["src"], "net": None, "data": s["data"], "in": list(dict.fromkeys(IDX[REGOF[p[0]]] for p in s["pins"] if len(p) == 2))})
        for k in s["pl"]:
            if k not in fpl: fpl.append(k)
        for i in exi:
            if i not in fex: fex.append(i)
    FLOWS.append({"id": fl["id"], "part": fl["part"], "scope": fl["scope"], "title": fl["title"], "kick": fl["kick"], "sum": fl["sum"], "out": fl["out"], "roles": fl["roles"], "steps": steps,
                  "players": fpl, "src": fl["src"], "rec": fl["rec"], "bridge": fl["bridge"], "cty": {}, "ex": fex, "bb": [-170, -50, 170, 70], "regs": [r["k"] for r in REG]})
    for k in fpl: PBY[k]["flows"].append(fl["id"])
assert used_ex == set(EXK), ("records not used in any slide", set(EXK) - used_ex)
assert used_pl == set(PBY), ("bodies not named in any slide", set(PBY) - used_pl)
for p in PLAY: CTY[p["c"]]["players"].append(p["k"])
for i, r_ in enumerate(EX): CTY[r_["c"]]["ex"].append(i)
ids = [x["id"] for x in FLOWS]; assert len(ids) == len(set(ids))
SEROUT = {}
for k in SER:
    if k not in used_ser: continue
    s_ = dict(SER[k])
    if "labs" in s_: s_["breaks"] = [i + 0.5 for i in range(len(s_["labs"]) - 1)]; s_.setdefault("unit", "")
    SEROUT[k] = s_
print("series used:", sorted(used_ser), "| not used:", sorted(set(SER) - used_ser))

DATA_OUT = {"meta": {"built": "2027-01-01", "title": PG.TITLE}, "types": OG.TYPES, "regions": REG, "parts": S.PARTS, "flows": FLOWS, "players": PLAY, "ex": EX,
            "cty": CTY, "cw": CW, "gloss": RC.GLOSS, "cen": CEN, "series": SEROUT, "pts": PTS, "pow": {"total": len(M), "file": ""}, "menu": MENU, "ppts": PPTS, "ess": [], "thr": S.THR}
nslides = sum(len(x["steps"]) for x in FLOWS)
wordsn = sum(len(re.sub(r"<[^>]+>", " ", x["sum"] + " " + x["bridge"]).split()) + sum(len(s["t"].split()) for s in x["steps"]) for x in FLOWS)
print(len(S.PARTS), "parts", len(FLOWS), "chapters", nslides, "slides", len(PLAY), "bodies", len(EX), "records", len(M), "regimes", len(PTS), "places", len(PL), "people", wordsn, "story words")
testlist = "".join("<p><b>" + e(v[0]) + ".</b> " + e(v[1]) + " " + str(tc[k]) + " regimes are red on this ground.</p>" for k, v in MN.TESTS.items())
serlist = "".join("<tr><td>" + e(s["label"]) + "</td><td><a href=\"" + e(s["src"]) + "\" target=\"_blank\" rel=\"noopener\">" + e(s["srcname"]) + "</a></td><td>" + str(len(s["v"])) + "</td></tr>" for k, s in SEROUT.items())
rk = collections.Counter(m["k"] for m in M)
PN = dict(N); PN.update(rk3=rk[3], rk2=rk[2], chapters=len(FLOWS), slides=nslides, orgs=len(PLAY), built=BUILT, testlist=testlist, serlist=serlist, nser=len(SEROUT), pman_n=sum(1 for q in PLC.P if isinstance(q[0], list) or q[0] in MANUAL))
ABOUT = PG.ABOUT % PN; METHOD = PG.METHOD % PN
alltext = json.dumps(FLOWS, ensure_ascii=False) + ABOUT + METHOD + json.dumps(PLAY, ensure_ascii=False) + json.dumps(EX, ensure_ascii=False) + json.dumps(M, ensure_ascii=False) + json.dumps(PL, ensure_ascii=False) + json.dumps(PPTS, ensure_ascii=False) + json.dumps(CW, ensure_ascii=False)
alltext = re.sub(r'https?://[^\s"<\\]+', "", alltext).replace("Our World in Data", "")
for bad in ["dearer", "Welcome to Your Galaxy", " our ", "Our ", " we ", "We ", " us ", "investigat", "—", "%("]:
    assert bad not in alltext, (bad, alltext[max(0, alltext.find(bad) - 80):alltext.find(bad) + 40])

# ---------------------------------------------------------------- the page
def sub(a, b, count=1):
    global h
    assert h.count(a) >= 1, "not found: " + a[:70]
    assert count == 0 or h.count(a) == count, ("count", h.count(a), a[:70])
    h = h.replace(a, b)
def subre(pat, b):
    global h
    m = re.search(pat, h, flags=re.S); assert m, "not found: " + pat[:60]
    h = h[:m.start()] + b + h[m.end():]
h = BD.apply(EN.apply(h))
subre(r"attribution: 'Exchanges: .*?UN SSE</a>' \}\);", "attribution: 'Laws and rulings: compiled for this map, each with its reference' });")
sub(""" + " stock exchanges, with listings, value and regulator")""", """ + " legal regimes, each at the place where it took shape")""")
subre(r"Every exchange in the World Federation of Exchanges statistics.*?regulator and ownership\.", "Every legal regime, at the place where it took shape. Most began in one place and now run through the law of many countries. Red means that the reason given for the regime has not held up, and grey that it is still disputed. A bigger dot stands for more than one regime. Click a dot to read about it, and rings will show where else its laws were made.")
sub("<title>The Going Price</title>", "<title>" + PG.TITLE + "</title>")
sub("<h1>The Going Price</h1>", "<h1>" + PG.TITLE + "</h1>")
a = h.index('  <p class="lede">'); b = h.index("</p>", a) + 4
h = h[:a] + '  <p class="lede">' + PG.LEDE + "</p>" + h[b:]
a = h.index('<div id="story" class="card scroll">') + len('<div id="story" class="card scroll">'); b = h.index('</div>\n<button id="storyClose"')
h = h[:a] + ABOUT + "\n" + h[b:]
a = h.index('<div id="info" class="card scroll">') + len('<div id="info" class="card scroll">'); b = h.index('</div>\n<button id="infoClose"')
h = h[:a] + METHOD + "\n" + h[b:]
a = h.index("window.STOCK_DATA = "); b = h.index("\n", a)
h = h[:a] + "window.LAW_DATA = " + json.dumps(DATA_OUT, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";" + h[b:]
sub("const D = window.STOCK_DATA;", "const D = window.LAW_DATA;")
a = h.index('window.PLATE_IMG = "data:image/webp;base64,') + len('window.PLATE_IMG = "data:image/webp;base64,'); b = h.index('"', a)
h = h[:a] + base64.b64encode(open(HERE + "data/plate.webp", "rb").read()).decode() + h[b:]
subre(r"/\* The Going Price: [^\n]*", "/* Required by Law: the legal regimes that companies and governments rely on to put profit ahead of people and land.")
subre(r"The bodies that operate the stock market: .*?double-click to show only that kind\.", "The courts, legislatures and treaty bodies that made the rules, the companies and lobbies named in the story, and the researchers whose counts it uses. Each is drawn at its own address and stays there at every zoom; where several share a city, zoom in to separate them. Click a kind below to hide or show it; double-click to show only that kind.")
sub("Being on this map says only that this body is a working part of the stock market, or of the record about it, not that it has done anything wrong.",
    "Being on this map says only that this body made, used or recorded one of these rules, not that it has broken any law.")
subre(r"The exchange groups that hold most of the world\\'s listed value.*?stand behind them\.", "The courts, legislatures and treaty bodies behind many of the regimes in red, and three business lobbies.")
sub("""The Story, From the Whole Picture to the Parts</div>""", """The Story, From One Legal Regime to the Next</div>""")
subre(r"It starts with the whole picture, then goes inside: how a company lists.*?Click a chapter to start there\.",
    "It starts with what a legal regime is and what makes one red. It then goes from one to the next: whom a company serves, who is left with the cost, how the rules are kept, what governments take, and what happens across borders. Click a chapter to start there.")
subre(r"One share, followed from the company that sells it.*?click it to open its chapter\.", "The chain the story follows, one link for each chapter. The lit link is the one this chapter is about. Hover a link to light up its organisations on the map; click it to open its chapter.")
sub("""Show only the bodies at the centre <span""", """Show only the chief rule-makers <span""")
sub("""<div class="hp-h">Regulates or acts on</div>""", """<div class="hp-h">Acts on</div>""")
sub("""<div class="hp-h">Regulated or acted on by</div>""", """<div class="hp-h">Acted on by</div>""")
sub("map = window.stockMapGL = BM.maplibre;", "map = window.lawMapGL = BM.maplibre;")
sub("window.stockMap = {", "window.lawMap = { PIC, lawHi,")
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(h)
print("wrote", OUT, len(h), "bytes")
js = h[h.index("const D = window.LAW_DATA;"):]
head = h[:h.index("window.PLATE_IMG")]
for part, nm_ in ((js, "code"), (head, "head")):
    for w in ["exchange", "stock market", "Going Price", "listed compan", "World Federation", "broker", "Giga", "worship"]:
        hits = [m.start() for m in re.finditer(w, part, flags=re.I)]
        if hits: print("left in", nm_ + ":", w, len(hits), "|", part[max(0, hits[0] - 90):hits[0] + 110].replace("\n", " "))
