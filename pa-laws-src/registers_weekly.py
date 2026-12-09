#!/usr/bin/env python3
"""Parliament registers that will not answer a web page, read once a week.

The live feed row of invasion-of-nonhumans.html reads seven registers
directly when a country is clicked. Others publish the same kind of open
data but refuse requests that come from another site's page. This reads
those from the weekly job instead and keeps the newest matching bills in
pa-laws/press.json under "registers", which the country box shows marked
with the date of the copy.

Every row is a title match: the bill's own title holds one of the words
listed for its country. Nothing is judged for relevance beyond that.

  python3 registers_weekly.py PA_LAWS_DIR     # refresh only "registers"

press_by_country.py calls collect() on its weekly run.
"""
import datetime, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = {"User-Agent": "Mozilla/5.0 (pa-laws-registers; github.com/WelcomeToYourGalaxy/maps)", "Accept": "application/json, application/xml;q=0.9, */*;q=0.8"}
KEEP = 40


def get(url, timeout=90):
    for attempt in (1, 2, 3):                   # a register that says "too many requests" is asked again, slowly
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as err:
            if err.code != 429 or attempt == 3:
                raise
            time.sleep(20 * attempt)


def has(title, words):
    t = (title or "").lower()
    return any(w in t for w in words)


def uk_bills():
    words = ["national park", "wildlife", "countryside", "nature", "forestry", "commons", "planning and infrastructure"]
    seen, rows = set(), []
    for w in words:
        j = json.loads(get("https://bills-api.parliament.uk/api/v1/Bills?SearchTerm=%s&SortOrder=DateUpdatedDescending&Take=20" % urllib.parse.quote(w)))
        for b in j.get("items", []):
            if b["billId"] in seen or not has(b.get("shortTitle"), [w]):
                continue
            seen.add(b["billId"])
            st = (b.get("currentStage") or {}).get("description") or ""
            meta = " · ".join(x for x in ["Act" if b.get("isAct") else "Bill", b.get("currentHouse") or "", st] if x)
            rows.append([b["shortTitle"], "https://bills.parliament.uk/bills/%d" % b["billId"], (b.get("lastUpdate") or "")[:10], meta])
    return {"name": "UK Parliament: bills, by title", "words": words, "rows": rows}


def canada():
    words = ["park", "wildlife", "conservation", "protected area", "marine", "forest", "public land", "species at risk", "impact assessment"]
    d = json.loads(get("https://www.parl.ca/legisinfo/en/bills/json?parlsession=all").decode("utf-8-sig"))
    top = max(b.get("ParliamentNumber") or 0 for b in d)
    rows = []
    for b in d:
        if (b.get("ParliamentNumber") or 0) < top - 1:
            continue
        title = b.get("LongTitleEn") or b.get("ShortTitleEn") or ""
        if not has(title + " " + (b.get("ShortTitleEn") or ""), words):
            continue
        ses = "%s-%s" % (b.get("ParliamentNumber"), b.get("SessionNumber"))
        dates = [str(v)[:10] for k, v in b.items() if "Date" in k and v and not str(v).startswith("0001")]
        when = max(dates) if dates else ""
        rows.append(["%s: %s" % (b.get("NumberCode"), title), "https://www.parl.ca/legisinfo/en/bill/%s/%s" % (ses, str(b.get("NumberCode")).lower()), when, b.get("StatusNameEn") or ""])
    return {"name": "Parliament of Canada (LEGISinfo): bills of the current and last parliament, by title", "words": words, "rows": rows}


