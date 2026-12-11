#!/usr/bin/env python3
"""Build muni/ — the municipal contact shards the page fetches per level.

    python3 -I tools/build_muni.py                # every country
    python3 -I tools/build_muni.py ITA            # one of them
    python3 -I tools/build_muni.py --out /tmp/m   # somewhere else
    python3 -I tools/build_muni.py --merge POL     # one country, the rest kept as shipped

Each country is one entry in COUNTRIES: read the government's own register,
join it to Wikidata on a code both sides publish, and key the result by the
Wikidata id, which is what the panel has already resolved for the level a
reader clicked. No name matching at read time and none at build time either,
except where a country publishes no shared code at all and the four
conditions in the handoff's round-fifteen section are all met.

The rules the whole file turns on, and none of them is negotiable:

1. **Never derive an address.** A record states one or there is none. No
   guessing `cityname.gov`, no appending `/contact`. The one exception is
   `BRD` (round thirty-two): Brazil fixes every municipality's address as
   `<name>.<state>.gov.br`, so that address is built from the name, opened,
   and kept only if the page it serves names a prefeitura of that
   municipality. Nothing is kept that was not opened, and the page says so.
2. **Refuse an ambiguous join in both directions.** A code that maps to two
   live Wikidata items is dropped and counted; so is a Wikidata id claimed
   by two register rows, which is the one `put()` was missing until round
   twelve found 76 of them — the second row simply overwrote the first and
   the page then showed one municipality's telephone number under
   another's name.
3. **Check the join against a field it never touches**, with a floor under
   it that stops the country shipping. Italy's check is the official name
   against Wikidata's Italian label; Quebec's is the name against the French
   label, because its two code systems are nearly the same code and a slip
   could in principle land on another municipality.
4. **Say where every record came from.** `src` per record, so three sources
   can disagree visibly rather than silently overwriting each other.
5. **Ship what the register publishes, not a tidied subset.** A row with a
   telephone number and no email is a record, not a blank.
"""
import csv, io, json, os, re, sys, time, unicodedata
import urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SHARDS = 512

# ---------------------------------------------------------------- endpoints

QL = ["https://qlever.dev/api/wikidata",
      "https://qlever.cs.uni-freiburg.de/api/wikidata",
      "https://query.wikidata.org/sparql"]
PRE = ("PREFIX wdt: <http://www.wikidata.org/prop/direct/> "
       "PREFIX wd: <http://www.wikidata.org/entity/> "
       "PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> ")
UA = "HowToReachThem/1.0 (welcometoyourgalaxy.com; municipal contact build)"

def sparql(q, tries=3):
    """QLever first. Wikidata's own service has been answering `429
    Aggressively rate-limiting to 1 req / min` through an outage, which makes
    a build of this shape impossible; QLever holds the same dump and answers
    in milliseconds. It is a third party and its index is a dump rather than
    the live store, so every figure here is as of that dump."""
    body = urllib.parse.urlencode({"query": PRE + q}).encode()
    last = ""
    for ep in QL:
        for att in range(tries):
            try:
                rq = urllib.request.Request(ep, data=body, headers={
                    "Accept": "application/sparql-results+json",
                    "Content-Type": "application/x-www-form-urlencoded",
                    "User-Agent": UA})
                with urllib.request.urlopen(rq, timeout=300) as r:
                    return json.loads(r.read())["results"]["bindings"]
            except Exception as e:
                last = f"{ep}: {e}"
                time.sleep(2 * (att + 1))
    raise SystemExit("every endpoint refused: " + last)

def get(url, timeout=300):
    rq = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(rq, timeout=timeout) as r:
        return r.read()

# ---------------------------------------------------------------- the join

class Build:
    """One country's records, with both directions of ambiguity refused."""
    def __init__(self, iso3, src):
        self.iso3, self.src = iso3, src
        self.rec = {}            # qid -> record
        self.claimed = {}        # qid -> how many rows claimed it
        self.dropped_ambig_code = 0
        self.dropped_ambig_item = 0
        self.dropped_nocode = 0
        self.dropped_nocontact = 0

    def put(self, qid, rec):
        if not rec:
            self.dropped_nocontact += 1
            return
        self.claimed[qid] = self.claimed.get(qid, 0) + 1
        if self.claimed[qid] > 1:
            # two register rows for one jurisdiction: the page looks a place
            # up by its id and prints what it finds, so this is the same
            # fault as an ambiguous code reached from the other end. Both go.
            self.rec.pop(qid, None)
            self.dropped_ambig_item += 1
            return
        rec["src"] = self.src
        self.rec[qid] = rec

    def report(self):
        f = {}
        for r in self.rec.values():
            for k in r:
                f[k] = f.get(k, 0) + 1
        return {"shipped": len(self.rec),
                "refused_code_maps_to_two_items": self.dropped_ambig_code,
                "refused_item_claimed_twice": self.dropped_ambig_item,
                "no_shared_code": self.dropped_nocode,
                "register_publishes_no_contact": self.dropped_nocontact,
                "fields": f}

def index_by_code(rows, key):
    """code -> the one live Wikidata id holding it, or nothing. A code on two
    items is not a key, which is the Sardinian lesson from the other end."""
    seen = {}
    for qid, vals in rows.items():
        for v in vals.get(key, []):
            v = str(v).strip()
            if not v:
                continue
            seen.setdefault(v, set()).add(qid)
    return ({c: next(iter(s)) for c, s in seen.items() if len(s) == 1},
            sum(1 for s in seen.values() if len(s) > 1))

def fold(s):
    """For the *check*, never for the join."""
    s = unicodedata.normalize("NFKD", str(s or ""))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def gate(name, agree, total, floor):
    share = (agree / total) if total else 0.0
    print(f"    gate: {name} agrees on {agree:,} of {total:,} ({share:.2%}), "
          f"floor {floor:.0%}")
    if share < floor:
        raise SystemExit(f"    REFUSED: {name} below its floor — not shipping "
                         f"this country. A scrambled join sits near zero here, "
                         f"so check the code systems before lowering it.")
    return share

# ---------------------------------------------------------------- Italy

def build_italy():
    """IPA, the index of digital addresses the Italian public administration
    keeps of itself. Category L6 holds the comuni plus their consortia; the
    rows whose name begins "comune" are the comuni themselves.

    Two keys, both exact joins on a published code. Sardinia's provinces were
    reorganised in 2016 and the ISTAT codes reissued, so IPA carries the
    current code and Wikidata the pre-2016 one for a couple of hundred of
    them — the cadastral code did not change and picks up exactly that
    residue."""
    pkg = json.loads(get("https://www.indicepa.gov.it/ipa-dati/api/3/action/"
                         "package_show?id=enti").decode())
    url = next(r["url"] for r in pkg["result"]["resources"]
               if r.get("format") == "XLSX")
    print("    register:", url)
    raw = get(url)
    open("/tmp/enti.xlsx", "wb").write(raw)
    import openpyxl
    sh = openpyxl.load_workbook("/tmp/enti.xlsx", read_only=True).worksheets[0]
    it = sh.iter_rows(values_only=True)
    hdr = list(next(it))
    I = {h: i for i, h in enumerate(hdr)}
    rows = [r for r in it
            if r[I["Codice_Categoria"]] == "L6"
            and str(r[I["Denominazione_ente"]] or "").strip().lower().startswith("comune")]
    print(f"    {len(rows):,} comuni in the register")

    # `wdt:P31/wdt:P279*` and not a direct instance: 298 comuni are typed as a
    # subclass of "comune of Italy" (Valle d'Aosta's among them) and every one
    # of them carries the right code.
    wd = {}
    for r in sparql("""SELECT ?x ?istat ?cad ?lab WHERE {
            ?x wdt:P31/wdt:P279* wd:Q747074 .
            FILTER NOT EXISTS { ?x wdt:P576 ?d }
            OPTIONAL { ?x wdt:P635 ?istat }
            OPTIONAL { ?x wdt:P806 ?cad }
            OPTIONAL { ?x rdfs:label ?lab . FILTER(LANG(?lab)='it') } }"""):
        qid = r["x"]["value"].rsplit("/", 1)[-1]
        e = wd.setdefault(qid, {"istat": set(), "cad": set(), "lab": ""})
        if "istat" in r: e["istat"].add(r["istat"]["value"])
        if "cad" in r: e["cad"].add(r["cad"]["value"])
        if "lab" in r and not e["lab"]: e["lab"] = r["lab"]["value"]
    print(f"    {len(wd):,} live comune items on Wikidata")

    by_istat, amb_i = index_by_code(wd, "istat")
    by_cad, amb_c = index_by_code(wd, "cad")

    b = Build("ITA", "IPA")
    b.dropped_ambig_code = amb_i + amb_c
    agree = checked = 0
    for r in rows:
        istat = str(r[I["Codice_comune_ISTAT"]] or "").strip()
        cad = str(r[I["Codice_catastale_comune"]] or "").strip()
        qid = by_istat.get(istat) or by_cad.get(cad)
        if not qid:
            b.dropped_nocode += 1
            continue
        # the check: the register's own name against Wikidata's Italian label,
        # a field the join never looks at
        nm = fold(re.sub(r"^comune\s+(di|d')\s*", "",
                         str(r[I["Denominazione_ente"]]).strip(), flags=re.I))
        lab = fold(wd[qid]["lab"])
        if lab:
            checked += 1
            if nm == lab or nm in lab or lab in nm:
                agree += 1
        rec = {}
        site = str(r[I["Sito_istituzionale"]] or "").strip()
        if site:
            # IPA prints most of them as a bare hostname. A scheme is not an
            # address derived from anything: it is how a hostname is fetched.
            rec["u"] = site if site.startswith(("http://", "https://")) else "https://" + site
        pec, other = [], []
        for k in range(1, 6):
            m = str(r[I["Mail%d" % k]] or "").strip()
            t = str(r[I["Tipo_Mail%d" % k]] or "").strip().lower()
            if not m:
                continue
            (pec if t == "pec" else other).append(m)
        if other: rec["e"] = other
        # A PEC refuses mail from an ordinary account, so it is offered under
        # its own name saying so, never as an email address.
        if pec: rec["c"] = pec
        addr = str(r[I["Indirizzo"]] or "").strip()
        cap = str(r[I["CAP"]] or "").strip()
        if addr: rec["a"] = (addr + " " + cap).strip()
        b.put(qid, rec)
    gate("official name against the Italian label", agree, checked, 0.95)
    return b

# ---------------------------------------------------------------- Quebec

QC_POSTS = [("dirgen", "Director general"), ("gref", "Clerk"),
            ("tres", "Treasurer"), ("sectres", "Secretary-treasurer"),
            ("dirsecpub", "Director of public safety"), ("polic", "Police"),
            ("incen", "Fire"), ("loisir", "Recreation"),
            ("trvpub", "Public works"), ("mesurg", "Emergency measures"),
            ("urban", "Planning"), ("communic", "Communications"),
            ("permis", "Permits"), ("batim", "Buildings")]

