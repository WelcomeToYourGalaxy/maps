"""Build the payload for the global map of companies doing business with prisons, jails, probation and immigration detention
outside the United States. Sources: EU Tenders Electronic Daily award notices (eForms, Nov 2022 on), UK Contracts Finder awards,
Correctional Service of Canada and Parole Board of Canada contract disclosures, and a hand-checked list of privately run facilities."""
import json, re, math, random, unicodedata, collections, sys, csv
import pycountry
from shapely.geometry import shape, Point, box
from shapely.prepared import prep
from curated import FAC

csv.field_size_limit(10**9)
def a2(a3):
    try: return pycountry.countries.get(alpha_3=a3).alpha_2
    except Exception: return None
def cname(c2):
    if c2 == "XK": return "Kosovo"
    c = pycountry.countries.get(alpha_2=c2)
    return getattr(c, "common_name", None) or c.name if c else c2
def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()
def pnorm(s): return re.sub(r"[^A-Z0-9]", "", (s or "").upper())

# ---------------- geocoders ----------------
PC = {}; PRE = collections.defaultdict(lambda: [0, 0, 0])
for fn in ["pc/allCountries.txt", "pc/GB_full.txt", "pc/CA_full.txt"]:
    with open(fn, encoding="utf-8") as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 11 or not p[9]: continue
            cc, code = p[0], pnorm(p[1]); lat, lon = float(p[9]), float(p[10])
            PC[(cc, code)] = (lon, lat)
            for L in (3, 4, 5):
                if len(code) > L:
                    a = PRE[(cc, code[:L])]; a[0] += lon; a[1] += lat; a[2] += 1
CITY = {}
with open("pc/cities500.txt", encoding="utf-8") as f:
    for line in f:
        p = line.rstrip("\n").split("\t")
        cc, pop = p[8], int(p[14] or 0); lon, lat = float(p[5]), float(p[4])
        names = {p[1], p[2]} | set(p[3].split(",")[:40] if p[3] else [])
        for nm in names:
            k = (cc, norm(nm))
            if k[1] and (k not in CITY or CITY[k][2] < pop): CITY[k] = (lon, lat, pop)
def geo_pc(cc, code):
    c = pnorm(code)
    if not c: return None
    if (cc, c) in PC: return PC[(cc, c)]
    for L in (5, 4, 3):
        a = PRE.get((cc, c[:L]))
        if a and a[2]: return (a[0] / a[2], a[1] / a[2])
    return None
def geo_city(cc, city):
    k = (cc, norm(city))
    if k in CITY: return CITY[k][:2]
    k2 = (cc, norm(re.split(r"[,(/-]", city or "")[0]))
    if k2 in CITY: return CITY[k2][:2]
    return None

# ---------------- sectors ----------------
SECT = ["Food & Commissary", "Healthcare", "Construction & Maintenance", "Equipment & Supplies", "Technology & Telecom",
        "Security & Surveillance", "Transport", "Programmes, Education & Work", "Prison & Detention Operators",
        "Staffing & Business Services", "Financial Services", "Energy & Utilities", "Cleaning & Waste", "Community Supervision", "Other"]
def cpv_sector(c):
    c = re.sub(r"\D", "", str(c))[:8]
    if not c: return 14
    d2 = c[:2]
    if c.startswith("7523"): return 8
    if c.startswith("797"): return 5
    if c.startswith("7962") or c.startswith("7961"): return 9
    if d2 in ("03", "15", "55"): return 0
    if d2 in ("33", "85"): return 1
    if d2 in ("45", "71", "44", "50"): return 2
    if d2 in ("30", "48", "72", "32", "64"): return 4
    if d2 == "35": return 5
    if d2 in ("34", "60", "63"): return 6
    if d2 in ("80", "92"): return 7
    if d2 == "79": return 9
    if d2 == "66": return 10
    if d2 in ("09", "65"): return 11
    if d2 == "90": return 12
    if d2 in ("18", "19", "39", "31", "37", "38", "42", "43", "16", "22", "24", "14", "41", "76"): return 3
    return 14