def norway():
    words = ["nasjonalpark", "verneområde", "verneplan", "naturmangfold", "naturvern", "landskapsvern", "markalov", "friluftsl"]
    rows = []
    y = datetime.date.today().year
    for ses in ("%d-%d" % (y, y + 1), "%d-%d" % (y - 1, y)):
        try:
            j = json.loads(get("https://data.stortinget.no/eksport/saker?sesjonid=%s&format=json" % ses))
        except Exception:
            continue
        for s in j.get("saker_liste", []):
            if not has(s.get("tittel"), words):
                continue
            m = re.search(r"\((\d+)", s.get("sist_oppdatert_dato") or "")
            when = datetime.datetime.fromtimestamp(int(m.group(1)) / 1000, datetime.timezone.utc).date().isoformat() if m else ""
            rows.append([s["tittel"], "https://www.stortinget.no/no/Saker-og-publikasjoner/Saker/Sak/?p=%s" % s["id"], when, "session " + ses])
    return {"name": "Norway, Storting: matters before parliament this session and last, by title", "words": words, "rows": rows}


def chile():
    words = ["área protegida", "áreas protegidas", "parque nacional", "parques nacionales", "reserva nacional", "santuario de la naturaleza", "biodiversidad", "bosque nativo", "humedal", "glaciar"]
    ns = {"c": "http://opendata.camara.cl/camaradiputados/v1"}
    rows, seen = [], set()
    y = datetime.date.today().year
    for yr in (y, y - 1):
        for kind in ("Mociones", "Mensajes"):
            try:
                root = ET.fromstring(get("https://opendata.camara.cl/camaradiputados/WServices/WSLegislativo.asmx/retornar%sXAnno?prmAnno=%d" % (kind, yr)))
            except Exception:
                continue
            for p in root.findall("c:ProyectoLey", ns):
                name = (p.findtext("c:Nombre", "", ns) or "").strip()
                bol = (p.findtext("c:NumeroBoletin", "", ns) or "").strip()
                if not bol or bol in seen or not has(name, words):
                    continue
                seen.add(bol)
                rows.append([name, "https://www.camara.cl/legislacion/ProyectosDeLey/tramitacion.aspx?prmBoletin=%s" % bol, (p.findtext("c:FechaIngreso", "", ns) or "")[:10],
                             " · ".join(x for x in [bol, p.findtext("c:TipoIniciativa", "", ns), p.findtext("c:CamaraOrigen", "", ns)] if x)])
    return {"name": "Chile, Chamber of Deputies open data: bills entered this year and last, by title", "words": words, "rows": rows}


def denmark():
    words = ["nationalpark", "naturbeskyttelse", "naturfredning", "fredning", "skovlov", "naturpark", "naturnationalpark", "råstoflov"]
    f = " or ".join("substringof('%s',titel)" % w for w in words)
    # type 3 is a bill (lovforslag), type 5 a motion for a resolution (beslutningsforslag)
    url = "https://oda.ft.dk/api/Sag?$filter=" + urllib.parse.quote("(typeid eq 3 or typeid eq 5) and (%s)" % f) + "&$orderby=" + urllib.parse.quote("opdateringsdato desc") + "&$top=40&$expand=Periode&$format=json"
    rows = []
    for r in json.loads(get(url)).get("value", []):
        rows.append([(r.get("nummer") or "") + ": " + (r.get("titel") or "").strip(), "https://www.ft.dk/samling/%s/%s/%s/index.htm" % ((r.get("Periode") or {}).get("kode") or "", "lovforslag" if r.get("typeid") == 3 else "beslutningsforslag", (r.get("nummer") or "").replace(" ", "")),
                     (r.get("opdateringsdato") or "")[:10], "bill" if r.get("typeid") == 3 else "motion for a resolution"])
    return {"name": "Denmark, Folketing open data: bills and motions, by title", "words": words, "rows": rows}


def australia():
    words = ["national park", "marine park", "environment protection", "biodiversity", "heritage", "nature repair", "wilderness", "native title"]
    rows, seen = [], set()
    for w in words:
        url = "https://api.prod.legislation.gov.au/v1/titles/search(criteria='and(text(%22" + urllib.parse.quote(w) + "%22,name,contains),collection(Act))')?$top=100&$select=id,name,makingDate,status"
        for r in json.loads(get(url)).get("value", []):
            if r["id"] in seen:
                continue
            seen.add(r["id"])
            rows.append([r["name"], "https://www.legislation.gov.au/" + r["id"], (r.get("makingDate") or "")[:10], "Act · " + (r.get("status") or "")])
    return {"name": "Australia, Federal Register of Legislation: Commonwealth Acts as made, by title (bills before Parliament are not in this register)", "words": words, "rows": rows}