def build_quebec():
    """Canada keeps no national register of municipal contacts and the
    provinces keep their own, so this is a province rather than a country.
    The shards do not care: they are keyed by Wikidata id and the loader
    checks the ISO3 in index.json before fetching anything.

    The trap is two codes that are nearly the same code. The register keys
    each row by the ministry's five-digit geographic code; Wikidata holds the
    seven-digit Statistics Canada code, whose last five digits are usually
    those same five. Usually: where they slip the row does not join and is
    counted, and because a slip could in principle land on another
    municipality's code this is the one join here whose result is verified
    against the official name rather than trusted."""
    t = get("https://donneesouvertes.affmunqc.net/repertoire/MUN.csv").decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(t)))
    print(f"    {len(rows):,} municipal organisations in the register")

    wd = {}
    for r in sparql("""SELECT ?x ?sgc ?lab WHERE {
            ?x wdt:P3012 ?sgc ; wdt:P17 wd:Q16 .
            FILTER NOT EXISTS { ?x wdt:P576 ?d }
            OPTIONAL { ?x rdfs:label ?lab . FILTER(LANG(?lab)='fr') } }"""):
        qid = r["x"]["value"].rsplit("/", 1)[-1]
        e = wd.setdefault(qid, {"sgc": set(), "lab": ""})
        e["sgc"].add(r["sgc"]["value"])
        if "lab" in r and not e["lab"]: e["lab"] = r["lab"]["value"]
    # The last five digits of a seven-digit code, which is what the ministry
    # numbers a municipality by — **inside Quebec only**. The Statistics
    # Canada code is two digits of province, two of census division and three
    # of subdivision, so the last five collide across provinces: taken
    # nationally, 843 of them mapped to more than one item and were refused,
    # which cost a fifth of the province. Quebec is province 24, and that is
    # the published structure of the code rather than a pattern read off the
    # data.
    five = {}
    for qid, e in wd.items():
        for s in e["sgc"]:
            s = str(s).strip()
            if len(s) == 7 and s.startswith("24"):
                five.setdefault(s[-5:], set()).add(qid)
    by5 = {c: next(iter(s)) for c, s in five.items() if len(s) == 1}
    amb = sum(1 for s in five.values() if len(s) > 1)
    print(f"    {len(wd):,} Canadian items with a Statistics Canada code, "
          f"{len(by5):,} usable five-digit keys")

    b = Build("CAN", "Répertoire des municipalités du Québec")
    b.dropped_ambig_code = amb
    agree = checked = 0
    def clean(v):
        v = str(v or "").strip()
        return "" if not v or v.strip("0") == "" else v
    for r in rows:
        qid = by5.get(clean(r.get("mcode")))
        if not qid:
            b.dropped_nocode += 1
            continue
        nm, lab = fold(r.get("munnom")), fold(wd[qid]["lab"])
        if lab:
            checked += 1
            if nm == lab or nm in lab or lab in nm:
                agree += 1
        rec = {}
        site = clean(r.get("mweb"))
        if site:
            rec["u"] = site if site.startswith(("http://", "https://")) else "https://" + site
        mail = clean(r.get("mcourriel"))
        if mail: rec["e"] = [mail]
        tel = re.sub(r"\D", "", clean(r.get("mtel")))
        if len(tel) == 10:
            rec["p"] = f"{tel[0:3]}-{tel[3:6]}-{tel[6:]}"
        elif tel:
            rec["p"] = tel
        street, town, post = clean(r.get("madr1")), clean(r.get("madr2")), clean(r.get("mcodpos"))
        if street:
            rec["o"] = ", ".join(x for x in [street, town, post] if x)
        mayor = clean(r.get("maire"))
        if mayor: rec["m"] = mayor
        cn = [clean(r.get("con%d" % i)) for i in range(1, 76)]
        cn = [x for x in cn if x]
        if cn: rec["cn"] = cn
        # The register publishes the rest of the officials as well, and a
        # reader asking who to write to about a building permit is better
        # served by the name of whoever holds that job than by a switchboard.
        of = [[title, clean(r.get(k))] for k, title in QC_POSTS if clean(r.get(k))]
        if of: rec["of"] = of
        b.put(qid, rec)
    gate("official name against the French label", agree, checked, 0.97)
    return b

# ---------------------------------------------------------------- Spain

ES_ART = ("la", "el", "los", "las", "o", "a", "os", "as", "es", "l",
          "les", "els", "lo")

def es_key(name):
    """The canonical form of a Spanish official municipality name.

    Three things have to be undone, and all three are how the register
    writes a name rather than anything inferred:

    - the article sits at the end of an official name (`Vall de Gallinera,
      la`) where ordinary prose puts it in front, so it is moved off and
      dropped;
    - a bilingual official name is written in either order — REL has
      `Alacant/Alicante` where DIR3 has `Alicante/Alacant` — so the halves
      are sorted. Both sides must still hold the same two names spelled the
      same way, so this adds no fuzziness; it cost 19 municipalities until
      round sixteen found it;
    - accents and punctuation are dropped, because the two files disagree
      about them and about nothing else.
    """
    t = str(name or "").strip()
    t = re.sub(r"^ayuntamiento\s+(de\s+la|de\s+los|de\s+las|del|de|d')\s*", "",
               t, flags=re.I)
    t = re.sub(r"^ayuntamiento\s+", "", t, flags=re.I)
    m = re.match(r"^(.*),\s*([A-Za-zÀ-ÿ']{1,4})$", t)
    if m and fold(m.group(2)) in ES_ART:
        t = m.group(1)
    parts = [fold(x) for x in re.split(r"\s*/\s*", t) if fold(x)]
    return "/".join(sorted(parts))

def cif_code(cif):
    """The five digits a Spanish local-authority tax number carries between
    its letters. **Never a key**: those digits are the Registro de Entidades
    Locales' own sequence and they diverge from the INE code wherever a
    municipality has been created or dissolved — joining on them gives 59%
    of Spain a neighbouring town's address. They are only ever the check,
    below, because the join never touches them."""
    m = re.match(r"^[A-Za-z](\d{5})", str(cif or "").strip())
    return m.group(1) if m else None

def build_spain():
    """Two registers of the same bodies kept by the same ministry, and no
    code to join them on.

    REL, the Registro de Entidades Locales, is the authority list: every
    municipality with its official name and, inside `NUMERO_INSCRIPCION`,
    the INE code — `01`, then the five-digit code, then a check digit, so
    Abánades is `01190019` against INE 19001. That is the code Wikidata
    holds on 8,205 Spanish municipality items. DIR3 holds the contacts and
    carries no INE code at all: 8,133 top-level ayuntamientos with a tax
    number, a two-digit province and an email, and **exactly one** Spanish
    municipality on Wikidata carries a DIR3 id.

    So this is the one country here joined on a name, and the four
    conditions on that exception are in the code below:

    1. the match is exact on a canonical official name, never fuzzy and
       never nearest;
    2. it is bounded by a published administrative code — the province —
       so two places of one name in different provinces cannot meet;
    3. a name claimed by two rows on either side is refused and counted;
    4. the result is checked against a published field the match never
       uses, with a floor that stops the country shipping.
    """
    # --- REL: the authority list, keyed by the INE code
    rel = get("https://registroentidadeslocales.mpt.es/REL/frontend/"
              "export_data/file_export/export_excel/municipios/all/all",
              timeout=420)
    open("/tmp/rel.xls", "wb").write(rel)
    # The export is a legacy .xls. `xlrd` reads that format in process —
    # the first version of this shelled out to LibreOffice, which is on this
    # machine and is not on the Action's runner, so the build would have
    # worked here and failed there with no file to find.
    import xlrd
    sh = xlrd.open_workbook("/tmp/rel.xls").sheet_by_index(0)
    rows = [[sh.cell_value(i, c) for c in range(sh.ncols)]
            for i in range(sh.nrows)]
    hi = next(i for i, r in enumerate(rows)
              if any(str(x).strip() == "NUMERO_INSCRIPCION" for x in r))
    H = {str(h).strip(): i for i, h in enumerate(rows[hi]) if str(h).strip()}
    rel_rows = []
    for r in rows[hi + 1:]:
        # The column is stored as a number, so the leading zero is not in it
        # and a float arrives: 1189136.0 for the published 01189136. Zero-pad
        # to eight and the INE code is the five digits in the middle —
        # Abánades is 01190019 against INE 19001.
        num = r[H["NUMERO_INSCRIPCION"]]
        if isinstance(num, float):
            num = str(int(num))
        num = str(num or "").strip()
        num = num.zfill(8) if num.isdigit() else num
        if len(num) != 8 or not num.isdigit():
            continue
        ine = num[2:7]
        rel_rows.append({"ine": ine, "prov": ine[:2],
                         "name": str(r[H["DENOMINACION"]] or "").strip()})
    print(f"    REL: {len(rel_rows):,} municipalities with an INE code")

    # --- DIR3: the contacts, keyed by nothing that joins
    d3 = get("https://administracionelectronica.gob.es/ctt/resources/"
             "Soluciones/238/Descargas/Listado%20Unidades%20EELL.xlsx",
             timeout=420)
    open("/tmp/eell.xlsx", "wb").write(d3)
    import openpyxl
    # Not read_only: the file carries no usable dimension record, so a
    # read-only load reports one row by one column and finds nothing.
    sh = openpyxl.load_workbook("/tmp/eell.xlsx")["Unidades EELL"]
    rows = list(sh.iter_rows(values_only=True))
    D = {}
    for i, h in enumerate(rows[1]):
        D.setdefault(str(h), i)
    ay = []
    for r in rows[2:]:
        if str(r[D["C_ID_TIPO_ENT_PUBLICA"]]) != "AY":
            continue
        if str(r[D["N_NIVEL_JERARQUICO"]]) != "1":
            continue
        nm = str(r[D["C_DNM_UD_ORGANICA"]] or "").strip()
        # the file carries a few bodies of other kinds at this level — a
        # regional IT company among them — and they are not ayuntamientos
        if not nm.lower().startswith("ayuntamiento"):
            continue
        prov = str(r[D["C_ID_AMB_PROVINCIA"]] or "").strip().zfill(2)
        ay.append({"name": nm, "prov": prov,
                   "cif": str(r[D["NIF_CIF"]] or "").strip(),
                   "contact": str(r[D["CONTACTOS"]] or "").strip()})
    print(f"    DIR3: {len(ay):,} top-level ayuntamientos, "
          f"{sum(1 for x in ay if x['contact']):,} with a contact")

    # --- the name join, inside a province, one-to-one only
    def one_to_one(items):
        by = {}
        for x in items:
            by.setdefault((x["prov"], es_key(x["name"])), []).append(x)
        return ({k: v[0] for k, v in by.items() if len(v) == 1},
                sum(1 for v in by.values() if len(v) > 1))
    rel_by, rel_dup = one_to_one(rel_rows)
    ay_by, ay_dup = one_to_one(ay)
    pairs = {k: (rel_by[k], ay_by[k]) for k in rel_by if k in ay_by}
    print(f"    matched one-to-one: {len(pairs):,}; "
          f"names claimed twice refused: {rel_dup} in REL, {ay_dup} in DIR3; "
          f"in REL and not in DIR3 under that name: {len(rel_by)-len(pairs):,}")

    # --- the gate: an ordering the join never touches
    # Both the tax number's embedded digits and the INE code number a
    # province's municipalities alphabetically, from different epochs, so a
    # match that had swapped two towns would put a pair in the wrong order.
    # A scrambled match sits near half.
    byprov = {}
    for (prov, _), (rr, ar) in pairs.items():
        c = cif_code(ar["cif"])
        if c:
            byprov.setdefault(prov, []).append((int(rr["ine"]), int(c)))
    agree = total = 0
    for prov, lst in byprov.items():
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                total += 1
                if (lst[i][0] - lst[j][0]) * (lst[i][1] - lst[j][1]) > 0:
                    agree += 1
    gate("the INE and tax-number orderings inside a province", agree, total, 0.95)

    # --- Wikidata on the INE code
    wd = {}
    # The class filter is load-bearing: `P772` is the Instituto Nacional de
    # Estadística id and Spain puts it on twelve thousand other things as
    # well — census areas, districts, entities below the municipality — so
    # asking only for Spanish items with that property returned 37,317 of
    # them and would have let a non-municipality win a code. Municipality
    # items carrying it: 8,205, which is what round fifteen counted.
    for r in sparql("""SELECT ?x ?ine WHERE {
            ?x wdt:P772 ?ine ; wdt:P31/wdt:P279* wd:Q2074737 .
            FILTER NOT EXISTS { ?x wdt:P576 ?d } }"""):
        qid = r["x"]["value"].rsplit("/", 1)[-1]
        wd.setdefault(qid, {"ine": set()})["ine"].add(
            str(r["ine"]["value"]).zfill(5))
    by_ine, amb = index_by_code(wd, "ine")
    print(f"    {len(wd):,} Spanish municipality items with an INE code, "
          f"{len(by_ine):,} usable")

    b = Build("ESP", "DIR3 and the Registro de Entidades Locales")
    b.dropped_ambig_code = amb + rel_dup + ay_dup
    for (prov, _), (rr, ar) in pairs.items():
        qid = by_ine.get(rr["ine"])
        if not qid:
            b.dropped_nocode += 1
            continue
        rec = {}
        # A register can publish more than one address for one council, and
        # which to write to is the reader's choice, so each is its own entry
        # rather than one dead comma-joined string.
        mails = [m.strip() for m in re.split(r"[;,\s]+", ar["contact"])
                 if "@" in m]
        seen, keep = set(), []
        for m in mails:
            if m.lower() not in seen:
                seen.add(m.lower()); keep.append(m)
        if keep:
            rec["e"] = keep
            # every row that got in on a name says so, and the panel prints
            # it under the address
            rec["j"] = "name"
        b.put(qid, rec)
    return b


