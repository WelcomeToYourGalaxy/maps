"""Builds the network of parties tied to central banks -> out/net.json"""
import json, re, math, unicodedata
A = "/root/cb/agents/"
def load(f, d):
    try: return json.load(open(A + f))
    except Exception as e: print("missing", f, e); return d
parties = load("parties.json", {"links": []})["links"]
owners = load("owners.json", {"holdings": []})
nets = load("networks.json", {"links": []})["links"]
OU = load("ownership_unions.json", {"arrangements": []})
corr = load("corruption.json", {"cases": [], "revolving_door": []})
evg = load("events_gold.json", {"events": []})
HQF = load("hq.json", {})
GAPS = load("gaps.json", {})
PATS = load("patterns.json", {"patterns": []}).get("patterns", [])
# Suspected patterns are a third category in the box at right, added at round 49. They are
# shaped like a pattern but carry `established`, `not_established` and `test`, and are
# rendered by susExtra() in app.js. Keep their handling in step with PATS below.
SUS = load("suspected.json", {"suspected": []}).get("suspected", [])

# city points
pl = json.load(open("/root/cb/geo/places.geojson"))["features"]
def norm(s): return re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower())
CITY = {}
for f in pl:
    p = f["properties"]
    for nm in {p["name"], p["nameascii"], p.get("namealt") or ""}:
        if nm:
            k = (norm(nm), p["adm0_a3"])
            if k not in CITY or p["pop_max"] > CITY[k][2]: CITY[k] = (p["longitude"], p["latitude"], p["pop_max"])
# GeoNames towns of 1,000+ people (CC BY), for small places the Natural Earth list lacks
import pycountry
A2 = {c.alpha_2: c.alpha_3 for c in pycountry.countries}; A2["XK"] = "XKX"
GN = {}
for line in open("/root/cb/geo/cities1000.txt", encoding="utf-8"):
    f = line.rstrip("\n").split("\t")
    iso = A2.get(f[8]); pop = int(f[14] or 0)
    names = {f[1], f[2]} | ({x for x in f[3].split(",") if x} if pop > 50000 else set())
    for nm in names:
        k = (norm(nm), iso)
        if k[0] and (k not in GN or pop > GN[k][2]): GN[k] = (float(f[5]), float(f[4]), pop)
for k, v in GN.items():
    if k not in CITY or v[2] > CITY[k][2] * 3: CITY.setdefault(k, v)
CITY_ANY = {}
for (n, iso), v in CITY.items():
    if n not in CITY_ANY or v[2] > CITY_ANY[n][2]: CITY_ANY[n] = v
ALIAS = {"washington": "washingtondc", "washingtondc": "washingtondc", "newyorkcity": "newyork", "nyc": "newyork", "frankfurtammain": "frankfurt", "thehague": "thehague", "hongkong": "hongkong"}
core = json.load(open("/root/cb/out/core.json"))["E"]
ne = json.load(open("/root/cb/geo/ne10.geojson"))["features"]
LBL = {}
for f in ne:
    p = f["properties"]; k = p["ISO_A3"] if p["ISO_A3"] != "-99" else p["ADM0_A3"]
    LBL.setdefault(k, (p["LABEL_X"], p["LABEL_Y"]))
CAPITAL = {}
for line in open("/root/cb/geo/cities1000.txt", encoding="utf-8"):
    f = line.rstrip("\n").split("\t")
    if f[7] in ("PPLC", "PPLG") and A2.get(f[8]) and (A2[f[8]] not in CAPITAL or f[7] == "PPLC"): CAPITAL[A2[f[8]]] = (float(f[5]), float(f[4]))
CAPITAL.update({"KOS": CAPITAL.get("XKX", (21.17, 42.67))})
TINY = {norm(k): v for k, v in {"Appiano sulla strada del vino": (11.25, 46.46), "Selva di Val Gardena": (11.76, 46.56), "Ultimo": (11.0, 46.55), "Salorno sulla strada del vino": (11.21, 46.24), "Monguelfo-Tesido": (12.1, 46.76), "Vandoies": (11.72, 46.81), "Funes": (11.7, 46.64), "Cattaraugus": (-78.87, 42.33), "Falciano": (12.49, 43.96)}.items()}
def locate(city, iso):
    c = ALIAS.get(norm(city), norm(city)) if city else ""
    if c in TINY: return TINY[c], True
    iso2 = {"EMU": "DEU", "XKX": "KOS"}.get(iso, iso)
    if c:
        if (c, iso2) in CITY: return CITY[(c, iso2)][:2], True
        if not iso and c in CITY_ANY: return CITY_ANY[c][:2], True
    if iso2 in CAPITAL: return CAPITAL[iso2], False
    if iso2 in LBL: return LBL[iso2], False
    return None, False