def scotland():
    words = ["national park", "land reform", "wildlife", "natural environment", "forestry", "crofting", "nature", "wild", "land management", "planning"]
    bills = json.loads(get("https://data.parliament.scot/api/bills"))
    rows = []
    for b in sorted(bills, key=lambda b: b.get("ID") or 0, reverse=True):
        name = b.get("ShortName") or b.get("FullName") or ""
        if has(name, words):
            # the register gives no dates; the newest bills have the highest numbers
            rows.append([name, "https://www.parliament.scot/bills-and-laws/bills", "", " · ".join(x for x in [b.get("Reference") or "", "register no. %s" % b.get("ID")] if x)])
    return {"name": "Scottish Parliament open data: bills, newest first, by title (the register carries no dates; each links to the Parliament's bills page)", "words": words, "rows": rows, "sorted": True}


def european_parliament():
    words = ["nature", "biodiversity", "forest", "protected area", "habitat", "deforestation", "wildlife", "marine", "restoration", "wolf", "soil", "land use"]
    rows = []
    y = datetime.date.today().year
    for yr in (y, y - 1):
        try:
            data = json.loads(get("https://data.europarl.europa.eu/api/v2/adopted-texts?year=%d&format=application%%2Fld%%2Bjson&offset=0&limit=1000" % yr, 180)).get("data", [])
        except Exception:
            continue
        for x in data:
            title = ((x.get("title_dcterms") or {}).get("en") or "").strip()
            ident = x.get("identifier") or ""
            if title and ident and has(title, words):
                rows.append([title, "https://www.europarl.europa.eu/doceo/document/%s_EN.html" % ident, x.get("document_date") or "", "text adopted by Parliament · " + (x.get("label") or ident)])
    return {"name": "European Parliament open data: texts adopted this year and last, by English title (shown for every EU member)", "words": words, "rows": rows}


# ---- added 6 December 2026: nine more registers ----
def poland():
    words = ["parku narodow", "parków narodow", "parkach narodow", "ochronie przyrody", "o lasach", "rezerwat", "natura 2000", "obszar chronion", "obszarach chronion"]
    terms = json.loads(get("https://api.sejm.gov.pl/sejm/term"))
    term = max(t["num"] for t in terms)
    rows = []
    for x in json.loads(get("https://api.sejm.gov.pl/sejm/term%d/prints" % term, 180)):
        if has(x.get("title"), words):
            rows.append([x["title"].strip(), "https://www.sejm.gov.pl/Sejm%d.nsf/druk.xsp?nr=%s" % (term, x["number"]), x.get("documentDate") or "", "print no. %s · term %d" % (x["number"], term)])
    return {"name": "Poland, Sejm: bills, reports and resolutions printed this term, by title", "words": words, "rows": rows}


def estonia():
    words = ["looduskaitse", "rahvuspar", "kaitseala", "metsaseadus", "maapõue"]
    stage = {"VASTU_VOETUD": "adopted", "ESIMENE_LUGEMINE": "first reading", "TEINE_LUGEMINE": "second reading", "KOLMAS_LUGEMINE": "third reading", "MENETLUSSE_VOETUD": "taken into proceedings",
             "TAGASI_LUKATUD": "rejected", "TAGASI_VOETUD": "withdrawn", "ALGATATUD": "initiated", "MENETLUSEST_VALJA_LANGENUD": "dropped from proceedings"}
    rows, seen = [], set()
    for w in words:
        time.sleep(3)
        j = json.loads(get("https://api.riigikogu.ee/api/volumes/drafts?lang=et&size=60&title=" + urllib.parse.quote(w)))
        for x in (j.get("_embedded") or {}).get("content", []):
            if x["uuid"] in seen or not has(x.get("title"), [w]):
                continue
            seen.add(x["uuid"])
            st = x.get("activeDraftStage") or ""
            rows.append(["%s %s: %s" % (x.get("mark") or "", x.get("draftTypeCode") or "", x["title"].strip()), "https://www.riigikogu.ee/tegevus/eelnoud/eelnou/" + x["uuid"],
                         x.get("activeDraftStatusDate") or x.get("initiated") or "", "draft · " + stage.get(st, st.replace("_", " ").lower())])
    return {"name": "Estonia, Riigikogu: draft laws, by title", "words": words, "rows": rows}