# ---------------------------------------------------------------- Poland

PL_URL = ("https://api.dane.gov.pl/media/resources/20260316/"
          "Baza_teleadresowa_jst_w_Polsce_16.03.2026.xls")

def build_poland():
    """The Ministry of Digital Affairs' contact base of every local
    government in Poland (Baza teleadresowa jednostek samorządu
    terytorialnego, dane.gov.pl dataset 4431): 2,825 rows, every gmina,
    powiat, city with county rights, Warsaw district and voivodeship, each
    with its office's street address, telephone, email and website.

    Joined on the TERYT code, which Wikidata carries as P1653: seven digits
    for a gmina (province, county, gmina, type), four for a powiat. A city
    with county rights is one row and two governments on Wikidata — the
    city and the city county — so its row is offered to both codes. The
    sixteen voivodeships carry no TERYT on Wikidata and do not join.

    This door was recorded as closed in rounds seven, twelve and sixteen
    because api.dane.gov.pl did not answer from the build machine. It
    answers now, and the file is one request."""
    import xlrd
    sh = xlrd.open_workbook(file_contents=get(PL_URL)).sheet_by_index(0)
    head = [str(x).strip() for x in sh.row_values(0)]
    col = {h: i for i, h in enumerate(head)}
    rows = [sh.row_values(r) for r in range(1, sh.nrows)]
    print(f"    {len(rows):,} local governments in the register")

    wd = {}
    for r in sparql("""SELECT ?x ?t ?lab WHERE {
            ?x wdt:P1653 ?t . FILTER NOT EXISTS { ?x wdt:P576 ?d }
            OPTIONAL { ?x rdfs:label ?lab . FILTER(LANG(?lab)='pl') } }"""):
        qid = r["x"]["value"].rsplit("/", 1)[-1]
        e = wd.setdefault(qid, {"t": set(), "lab": ""})
        e["t"].add(r["t"]["value"].strip())
        if "lab" in r and not e["lab"]: e["lab"] = r["lab"]["value"]
    by, amb = index_by_code(wd, "t")
    print(f"    {len(wd):,} Wikidata items with a TERYT code, {len(by):,} usable keys")

    def cell(row, name):
        v = row[col[name]] if name in col else ""
        if isinstance(v, float):
            v = str(int(v)) if v == int(v) else str(v)
        return str(v or "").strip()
    def teryt(row):
        t = re.sub(r"\D", "", cell(row, "Kod_TERYT"))
        return t.zfill(7) if t else ""

    b = Build("POL", "Baza teleadresowa jednostek samorządu terytorialnego (dane.gov.pl, 16 March 2026)")
    b.dropped_ambig_code = amb
    agree = checked = 0
    for row in rows:
        t, typ = teryt(row), cell(row, "typ_JST")
        if not t: b.dropped_nocode += 1; continue
        if typ == "P": codes = [t[:4]]
        elif typ == "W": codes = [t[:2]]
        elif typ == "MNP": codes = [t, t[:4]]
        else: codes = [t]
        rec = {}
        site = cell(row, "adres www jednostki")
        if site:
            site = site.split()[0]
            rec["u"] = site if site.startswith(("http://", "https://")) else "https://" + site
        mails = [m for m in re.split(r"[\s;,]+", cell(row, "ogólny adres poczty elektronicznej gminy/powiatu/województwa")) if "@" in m]
        if mails: rec["e"] = mails
        area = re.sub(r"\D", "", cell(row, "telefon kierunkowy"))
        tel = re.split(r"[;\n,]", cell(row, "telefon"))[0]
        tel = re.sub(r"\D", "", tel)
        # nine digits is a whole Polish number; seven is the local part,
        # which the register's own area-code column completes
        if len(tel) == 9: rec["p"] = "+48 " + tel
        elif tel and area and len(area + tel) == 9: rec["p"] = "+48 " + area + " " + tel
        elif tel: rec["p"] = tel
        street = " ".join(x for x in [cell(row, "Ulica"), cell(row, "Nr domu")] if x)
        town = " ".join(x for x in [cell(row, "Kod pocztowy"), cell(row, "poczta")] if x)
        if street or town:
            rec["o"] = ", ".join(x for x in [street, town] if x)
        joined = False
        # a city with county rights is often one item holding both codes;
        # that is one government, offered once
        for qid in dict.fromkeys(by[c] for c in codes if c in by):
            joined = True
            nm, lab = fold(cell(row, "nazwa_samorządu")), fold(wd[qid]["lab"])
            nm = re.sub(r"^(gmina|powiat|miasto|wojewodztwo) ", "", nm)
            if lab:
                checked += 1
                if nm and (nm in lab or lab in nm): agree += 1
            b.put(qid, dict(rec))
        if not joined: b.dropped_nocode += 1
    gate("register name against the Polish label", agree, checked, 0.95)
    return b

# ---------------------------------------------------------------- United States

US_URL = "https://www2.census.gov/programs-surveys/gus/datasets/2022/govt_units_2022.ZIP"
US_SITE = re.compile(r"^(https?://)?[a-z0-9][a-z0-9.\-]*\.[a-z]{2,}(/\S*)?$", re.I)
US_NAME_FLOOR = 0.95

def build_usa():
    """The Census Bureau's Government Units Listing from the 2022 Census of
    Governments: every county, municipality and township government in the
    United States (38,736 general-purpose governments), each with its
    mailing address and, for about four in ten, the web address the
    government gave the Bureau.

    Joined on the FIPS codes the listing prints and Wikidata carries: state
    plus place or county-subdivision code is P774 ("01-03076"), state plus
    county is P882 ("01001"). Checked against the English label.

    The listing is a census, taken every five years, so it is the oldest
    source in this build. Where Wikidata already holds a website for the
    government this record leaves `u` out, so the page shows the value that
    is read live and this file fills only what is blank. The mailing
    address is kept for every row: Wikidata holds almost none."""
    import zipfile, openpyxl
    z = zipfile.ZipFile(io.BytesIO(get(US_URL)))
    name = [n for n in z.namelist() if n.lower().endswith(".xlsx")][0]
    ws = openpyxl.load_workbook(io.BytesIO(z.read(name)), read_only=True)["General Purpose"]
    it = ws.iter_rows(values_only=True)
    head = [str(x).strip() for x in next(it)]
    rows = [dict(zip(head, ["" if v is None else str(v).strip() for v in r])) for r in it]
    rows = [r for r in rows if r.get("IS_ACTIVE") == "Y"]
    print(f"    {len(rows):,} active general-purpose governments in the listing")

    wd = {}
    for prop, key in (("P774", "place"), ("P882", "county")):
        for r in sparql(f"""SELECT ?x ?c ?w ?lab WHERE {{
                ?x wdt:{prop} ?c . FILTER NOT EXISTS {{ ?x wdt:P576 ?d }}
                OPTIONAL {{ ?x wdt:P856 ?w }}
                OPTIONAL {{ ?x rdfs:label ?lab . FILTER(LANG(?lab)='en') }} }}"""):
            qid = r["x"]["value"].rsplit("/", 1)[-1]
            e = wd.setdefault(qid, {"place": set(), "county": set(), "lab": "", "w": False})
            e[key].add(r["c"]["value"].strip())
            if "w" in r: e["w"] = True
            if "lab" in r and not e["lab"]: e["lab"] = r["lab"]["value"]
    by_place, amb1 = index_by_code(wd, "place")
    by_county, amb2 = index_by_code(wd, "county")
    print(f"    {len(by_place):,} usable place codes and {len(by_county):,} county codes on Wikidata")

    b = Build("USA", "Census Bureau, Government Units Listing, 2022 Census of Governments")
    b.dropped_ambig_code = amb1 + amb2
    agree = checked = filled = 0
    for r in rows:
        typ = r["UNIT_TYPE"][:1]
        st = r["FIPS_STATE"].zfill(2)
        if typ == "1":
            qid = by_county.get(st + r["FIPS_COUNTY"].zfill(3))
        else:
            qid = by_place.get(st + "-" + r["FIPS_PLACE"].zfill(5))
        if not qid: b.dropped_nocode += 1; continue
        rec = {}
        site = r["WEB_ADDRESS"].strip().rstrip(".")
        if site and US_SITE.match(site) and "@" not in site and not wd[qid]["w"]:
            rec["u"] = site if site.lower().startswith(("http://", "https://")) else "https://" + site
        line = " ".join(x for x in [r["ADDRESS1"], r["ADDRESS2"]] if x)
        zipc = r["ZIP"].zfill(5) if r["ZIP"] else ""
        if zipc and r["ZIP4"]: zipc += "-" + r["ZIP4"].zfill(4)
        town = " ".join(x for x in [r["CITY"].title() + ("," if r["CITY"] else ""), r["STATE"], zipc] if x)
        if line or town:
            rec["o"] = ", ".join(x for x in [line.title(), town] if x)
        if not rec: b.dropped_nocontact += 1; continue
        nm = re.sub(r"^(city and county|city|town|village|borough|township|county|charter township|municipality|plantation|parish|consolidated government|unified government|metropolitan government|urban county government) (of )?", "", fold(r["UNIT_NAME"]))
        nm = re.sub(r" (city|town|village|borough|township|county|parish|plantation|charter township)$", "", nm)
        lab = fold(wd[qid]["lab"])
        if lab and nm:
            checked += 1
            if nm in lab or lab in nm or nm.replace(" ", "") in lab.replace(" ", ""): agree += 1
        if "u" in rec: filled += 1
        b.put(qid, rec)
    gate("listing name against the English label", agree, checked, US_NAME_FLOOR)
    print(f"    {filled:,} websites for governments Wikidata holds none for")
    return b

