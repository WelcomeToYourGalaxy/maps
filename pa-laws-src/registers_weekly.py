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


READERS = {"GBR": uk_bills, "CAN": canada, "NOR": norway, "CHL": chile}


def collect(prev=None):
    """{"generated": date, "by": {ISO3: [{name, words, rows}]}}; a reader that
    fails keeps last week's copy for its country."""
    prev = (prev or {}).get("by", {})
    by, failed = {}, []
    for iso, fn in READERS.items():
        try:
            r = fn()
            r["rows"] = sorted(r["rows"], key=lambda x: x[2], reverse=True)[:KEEP]
            r["read"] = datetime.date.today().isoformat()
            by[iso] = [r]
        except Exception as e:
            failed.append(iso)
            if iso in prev:
                by[iso] = prev[iso]
            print(iso, "register failed:", e, file=sys.stderr)
    return {"generated": datetime.date.today().isoformat(), "failed": failed, "by": by}


if __name__ == "__main__":
    path = os.path.join(sys.argv[1], "press.json")
    d = json.load(open(path, encoding="utf-8"))
    d["registers"] = collect(d.get("registers"))
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for iso, v in d["registers"]["by"].items():
        print(iso, len(v[0]["rows"]), "rows;", v[0]["rows"][0][:3] if v[0]["rows"] else "")
    print("failed:", d["registers"]["failed"])