KW = [(8, r"prison operat|operation of (the )?prison|custodial services|detention centre operat|removal centre|detainee services|detention services|facilities and detainee|garrison and welfare|regional processing"),
      (13, r"electronic monitoring|halfway|community residential|residential facilit|community correction|approved premises|bail accommodation"),
      (0, r"food|milk|meat|bread|grocer|produce|dairy|bakery|catering|canteen|commissary|beverage|kitchen supplies"),
      (1, r"pharma|medic|physician|psychiatr|psycholog|health|dental|nurs|laborator|hospital|clinic|optometr|drug"),
      (11, r"fuel|oil|electric power|electricity|natural gas|propane|heating|energy|utilit"),
      (12, r"clean|janitor|waste|laundry|pest"),
      (5, r"security|protection services|surveillance|camera|scanner|x-ray|alarm|guard|body worn"),
      (4, r"computer|software|telecom|telephon|communication|network|data|information technolog|it services|radio"),
      (6, r"vehicle|motor|transport|courier|freight|escort|bus |automobile|truck|van "),
      (7, r"educat|training|elder|chaplain|spiritual|program|programme|counsel|employment|vocational|library|recreation|sport|resettlement|rehabilitat|horticultur"),
      (9, r"personnel|temporary help|consult|management services|professional services|legal|translation|interpret|audit|business services"),
      (10, r"bank|financial|payment|insurance|card services"),
      (2, r"construct|repair|maintenance|building|renovat|architect|engineering|plumb|roof|paving|carpent|electrical work|install"),
      (3, r"furniture|cloth|uniform|textile|bedding|mattress|equipment|supplies|tools|hardware|metal|lumber|wood|paper|stationery|chemical|furnish|appliance|footwear")]
def kw_sector(txt):
    t = (txt or "").lower()
    for s, rx in KW:
        if re.search(rx, t): return s
    return 14

# ---------------- name keys and groups ----------------
SUFFIX = r"\b(pty|proprietary|inc|incorporated|ltd|limited|ltee|corp|corporation|co|company|llc|ulc|plc|gmbh|ag|ab|as|a s|aps|oy|oyj|sa|s a|sas|sarl|srl|s r l|spa|s p a|bv|b v|nv|n v|sp z o o|sp zoo|s r o|kft|zrt|d o o|doo|ad|ood|eood|eood|uab|sia|as|ou|kg|se|ehf|asa|s l|sl|slu|lda|ltda|kft|nyrt|bt)\b"
def key(name):
    k = norm(name); k = re.sub(SUFFIX, " ", k); k = re.sub(r"\s+", " ", k).strip()
    return k or norm(name)
GROUPS = [("Sodexo", r"\bsodexo|\bsodexho|\bsiges\b"), ("Serco", r"\bserco\b"), ("G4S", r"\bg4s\b"), ("GEO Group", r"\bgeo group\b"),
          ("Mitie", r"\bmitie\b"), ("MTC", r"\bmtc australia|management and training corp"), ("Engie", r"\bengie\b|\bgepsa\b"),
          ("Securitas", r"\bsecuritas\b"), ("Aramark", r"\baramark\b"), ("Compass Group", r"\bcompass group|eurest\b"),
          ("ISS", r"\biss facility|\biss a s\b|\biss world"), ("Allied Universal", r"\ballied universal"), ("Elior", r"\belior\b"),
          ("McKesson", r"\bmckesson\b"), ("Siemens", r"\bsiemens\b"), ("Motorola Solutions", r"\bmotorola\b"), ("Securus", r"\bsecurus\b"),
          ("Telio", r"\btelio\b"), ("Engie", r"\bcofely\b"), ("Spie", r"\bspie\b"), ("Eiffage", r"\beiffage\b"), ("Vinci", r"\bvinci\b"),
          ("Bouygues", r"\bbouygues\b"), ("Idex", r"\bidex\b"), ("Onet", r"\bonet\b"), ("Obayashi/ALSOK", r"\bobayashi|\balsok\b|social support\b"),
          ("Fletcher", r"\bfletcher construction"), ("Spotless", r"\bspotless\b"), ("Besalco", r"\bbesalco\b"), ("Canon", r"\bcanon\b"),
          ("Dell", r"\bdell\b"), ("Ricoh", r"\bricoh\b"), ("Xerox", r"\bxerox\b"), ("Hewlett-Packard", r"\bhewlett|\bhp inc"), ("Corps of Commissionaires", r"commissionaires")]