# ---------------------------------------------------------------- United States, the .gov register

DOTGOV_URL = "https://raw.githubusercontent.com/cisagov/dotgov-data/main/current-full.csv"
_US_PRE = re.compile(r"^(the )?(city and county|city|town|village|borough|township|county|charter township|"
                     r"municipality|plantation|parish|consolidated government|unified government|"
                     r"metropolitan government|urban county government|incorporated village|"
                     r"corporation|government) (of )?")
_US_SUF = re.compile(r" (city|town|village|borough|township|county|parish|plantation|charter township|"
                     r"government|municipality)$")

def _us_name(s):
    s = fold(re.sub(r",.*$", "", s))
    for _ in range(2):
        s = _US_SUF.sub("", _US_PRE.sub("", s)).strip()
    return s

def build_dotgov():
    """United States. The web address in the official register of .gov
    domains (CISA's dotgov-data, published daily), for county, city, town,
    village, borough and township governments the Census listing reaches
    and that have no website on Wikidata or in the listing itself.

    The .gov register names the organisation and its state but carries no
    FIPS code, so this is the one join in this file made on a name. It is
    held to exact equality and refused wherever it could be wrong:
    - only rows of type City or County with no sub-organisation (a police
      department's or a library's domain names a sub-organisation);
    - the organisation's name, with "City of", "Township" and the like
      taken off, must equal the Census listing's name taken down the same
      way, in the same state, and county with county only;
    - a name held by two governments of the same kind in one state (Ohio
      has many Springfield Townships) is refused outright;
    - where the organisation holds several domains, only one whose host
      carries the place's name is kept, and if there are two, none is."""
    import zipfile, openpyxl, csv as _csv
    z = zipfile.ZipFile(io.BytesIO(get(US_URL)))
    name = [n for n in z.namelist() if n.lower().endswith(".xlsx")][0]
    ws = openpyxl.load_workbook(io.BytesIO(z.read(name)), read_only=True)["General Purpose"]
    it = ws.iter_rows(values_only=True)
    head = [str(x).strip() for x in next(it)]
    rows = [dict(zip(head, ["" if v is None else str(v).strip() for v in r])) for r in it]
    rows = [r for r in rows if r.get("IS_ACTIVE") == "Y"]
    wd = {}
    for prop, key in (("P774", "place"), ("P882", "county")):
        for r in sparql(f"""SELECT ?x ?c ?w WHERE {{
                ?x wdt:{prop} ?c . FILTER NOT EXISTS {{ ?x wdt:P576 ?d }} OPTIONAL {{ ?x wdt:P856 ?w }} }}"""):
            qid = r["x"]["value"].rsplit("/", 1)[-1]
            e = wd.setdefault(qid, {"place": set(), "county": set(), "w": False})
            e[key].add(r["c"]["value"].strip())
            if "w" in r: e["w"] = True
    by_place, _ = index_by_code(wd, "place")
    by_county, _ = index_by_code(wd, "county")
    gov = {}                                   # (state, kind, name) -> [qid or None, listing site]
    for r in rows:
        kind = "county" if r["UNIT_TYPE"][:1] == "1" else "muni"
        st = r["FIPS_STATE"].zfill(2)
        qid = by_county.get(st + r["FIPS_COUNTY"].zfill(3)) if kind == "county" \
              else by_place.get(st + "-" + r["FIPS_PLACE"].zfill(5))
        k = (r["STATE"].upper(), kind, _us_name(r["UNIT_NAME"]))
        gov.setdefault(k, []).append((qid, bool(r["WEB_ADDRESS"].strip())))
    reg = {}
    for r in _csv.DictReader(io.StringIO(get(DOTGOV_URL).decode("utf-8", "replace"))):
        if r["Domain type"] not in ("City", "County") or r["Suborganization name"].strip(): continue
        kind = "county" if r["Domain type"] == "County" else "muni"
        reg.setdefault((r["State"].upper(), kind, _us_name(r["Organization name"])), set()).add(r["Domain name"].lower())
    print(f"    {sum(len(v) for v in reg.values()):,} city and county .gov domains under {len(reg):,} names")
    b = Build("GOV", "the official register of .gov domains (CISA, dotgov-data)")
    b.world = {"USA"}
    for k, doms in reg.items():
        if not k[2] or k not in gov: b.dropped_nocode += 1; continue
        if len(gov[k]) != 1: b.dropped_ambig_code += 1; continue
        qid, listed = gov[k][0]
        if not qid: b.dropped_nocode += 1; continue
        if wd[qid]["w"] or listed: b.dropped_nocontact += 1; continue
        if len(doms) > 1:
            nm = k[2].replace(" ", "")
            doms = {d for d in doms if nm and nm in d.replace("-", "")}
            if len(doms) != 1: b.dropped_ambig_item += 1; continue
        b.put(qid, {"u": "https://" + next(iter(doms))})
    return b

# ---------------------------------------------------------------- Argentina

AR_PKG = "https://datos.gob.ar/api/3/action/package_show?id=otros-refeglo---registro-federal-gobiernos-locales"
AR_CSV = "https://infra.datos.gob.ar/catalog/otros/dataset/14/distribution/14.1/download/datos-refeglo-25-04-2025.csv"
AR_GEOREF = "https://apis.datos.gob.ar/georef/api/v2.0/%s.json"
AR_NAME_FLOOR = 0.95
AR_NONE = {"", "-", "s/d", "sin dato", "sin datos"}

def build_argentina():
    """Argentina. The website column of REFEGLO, the Ministry of the
    Interior's federal register of every local government (municipios,
    comunas, juntas de gobierno), keyed by the INDEC local-government code.

    Wikidata carries no local-government code for Argentina, but 87% of its
    municipality items (Q15284 and below; the settlements are left out, or
    every village would claim its municipality's site) carry a BAHRA id
    (P13052), the national settlement code. The national geographic service (Georef, datos.gob.ar) publishes,
    for every BAHRA settlement, the local government it belongs to, under
    the same INDEC code REFEGLO uses. So the join is code to code to code:
    item → BAHRA id → Georef settlement → local-government code → REFEGLO.
    Refused: an item whose settlements point at two governments, and a
    government reached from two items. Checked against a field the join
    never touches: REFEGLO's name against the Spanish label.

    Only the website is taken (the register also prints a telephone and a
    postal address; this round's brief was websites only). A record is
    written only where Wikidata holds no website for the place."""
    try:
        res = json.loads(get(AR_PKG, 60))["result"]["resources"]
        url = next(r["url"] for r in res if (r.get("format") or "").upper() == "CSV")
    except Exception:
        url = AR_CSV
    t = get(url).decode("latin-1")
    rows = list(csv.DictReader(io.StringIO(t), delimiter=";" if t.count(";") > t.count(",") else ","))
    reg = {r["cod_gl_res144_indec"].strip().zfill(6): r for r in rows if r.get("cod_gl_res144_indec", "").strip()}
    print(f"    {len(reg):,} local governments in REFEGLO ({url.rsplit('/', 1)[-1]})")
    gl = {}
    for kind in ("asentamientos", "localidades"):
        for a in json.loads(get(AR_GEOREF % kind))[kind]:
            g = (a.get("gobierno_local") or {}).get("id")
            if g: gl.setdefault(a["id"], set()).add(g)
    print(f"    {len(gl):,} settlements with a local government in Georef")
    wd = {}
    for r in sparql("""SELECT ?x ?b ?w ?lab WHERE {
            ?x wdt:P31/wdt:P279* wd:Q15284 ; wdt:P17 wd:Q414 ; wdt:P13052 ?b .
            FILTER NOT EXISTS { ?x wdt:P576 ?d }
            OPTIONAL { ?x wdt:P856 ?w }
            OPTIONAL { ?x rdfs:label ?lab . FILTER(LANG(?lab)='es') } }"""):
        qid = r["x"]["value"].rsplit("/", 1)[-1]
        e = wd.setdefault(qid, {"b": set(), "w": False, "lab": ""})
        e["b"].add(r["b"]["value"].strip())
        if "w" in r: e["w"] = True
        if "lab" in r and not e["lab"]: e["lab"] = r["lab"]["value"]
    q2g = {}
    b = Build("ARG", "REFEGLO, the Ministry of the Interior's federal register of local governments")
    for qid, e in wd.items():
        gs = set().union(*[gl.get(x, set()) for x in e["b"]])
        if len(gs) == 1: q2g[qid] = next(iter(gs))
        elif gs: b.dropped_ambig_code += 1
        else: b.dropped_nocode += 1
    owners = {}
    for qid, g in q2g.items(): owners.setdefault(g, []).append(qid)
    norm = lambda s: re.sub(r" +", " ", re.sub(r"[^a-z0-9 ]", " ", fold(s))).strip()
    agree = checked = 0
    for g, qs in owners.items():
        if len(qs) > 1: b.dropped_ambig_item += len(qs); continue
        qid, row = qs[0], reg.get(g)
        if not row: b.dropped_nocode += 1; continue
        a, n = norm(wd[qid]["lab"]), norm(row["nombre_del_gobierno_local"])
        if not (a and n): b.dropped_nocode += 1; continue
        checked += 1
        if not (a == n or re.search(r"(^| )" + re.escape(a) + r"( |$)", n)
                or re.search(r"(^| )" + re.escape(n) + r"( |$)", a)):
            b.dropped_nocode += 1; continue
        agree += 1
        s = row["sitio_web"].strip().rstrip(".")
        if s.lower() in AR_NONE or "no tiene" in s.lower() or " " in s or "." not in s or "@" in s:
            b.dropped_nocontact += 1; continue
        if wd[qid]["w"]: b.dropped_nocontact += 1; continue
        b.put(qid, {"u": s if s.lower().startswith(("http://", "https://")) else "https://" + s})
    gate("REFEGLO name against the Spanish label", agree, checked, AR_NAME_FLOOR)
    return b

# ---------------------------------------------------------------- Brazil, the municipal domain rule

BR_UF = {"11": "ro", "12": "ac", "13": "am", "14": "rr", "15": "pa", "16": "ap", "17": "to",
         "21": "ma", "22": "pi", "23": "ce", "24": "rn", "25": "pb", "26": "pe", "27": "al",
         "28": "se", "29": "ba", "31": "mg", "32": "es", "33": "rj", "35": "sp", "41": "pr",
         "42": "sc", "43": "rs", "50": "ms", "51": "mt", "52": "go", "53": "df"}

def _br_open(u):
    import ssl, html as _html
    for ctx in (ssl.create_default_context(), ssl._create_unverified_context()):
        try:
            rq = urllib.request.Request(u, headers={"Accept": "text/html,*/*",
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                              "Chrome/120 Safari/537.36"})
            with urllib.request.urlopen(rq, timeout=15, context=ctx) as r:
                b = r.read(500000)
                return r.status, _html.unescape(b.decode(r.headers.get_content_charset() or "utf-8", "replace"))
        except urllib.error.URLError as e:
            if "CERTIFICATE" in str(e) or "SSL" in str(e): continue
            return None, str(e)
        except Exception as e:
            return None, str(e)
    return None, "ssl"