def iceland():
    words = ["þjóðgarð", "náttúruvernd", "friðlýs", "hálendi", "orkunýtingaráætlun", "vernd og orkunýting"]
    rows, top = [], None
    for back in (0, 1):
        url = "https://www.althingi.is/altext/xml/thingmalalisti/" + ("?lthing=%d" % (top - back) if back and top else "")
        if back and not top:
            break
        root = ET.fromstring(get(url))
        for m in root.iter("mál"):
            ses, no = int(m.get("þingnúmer")), int(m.get("málsnúmer"))
            top = top or ses
            name = (m.findtext("málsheiti") or "").strip()
            if has(name + " " + (m.findtext("efnisgreining") or ""), words):
                kind = m.find("málstegund")
                rows.append([name, "https://www.althingi.is/thingstorf/thingmalalistar-eftir-thingum/ferill/%d/%d/?ltg=%d&mnr=%d" % (ses, no, ses, no), "",
                             " · ".join(x for x in [(kind.findtext("heiti") if kind is not None else "") or "", "session %d, matter %d" % (ses, no)] if x), ses * 10000 + no])
    rows.sort(key=lambda r: r[4], reverse=True)       # the list carries no dates; newest session and number first
    return {"name": "Iceland, Althingi: bills and motions of this session and the last, newest first, by title (the list carries no dates)", "words": words, "rows": [r[:4] for r in rows], "sorted": True}


def south_africa():
    words = ["protected areas", "national parks", "biodiversity", "forest", "environmental management", "environmental laws", "mineral", "marine", "world heritage", "conservation", "expropriation", "communal land"]
    rows, seen = [], set()
    for page in range(6):                       # 50 a page, newest first
        j = json.loads(get("https://api.pmg.org.za/bill/?format=json&page=%d" % page))
        for b in j.get("results", []):
            if has(b.get("title"), words) and b["id"] not in seen:
                seen.add(b["id"])
                rows.append([b["title"], "https://pmg.org.za/bill/%s/" % b["id"], b.get("date_of_introduction") or (str(b.get("year") or "")),
                             " · ".join(x for x in [(b.get("type") or {}).get("name") or "", b.get("code") or "", (b.get("status") or {}).get("description") or ""] if x)])
        if not j.get("next"):
            break
    return {"name": "South Africa, Parliamentary Monitoring Group: the 300 newest bills, by title", "words": words, "rows": rows}


def taiwan():
    words = ["國家公園", "野生動物保育", "森林法", "濕地保育", "海洋保育", "礦業法", "國土計畫"]
    rows, seen = [], set()
    for w in words:
        j = json.loads(get("https://ly.govapi.tw/v2/bills?limit=100&q=" + urllib.parse.quote('"%s"' % w)))
        for b in j.get("bills", []):
            name = (b.get("議案名稱") or "").strip()
            # 草案 marks a draft law; without it the title is a budget letter or report
            if b.get("議案編號") in seen or w not in name or "草案" not in name:
                continue
            seen.add(b.get("議案編號"))
            rows.append([name, b.get("url") or "https://ppg.ly.gov.tw/ppg/bills/%s/details" % b.get("議案編號"), b.get("最新進度日期") or "",
                         " · ".join(x for x in [b.get("提案單位/提案委員") or "", b.get("議案狀態") or ""] if x)])
    return {"name": "Taiwan, Legislative Yuan: draft laws and amendments, by title (ly.govapi.tw)", "words": words, "rows": rows}