REL = {"paid or bribed the bank's officials": "corrupt", "received money, favors or contracts from the bank": "corrupt", "received leaked information": "corrupt",
       "owned or ran an asset officials held": "service", "employed an official before or after (revolving door)": "people", "paid a former official for speeches or advice": "people",
       "pressured, dismissed or prosecuted bank officials": "control", "froze or seized the bank's reserves": "control", "audited or investigated": "service", "other": "service",
       "member of the same forum": "people", "sits on the board": "people", "appoints or directs the bank's board": "own", "directs the bank's management of a state fund": "control", "prints its banknotes": "service", "prints some of its banknotes": "service", "makes its banknote paper": "service", "supplies its banknote substrate": "service", "audits its accounts": "service",
       "manages its reserves or programmes": "service", "holds its gold reserves in custody": "service", "bribery or misconduct with the bank": "corrupt"}
# Head offices for firms and bodies whose sources did not state one (used only to place the marker).
HQ = {"Citi": ("New York", "USA"), "BlackRock": ("New York", "USA"), "UBS Group AG": ("Zurich", "CHE"), "Standard Chartered": ("London", "GBR"),
      "Compagnie Financière Richemont SA": ("Geneva", "CHE"), "Allianz": ("Munich", "DEU"), "BTG Pactual": ("Sao Paulo", "BRA"), "PIMCO": ("Newport Beach", "USA"),
      "Chubb": ("Zurich", "CHE"), "Airbus Group": ("Leiden", "NLD"), "Amadeus IT Holding": ("Madrid", "ESP"), "Aviva": ("London", "GBR"),
      "International Monetary Fund": ("Washington", "USA"), "World Bank": ("Washington", "USA"), "OECD": ("Paris", "FRA"), "European Commission": ("Brussels", "BEL"),
      "International Association of Insurance Supervisors": ("Basel", "CHE"), "IOSCO": ("Madrid", "ESP"), "International Accounting Standards Board": ("London", "GBR"),
      "Group of Thirty": ("Washington", "USA"), "Financial Stability Board": ("Basel", "CHE"), "State Street": ("Boston", "USA"), "KPMG": ("Amstelveen", "NLD"),
      "Deloitte": ("London", "GBR"), "PwC": ("London", "GBR"), "EY": ("London", "GBR"), "De La Rue": ("Basingstoke", "GBR"), "Giesecke+Devrient": ("Munich", "DEU"),
      "Oberthur Fiduciaire": ("Paris", "FRA"), "BDO": ("Zaventem", "BEL"), "Gramercy Funds Management": ("Greenwich", "USA"), "BDT & MSD": ("Chicago", "USA"),
      "Andersen Tax": ("San Francisco", "USA"), "Ualá": ("Buenos Aires", "ARG"), "William R. Rhodes Global Advisors": ("New York", "USA"), "RLUSD": ("New York", "USA"), "Crane Currency": ("Boston", "USA"), "Goznak": ("Moscow", "RUS"), "Forvis Mazars": ("Paris", "FRA"), "Mazars": ("Paris", "FRA")}