def build_brdomain():
    """Brazil. Every municipality's web address is fixed by the country's
    domain rules as `<name>.<state>.gov.br` (the name without spaces or
    accents, the state's two letters). For each municipality Wikidata holds
    no website for, that address is built from its Portuguese label and
    opened. It is kept only if the page answers and names both a prefeitura
    (or "município de") and this municipality. The join to Wikidata is the
    IBGE code (P1585); a code on two items, or an item with two codes, is
    refused. Rebuilt monthly, so an address that stops answering drops out.

    This is the one source in this file whose address is built rather than
    read (rule 1 above). A sample of 25 kept pages read right in round
    thirty-two; the ones left out were pages that did not name the town
    (a transparency portal, a hosting company, a redirect to a search
    engine) or answered nothing."""
    from concurrent.futures import ThreadPoolExecutor
    wd, codes = {}, {}
    for r in sparql("""SELECT ?x ?c ?w ?lab WHERE {
            ?x wdt:P1585 ?c . FILTER NOT EXISTS { ?x wdt:P576 ?d }
            OPTIONAL { ?x wdt:P856 ?w }
            OPTIONAL { ?x rdfs:label ?lab . FILTER(LANG(?lab)='pt') } }"""):
        qid = r["x"]["value"].rsplit("/", 1)[-1]
        e = wd.setdefault(qid, {"c": set(), "w": False, "lab": ""})
        e["c"].add(r["c"]["value"].strip())
        if "w" in r: e["w"] = True
        if "lab" in r and not e["lab"]: e["lab"] = r["lab"]["value"]
    for qid, e in wd.items():
        for c in e["c"]: codes.setdefault(c, set()).add(qid)
    b = Build("BRD", "Brazil's municipal web address rule (name.state.gov.br), opened and checked")
    b.world = {"BRA"}
    todo = []
    for qid, e in wd.items():
        if len(e["c"]) != 1: b.dropped_ambig_item += 1; continue
        c = next(iter(e["c"]))
        if len(codes[c]) != 1 or len(c) != 7: b.dropped_ambig_code += 1; continue
        if e["w"]: b.dropped_nocontact += 1; continue
        uf, nm = BR_UF.get(c[:2]), re.sub(r"[^a-z0-9]", "", fold(e["lab"]))
        if not (uf and nm): b.dropped_nocode += 1; continue
        todo.append((qid, f"{nm}.{uf}.gov.br", fold(e["lab"])))
    print(f"    {len(todo):,} municipalities with no website on Wikidata to open")
    def probe(t):
        qid, host, name = t
        for u in (f"https://www.{host}/", f"https://{host}/", f"http://www.{host}/"):
            st, page = _br_open(u)
            if st != 200:
                if "Name or service not known" in page or "No address associated" in page: break
                continue
            low = re.sub(r"\s+", " ", fold(page))
            if name in low and ("prefeitura" in low or "municipio de" in low):
                return qid, u
            break
        return qid, None
    with ThreadPoolExecutor(16) as ex:
        for qid, u in ex.map(probe, todo):
            if u: b.put(qid, {"u": u})
            else: b.dropped_nocontact += 1
    return b

# ---------------------------------------------------------------- France

FR_URL = ("https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/"
          "api-lannuaire-administration/exports/json?where=pivot%20like%20%22mairie%22"
          "&select=nom,pivot,site_internet,adresse_courriel,telephone,adresse")

def _intl(tel, cc, digits):
    """A national number written with its trunk zero, as `+cc …`. Anything
    of another shape (a short code, an extension) is left as printed."""
    d = re.sub(r"\D", "", tel or "")
    if len(d) == digits and d.startswith("0"):
        return "+%s %s" % (cc, d[1:])
    return (tel or "").strip()

def build_france():
    """The annuaire de l'administration (DILA, service-public.fr), read live:
    one row per town hall, each with the commune's INSEE code, which Wikidata
    carries as P374. Only items that are a commune of France today (P31
    Q484170, no end date) are offered a row, so a delegated commune that
    kept its old code cannot take its successor's town hall.

    A row that lists several INSEE codes is the town hall of a merged
    commune listing the communes it absorbed; it joins only when exactly one
    of those codes is a live commune. Where one commune has several rows
    (annexes, district town halls), the row named for the commune alone is
    taken if there is exactly one, and otherwise none is."""
    rows = json.loads(get(FR_URL, 600))
    print(f"    {len(rows):,} town-hall rows in the annuaire")
    wd = {}
    for r in sparql("""SELECT ?x ?c ?lab WHERE {
            ?x wdt:P374 ?c ; wdt:P31 wd:Q484170 . FILTER NOT EXISTS { ?x wdt:P576 ?d }
            OPTIONAL { ?x rdfs:label ?lab . FILTER(LANG(?lab)='fr') } }"""):
        qid = r["x"]["value"].rsplit("/", 1)[-1]
        e = wd.setdefault(qid, {"c": set(), "lab": ""})
        e["c"].add(r["c"]["value"].strip())
        if "lab" in r and not e["lab"]: e["lab"] = r["lab"]["value"]
    by, amb = index_by_code(wd, "c")
    print(f"    {len(by):,} live communes with a usable INSEE code on Wikidata")

    per = {}
    nocode = 0
    for r in rows:
        codes = set()
        for pv in json.loads(r.get("pivot") or "[]"):
            if pv.get("type_service_local") == "mairie":
                codes |= {c for c in pv.get("code_insee_commune") or [] if c in by}
        if len(codes) != 1: nocode += 1; continue
        per.setdefault(next(iter(codes)), []).append(r)

    b = Build("FRA", "Annuaire de l'administration (DILA, service-public.fr)")
    b.dropped_ambig_code = amb
    b.dropped_nocode = nocode
    agree = checked = 0
    aside = re.compile(r"annexe|délégu|quartier|arrondissement|secteur", re.I)
    for code, rs in per.items():
        if len(rs) > 1:
            rs = [r for r in rs if r["nom"].count(" - ") == 1 and not aside.search(r["nom"])]
            if len(rs) != 1: b.dropped_ambig_item += 1; continue
        r, qid, rec = rs[0], by[code], {}
        sites = [x.get("valeur", "").strip() for x in json.loads(r.get("site_internet") or "[]")]
        sites = [x for x in sites if x.lower().startswith(("http://", "https://"))]
        if sites: rec["u"] = sites[0]
        mails = [m.strip() for m in re.split(r"[\s;,]+", r.get("adresse_courriel") or "")
                 if re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]{2,}", m.strip())]
        if mails: rec["e"] = mails
        tels = [x.get("valeur", "") for x in json.loads(r.get("telephone") or "[]") if x.get("valeur")]
        if tels: rec["p"] = _intl(tels[0], "33", 10)
        ads = json.loads(r.get("adresse") or "[]")
        ad = next((a for a in ads if a.get("type_adresse") == "Adresse"), ads[0] if ads else None)
        if ad:
            town = " ".join(x for x in [ad.get("code_postal"), ad.get("nom_commune")] if x)
            line = ", ".join(x for x in [ad.get("complement1"), ad.get("numero_voie"), town] if x)
            if line: rec["o"] = line
        if not rec: b.dropped_nocontact += 1; continue
        nm = fold(r["nom"].split(" - ", 1)[-1].split(" - ")[0]); lab = fold(wd[qid]["lab"])
        if nm and lab:
            checked += 1
            if nm == lab or nm in lab or lab in nm: agree += 1
        b.put(qid, rec)
    gate("town hall's commune name against the French label", agree, checked, 0.97)
    return b

# ---------------------------------------------------------------- Netherlands

NL_URL = "https://organisaties.overheid.nl/archive/exportOO.xml"
# the blocks inside an entry that carry end dates of their own; an end date
# outside them is the organisation's
NL_INNER = re.compile(r"<p:(classificaties|raad|adressen|contact|woo|functies|medewerkers)>.*?</p:\1>", re.S)

def build_netherlands():
    """The Register van Overheidsorganisaties (organisaties.overheid.nl),
    daily export. Every municipality in it carries its own identifier,
    `gm` and the four-digit CBS municipality code, which Wikidata holds as
    P382. The export keeps municipalities that have been merged away,
    each with an end date of its own; those are left out."""
    xml = get(NL_URL, 600).decode("utf-8")
    orgs = [o for o in re.findall(r"<p:organisatie .*?</p:organisatie>", xml, flags=re.S)
            if "<p:type>Gemeente</p:type>" in o and "<p:eindDatum>" not in NL_INNER.sub("", o)]
    print(f"    {len(orgs):,} current municipalities in the register")
    wd = {}
    for r in sparql("""SELECT ?x ?c ?lab WHERE {
            ?x wdt:P382 ?c . FILTER NOT EXISTS { ?x wdt:P576 ?d }
            OPTIONAL { ?x rdfs:label ?lab . FILTER(LANG(?lab)='nl') } }"""):
        qid = r["x"]["value"].rsplit("/", 1)[-1]
        e = wd.setdefault(qid, {"c": set(), "lab": ""})
        e["c"].add(r["c"]["value"].strip().zfill(4))
        if "lab" in r and not e["lab"]: e["lab"] = r["lab"]["value"]
    by, amb = index_by_code(wd, "c")
    un = lambda t: (t or "").replace("&amp;", "&").strip()
    def first(o, tag):
        m = re.search(r"<p:%s>([^<]*)</p:%s>" % (tag, tag), o)
        return un(m.group(1)) if m else ""
    b = Build("NLD", "Register van Overheidsorganisaties (organisaties.overheid.nl)")
    b.dropped_ambig_code = amb
    agree = checked = 0
    for o in orgs:
        m = re.search(r'resourceIdentifierTOOI="[^"]*/gemeente/gm(\d{4})"', o[:600])
        qid = by.get(m.group(1)) if m else None
        if not qid: b.dropped_nocode += 1; continue
        rec = {}
        contact = (re.search(r"<p:contact>.*?</p:contact>", o, flags=re.S) or [""])[0] if "<p:contact>" in o else ""
        u = first(contact, "url")
        if u.lower().startswith(("http://", "https://")): rec["u"] = u
        mails = [un(x) for x in re.findall(r"<p:email>([^<]*)</p:email>", contact) if "@" in x]
        if mails: rec["e"] = list(dict.fromkeys(mails))
        tel = first(contact, "nummer")
        if tel: rec["p"] = _intl(tel, "31", 10)
        for ad in re.findall(r"<p:adres>.*?</p:adres>", o, flags=re.S):
            typ = first(ad, "adresType")
            if typ == "Bezoekadres" and "o" not in rec:
                street = " ".join(x for x in [first(ad, "openbareRuimte"), first(ad, "huisnummer"), first(ad, "toevoeging")] if x)
                town = " ".join(x for x in [first(ad, "postcode"), first(ad, "woonplaats").title()] if x)
                if street or town: rec["o"] = ", ".join(x for x in [street, town] if x)
        if not rec: b.dropped_nocontact += 1; continue
        nm = re.sub(r"^gemeente ", "", fold(first(o, "naam"))); lab = fold(wd[qid]["lab"])
        if nm and lab:
            checked += 1
            if nm == lab or nm in lab or lab in nm: agree += 1
        b.put(qid, rec)
    gate("register name against the Dutch label", agree, checked, 0.95)
    return b