def israel():
    words = ["גנים לאומיים", "שמורות טבע", "יערות", "הגנת חיית הבר", "הסביבה החופית"]
    rows, seen = [], set()
    for w in words:                             # one word a request: the Knesset's server refuses a long filter
        time.sleep(2)
        j = json.loads(get("https://knesset.gov.il/Odata/ParliamentInfo.svc/KNS_Bill?$filter=" + urllib.parse.quote("substringof('%s',Name)" % w) + "&$format=json&$top=30&$orderby=" + urllib.parse.quote("LastUpdatedDate desc")))
        for b in j.get("value", []):
            if b["BillID"] in seen:
                continue
            seen.add(b["BillID"])
            rows.append([b["Name"], "https://main.knesset.gov.il/Activity/Legislation/Laws/Pages/LawBill.aspx?t=lawsuggestionssearch&lawitemid=%s" % b["BillID"], (b.get("LastUpdatedDate") or "")[:10],
                         " · ".join(x for x in [b.get("SubTypeDesc") or "", "Knesset %s" % b.get("KnessetNum")] if x)])
    return {"name": "Israel, Knesset open data: bills, by title", "words": words, "rows": rows}


def spain():
    words = ["parques nacionales", "parque nacional de", "espacios naturales", "espacios protegidos", "patrimonio natural", "montes", "reserva natural"]
    q = {"query": {"query_string": {"query": "titulo:(%s)" % " OR ".join('"%s"' % w for w in words)}}, "sort": [{"fecha_publicacion": "desc"}]}
    j = json.loads(get("https://www.boe.es/datosabiertos/api/legislacion-consolidada?limit=60&query=" + urllib.parse.quote(json.dumps(q))))
    rows = []
    for x in j.get("data", []):
        d = x.get("fecha_publicacion") or ""
        rows.append([x["titulo"].strip(), x.get("url_html_consolidada") or "https://www.boe.es/buscar/act.php?id=" + x["identificador"], "%s-%s-%s" % (d[:4], d[4:6], d[6:8]) if len(d) >= 8 else "",
                     " · ".join(v for v in [(x.get("rango") or {}).get("texto") or "", (x.get("ambito") or {}).get("texto") or "", (x.get("departamento") or {}).get("texto") or ""] if v)])
    return {"name": "Spain, Boletín Oficial del Estado: laws and decrees in force, state and regional, by title (bills before the Cortes are not in this register)", "words": words, "rows": rows}


def italy():
    words = ["parco nazionale", "parchi nazionali", "aree protette", "area protetta", "riserva naturale", "aree naturali protette", "demanio forestale"]
    since = "%d0101" % (datetime.date.today().year - 2)
    q = ('PREFIX ocd: <http://dati.camera.it/ocd/> PREFIX dc: <http://purl.org/dc/elements/1.1/> '
         'SELECT DISTINCT ?a ?t ?d WHERE { ?a a ocd:atto ; dc:title ?t ; dc:date ?d . FILTER(?d > "%s") FILTER(REGEX(?t, "%s", "i")) } ORDER BY DESC(?d) LIMIT 80' % (since, "|".join(words)))
    j = json.loads(get("https://dati.camera.it/sparql?format=json&query=" + urllib.parse.quote(q), 180))
    rows, seen = [], set()
    for b in j["results"]["bindings"]:
        uri = b["a"]["value"]
        if uri in seen:
            continue
        seen.add(uri)
        m = re.search(r"ac(\d+)_(\d+)$", uri)
        d = b["d"]["value"]
        rows.append([re.sub(r"\s+", " ", html.unescape(b["t"]["value"])).strip(), "https://www.camera.it/leg%s/126?leg=%s&idDocumento=%s" % (m.group(1), m.group(1), m.group(2)) if m else uri,
                     "%s-%s-%s" % (d[:4], d[4:6], d[6:8]), "bill, Chamber of Deputies" + (" no. " + m.group(2) if m else "")])
    return {"name": "Italy, Chamber of Deputies open data: bills of the last two years, by title", "words": words, "rows": rows}