HQ.update({"Bank of Credit and Commerce International (BCCI)": ("London", "GBR"), "Global Witness": ("London", "GBR"), "BlueMountain Capital Management": ("New York", "USA"), "Bozano Simonsen": ("Rio de Janeiro", "BRA"), "BankUnited, N.A. (BankUnited, Inc.)": ("Miami", "USA"), "Infrastructure Development Finance Company": ("Chennai", "IND"), "Giesecke+Devrient Currency Technologies GmbH": ("Munich", "DEU"), "Official Stanford Investors Committee": ("Dallas", "USA"), "Claritas Investments": ("Sao Paulo", "BRA"), "Autonomous Research": ("London", "GBR"), "Nambib Resources": ("Windhoek", "NAM"), "DSB Bank": ("Amsterdam", "NLD"), "Commissie Scheltema": ("The Hague", "NLD"), "Baker Tilly GmbH & Co. KG Wirtschaftsprüfungsgesellschaft": ("Munich", "DEU"), "Credit Suisse": ("Zurich", "CHE"), "Forry Associates": ("Road Town", "VGB"), "UN Monitoring Group for Somalia and Eritrea": ("New York", "USA"), "UN Commission on Human Rights in South Sudan": ("Geneva", "CHE"), "UN Panel of Experts on Yemen": ("New York", "USA"), "Bank of Antigua": ("Saint John's", "ATG")})
HQ_APPROX = set()
NAME_CLASH = set()
nodes, idx, links = [], {}, []
# A party's type is printed verbatim in its box header and in the search list, so
# two spellings of one type show a reader two different things for the same kind
# of body. Round 62 found seven state banknote printing works typed "state works"
# beside twenty-eight typed "state printing works", one pension fund typed
# "pension" beside twenty-four typed "pension fund", and one asset manager typed
# "asset_manager", underscore and all, beside seven typed "asset manager".
TYPE_ALIAS = {"state works": "state printing works",
              "pension": "pension fund",
              "asset_manager": "asset manager"}