# ---------------------------------------------------------------- Norway

NO_URL = "https://data.brreg.no/enhetsregisteret/api/enheter?organisasjonsform=KOMM&size=1000"

def build_norway():
    """Brønnøysund's register of legal entities, the ones whose form is
    KOMM (municipality), read live. Each gives the municipality number of
    its own seat, which Wikidata holds as P2504."""
    ents = json.loads(get(NO_URL))["_embedded"]["enheter"]
    print(f"    {len(ents):,} municipalities in the register")
    wd = {}
    for r in sparql("""SELECT ?x ?c ?lab WHERE {
            ?x wdt:P2504 ?c ; wdt:P31/wdt:P279* wd:Q755707 . FILTER NOT EXISTS { ?x wdt:P576 ?d }
            OPTIONAL { ?x rdfs:label ?lab . FILTER(LANG(?lab)='nb') } }"""):
        qid = r["x"]["value"].rsplit("/", 1)[-1]
        e = wd.setdefault(qid, {"c": set(), "lab": ""})
        e["c"].add(r["c"]["value"].strip().zfill(4))
        if "lab" in r and not e["lab"]: e["lab"] = r["lab"]["value"]
    by, amb = index_by_code(wd, "c")
    b = Build("NOR", "Enhetsregisteret (Brønnøysundregistrene)")
    b.dropped_ambig_code = amb
    agree = checked = 0
    for x in ents:
        if x.get("slettedato") or x.get("konkurs"): continue
        ad = x.get("forretningsadresse") or {}
        qid = by.get(str(ad.get("kommunenummer") or "").zfill(4))
        if not qid: b.dropped_nocode += 1; continue
        rec = {}
        u = (x.get("hjemmeside") or "").strip()
        if u and US_SITE.match(u):
            rec["u"] = u if u.lower().startswith(("http://", "https://")) else "https://" + u
        if "@" in (x.get("epostadresse") or ""): rec["e"] = [x["epostadresse"].strip()]
        tel = x.get("telefon") or x.get("mobil") or ""
        d = re.sub(r"\D", "", tel)
        if len(d) == 8: rec["p"] = "+47 " + d
        elif tel: rec["p"] = tel.strip()
        street = ", ".join(a for a in ad.get("adresse") or [] if a)
        town = " ".join(a for a in [ad.get("postnummer"), (ad.get("poststed") or "").title()] if a)
        if street or town: rec["o"] = ", ".join(a for a in [street, town] if a)
        if not rec: b.dropped_nocontact += 1; continue
        nm = re.sub(r" kommune$", "", fold(x.get("navn"))); lab = re.sub(r" kommune$", "", fold(wd[qid]["lab"]))
        if nm and lab:
            checked += 1
            if nm == lab or nm in lab or lab in nm: agree += 1
        b.put(qid, rec)
    gate("register name against the Norwegian label", agree, checked, 0.95)
    return b

# ---------------------------------------------------------------- Brazil

BR_ENTES = "https://apidatalake.tesouro.gov.br/ords/siconfi/tt/entes"
BR_CNPJ = "https://minhareceita.org/"
BR_GATE_FLOOR = 0.97

def build_brazil():
    """Two public sources in a row. The Treasury's SICONFI list of every
    government gives each municipality's IBGE code (P1585 on Wikidata) next
    to the tax number of the municipality itself; the federal revenue
    register of legal entities, read through the Minha Receita mirror,
    gives that entity's registered street address and telephone. The
    revenue register holds almost no municipal email and no website.

    Checked twice: the Treasury's name against the Portuguese label, and
    the revenue record's legal form, which must be a municipality's."""
    from concurrent.futures import ThreadPoolExecutor
    ents = [e for e in json.loads(get(BR_ENTES))["items"] if e.get("esfera") == "M" and e.get("cnpj")]
    print(f"    {len(ents):,} municipalities in the Treasury's list")
    wd = {}
    for r in sparql("""SELECT ?x ?c ?lab WHERE {
            ?x wdt:P1585 ?c . FILTER NOT EXISTS { ?x wdt:P576 ?d }
            OPTIONAL { ?x rdfs:label ?lab . FILTER(LANG(?lab)='pt') } }"""):
        qid = r["x"]["value"].rsplit("/", 1)[-1]
        e = wd.setdefault(qid, {"c": set(), "lab": ""})
        e["c"].add(r["c"]["value"].strip())
        if "lab" in r and not e["lab"]: e["lab"] = r["lab"]["value"]
    by, amb = index_by_code(wd, "c")
    def fetch(e):
        for att in range(4):
            try:
                return e, json.loads(get(BR_CNPJ + re.sub(r"\D", "", e["cnpj"]).zfill(14), 40))
            except Exception:
                time.sleep(2 * (att + 1))
        return e, None
    with ThreadPoolExecutor(6) as ex:
        got = list(ex.map(fetch, ents))
    b = Build("BRA", "SICONFI (Tesouro Nacional) and the Cadastro Nacional da Pessoa Jurídica (Receita Federal)")
    b.dropped_ambig_code = amb
    agree = checked = failed = 0
    for e, c in got:
        qid = by.get(str(e["cod_ibge"]))
        if not qid: b.dropped_nocode += 1; continue
        if not c: failed += 1; b.dropped_nocontact += 1; continue
        # 1244 is the revenue register's legal form for a municipality
        if int(c.get("codigo_natureza_juridica") or 0) != 1244: b.dropped_nocontact += 1; continue
        rec = {}
        street = " ".join(x for x in [c.get("descricao_tipo_de_logradouro"), c.get("logradouro")] if x).title()
        num = (c.get("numero") or "").strip()
        if num and num.upper() not in ("S/N", "SN"): street += ", " + num
        cep = re.sub(r"\D", "", c.get("cep") or "")
        town = " ".join(x for x in [(c.get("municipio") or "").title(), "-", c.get("uf")] if x)
        if c.get("logradouro"):
            rec["o"] = ", ".join(x for x in [street, (c.get("bairro") or "").title(), town,
                                             (cep[:5] + "-" + cep[5:]) if len(cep) == 8 else ""] if x)
        tel = re.sub(r"\D", "", c.get("ddd_telefone_1") or "")
        if len(tel) in (10, 11): rec["p"] = "+55 %s %s" % (tel[:2], tel[2:])
        if re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]{2,}", (c.get("email") or "").strip()):
            rec["e"] = [c["email"].strip().lower()]
        if not rec: b.dropped_nocontact += 1; continue
        nm, lab = fold(e["ente"]), fold(wd[qid]["lab"])
        if nm and lab:
            checked += 1
            if nm == lab or nm in lab or lab in nm: agree += 1
        b.put(qid, rec)
    if failed: print(f"    {failed:,} revenue lookups did not answer")
    gate("Treasury name against the Portuguese label", agree, checked, BR_GATE_FLOOR)
    return b

# ---------------------------------------------------------------- OpenStreetMap

OSM_EP = "https://qlever.dev/api/osm-planet"
OSM_Q = """PREFIX k: <https://www.openstreetmap.org/wiki/Key:>
SELECT ?wd ?site ?csite ?mail ?cmail ?tel ?ctel WHERE {
  ?r k:boundary "administrative" ; k:wikidata ?wd .
  OPTIONAL { ?r k:website ?site }
  OPTIONAL { ?r <https://www.openstreetmap.org/wiki/Key:contact:website> ?csite }
  OPTIONAL { ?r k:email ?mail }
  OPTIONAL { ?r <https://www.openstreetmap.org/wiki/Key:contact:email> ?cmail }
  OPTIONAL { ?r k:phone ?tel }
  OPTIONAL { ?r <https://www.openstreetmap.org/wiki/Key:contact:phone> ?ctel }
  FILTER(BOUND(?site) || BOUND(?csite) || BOUND(?mail) || BOUND(?cmail) || BOUND(?tel) || BOUND(?ctel))
}"""
WDQS = "https://query.wikidata.org/sparql"

def _post(ep, q, timeout=280):
    body = urllib.parse.urlencode({"query": q}).encode()
    rq = urllib.request.Request(ep, data=body, headers={
        "Accept": "application/sparql-results+json", "User-Agent": UA,
        "Content-Type": "application/x-www-form-urlencoded"})
    for att in range(3):
        try:
            with urllib.request.urlopen(rq, timeout=timeout) as r:
                return json.loads(r.read())["results"]["bindings"]
        except Exception:
            if att == 2: raise
            time.sleep(5 * (att + 1))

def build_osm():
    """Worldwide, not a country: the website, email and telephone that
    OpenStreetMap's mappers have put on an administrative boundary, for
    the boundaries that also name their own Wikidata item. That tag is the
    join, so nothing is matched by name or by position.

    It is the weakest source in this file and is treated as one:
    - only items Wikidata itself classes as a live administrative
      territorial entity are kept;
    - a field is written only where Wikidata holds nothing for it, so the
      value read live always stands where there is one;
    - an item given two different values for a field gets none for it;
    - a register record for the same item replaces this one outright
      (`write_shards` writes this build first)."""
    got = {}
    for r in _post(OSM_EP, OSM_Q):
        q = r["wd"]["value"].strip()
        if not re.fullmatch(r"Q\d+", q): continue
        e = got.setdefault(q, {"u": set(), "e": set(), "p": set()})
        for k, f in (("site", "u"), ("csite", "u"), ("mail", "e"), ("cmail", "e"), ("tel", "p"), ("ctel", "p")):
            if k in r and r[k]["value"].strip(): e[f].add(r[k]["value"].strip())
    print(f"    {len(got):,} Wikidata ids named on a boundary that carries a contact tag")
    ids, st = sorted(got), {}
    for i in range(0, len(ids), 400):
        q = PRE + """SELECT ?x (SAMPLE(?i) AS ?iso) (COUNT(DISTINCT ?w) AS ?nw) (COUNT(DISTINCT ?e) AS ?ne) (COUNT(DISTINCT ?t) AS ?nt) WHERE {
          VALUES ?x { %s } ?x wdt:P31/wdt:P279* wd:Q56061 . FILTER NOT EXISTS { ?x wdt:P576 ?d }
          OPTIONAL { ?x wdt:P17 ?c . ?c wdt:P298 ?i } OPTIONAL { ?x wdt:P856 ?w }
          OPTIONAL { ?x wdt:P968 ?e } OPTIONAL { ?x wdt:P1329 ?t } } GROUP BY ?x""" % " ".join("wd:" + x for x in ids[i:i+400])
        for r in _post(WDQS, q, 90):
            st[r["x"]["value"].rsplit("/", 1)[-1]] = (r.get("iso", {}).get("value"),
                int(r["nw"]["value"]), int(r["ne"]["value"]), int(r["nt"]["value"]))
        time.sleep(1)
    print(f"    {len(st):,} of them are live administrative entities on Wikidata")
    b = Build("OSM", "OpenStreetMap contributors (ODbL), tags on the boundary that names this Wikidata item")
    b.world = set()
    for q, e in got.items():
        if q not in st: b.dropped_nocode += 1; continue
        iso, nw, ne, nt = st[q]
        if not iso: b.dropped_nocode += 1; continue
        rec = {}
        sites = {x.split()[0].rstrip("/") for x in e["u"] if US_SITE.match(x.split()[0]) and "@" not in x}
        if not nw and len({re.sub(r"^https?://(www\.)?", "", x.lower()) for x in sites}) == 1:
            u = sorted(sites)[-1]
            rec["u"] = u if u.lower().startswith(("http://", "https://")) else "https://" + u
        mails = {x.lower() for x in e["e"] if re.fullmatch(r"[^@\s;,]+@[^@\s;,]+\.[a-z]{2,}", x, re.I)}
        if not ne and len(mails) == 1: rec["e"] = sorted(mails)
        if not nt and len(e["p"]) == 1 and re.fullmatch(r"\+[\d ()\-./]{6,24}", next(iter(e["p"]))):
            rec["p"] = next(iter(e["p"]))
        if not rec: b.dropped_nocontact += 1; continue
        b.world.add(iso)
        b.put(q, rec)
    return b