def group_of(name):
    n = norm(name)
    for g, rx in GROUPS:
        if re.search(rx, n): return g
    return ""

CO = {}  # key -> company dict
BUY = {}; BUYL = []
def buyer(name, cc, lonlat):
    k = (norm(name)[:80], cc)
    if k not in BUY:
        BUY[k] = len(BUYL); BUYL.append([name.strip()[:140], cc, round(lonlat[0], 4) if lonlat else None, round(lonlat[1], 4) if lonlat else None])
    return BUY[k]
def company(name, cc, city="", pcode="", ident=""):
    k = (key(name), cc)
    c = CO.get(k)
    if not c:
        c = CO[k] = {"n": name.strip(), "cc": cc, "city": (city or "").strip(), "pc": pcode or "", "id": ident or "", "src": set(), "sec": collections.Counter(),
                     "C": [], "nC": 0, "val": collections.Counter(), "buy": collections.Counter(), "op": [], "yrs": set()}
    if not c["city"] and city: c["city"] = city.strip()
    if not c["pc"] and pcode: c["pc"] = pcode
    return c

# ---------------- EU: TED ----------------
STRICT = re.compile(r"(?<![a-zà-ž])prison|penitentiar|p[eé]nitentiaire|penitenziari|penitenciar|prisiona|justizvollzug|justizanstalt|strafvollzug|\bjva\b|gevangenis|justiti[eë]le inrichting|(?<![a-zà-ž])wi[eę]zien|zak[lł]ad karny|areszt [sś]ledczy|v[eě]ze[nň]|(?<![a-zà-ž])v[aä]zen|v[ýy]kon[ue]? trestu|b[üu]ntet[eé]s.v[eé]grehajt|b[öo]rt[öo]n|fegyh[aá]z|bv\.? int[eé]zet|затвор|наказанията|φυλακ|κρ[αά]τησης|σωφρονιστ|kaznionic|\bzatvor(?:a|u|i|e|om|ima|sk\w*|enik\w*)?\b|kazenskih sankcij|prestajanje kazni|kal[eė]jim|pataisos|ieslodz[iī]juma|cietum|vangla|rikosseuraamus|vankila|kriminalv[aå]rd|kriminalforsorg|kriminalomsorg|f[æa]ngsel|fengsel|correctional|probation|reclusione|circondariale|maison d.arr|trabajo penitenciario|reinser[cç][aã]o", re.I)
STRICT_T = re.compile(r"(?<![a-zà-ž])prison|penitentiar|p[eé]nitentiaire|penitenziari|penitenciari|justizvollzug|justizvollzugsanstalt|gevangenis|(?<![a-zà-ž])wi[eę]zien|zak[lł]ad karny|areszt [sś]ledczy|(?<![a-zà-ž])v[eě]znic|(?<![a-zà-ž])v[aä]znic|b[öo]rt[öo]n|fegyh[aá]z|затвор|φυλακ|kaznionic|\bzatvor(?:a|u|i|e|om|ima|sk\w*|enik\w*)?\b|kal[eė]jim|cietum|vangla|vankila|f[äa]ngelse|f[æa]ngsel|fengsel|kriminalv[aå]rd", re.I)
ted = json.load(open("ted_raw.json"))
def first_lang(v, pref=("eng",)):
    if not v: return []
    if isinstance(v, list): return v
    for p in pref:
        if p in v: return v[p]
    for x in v.values(): return x
    return []