def brazil_senate():
    words = ["parque nacional", "unidade de conservação", "unidades de conservação", "terra indígena", "terras indígenas", "floresta nacional", "reserva extrativista"]
    rows, seen = [], set()
    y = datetime.date.today().year
    for w in words:
        for yr in (y, y - 1):
            try:
                j = json.loads(get("https://legis.senado.leg.br/dadosabertos/processo?v=1&termo=%s&ano=%d" % (urllib.parse.quote(w), yr)))
            except Exception:
                continue
            for x in j if isinstance(j, list) else []:
                if x.get("id") in seen or not has(x.get("ementa"), [w]):
                    continue
                seen.add(x.get("id"))
                rows.append(["%s: %s" % (x.get("identificacao") or "", (x.get("ementa") or "").strip()), "https://www25.senado.leg.br/web/atividade/materias/-/materia/%s" % x.get("codigoMateria"),
                             (x.get("dataUltimaAtualizacao") or x.get("dataApresentacao") or "")[:10], " · ".join(v for v in [x.get("autoria") or "", (x.get("situacaoAtual") or "").capitalize()] if v)])
    if not rows and not seen:
        raise RuntimeError("no answer")
    return {"name": "Brazil, Federal Senate open data: bills and draft decrees of this year and last, by summary", "words": words, "rows": rows}


def _acts(a, out):
    """Every dated step under a French dossier's legislative acts."""
    if isinstance(a, list):
        for x in a:
            _acts(x, out)
    elif isinstance(a, dict):
        if a.get("dateActe"):
            out.append((a["dateActe"][:10], ((a.get("libelleActe") or {}).get("nomCanonique") or "")))
        _acts((a.get("actesLegislatifs") or {}).get("acteLegislatif"), out)


def france():
    # The Assemblée nationale publishes every dossier of the current
    # legislature as one zip of JSON files. It is downloaded whole (about
    # 12 MB) and searched here by the dossier's title.
    import io, zipfile
    words = ["parc national", "parcs nationaux", "parc naturel", "réserve naturelle", "réserves naturelles", "aire protégée", "aires protégées",
             "espaces naturels", "littoral", "forêt", "forestier", "zones humides", "biodiversité", "artificialisation"]
    for leg in (18, 17):
        try:
            z = zipfile.ZipFile(io.BytesIO(get("https://data.assemblee-nationale.fr/static/openData/repository/%d/loi/dossiers_legislatifs/Dossiers_Legislatifs.json.zip" % leg, timeout=180)))
            break
        except urllib.error.HTTPError:
            continue
    else:
        raise RuntimeError("no legislature file")
    rows = []
    for n in z.namelist():
        if "dossierParlementaire" not in n:
            continue
        d = json.loads(z.read(n)).get("dossierParlementaire") or {}
        title = (d.get("titreDossier") or {}).get("titre") or ""
        if not has(title, words):
            continue
        steps = []
        _acts((d.get("actesLegislatifs") or {}).get("acteLegislatif"), steps)
        today = datetime.date.today().isoformat()       # a step can be dated ahead (a meeting set for next week)
        done = [x for x in steps if x[0] <= today]
        last = max(done) if done else (max(steps) if steps else ("", ""))
        kind = (d.get("procedureParlementaire") or {}).get("libelle") or ""
        rows.append([title, "https://www.assemblee-nationale.fr/dyn/%d/dossiers/%s" % (leg, d.get("uid")), last[0], " · ".join(x for x in [kind, last[1]] if x)])
    return {"name": "France, Assemblée nationale open data: legislative dossiers of the current legislature, by title", "words": words, "rows": rows}