def node(name, typ, city, iso, parent=None):
    typ = TYPE_ALIAS.get((typ or "").strip(), (typ or "").strip()) or None
    name = {"Ernst & Young": "EY", "Ernst and Young": "EY", "Citigroup": "Citi", "Securency International (now CCL Secure)": "Securency", "Oesterreichische Banknoten- und Sicherheitsdruck (OeBS)": "OeBS", "Pallas Athéné Domus Meriti Foundation": "Pallas Athéné foundations", "Citibank": "Citi", "Citibank, N.A.": "Citi", "uniBank": "uniBank Ghana", "Giesecke & Devrient GmbH": "Giesecke+Devrient", "Giesecke+Devrient Currency Technologies GmbH": "Giesecke+Devrient", "Oberthur Technologies S.A.": "Oberthur Fiduciaire", "Securency International": "Securency", "PricewaterhouseCoopers Oy": "PwC", "PricewaterhouseCoopers Inc.": "PwC", "KPMG Ltd": "KPMG", "Forvis Mazars GmbH & Co. KG Wirtschaftsprüfungsgesellschaft Steuerberatungsgesellschaft": "Forvis Mazars", "Mazars S.A.": "Forvis Mazars", "Mazars": "Forvis Mazars", "Deloitte & Associés S.A.S.": "Deloitte", "Deloitte & Associés": "Deloitte", "Deloitte & Touche S.p.A.": "Deloitte", "KPMG Auditores S.L.": "KPMG", "KPMG LLP": "KPMG", "KPMG Taseer Hadi & Co.": "KPMG", "EY Accountants B.V.": "EY", "Ernst and Young LLP (EY)": "EY", "Ernst & Young LLP": "EY", "Ernst & Young AS": "EY", "PricewaterhouseCoopers LLP": "PwC", "Price Waterhouse & Co. S.R.L.": "PwC", "BDO Ebrahim & Co.": "BDO", "Credit Suisse First Boston": "Credit Suisse", "Orell F\u00fcssli Security Printing Ltd": "Orell F\u00fcssli", "Orell Fuessli": "Orell F\u00fcssli", "Orell Fussli": "Orell F\u00fcssli", "UBS Group AG": "UBS", "Standard Chartered Bank": "Standard Chartered", "JPMorgan Chase Bank": "JPMorgan Chase", "JPMorgan Chase Bank, N.A.": "JPMorgan Chase", "ING Bank": "ING", "ING Group": "ING", "Absa": "Absa Group", "Absa Bank Limited": "Absa Group", "AKO Capital LLP": "AKO Capital", "AIA Group Limited": "AIA Group", "Bear Stearns & Co., Inc.": "Bear Stearns", "Northern Trust Company": "Northern Trust", "The Northern Trust Company (Northern Trust Corp.)": "Northern Trust", "State Tribunal (Poland)": "State Tribunal of Poland", "Directorate of Public Prosecutions (Botswana)": "Directorate of Public Prosecutions of Botswana", "PricewaterhouseCoopers": "PwC", "Cristina Kirchner": "Cristina Fern\u00e1ndez de Kirchner", "Government of Argentina (Treasury)": "Government of Argentina", "Council of Representatives of Iraq (committee)": "Council of Representatives of Iraq", "Board of Supreme Audit": "Board of Supreme Audit (Iraq)", "M\u00fcnze \u00d6sterreich AG (Austrian Mint), Vienna": "Austrian Mint", "Goldman Sachs Bank USA": "Goldman Sachs", "Morgan Stanley Bank, N.A.": "Morgan Stanley", "Morgan Stanley Private Bank, N.A.": "Morgan Stanley", "Sejm of the Republic of Poland": "Sejm of Poland", "Attorney-General of Libya": "Attorney General's Office (Libya)", "Parliamentary inquiry commission on Novo Banco's losses": "Assembleia da Rep\u00fablica committee of inquiry into Novo Banco", "Supreme Court of Thailand, Criminal Division for Holders of Political Positions": "Supreme Court of Thailand"}.get(name, name)
    if name in HQ: city, iso = HQ[name]; HQ_APPROX.add(name)
    key = norm(name)
    if key not in idx:
        idx[key] = len(nodes); nodes.append({"name": name, "type": typ, "city": city, "iso3": iso, "parent": parent})
    else:
        nd = nodes[idx[key]]
        # WHY THIS WARNING EXISTS. Only the first record to name a party sets its head
        # office; later ones fill blanks and are otherwise ignored. So when two records
        # name what looks like one party but place it in two different countries, the
        # second placement vanishes silently and one marker stands for both. That is how
        # four national audit offices became one diamond, and how a node carrying Kenya
        # and Bermuda ended up sitting in Hamilton labelled KEN. A party whose name is
        # unique only inside its own country needs a country-qualified name in the data.
        # Round 71 folded uniBank into uniBank Ghana rather than the other way round. Both
        # records state "uniBank" and both place it in Accra, so it was one Ghanaian bank drawn
        # as two diamonds -- a corruption case and a career move that are the same institution.
        # The fold goes TOWARD the country-qualified name because Unibank is also the name of a
        # large Haitian bank, and Haiti is on this map: keeping the bare spelling canonical is
        # how four national audit offices became one diamond.
        if iso and nd.get("iso3") and iso != nd["iso3"]:
            NAME_CLASH.add((name, nd["iso3"], iso))
        for f2, v in (("city", city), ("iso3", iso), ("parent", parent), ("type", typ)):
            if not nd.get(f2) and v: nd[f2] = v
    return idx[key]
def add(n, cb, rel, role, detail, st, su, kind, tn=None):
    if not cb and tn is None: return
    d = {"n": n, "cb": cb, "rel": rel, "role": role, "detail": detail, "src_t": st, "src_u": su, "kind": kind}
    if tn is not None: d["tn"] = tn
    links.append(d)

CASES, RD, EV = corr["cases"], corr["revolving_door"], evg["events"]
for l in parties:
    rec = (CASES if l["record_type"] == "case" else RD if l["record_type"] == "revolving_door" else EV)
    try: r = rec[l["record_index"]]
    except Exception: r = {}
    n = node(l["party"], l.get("party_type"), l.get("hq_city"), l.get("hq_iso3"), l.get("parent"))
    detail = r.get("summary") or r.get("move") or ""
    if l["record_type"] == "revolving_door" and r.get("people"): detail = (r.get("people") or "") + ": " + (r.get("move") or "")
    if l["record_type"] == "revolving_door" and r.get("summary") and l["party"].lower() not in detail.lower() and (l.get("name_as_stated") or l["party"]).lower() not in detail.lower(): detail += ". " + r["summary"]
    rel = REL.get(l["role"], "service")
    pt = (l.get("party_type") or "").lower(); nm = l["party"].lower()
    # courts, prosecutors, inspectors and inquiries holding officials to account are kept apart from political pressure
    if l["role"] in ("pressured, dismissed or prosecuted bank officials", "audited or investigated", "other") and (pt == "court" or re.search(r"court|prosecut|tribunal|inspector general|anti-?corruption|fraud office|commission|ombudsman|attorney|justice|police|investigat|audit|panel", nm)):
        rel = "account"
    role = l["role"][0].upper() + l["role"][1:]
    if l["role"] == "other": role = "Named in the " + {"case": "case", "revolving_door": "record", "event": "event"}[l["record_type"]]
    add(n, l.get("cb_iso3"), rel, role, detail, r.get("source_title") or "source", l.get("source_url") or r.get("source_url"), l["record_type"])