kept = 0; tedskip = collections.Counter()
for pn, n in ted.items():
    bnames = first_lang(n.get("organisation-name-buyer"))
    bname = bnames[0] if bnames else ""
    title = n.get("notice-title") or {}
    t_eng = title.get("eng") if isinstance(title, dict) else ""
    t_all = " ".join(title.values()) if isinstance(title, dict) else ""
    if not STRICT.search(" ".join(bnames)) and not STRICT_T.search(t_all):
        tedskip["not a prison buyer"] += 1; continue
    names = first_lang(n.get("organisation-name-tenderer"))
    if not names: tedskip["no winner named"] += 1; continue
    kept += 1
    bcc = a2((n.get("buyer-country") or [""])[0]) or ""
    bcity = (n.get("organisation-city-buyer") or [""])[0]
    bloc = geo_city(bcc, bcity) if bcity else None
    bi = buyer(bname, bcc, bloc)
    ccs = n.get("organisation-country-tenderer") or n.get("winner-country") or []
    cities = n.get("organisation-city-tenderer") or n.get("winner-city") or []
    pcs = n.get("organisation-post-code-tenderer") or n.get("winner-post-code") or []
    ids = n.get("winner-identifier") or []
    al = len(ccs) == len(names)
    cpv = (n.get("classification-cpv") or [""])[0]
    sec = cpv_sector(cpv)
    date = (n.get("publication-date") or "")[:10]
    tv = n.get("total-value"); cur = (n.get("total-value-cur") or [""])[0]
    t_short = re.sub(r"^[^–-]+[–-]\s*", "", t_eng or "") if t_eng else (list(title.values())[0] if title else "")
    seen = set()
    for i, nm in enumerate(names):
        if not nm or norm(nm) in seen: continue
        seen.add(norm(nm))
        cc = a2(ccs[i]) if al and i < len(ccs) else bcc
        city = cities[i] if al and i < len(cities) else ""
        pc = pcs[i] if al and i < len(pcs) else ""
        c = company(nm, cc or bcc, city, pc, ids[i] if al and i < len(ids) else "")
        c["src"].add("EU"); c["sec"][sec] += 1; c["nC"] += 1; c["buy"][bi] += 1; c["yrs"].add(date[:4])
        c["C"].append([date, t_short[:220], bi, tv, cur, pn, "EU", len(names)])
print("TED kept", kept, dict(tedskip))

# ---------------- EU: older award notices from the yearly TED CSV exports (2016 to Oct 2022) ----------------
EFORM_PN = set(ted.keys())
old = json.load(open("/home/claude/tedcsv/old_rows.json"))
seen_old = set(); oldn = collections.Counter()
for r in old:
    pn = r.get("pn") or ""
    if pn in EFORM_PN: oldn["already in eForms set"] += 1; continue
    bcc = (r.get("ISO_COUNTRY_CODE") or "").replace("UK", "GB")
    bloc = geo_city(bcc, r.get("CAE_TOWN") or "") or (geo_pc(bcc, r.get("CAE_POSTAL_CODE") or ""))
    bi = buyer((r.get("CAE_NAME") or "").split("---")[0], bcc, bloc)
    names = (r.get("WIN_NAME") or "").split("---"); towns = (r.get("WIN_TOWN") or "").split("---")
    pcs = (r.get("WIN_POSTAL_CODE") or "").split("---"); ccs = (r.get("WIN_COUNTRY_CODE") or "").split("---")
    al = len(names) == len(ccs)
    sec = cpv_sector(r.get("CPV") or "")
    d = r.get("DT_DISPATCH") or ""
    m = re.match(r"(\d{2})/(\d{2})/(\d{2})", d); date = f"20{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else ""
    try: v = float(r.get("AWARD_VALUE_EURO") or 0) or None
    except ValueError: v = None
    for i, nm in enumerate(names):
        nm = nm.strip()
        if not nm: continue
        cc = (ccs[i] if al and ccs[i] else bcc).replace("UK", "GB")
        c = company(nm, cc, towns[i] if al and i < len(towns) else "", pcs[i] if al and i < len(pcs) else "")
        k = (pn, id(c))
        if k in seen_old: continue
        seen_old.add(k); oldn["kept"] += 1
        c["src"].add("EU"); c["sec"][sec] += 1; c["nC"] += 1; c["buy"][bi] += 1; c["yrs"].add(date[:4])
        c["C"].append([date, (r.get("TITLE") or "")[:220], bi, v, "EUR" if v else "", pn, "EU", len(names)])
print("TED old", dict(oldn))