def finland():
    # The Eduskunta's open data holds each parliamentary document as XML,
    # findable by its number (HE = government bill, LA = members' bill).
    # Titles already read are kept in pa-laws/fi_bill_titles.json, so each
    # week asks only for numbers not seen before, stopping after a run of
    # numbers that do not exist yet.
    words = ["kansallispuisto", "luonnonsuojel", "suojelualue", "erämaa", "metsälai", "metsälaki", "natura 2000", "kaivoslai", "kaivoslaki",
             "maankäyttö", "rakentamislai", "ulkoilulai", "metsästyslai", "vesilai", "valtion maa"]
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pa-laws", "fi_bill_titles.json")
    cache = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    y = datetime.date.today().year
    asked, refused = 0, ""
    for kind in ("HE", "LA"):
        for yr in (y - 1, y):
            if refused:
                break
            n, miss = 1, 0
            while miss < 8 and n < 1000:
                key = "%s %d/%d vp" % (kind, n, yr)
                if key not in cache:
                    try:        # a refusal ends the asking for this week; the titles already kept are still shown
                        j = json.loads(get("https://avoindata.eduskunta.fi/api/v1/tables/VaskiData/rows?perPage=10&page=0&columnName=Eduskuntatunnus&columnValue=" + urllib.parse.quote(key)))
                    except Exception as err:
                        refused = str(err)[:80]
                        break
                    asked += 1
                    cols = j.get("columnNames") or []
                    got = j.get("rowData") or []
                    if got:
                        x = got[0][cols.index("XmlData")] or ""
                        m = re.search(r"NimekeTeksti[^>]*>([^<]{3,600})<", x)
                        when = min((r[cols.index("Created")] or "")[:10] for r in got)
                        cache[key] = [html.unescape(m.group(1)).strip() if m else "", when]
                    else:
                        miss += 1
                        n += 1
                        continue
                miss = 0
                n += 1
    cache = {k: v for k, v in cache.items() if int(k.split()[1].split("/")[1]) >= y - 1}
    json.dump(cache, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    rows = []
    for key, (title, when) in cache.items():
        if has(title, words):
            rows.append([key + ": " + title, "https://www.eduskunta.fi/asiat-ja-aanestykset/valtiopaivaasiat/" + urllib.parse.quote(key), when,
                         "government bill" if key.startswith("HE") else "members' bill"])
    print("finland: asked", asked, "new numbers;", len(cache), "titles kept;", refused or "no refusal", file=sys.stderr)
    if refused and not cache:
        raise RuntimeError(refused)
    newest = max((v[1] for v in cache.values()), default="")
    return {"name": "Finland, Eduskunta open data: government and members' bills of this year and last, by title" + (" (the register refused this week's reading; bills up to %s)" % newest if refused else ""), "words": words, "rows": rows}


def austria():
    # The Austrian Parliament's own list of business answers a filter sent
    # as JSON: government bills (RV) and members' motions (A) of the
    # current legislative period and the one before.
    words = ["nationalpark", "naturschutz", "schutzgebiet", "forstgesetz", "bundesforste", "umweltverträglichkeit", "wasserrecht", "biodiversität",
             "bodenschutz", "bodenverbrauch", "erneuerbaren-ausbau", "alpenkonvention", "forst", "waldfonds", "wälder"]
    rows = []
    for gp in ("XXVIII", "XXVII"):
        req = urllib.request.Request("https://www.parlament.gv.at/Filter/api/filter/data/101?js=eval&showAll=true",
                                     data=json.dumps({"GP_CODE": [gp], "VHG": ["RV", "ANTR"]}).encode(), headers=dict(UA, **{"Content-Type": "application/json"}))
        with urllib.request.urlopen(req, timeout=120) as r:
            j = json.loads(r.read())
        col = {h["label"]: i for i, h in enumerate(j["header"])}
        for x in j.get("rows", []):
            title = x[col["Betreff"]] or ""
            if not has(title, words):
                continue
            d = x[col["DATUMSORT"]] or ""
            rows.append([re.sub(r"<[^>]+>", "", html.unescape(title)).strip(), "https://www.parlament.gv.at" + (x[col["HIS_URL"]] or ""),
                         "%s-%s-%s" % (d[:4], d[4:6], d[6:8]) if len(d) == 8 else "", " · ".join(v for v in [x[col["DOKTYP_LANG"]] or "", x[col["Nummer"]] or ""] if v)])
    return {"name": "Austria, Parliament open data: government bills and motions of this legislative period and the last, by title", "words": words, "rows": rows}


def germany():
    # The Bundestag's documentation service (DIP) answers only with a key,
    # given on application and kept out of the code: the weekly job passes
    # it in DIP_API_KEY. Unlike the other registers this one matches the
    # Bundestag's own subject words, not the title, because a German bill
    # title welds the subject into one long word ("Bundesnaturschutzgesetz")
    # and a title search misses it. Law-making and motions only, this
    # electoral term and the last.
    key = os.environ.get("DIP_API_KEY", "").strip()
    if not key:
        raise RuntimeError("DIP_API_KEY is not set")
    words = ["Naturschutz", "Nationalpark", "Naturpark", "Landschaftsschutz", "Artenschutz", "Jagdrecht", "Waldschutz", "Wald", "Forstwirtschaft",
             "Bundesforst", "Moor", "Grünland", "Bodenschutz", "Bodenversiegelung", "Flächennutzung", "Meeresschutz", "Küstenschutz", "Wattenmeer",
             "Gewässerschutz", "Umweltschutz"]
    seen, rows = set(), []
    for w in words:
        q = ("https://search.dip.bundestag.de/api/v1/vorgang?format=json&f.wahlperiode=21&f.wahlperiode=20"
             "&f.vorgangstyp=Gesetzgebung&f.vorgangstyp=Antrag&f.deskriptor=" + urllib.parse.quote(w))
        req = urllib.request.Request(q, headers=dict(UA, Authorization="ApiKey " + key))
        with urllib.request.urlopen(req, timeout=90) as r:
            j = json.loads(r.read())
        for v in j.get("documents", []):
            if v["id"] in seen:
                continue
            seen.add(v["id"])
            rows.append([v.get("titel") or "", "https://dip.bundestag.de/vorgang/-/" + v["id"], (v.get("datum") or "")[:10],
                         " · ".join(x for x in [v.get("vorgangstyp") or "", v.get("beratungsstand") or ""] if x)])
        time.sleep(1)
    return {"name": "Germany, Bundestag DIP: bills and motions of this electoral term and the last, by the Bundestag's own subject words", "words": words, "rows": rows}


READERS = {"GBR": [uk_bills, scotland], "CAN": [canada], "NOR": [norway], "CHL": [chile], "DNK": [denmark], "AUS": [australia], "EUU": [european_parliament],
           "POL": [poland], "EST": [estonia], "ISL": [iceland], "ZAF": [south_africa], "TWN": [taiwan], "ISR": [israel], "ESP": [spain], "ITA": [italy], "BRA": [brazil_senate],
           "FRA": [france], "FIN": [finland], "AUT": [austria], "DEU": [germany]}


def collect(prev=None):
    """{"generated": date, "by": {ISO3: [{name, words, rows}]}}; a reader that
    fails keeps last week's copy for its country."""
    prev = (prev or {}).get("by", {})
    by, failed = {}, []
    for iso, fns in READERS.items():
        was = {r.get("name"): r for r in prev.get(iso, [])}
        for fn in fns:
            try:
                r = fn()
                if not r.pop("sorted", False):
                    r["rows"] = sorted(r["rows"], key=lambda x: x[2], reverse=True)
                r["rows"] = r["rows"][:KEEP]
                r["read"] = datetime.date.today().isoformat()
                by.setdefault(iso, []).append(r)
            except Exception as e:
                failed.append(iso + ":" + fn.__name__)
                old = [v for k, v in was.items() if fn.__name__.split("_")[0] in (k or "").lower()]
                by.setdefault(iso, []).extend(old[:1])
                print(iso, fn.__name__, "register failed:", e, file=sys.stderr)
    return {"generated": datetime.date.today().isoformat(), "failed": failed, "by": by}


if __name__ == "__main__":
    path = os.path.join(sys.argv[1], "press.json")
    d = json.load(open(path, encoding="utf-8"))
    d["registers"] = collect(d.get("registers"))
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for iso, regs in d["registers"]["by"].items():
        for v in regs:
            print(iso, len(v["rows"]), "rows;", v["rows"][0][:3] if v["rows"] else "")
    print("failed:", d["registers"]["failed"])