TCLS = {t["holder"]: t for t in GAPS.get("tur_classes", [])}
for h in owners.get("holdings", []):
    if not h.get("holder"): continue
    if h.get("cb_iso3") == "GRC" and "EFKA" in h["holder"] and GAPS.get("grc"):
        g = GAPS["grc"]; h.update({"verified": True, "shares": g.get("shares"), "pct": g.get("pct"), "as_of": g.get("as_of"), "source_title": g.get("source_title"), "source_url": g.get("source_url")})
    if h.get("cb_iso3") == "TUR" and h["holder"] in TCLS:
        t = TCLS[h["holder"]]; h["note"] = ((h.get("note") or "") + " Class " + t["class"] + " shares" + ("" if t.get("basis", "").startswith("stated") else " (class inferred from the bank's class totals, not stated per holder)") + ".").strip()
    n = node(h["holder"], h.get("holder_type"), h.get("hq_city"), h.get("hq_iso3"), h.get("parent"))
    amt = []
    if h.get("shares") is not None: amt.append(f"{h['shares']:,.0f} shares")
    if h.get("pct") is not None: amt.append(f"{h['pct']}%")
    det = (h.get("cb_unit") or "") + (": " if h.get("cb_unit") else "") + (", ".join(amt) or "holding size not stated") + (" (" + h["as_of"] + ")" if h.get("as_of") else "") + ("" if h.get("verified", True) else " [figure not verified against a primary source]") + (". " + h["note"] if h.get("note") else "")
    add(n, {"EUU": "EMU"}.get(h.get("cb_iso3"), h.get("cb_iso3")), "own", "Owns shares", det, h.get("source_title"), h.get("source_url"), "holding")

for l in nets:
    city, iso = l.get("entity_hq_city"), l.get("entity_hq_iso3")
    if not city and l["entity"] in HQ: city, iso = HQ[l["entity"]]; HQ_APPROX.add(l["entity"])
    n = node(l["entity"], l.get("entity_type"), city, iso)
    rel, role = REL.get(l["relation"], "service"), l["relation"][0].upper() + l["relation"][1:]
    if l.get("cb_iso3") is None:
        det = l.get("detail") or ""
        if l["entity"] == "Financial Stability Board":
            m = re.search(r":\s*([^(]+?)\s*\(", det)
            if m:
                nm = m.group(1).strip(); c2, i2 = HQ.get(nm, (None, None))
                add(node(nm, "international body", c2, i2), None, "inst", "Member of the Financial Stability Board", det, l.get("source_title"), l.get("source_url"), "network", tn=n)
        elif "Group of Thirty" in det:
            c2, i2 = HQ["Group of Thirty"]
            add(n, None, "people", "Represented in the Group of Thirty", det, l.get("source_title"), l.get("source_url"), "network", tn=node("Group of Thirty", "forum", c2, i2))
        continue
    if l["entity"] == "Financial Stability Board": rel = "inst"
    add(n, l.get("cb_iso3"), rel, role, l.get("detail"), l.get("source_title"), l.get("source_url"), "network")
# gaps filled later: verified South African holders, other Reserve Banks' holders, auditors
for h in GAPS.get("zaf_holders", []):
    n = node(h["holder"], "other", None, "ZAF")
    det = (f"{h['shares']:,.0f} shares" if isinstance(h.get("shares"), (int, float)) else "holding size not stated") + (" (" + h["as_of"] + ")" if h.get("as_of") else "") + ("" if h.get("verified") else " [not verified against a primary source]")
    add(n, "ZAF", "own", "Owns shares", det, h.get("source_title"), h.get("source_url"), "holding")