# ---------------------------------------------------------------- read by hand

def build_hand():
    """Countries and regions whose site no other source here reaches, each
    read by hand from the government's own portal and listed with the date
    it was checked in `tools/hand_sites.json`. Nothing is recalled: a site
    goes in that file only after it has been opened, or confirmed from pages
    the site itself serves. A place that has since been given a website on
    Wikidata is skipped, so the live value stands."""
    rows = json.load(open(os.path.join(HERE, "hand_sites.json")))
    ids = sorted(k for k in rows if re.fullmatch(r"Q\d+", k))
    st = {}
    for i in range(0, len(ids), 300):
        q = PRE + """SELECT ?x (SAMPLE(?i) AS ?iso) (COUNT(?w) AS ?nw) WHERE { VALUES ?x { %s }
          FILTER NOT EXISTS { ?x wdt:P576 ?d }
          { ?x wdt:P298 ?i } UNION { ?x wdt:P17 ?c . ?c wdt:P298 ?i } OPTIONAL { ?x wdt:P856 ?w } } GROUP BY ?x""" % " ".join("wd:" + x for x in ids[i:i+300])
        for r in _post(WDQS, q, 90):
            st[r["x"]["value"].rsplit("/", 1)[-1]] = (r["iso"]["value"], int(r["nw"]["value"]))
    b = Build("HND", "Read by hand from the government's own portal")
    b.world = set()
    for q in ids:
        if q not in st: b.dropped_nocode += 1; continue
        iso, nw = st[q]
        if nw: b.dropped_nocontact += 1; continue
        b.world.add(iso)
        b.put(q, {"u": rows[q]["u"]})
    return b

# ---------------------------------------------------------------- the town hall inside the boundary

OTH_Q = """PREFIX ok: <https://osm2rdf.cs.uni-freiburg.de/rdf/key#>
PREFIX osmkey: <https://www.openstreetmap.org/wiki/Key:>
PREFIX geo: <http://www.opengis.net/ont/geosparql#>
PREFIX sj: <https://qlever.cs.uni-freiburg.de/spatialSearch/>
SELECT ?q ?th ?w ?tn ?tt WHERE {
  ?b osmkey:boundary "administrative" ; osmkey:admin_level %d ; ok:wikidata ?q ; geo:hasGeometry/geo:asWKT ?bg .
  SERVICE sj: { _:c sj:algorithm sj:libspatialjoin ; sj:left ?bg ; sj:right ?tg ;
                    sj:joinType sj:contains ; sj:payload sj:all .
    { ?th osmkey:amenity "townhall" ; osmkey:website ?w ; geo:hasGeometry/geo:asWKT ?tg .
      OPTIONAL { ?th osmkey:name ?tn } OPTIONAL { ?th <https://www.openstreetmap.org/wiki/Key:townhall:type> ?tt } } } }"""
# a town hall that says it belongs to a level above the municipality
OTH_HIGH_TYPE = {"district", "county", "province", "annex", "ward", "suburb",
                 "arrondissement", "borough", "regional"}
OTH_HIGH_NAME = re.compile(r"район|rayon|district|county|kreis|comarca|provinc|okrug|округ|област|"
                           r"oblast|regional|région|departament", re.I)
# words in a place's name that say what it is rather than which one it is
OTH_GENERIC = {"municipality", "municipio", "commune", "gemeinde", "city", "town", "village",
               "rural", "urban", "settlement", "township", "selskoe", "gorodskoe",
               "posselenije", "poselenie", "comuna", "municipal", "county", "borough"}

def build_townhall():
    """Worldwide. The website on the town hall (`amenity=townhall`) that
    stands inside a municipality's boundary, for municipalities with no
    website on Wikidata. The boundary names its own Wikidata item, and
    QLever's planet index does the containment test, so the join is a
    published id plus a point inside a polygon: nothing is matched by name.

    Round thirty measured it: 22,177 town halls with a website stand inside
    a municipality's boundary, and Wikidata already holds a site for 18,718
    of those municipalities, so this reaches several hundred places rather
    than tens of thousands.

    Every record has to pass all of these:
    - the town hall goes to the deepest boundary around it whose item
      Wikidata classes as a municipality (Q15284), so a district's
      boundary never takes the town hall of a town inside it;
    - the municipality is live and has no website on Wikidata;
    - the town hall does not say it belongs to a level above (`townhall:type`
      district, county, annex…, or a name such as "district administration");
    - every such town hall inside the municipality gives the same host;
    - the check, which the join never touches: a word of the place's own
      name, four letters or more, is in the host or in the town hall's name.
      Round thirty: 762 kept, 242 failed it — a gardening cooperative tagged
      as a town hall was one."""
    rows = []
    for lvl in (4, 5, 6, 7, 8, 9, 10):
        for r in _post(OSM_EP, OTH_Q % lvl, 900):
            rows.append({"lvl": lvl, **{k: r[k]["value"] for k in r}})
        time.sleep(1)
    print(f"    {len(rows):,} pairs of a boundary and a town hall with a website inside it")
    qs = sorted({r["q"].rsplit("/", 1)[-1] for r in rows})
    info = {}
    for i in range(0, len(qs), 250):
        q = PRE + """SELECT ?x (SAMPLE(?m_) AS ?m) (SAMPLE(?i_) AS ?iso) (SAMPLE(?w_) AS ?w) (SAMPLE(?d_) AS ?d)
          (GROUP_CONCAT(DISTINCT ?l_; separator="\u0001") AS ?ls) WHERE { VALUES ?x { %s }
          OPTIONAL { ?x wdt:P31/wdt:P279* wd:Q15284 . BIND(1 AS ?m_) }
          OPTIONAL { ?x wdt:P17 ?c . ?c wdt:P298 ?i_ } OPTIONAL { ?x wdt:P856 ?w_ } OPTIONAL { ?x wdt:P576 ?d_ }
          OPTIONAL { ?x rdfs:label ?l_ } } GROUP BY ?x""" % " ".join("wd:" + x for x in qs[i:i+250])
        for r in _post(WDQS, q, 120):
            info[r["x"]["value"].rsplit("/", 1)[-1]] = {
                "m": "m" in r, "iso": r.get("iso", {}).get("value", ""),
                "w": "w" in r, "d": "d" in r, "ls": r.get("ls", {}).get("value", "").split("\u0001")}
        time.sleep(1)
    deepest = {}
    for r in rows:
        q = r["q"].rsplit("/", 1)[-1]
        if not info.get(q, {}).get("m"): continue
        deepest.setdefault(r["th"], []).append((r["lvl"], q, r))
    at = {}
    for th, c in deepest.items():
        lv = max(x[0] for x in c)
        here = {x[1] for x in c if x[0] == lv}
        if len(here) != 1: continue
        at.setdefault(here.pop(), []).append(next(x[2] for x in c if x[0] == lv))
    host = lambda u: re.sub(r"^(https?://)?(www\.)?", "", u.strip().lower()).split("/")[0]
    b = Build("OTH", "OpenStreetMap contributors (ODbL), the website on the town hall inside this place's boundary")
    b.world = set()
    unnamed = 0
    for q, ths in at.items():
        i = info[q]
        if i["d"] or i["w"] or not i["iso"]: b.dropped_nocode += 1; continue
        ths = [r for r in ths if r.get("tt", "") not in OTH_HIGH_TYPE and not OTH_HIGH_NAME.search(r.get("tn", ""))]
        if not ths: b.dropped_nocontact += 1; continue
        if len({host(r["w"]) for r in ths}) != 1: b.dropped_ambig_item += 1; continue
        u = sorted({r["w"].strip() for r in ths}, key=len)[0]
        if not re.match(r"https?://", u, re.I): u = "https://" + u.lstrip("/")
        # an encyclopedia article about the place is not its government's site
        if re.search(r"(^|\.)(wikipedia|wikidata|wikimedia)\.org$", host(u)): b.dropped_nocontact += 1; continue
        toks = {t for l in i["ls"] for t in fold(l).split() if len(t) >= 4} - OTH_GENERIC
        h = fold(host(u)).replace(" ", ""); names = " ".join(fold(r.get("tn", "")) for r in ths)
        if not any(t in h or t in names or (len(t) >= 6 and t[:5] in h) for t in toks):
            unnamed += 1; continue
        b.world.add(i["iso"])
        b.put(q, {"u": u})
    print(f"    {len(b.rec):,} kept; {unnamed:,} left out because neither the host nor the town hall carries the place's name")
    return b

# ---------------------------------------------------------------- a government body's own site

WDG_LANGS = '"en","es","fr","pt","de","it","nl","ru","pl","tr","id"'
WDG_Q = ["""SELECT ?x ?g ?u ?xl ?gl WHERE {
  ?x wdt:P208 ?g . ?g wdt:P31/wdt:P279* wd:Q7188 ; wdt:P856 ?u .
  FILTER NOT EXISTS { ?g wdt:P576 ?d } FILTER NOT EXISTS { ?x wdt:P856 ?w } FILTER NOT EXISTS { ?x wdt:P576 ?d2 }
  OPTIONAL { ?g rdfs:label ?gl . FILTER(LANG(?gl) IN (%s)) }
  OPTIONAL { ?x rdfs:label ?xl . FILTER(LANG(?xl) IN (%s)) } }""" % (WDG_LANGS, WDG_LANGS),
         """SELECT ?x ?g ?u ?xl ?gl WHERE {
  ?g wdt:P31/wdt:P279* wd:Q7188 ; wdt:P1001 ?x ; wdt:P856 ?u .
  FILTER NOT EXISTS { ?g wdt:P576 ?d } FILTER NOT EXISTS { ?x wdt:P856 ?w } FILTER NOT EXISTS { ?x wdt:P576 ?d2 }
  OPTIONAL { ?g rdfs:label ?gl . FILTER(LANG(?gl) IN (%s)) }
  OPTIONAL { ?x rdfs:label ?xl . FILTER(LANG(?xl) IN (%s)) } }""" % (WDG_LANGS, WDG_LANGS)]