# ---------------- Canada ----------------
ca = json.load(open("ca_raw.json"))
PERSON = re.compile(r"^[A-Z'\- ]+,\s*[A-Z'\- .]+$")
BIZ = re.compile(r"\b(INC|LTD|LIMITED|CORP|COMPANY|SERVICES|ASSOCIATION|SOCIETY|GROUP|ENTERPRISES|CENTRE|CENTER|CONSULTING|LLC|LTEE|MUSEUM|SOLUTIONS|SYSTEMS|SECTION|FOUNDATION|CLINIC)\b")
cabuy = {"csc-scc": buyer("Correctional Service of Canada", "CA", (-75.6972, 45.4215)), "pbc-clcc": buyer("Parole Board of Canada", "CA", (-75.6972, 45.4215))}
caskip = collections.Counter()
for r in ca:
    nm = (r.get("vendor_name") or "").strip()
    if not nm: caskip["no vendor name"] += 1; continue
    if PERSON.match(nm.upper()) and not BIZ.search(nm.upper()): caskip["individual person"] += 1; continue
    cc = r.get("country_of_vendor") or "CA"
    c = company(nm, cc, "", r.get("vendor_postal_code") or "")
    desc = r.get("description_en") or ""
    c["src"].add("CA"); c["sec"][kw_sector(desc + " " + (r.get("comments_en") or ""))] += 1; c["nC"] += 1
    c["buy"][cabuy[r["owner_org"]]] += 1
    d = (r.get("contract_date") or "")[:10]; c["yrs"].add(d[:4])
    try: v = float(r.get("contract_value") or 0)
    except ValueError: v = 0
    c["val"]["CAD"] += v
    c["C"].append([d, desc[:200], cabuy[r["owner_org"]], round(v, 2) if v else None, "CAD",
                   r["owner_org"] + "," + (r.get("reference_number") or ""), "CA", 1])
print("Canada", dict(caskip))

# ---------------- United Kingdom ----------------
try:
    uk_items = json.load(open("uk_items.json")); uk_aw = json.load(open("uk_awards.json")) if __import__("os").path.exists("uk_awards.json") else {}
except FileNotFoundError:
    uk_items, uk_aw = {}, {}
UKPC = re.compile(r"\b([A-Z]{1,2}\d[A-Z\d]?\s*\d[A-Z]{2})\b")
UKREL = re.compile(r"prison|\bhmp\b|\byoi\b|probation|offender|custod|detain|detention|removal centre|secure training|electronic monitoring|escort|approved premises|resettlement|hmpps", re.I)
ukn = 0
for nid, it in uk_items.items():
    txt = (it.get("title") or "") + " " + (it.get("description") or "")
    org = it.get("organisationName") or ""
    if not (re.search(r"prison|probation|youth custody|hmpps", org, re.I) or UKREL.search(txt)): continue
    aws = uk_aw.get(nid) or [{"supplierName": it.get("awardedSupplier"), "supplierAddress": "", "value": it.get("awardedValue")}]
    bloc = None
    if it.get("postcode"): bloc = geo_pc("GB", it["postcode"])
    bi = buyer(org, "GB", bloc or (-0.1337, 51.4995))
    sec = cpv_sector((it.get("cpvCodes") or [""])[0] if isinstance(it.get("cpvCodes"), list) else (it.get("cpvCodes") or "").split(",")[0])
    if sec == 14: sec = kw_sector(txt + " " + (it.get("cpvDescription") or ""))
    d = (it.get("awardedDate") or it.get("publishedDate") or "")[:10]
    names = [a for a in aws if (a or {}).get("supplierName")]
    for a in names:
        addr = a.get("supplierAddress") or ""; m = UKPC.search(addr.upper())
        c = company(a["supplierName"], "GB", "", m.group(1) if m else "")
        c["src"].add("UK"); c["sec"][sec] += 1; c["nC"] += 1; c["buy"][bi] += 1; c["yrs"].add(d[:4])
        v = a.get("value") or a.get("supplierAwardedValue") or it.get("awardedValue")
        if v and len(names) == 1: c["val"]["GBP"] += float(v)
        c["C"].append([d, (it.get("title") or "")[:220], bi, v, "GBP", nid, "UK", len(names)])
        ukn += 1
print("UK awards used", ukn)

# ---------------- Australia ----------------
import glob as _g
AUPC = re.compile(r"\b(\d{4})\s*$")
aun = collections.Counter()
qbuy = buyer("Queensland Corrective Services", "AU", (153.0260, -27.4705))
def au_add(name, addr, desc, date, val, link, bi, abn=""):
    name = (name or "").strip()
    if not name or name in ("0",): return
    m = AUPC.search((addr or "").strip()); pc = m.group(1) if m else ""
    c = company(name, "AU", "", pc, abn)
    c["src"].add("AU"); c["sec"][kw_sector(desc)] += 1; c["nC"] += 1; c["buy"][bi] += 1; c["yrs"].add((date or "")[:4])
    c["C"].append([date or "", (desc or "")[:200], bi, val, "AUD" if val else "", link, "AU", 1]); aun["kept"] += 1