for h in GAPS.get("fed_holders", []):
    n = node(h["holder"], "bank", h.get("hq_city"), h.get("hq_iso3"))
    amt = [x for x in [(f"{h['shares']:,.0f} shares" if h.get("shares") else ""), (f"${h['stock_usd']:,.0f} of Reserve Bank stock" if h.get("stock_usd") else ""), (f"{h['pct']}%" if h.get("pct") is not None else "")] if x]
    add(n, "USA", "own", "Owns shares", (h.get("district") or "") + ": " + (", ".join(amt) or "holding size not stated") + (" (" + h["as_of"] + ")" if h.get("as_of") else ""), h.get("source_title"), h.get("source_url"), "holding")
for a_ in GAPS.get("auditors", []):
    if not a_.get("auditor"): continue
    # a bank with no private auditor is audited by a state body named in its law.
    # That is the finding, so the node must not be typed as a firm.
    kind = "state body" if a_.get("auditor_kind") == "public body" else "firm"
    # A state audit office's name is unique only inside its own country. Four countries
    # printed theirs as a plain "Auditor General" and the node key folded all four into
    # one diamond, placed in Zambia and labelled Uganda, so the map said Guyana's bank
    # was audited by Uganda's audit office. Those records now carry a country-qualified
    # name; auditor_as_stated keeps the source's own wording for the popup sentence.
    n = node(a_["auditor"], kind, a_.get("auditor_hq_city"), a_.get("auditor_hq_iso3"))
    say = a_.get("auditor_as_stated") or a_.get("auditor") or ""
    add(n, a_.get("cb_iso3"), "service", "Audits its accounts", say + " audits the accounts" + (" (" + str(a_["year"]) + ")" if a_.get("year") else ""), a_.get("source_title"), a_.get("source_url"), "network")
# the central banks' own bank: the BIS, owned by its member central banks
bis = node("Bank for International Settlements", "international body", "Basel", "CHE")
for m in owners.get("bis_members", []):
    cb = {"EUU": "EMU"}.get(m.get("iso3"), m.get("iso3"))
    if cb: add(bis, cb, "inst", "Member and shareholder of the BIS", m.get("cb", "") + " is one of the " + str(len(owners["bis_members"])) + " central banks that own the BIS; its capital is held by central banks only (private shares were bought back in 2001).", "BIS member central banks", "https://www.bis.org/about/organisation/members", "bis")
# foreign governments with formal power over a currency (CFA zones, Comoros, Cabo Verde)
GOV = {"FRA": ("French Treasury", "Paris"), "PRT": ("Government of Portugal", "Lisbon")}
for a in OU.get("arrangements", []):
    if a.get("kind") == "external guarantee" and a.get("issuer_iso3") in GOV:
        nm, city = GOV[a["issuer_iso3"]]
        n = node(nm, "government", city, a["issuer_iso3"])
        src = (a.get("sources") or [{}])[0]
        for m in a.get("member_iso3", []):
            add(n, m, "control", "Guarantees the currency under a cooperation agreement", a["name"] + ". " + " ".join(a.get("facts", [])[:2]), src.get("title"), src.get("url"), "arrangement")
# de-duplicate identical ties
seen, L2 = set(), []
for l in links:
    k = (l["n"], l["cb"], l.get("tn"), l["rel"], (l["detail"] or "")[:80])
    if k in seen: continue
    seen.add(k); L2.append(l)