def build_wdgov():
    """Worldwide. A country, region or municipality with no website of its
    own on Wikidata, whose government — the body Wikidata records as its
    executive (P208), or a government recorded as having authority over it
    (P1001) — does have one. A place's government portal is the place's
    site; Wikidata has simply put it on the other item.

    The link is a statement somebody typed, not a code, so each one has to
    pass all of these or it is left out:
    - the body is a kind of government (P31/P279* Q7188) with no end date;
    - the place is a live country or administrative territorial entity;
    - the place's own name is inside the body's name, in the same language
      ("Napier" in "Napier City Council");
    - the body is linked to this one place and no other;
    - every body linked to the place gives the same site.
    Only `u` is written, and a register or OpenStreetMap record for the
    same place replaces this one."""
    cand, owner = {}, {}
    for q in WDG_Q:
        for r in _post(WDQS, PRE + q, 120):
            x = r["x"]["value"].rsplit("/", 1)[-1]; g = r["g"]["value"].rsplit("/", 1)[-1]
            if x == g: continue
            e = cand.setdefault(x, {}).setdefault(g, {"u": set(), "xl": {}, "gl": {}})
            e["u"].add(r["u"]["value"].strip())
            for k in ("xl", "gl"):
                if k in r: e[k][r[k].get("xml:lang", "")] = r[k]["value"]
            owner.setdefault(g, set()).add(x)
        time.sleep(1)
    print(f"    {len(cand):,} places with no website whose government body records one")
    ids, st = sorted(cand), {}
    for i in range(0, len(ids), 300):
        q = PRE + """SELECT ?x (SAMPLE(?i) AS ?iso) WHERE { VALUES ?x { %s }
          { ?x wdt:P31/wdt:P279* wd:Q56061 . ?x wdt:P17 ?c . ?c wdt:P298 ?i }
          UNION { ?x wdt:P31/wdt:P279* wd:Q6256 ; wdt:P298 ?i } } GROUP BY ?x""" % " ".join("wd:" + x for x in ids[i:i+300])
        for r in _post(WDQS, q, 90):
            st[r["x"]["value"].rsplit("/", 1)[-1]] = r["iso"]["value"]
        time.sleep(1)
    b = Build("WDG", "Wikidata, the official website recorded for this place's own government body")
    b.world = set()
    named = unnamed = 0
    host = lambda u: re.sub(r"^https?://(www\.)?", "", u.lower()).split("/")[0]
    for x, bodies in cand.items():
        if x not in st: b.dropped_nocode += 1; continue
        if any(len(owner[g]) > 1 for g in bodies): b.dropped_ambig_code += 1; continue
        urls = {u for e in bodies.values() for u in e["u"] if u.lower().startswith(("http://", "https://"))}
        if len({host(u) for u in urls}) != 1: b.dropped_ambig_item += 1; continue
        ok = False
        for e in bodies.values():
            for lang, xl in e["xl"].items():
                a, c = fold(xl), fold(e["gl"].get(lang, ""))
                if len(a) >= 3 and c and re.search(r"(^| )" + re.escape(a) + r"( |$)", c): ok = True
        if not ok: unnamed += 1; b.dropped_nocontact += 1; continue
        named += 1
        b.world.add(st[x])
        b.put(x, {"u": sorted(urls, key=len)[0]})
    print(f"    {named:,} kept; {unnamed:,} left out because the body's name does not carry the place's")
    return b

# ---------------------------------------------------------------- registry

COUNTRIES = {
    "ITA": ("Italy", build_italy),
    "ESP": ("Spain", build_spain),
    "CAN": ("Canada — Quebec only", build_quebec),
    "POL": ("Poland", build_poland),
    "USA": ("United States", build_usa),
    "FRA": ("France", build_france),
    "NLD": ("Netherlands", build_netherlands),
    "NOR": ("Norway", build_norway),
    "BRA": ("Brazil", build_brazil),
    "ARG": ("Argentina", build_argentina),
    "WDG": ("worldwide — the website of a place's own government body", build_wdgov),
    "OSM": ("worldwide — OpenStreetMap boundary tags", build_osm),
    "HND": ("worldwide — countries and regions, read by hand from each government's portal", build_hand),
    "GOV": ("United States — the official register of .gov domains", build_dotgov),
    "OTH": ("worldwide — the website on the town hall inside a municipality's boundary", build_townhall),
    "BRD": ("Brazil — the municipal web address rule, each address opened and checked", build_brdomain),
}

FIELDS = {
    "u": "the government's own website, as the register publishes it",
    "e": "public email addresses, every one the register holds",
    "c": "certified email (Italy's PEC): refuses mail from an ordinary account",
    "p": "switchboard",
    "a": "street address as printed, with the place's name added at render time",
    "o": "full postal address",
    "m": "the mayor, by name",
    "cn": "the councillors, by name",
    "of": "other named post-holders, as [title, name]",
    "j": "how the row was joined, where it was not a shared code",
    "us": "where the website came from, when it is not from the record's own source",
    "src": "which register the record came from",
}

FILLS = ("HND", "GOV", "OSM", "OTH", "WDG", "BRD")      # highest first; anything else is a register
COUNTRIES_SRC = {}          # source key -> the `src` string its records carry

def write_shards(builds, out, merge=False):
    os.makedirs(out, exist_ok=True)
    shards = {}
    old_idx = {}
    is_fill = lambda rec: any(str(rec.get("src", "")) == COUNTRIES_SRC.get(f) for f in FILLS)
    if merge and os.path.exists(os.path.join(out, "index.json")):
        # --merge: keep every other source's records exactly as shipped
        # and replace only the ones built this run, recognised by the
        # source name each record carries in `src`
        old_idx = json.load(open(os.path.join(out, "index.json")))
        # A source merged for the first time has no entry in the old index,
        # and the empty value that lookup gives must not join the set: every
        # record with no `us` would match it and lose its website. Round
        # thirty's first --merge of a new source did exactly that to 39,700
        # register websites before the chart caught it.
        redo = {x for x in (old_idx.get("registers", {}).get(b.iso3) for b in builds) if x} | {b.src for b in builds}
        for k in range(SHARDS):
            p = os.path.join(out, f"{k}.json")
            if os.path.exists(p):
                keep = {}
                for q, r in json.load(open(p)).items():
                    if r.get("src") in redo: continue
                    if r.get("us") in redo:          # a website lent by a fill that is being rebuilt
                        r.pop("u", None); r.pop("us", None)
                    keep[q] = r
                if keep: shards[k] = keep
    for b in builds:
        COUNTRIES_SRC[b.iso3] = b.src
    for f, name in (old_idx.get("registers") or {}).items():
        COUNTRIES_SRC.setdefault(f, name)
    # Registers first. A register's record replaces a fill's whole, except
    # that a website the fill held is kept when the register publishes none,
    # and `us` says where that one field came from.
    for b in builds:
        if b.iso3 in FILLS: continue
        for qid, rec in b.rec.items():
            sh = shards.setdefault(int(qid[1:]) % SHARDS, {})
            was = sh.get(qid)
            if was and "u" in was and "u" not in rec and (is_fill(was) or was.get("us")):
                rec = dict(rec, u=was["u"], us=was.get("us") or was["src"])
            sh[qid] = rec
    # Then the worldwide fills: the hand-read list, OpenStreetMap's boundary
    # tags, its town halls, then the government-body
    # one. A fill writes a record only where there is none, and otherwise
    # adds its website to a record that has no website.
    for b in sorted((b for b in builds if b.iso3 in FILLS), key=lambda b: FILLS.index(b.iso3)):
        for qid, rec in b.rec.items():
            sh = shards.setdefault(int(qid[1:]) % SHARDS, {})
            have = sh.get(qid)
            if have is None:
                sh[qid] = rec
            elif "u" not in have and "u" in rec:
                have["u"], have["us"] = rec["u"], b.src
                b.lent = getattr(b, "lent", 0) + 1
    # Shards are keyed by the id alone, so two countries share a shard file
    # happily and the loader needs no per-country logic. Every shard is
    # rewritten, including the ones that came out empty, or a country removed
    # from the build would leave its records behind.
    for k in range(SHARDS):
        p = os.path.join(out, f"{k}.json")
        data = shards.get(k, {})
        if data or os.path.exists(p):
            json.dump(data, open(p, "w"), separators=(",", ":"), ensure_ascii=False)
    regs = dict(old_idx.get("registers", {})); regs.update({b.iso3: b.src for b in builds})
    counts = dict(old_idx.get("counts", {})); counts.update({b.iso3: b.report() for b in builds})
    # which countries each fill reaches, kept per fill so that rebuilding
    # one with --merge does not forget the other's
    wby = dict(old_idx.get("world_by") or ({"OSM": old_idx["world"]} if old_idx.get("world") else {}))
    for b in builds:
        if b.iso3 in FILLS: wby[b.iso3] = sorted(getattr(b, "world", set()))
    world = sorted(set().union(*wby.values())) if wby else []
    idx = {"built": time.strftime("%Y-%m-%d"),
           "shards": SHARDS,
           "countries": sorted(k for k in regs if k not in FILLS),
           "world": world,
           "world_by": wby,
           "registers": regs,
           "counts": counts,
           "fields": FIELDS,
           "note": "Keyed by Wikidata id. shard = int(qid[1:]) % 512. "
                   "A record states what its source publishes. Two sources are "
                   "joined on a name (j=name, and GOV); one, BRD, builds Brazil's "
                   "fixed municipal address from the name and keeps it only after "
                   "opening the page and finding the municipality named there."}
    json.dump(idx, open(os.path.join(out, "index.json"), "w"),
              indent=1, ensure_ascii=False)
    return shards, idx

if __name__ == "__main__":
    args = sys.argv[1:]
    out = os.path.join(ROOT, "muni")
    if "--out" in args:
        i = args.index("--out"); out = args[i+1]; del args[i:i+2]
    merge = "--merge" in args
    if merge: args.remove("--merge")
    want = [a.upper() for a in args] or list(COUNTRIES)
    builds, failed = [], []
    for iso in want:
        if iso not in COUNTRIES:
            raise SystemExit(f"no builder for {iso}; have {sorted(COUNTRIES)}")
        name, fn = COUNTRIES[iso]
        print(f"\n== {iso} — {name}")
        # One source being down must not stop the rest. Spain's register
        # served an expired certificate on 9 December 2026 and the whole
        # monthly build died on it. A source that fails, or falls under its
        # own gate, keeps the records it last shipped (the run turns into a
        # --merge of the ones that did build) and is named at the end.
        try:
            b = fn()
        except (Exception, SystemExit) as e:
            failed.append(iso)
            print(f"    NOT REBUILT, last shipped records kept: {str(e)[:300]}")
            continue
        r = b.report()
        print(f"    shipped {r['shipped']:,}; "
              f"no shared code {r['no_shared_code']:,}; "
              f"register publishes no contact {r['register_publishes_no_contact']:,}; "
              f"refused as ambiguous {r['refused_code_maps_to_two_items']:,} codes "
              f"and {r['refused_item_claimed_twice']:,} rows")
        print("    fields: " + ", ".join(f"{k} {v:,}" for k, v in
              sorted(r["fields"].items(), key=lambda kv: -kv[1]) if k != "src"))
        builds.append(b)
    if not builds:
        raise SystemExit("nothing built: " + ", ".join(failed))
    shards, idx = write_shards(builds, out, merge or bool(failed))
    if failed:
        print("\nnot rebuilt this run, kept as last shipped: " + ", ".join(failed))
    for b in builds:
        if getattr(b, "lent", 0):
            print(f"{b.iso3}: {b.lent:,} websites added to another source's record that had none")
    tot = sum(len(v) for v in shards.values())
    big = max((len(json.dumps(v)) for v in shards.values()), default=0)
    print(f"\nwrote {out}: {tot:,} records, largest shard {big/1024:.0f} KB")