def qld_rows():
    import openpyxl
    for fn in sorted(_g.glob("/home/claude/au/*.csv")) + sorted(_g.glob("/home/claude/au/*.xlsx")):
        if fn.endswith(".csv"):
            rows = list(csv.reader(open(fn, encoding="utf-8-sig", errors="ignore")))
        else:
            rows = [[("" if v is None else v) for v in r] for r in openpyxl.load_workbook(fn, read_only=True).active.iter_rows(values_only=True)]
        hi = next((i for i, r in enumerate(rows) if any(re.fullmatch(r"\s*supplier name\s*", str(x), re.I) for x in r)), None)
        if hi is None: continue
        H = [re.sub(r"\s+", " ", str(x)).strip().lower() for x in rows[hi]]
        col = lambda *ks: next((i for i, h in enumerate(H) if any(h.startswith(k) for k in ks)), None)
        cn, ca, cd, cdt, cv, cr, cabn = col("supplier name"), col("supplier address"), col("contract description"), col("award contract date", "contract award date"), col("contract value"), col("contract reference"), col("supplier abn")
        for r in rows[hi + 1:]:
            if cn is None or cn >= len(r) or not str(r[cn]).strip(): continue
            dv = r[cdt] if cdt is not None and cdt < len(r) else ""
            if hasattr(dv, "strftime"): dv = dv.strftime("%Y-%m-%d")
            else:
                m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{2,4})", str(dv)); dv = (("20" + m.group(3)) if len(m.group(3)) == 2 else m.group(3)) + "-" + m.group(2).zfill(2) + "-" + m.group(1).zfill(2) if m else ""
            try: v = float(re.sub(r"[^\d.]", "", str(r[cv]))) if cv is not None and cv < len(r) and str(r[cv]).strip() else None
            except ValueError: v = None
            yield str(r[cn]), str(r[ca]) if ca is not None and ca < len(r) else "", str(r[cd]) if cd is not None and cd < len(r) else "", dv, v, os.path.basename(fn), str(r[cabn]) if cabn is not None and cabn < len(r) else ""
import os
for (nm, addr, desc, d, v, fn, abn) in qld_rows():
    au_add(nm, addr, desc, d, v, "QLD:" + fn, qbuy, abn)
AUSTRICT = re.compile(r"detention|detainee|correctional|corrective|prison|regional processing|processing cent|custodial|transit accommodation|alternative place of detention|offshore processing", re.I)
AUHA = re.compile(r"home affairs|immigration and border protection|immigration and citizenship|border force", re.I)
AUPLACE = re.compile(r"nauru|manus|christmas island|villawood", re.I)
for fn in sorted(_g.glob("/home/claude/au/m_*.json")):
    for r in json.load(open(fn)):
        pe = [p for p in r.get("parties", []) if "procuringEntity" in p.get("roles", [])]
        _pen = pe[0]["name"] if pe else ""
        _txt = " ".join((c.get("description") or "") + " " + (c.get("title") or "") for c in r.get("contracts", []))
        if not (AUSTRICT.search(_txt) or (AUHA.search(_pen) and AUPLACE.search(_txt))): aun["dropped as unrelated"] += 1; continue
        sup = {p["id"]: p for p in r.get("parties", []) if "supplier" in p.get("roles", [])}
        bi = buyer(pe[0]["name"] if pe else "Australian Government", "AU", (149.1300, -35.2809))
        for c in r.get("contracts", []):
            aw = next((a for a in r.get("awards", []) if a.get("id") == c.get("awardID")), None) or (r.get("awards") or [{}])[0]
            for s_ in (aw.get("suppliers") or []):
                p = sup.get(s_.get("id"), {}); ad = p.get("address") or {}
                v = (c.get("value") or {}).get("amount")
                au_add(s_.get("name"), (ad.get("postalCode") or ""), (c.get("description") or c.get("title") or ""), (c.get("dateSigned") or "")[:10], v, "CN:" + (c.get("id") or ""), bi)
