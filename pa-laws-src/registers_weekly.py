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
import datetime, json, os, re, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = {"User-Agent": "Mozilla/5.0 (pa-laws-registers; github.com/WelcomeToYourGalaxy/maps)"}
KEEP = 40


def get(url, timeout=90):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read()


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


READERS = {"GBR": [uk_bills, scotland], "CAN": [canada], "NOR": [norway], "CHL": [chile], "DNK": [denmark], "AUS": [australia], "EUU": [european_parliament]}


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