links = L2
# Round 83: fold near-duplicate ties into one. The owner found the Bank of England's box listing
# Ibrahim Stevens's secondment to Sierra Leone twice, once from each of two records that said the
# same thing. The exact-match pass above cannot see that, because the two details are worded
# differently. Within one party, one far end and one kind of tie, two ties are the same tie when
# they name the same person (career moves), when one auditor is filed twice against one bank, when
# they rest on the same page and overlap in wording, or when their wording overlaps heavily (one
# episode filed as both a case and an event, as the owner settled on 14 November). The fuller
# detail is kept; any other source moves to `more`, and a second, different move by the same
# person is kept as a sentence after the first, so nothing documented is dropped.
def _person(d):
    s = re.sub(r"^(Dr\.?|Mr\.?|Mrs\.?|Ms\.?|Prof\.?|Professor|Sir|Dame|Lord|H\.?E\.?)\s+", "", (d or "").strip())
    s = re.split(r"[\(:,;]", s)[0]
    return re.sub(r"[^a-z ]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()).strip()
def _words(s): return set(re.findall(r"[a-z]{4,}", (s or "").lower()))
def _jac(a, b):
    A, B = _words(a), _words(b); return len(A & B) / max(1, len(A | B))
def _same(a, b):
    if a["kind"] == "revolving_door" and b["kind"] == "revolving_door":
        pa, pb = _person(a["detail"]), _person(b["detail"])
        return bool(pa) and len(pa.split()) >= 2 and pa == pb
    if a["role"] == "Audits its accounts" and b["role"] == "Audits its accounts": return True
    j = _jac(a["detail"], b["detail"])
    if a["src_u"] and a["src_u"] == b["src_u"] and a["kind"] == b["kind"] == "network": return True
    # one episode filed on both case and removal layers reads as the same tie in a party's box
    if {a["kind"], b["kind"]} == {"case", "event"}: return j >= 0.33
    if a["src_u"] and a["src_u"] == b["src_u"]: return j >= 0.45
    return j >= 0.42
_grp, _order = {}, []
for l in links:
    k = (l["n"], l["cb"], l.get("tn"), l["rel"], l["role"])
    if k not in _grp: _grp[k] = []; _order.append(k)
    _grp[k].append(l)
L3, FOLDED = [], 0
for k in _order:
    out = []
    for l in _grp[k]:
        hit = next((m for m in out if any(_same(x, l) for x in m)), None)
        if hit is None: out.append([l])
        else: hit.append(l)
    for m in out:
        if len(m) == 1: L3.append(m[0]); continue
        FOLDED += len(m) - 1
        m.sort(key=lambda x: -len(x["detail"] or ""))
        top = dict(m[0]); more = []
        for x in m[1:]:
            if x["src_u"] and x["src_u"] != top["src_u"] and x["src_u"] not in [y["u"] for y in more]: more.append({"t": x["src_t"] or "source", "u": x["src_u"]})
            # a different move by the same person: keep it, after the first
            if x["kind"] == "revolving_door" and _jac(x["detail"], top["detail"]) < 0.5:
                mv = (x["detail"] or "").split(": ", 1)[-1].strip().rstrip(".")
                if mv and mv.lower()[:60] not in (top["detail"] or "").lower(): top["detail"] = (top["detail"] or "").rstrip().rstrip(".") + ". Also on record: " + mv
        if more: top["more"] = more
        L3.append(top)
print("near-duplicate ties folded:", FOLDED)
links = L3
# researched head offices
for nd in nodes:
    h = HQF.get(nd["name"])
    if h and (h.get("city") or h.get("iso3")):
        nd["city"], nd["iso3"] = h.get("city") or (nd.get("city") if h.get("iso3") == nd.get("iso3") else None), h.get("iso3") or nd.get("iso3")
        nd["hq_src"] = h.get("source")
        if h.get("city"): HQ_APPROX.discard(nd["name"])
# a government, court, agency or person with no stated base acts from the country of the bank it is tied to
for i, nd in enumerate(nodes):
    if not nd.get("iso3") and not nd.get("city") and (nd.get("type") or "") in ("government", "court", "agency", "person", "state body", "other", "firm", "bank"):
        cbs = {l["cb"] for l in links if l["n"] == i and l["cb"]}
        if len(cbs) == 1 and list(cbs)[0] not in ("EMU", "BIS"): nd["iso3"] = list(cbs)[0]
# place each node; spread nodes that share a point around it
used = {}
for nd in nodes:
    ll, exact = locate(nd.get("city"), nd.get("iso3"))
    nd["exact"] = exact
    if ll:
        # the true location; the map fans out parties sharing one point at a fixed screen spacing
        nd["ll"] = [round(ll[0], 3), round(ll[1], 3)]
# pattern link ends: a country code, a party already on the map, or a stated city
cpts = {}
for k, v in core.items(): pass
def end_pt(name, city, iso):
    if name and re.fullmatch(r"[A-Z]{3}", name):
        if name == "EMU": return [8.68, 50.11]
        if name == "BIS": return [7.59, 47.56]
        ll, _ = locate(None, name); return list(ll) if ll else None
    k = norm(name or "")
    if k in idx and nodes[idx[k]].get("ll"): return nodes[idx[k]]["ll"]
    ll, _ = locate(city, iso)
    return [round(ll[0], 3), round(ll[1], 3)] if ll else None
ROLEINFO = load("role_info.json", {})
for p in PATS:
    if p["id"] in ROLEINFO: p["role_info"] = ROLEINFO[p["id"]]
IMPL = load("implications.json", {})
for p in PATS:
    if p["id"] in IMPL: p["implications"] = IMPL[p["id"]]
    for l in p.get("links", []):
        l["a"] = end_pt(l.get("from"), l.get("from_city"), l.get("from_iso3"))
        l["b"] = end_pt(l.get("to"), l.get("to_city"), l.get("to_iso3"))
    for c in p.get("countries", []):
        if c.get("iso3") == "EUU": c["iso3"] = "EMU"
for p_ in SUS:
    if p_.get("id") in ROLEINFO and not p_.get("role_info"): p_["role_info"] = ROLEINFO[p_["id"]]
    for l in p_.get("links", []):
        l["a"] = end_pt(l.get("from"), l.get("from_city"), l.get("from_iso3"))
        l["b"] = end_pt(l.get("to"), l.get("to_city"), l.get("to_iso3"))
    for c in p_.get("countries", []):
        if c.get("iso3") == "EUU": c["iso3"] = "EMU"
for nd in nodes: nd["approx"] = not nd.get("exact")
# Parties placed at one point get their own fixed spot a few kilometers around it, over land. A spot never moves with zoom; the city point itself goes to the most connected party.
from shapely.geometry import shape as _shape, Point as _Pt
from shapely.strtree import STRtree as _Tree
import math as _m
_land = [_shape(f["geometry"]).buffer(0) for f in ne]; _tree = _Tree(_land)
def _on_land(lon, lat, tol=0.004):
    p = _Pt(lon, lat)
    for i in _tree.query(p.buffer(tol)):
        if _land[i].distance(p) <= tol: return True
    return False
_deg = {}
for l in links:
    for m in (l["n"], l.get("tn")):
        if m is not None: _deg[m] = _deg.get(m, 0) + 1
_groups = {}
for i, nd in enumerate(nodes):
    if nd.get("ll"): _groups.setdefault((round(nd["ll"][0], 2), round(nd["ll"][1], 2)), []).append(i)
for key, ids in _groups.items():
    if len(ids) < 2: continue
    ids.sort(key=lambda i: -_deg.get(i, 0))
    lon, lat = nodes[ids[0]]["ll"]; c = max(0.25, _m.cos(_m.radians(lat)))
    j = 0
    for i in ids[1:]:
        placed = None
        for _try in range(3000):
            j += 1
            r, th = 0.011 * _m.sqrt(j), j * 2.39996
            x, y = lon + r * _m.cos(th) / c, lat + r * _m.sin(th)
            if _on_land(x, y): placed = [round(x, 5), round(y, 5)]; break
            if r > 0.35: break
        if placed is None:
            j2 = ids.index(i); r, th = 0.004 * _m.sqrt(j2), j2 * 2.39996
            placed = [round(lon + r * _m.cos(th) / c, 5), round(lat + r * _m.sin(th), 5)]
        nodes[i]["ll"] = placed
json.dump({"nodes": nodes, "links": links, "hist": owners.get("history", []), "pats": PATS, "sus": SUS}, open("/root/cb/out/net.json", "w"), ensure_ascii=False)
from collections import Counter
print("suspected patterns", len(SUS))
print("nodes", len(nodes), "links", len(links), Counter(l["rel"] for l in links), "unplaced", [n["name"] for n in nodes if "ll" not in n][:20])
print("approx placed (country centre):", sum(1 for n in nodes if not n.get("exact")))
if NAME_CLASH:
    print("NAME CLASH -- one party name given two home countries; qualify it by country in the data:")
    for nm, a, b in sorted(NAME_CLASH): print("   %s: kept %s, ignored %s" % (nm, a, b))