print("Australia", dict(aun))

# ---------------- hand-checked facilities ----------------
FACS = []
for (fname, town, cc, kind, comps, status, note, srcs) in FAC:
    loc = geo_city(cc, town)
    if not loc: print("NO TOWN", town, cc); continue
    fi = len(FACS)
    cl = []
    for (cn, role, grp) in comps:
        c = company(cn, cc)
        c["src"].add("OP"); c["sec"][8] += 2; c["op"].append([fi, role]); c["grp"] = grp
        cl.append(cn)
    FACS.append({"n": fname, "t": town, "cc": cc, "k": kind, "x": round(loc[0], 4), "y": round(loc[1], 4), "s": status, "no": note, "src": srcs, "co": cl})

# ---------------- place companies ----------------
B = json.load(open("/tmp/b.geojson"))
CSH = {}
for f in B["features"]:
    i3 = f["properties"]["iso3"]; i2 = a2(i3)
    if i2: CSH[i2] = shape(f["geometry"]).buffer(0)
if "XK" not in CSH:
    for f in B["features"]:
        if "Kosovo" in f["properties"]["name"]: CSH["XK"] = shape(f["geometry"]).buffer(0)
CLIP = {"CA": box(-141, 41, -52, 60), "US": box(-125, 25, -67, 49), "AU": box(113, -39, 154, -26), "FR": box(-5, 41, 10, 52), "NO": box(4, 57, 16, 64),
        "SE": box(11, 55, 20, 61), "FI": box(20, 59.5, 30, 64), "RU": box(30, 50, 60, 60), "CN": box(97, 20, 125, 42), "NL": box(3, 50, 8, 54), "DK": box(8, 54.5, 13, 58), "ES": box(-9.5, 36, 3.5, 44), "PT": box(-9.7, 36.8, -6, 42.2)}
def spread_pts(cc, n, seed):
    """An even, slightly jittered grid over the country (its main landmass), so rings read as 'somewhere in this country'."""
    g = CSH.get(cc)
    if g is None: return None
    if cc in CLIP: g = g.intersection(CLIP[cc])
    if g.geom_type == "MultiPolygon":
        parts = sorted(g.geoms, key=lambda p: -p.area); g = parts[0]
    rnd = random.Random(seed); pg = prep(g); minx, miny, maxx, maxy = g.bounds
    def grid(step):
        pts = []; row = 0; y = miny + step / 2
        while y < maxy:
            dx = step / max(0.2, math.cos(math.radians(y))); x = minx + (dx / 2 if row % 2 else 0)
            while x < maxx:
                if pg.contains(Point(x, y)): pts.append((x, y, dx))
                x += dx
            y += step * 0.866; row += 1
        return pts
    area = g.area * math.cos(math.radians((miny + maxy) / 2)); step = math.sqrt(area / max(1, n)) * 1.1
    pts = grid(step)
    while len(pts) < n: step *= 0.92; pts = grid(step)
    rnd.shuffle(pts); out = []
    for x, y, dx in pts[:n]:
        for _ in range(6):
            q = (x + rnd.uniform(-0.3, 0.3) * dx, y + rnd.uniform(-0.3, 0.3) * step)
            if pg.contains(Point(q)): break
        else: q = (x, y)
        out.append(q)
    return out
# Canadian companies with no postal code: look the name up in the federal corporations registry
need = {key(c["n"]) for c in CO.values() if c["cc"] == "CA" and not c["pc"]}
REGPC = {}; amb = set()
for fn, act in [("/home/claude/cacorp/corporations-active-cbca-en.csv", 1), ("/home/claude/cacorp/corporations-active-non-cbca-en.csv", 1), ("/home/claude/cacorp/corporations-inactive-or-dissolved-cbca-en.csv", 0)]:
    for row in csv.DictReader(open(fn, encoding="utf-8-sig", errors="ignore")):
        for nm in (row.get("Corporate name - form 1"), row.get("Corporate name - form 2")):
            if not nm: continue
            k = key(nm)
            if k not in need or not row.get("Postal code"): continue
            pcv = row["Postal code"]
            if k in REGPC and REGPC[k][0] != pcv:
                if REGPC[k][1] == act: amb.add(k)
                continue
            if k not in REGPC: REGPC[k] = (pcv, act)
regn = 0
for c in CO.values():
    if c["cc"] == "CA" and not c["pc"]:
        k = key(c["n"])
        if k in REGPC and k not in amb:
            c["pc"] = REGPC[k][0]; c["reg"] = 1; regn += 1
print("Canada registry postal codes", regn, "ambiguous", len(amb & need))
places = collections.Counter(); nogeo = collections.defaultdict(list); how = collections.Counter()
for c in CO.values():
    loc = None
    if c["pc"]: loc = geo_pc(c["cc"], c["pc"]); c["loc"] = ("registry" if c.get("reg") else "postcode") if loc else ""
    if not loc and c["city"]: loc = geo_city(c["cc"], c["city"]); c["loc"] = "town" if loc else ""
    if not loc and c["op"]:
        f = FACS[c["op"][0][0]]
        if f["cc"] == c["cc"]: loc = (f["x"], f["y"]); c["loc"] = "facility"
    if loc:
        k = (round(loc[0], 3), round(loc[1], 3)); j = places[k]; places[k] += 1
        if j:   # several companies at one postcode or town: small spiral so each dot shows
            a = j * 2.39996; r = 0.006 * math.sqrt(j)
            loc = (loc[0] + r * math.cos(a) / max(0.2, math.cos(math.radians(loc[1]))), loc[1] + r * math.sin(a))
        c["x"], c["y"] = loc; how[c["loc"]] += 1
    else:
        nogeo[c["cc"]].append(c)
for cc, cs in nogeo.items():
    pts = spread_pts(cc, len(cs), hash(cc) & 0xffff)
    for c, p in zip(cs, pts or []):
        c["x"], c["y"] = p; c["loc"] = "country"; how["country"] += 1
    if not pts:
        for c in cs: c["x"], c["y"] = None, None; how["none"] += 1
print("placement", dict(how))

# ---------------- compact ----------------
TT = {}; TL = []
def TI(t):
    if t not in TT: TT[t] = len(TL); TL.append(t)
    return TT[t]
recs = []
for c in sorted(CO.values(), key=lambda c: (-c["nC"], c["n"])):
    if c.get("x") is None: continue
    C = sorted(c["C"], key=lambda x: x[0], reverse=True)
    secs = [s for s, _ in c["sec"].most_common()]
    recs.append({"n": c["n"], "cc": c["cc"], "ci": c["city"].title() if c["city"].isupper() else c["city"], "x": round(c["x"], 4), "y": round(c["y"], 4), "lo": c["loc"],
                 "s": sorted(c["src"]), "sec": secs[:4], "nC": c["nC"], "v": {k: round(v) for k, v in c["val"].items() if v},
                 "b": [[b, n] for b, n in c["buy"].most_common(25)], "C": [[x[0], TI(x[1][:150])] + x[2:] for x in C[:12]], "op": c["op"], "g": c.get("grp") or group_of(c["n"]), "mx": max(([float(x[3]), x[4]] for x in c["C"] if x[3] and x[4] and x[7] == 1), default=None, key=lambda z: z[0]),
                 "y0": min(c["yrs"]) if c["yrs"] - {""} else "", "y1": max(c["yrs"]) if c["yrs"] - {""} else ""})
for r in recs:
    for k in list(r):
        if r[k] in ("", [], {}, None): del r[k]
CN = {cc: cname(cc) for cc in {r["cc"] for r in recs} | {b[1] for b in BUYL if b[1]} | {f["cc"] for f in FACS}}
I3 = {}
for cc in CN:
    try: I3[cc] = pycountry.countries.get(alpha_2=cc).alpha_3
    except Exception: pass
for f in B["features"]:
    if "Kosovo" in f["properties"]["name"]: I3["XK"] = f["properties"]["iso3"]
json.dump({"I3": I3, "R": recs, "T": TL, "B": BUYL, "F": FACS, "SECT": SECT, "CN": CN}, open(sys.argv[1], "w"), separators=(",", ":"), ensure_ascii=False)
print(len(recs), "companies,", len(BUYL), "buyers,", len(FACS), "facilities")
print(collections.Counter(c for r in recs for c in r["s"]))
print(collections.Counter(r["cc"] for r in recs).most_common(30))
