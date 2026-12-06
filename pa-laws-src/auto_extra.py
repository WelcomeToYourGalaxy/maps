#!/usr/bin/env python3
"""Helpers for auto_update.py: searches in the country's own language, words
that suggest a decision, archived copies of failing links, and the feed.
No person and no AI is involved in any of it."""
import datetime, email.utils, json, re, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

UA = "Mozilla/5.0 (pa-laws-auto; github.com/WelcomeToYourGalaxy/maps)"

# ---- 1. the press in the country's own language (Google News editions) ----
# Six languages written in Latin script, where a place's name is usually
# spelled as in the rundown (Yasuní, Doñana, Madidi). Each: the edition, the
# words for a kind of protected place, and the words for a legal act.
LANGS = {
    "es": ("hl=es-419&gl=US&ceid=US:es-419",
           '("parque nacional" OR "área protegida" OR "áreas protegidas" OR "reserva natural" OR "reserva forestal" OR "tierras públicas")',
           '(ley OR decreto OR "proyecto de ley" OR tribunal OR corte OR minería OR deroga OR concesión)'),
    "pt": ("hl=pt-BR&gl=BR&ceid=BR:pt-419",
           '("parque nacional" OR "unidade de conservação" OR "área protegida" OR "reserva natural" OR "terra indígena" OR "terras públicas")',
           '(lei OR decreto OR "projeto de lei" OR tribunal OR STF OR mineração OR revoga OR concessão)'),
    "fr": ("hl=fr&gl=FR&ceid=FR:fr",
           '("parc national" OR "aire protégée" OR "aires protégées" OR "réserve naturelle" OR "forêt classée" OR "domaine public")',
           '(loi OR décret OR "projet de loi" OR tribunal OR "Conseil d\'État" OR minier OR abroge OR déclassement)'),
    "de": ("hl=de&gl=DE&ceid=DE:de",
           '(Nationalpark OR Naturschutzgebiet OR Schutzgebiet OR Biosphärenreservat OR Staatswald)',
           '(Gesetz OR Verordnung OR Gesetzentwurf OR Gericht OR Urteil OR Bergbau OR Klage)'),
    "it": ("hl=it&gl=IT&ceid=IT:it",
           '("parco nazionale" OR "area protetta" OR "aree protette" OR "riserva naturale" OR demanio)',
           '(legge OR decreto OR "disegno di legge" OR tribunale OR TAR OR sentenza OR cava)'),
    "id": ("hl=id&gl=ID&ceid=ID:id",
           '("taman nasional" OR "kawasan konservasi" OR "hutan lindung" OR "cagar alam" OR "kawasan hutan")',
           '(undang-undang OR peraturan OR RUU OR pengadilan OR "Mahkamah Konstitusi" OR tambang OR gugatan)'),
}
LANG_OF = {}
for lang, isos in {
    "es": "ARG BOL CHL COL CRI CUB DOM ECU SLV GTM HND MEX NIC PAN PRY PER ESP URY VEN GNQ PRI",
    "pt": "BRA PRT AGO MOZ CPV GNB STP TLS",
    "fr": "FRA SEN MLI BFA NER TCD CIV CMR GAB COG COD MDG BEN TGO GIN HTI DJI COM MRT TUN MAR DZA LUX MCO BDI CAF PYF NCL",
    "de": "DEU AUT CHE", "it": "ITA SMR", "id": "IDN"}.items():
    for iso in isos.split():
        LANG_OF[iso] = lang
# the country's name in that language, where it is not spelled as in English
LOCAL_NAME = {"MEX": "México", "PER": "Perú", "PAN": "Panamá", "DOM": "República Dominicana", "ESP": "España", "GNQ": "Guinea Ecuatorial",
              "BRA": "Brasil", "MOZ": "Moçambique", "CPV": "Cabo Verde", "GNB": "Guiné-Bissau", "STP": "São Tomé e Príncipe",
              "SEN": "Sénégal", "TCD": "Tchad", "CMR": "Cameroun", "COG": "Congo-Brazzaville", "COD": "RDC", "BEN": "Bénin",
              "GIN": "Guinée", "HTI": "Haïti", "COM": "Comores", "MRT": "Mauritanie", "TUN": "Tunisie", "MAR": "Maroc", "DZA": "Algérie",
              "CAF": "Centrafrique", "PYF": "Polynésie française", "NCL": "Nouvelle-Calédonie", "CIV": "Côte d'Ivoire",
              "DEU": "Deutschland", "AUT": "Österreich", "CHE": "Schweiz", "ITA": "Italia"}


def local_name(e):
    return LOCAL_NAME.get(e.get("iso3") or "") or e["jur"].split(",")[-1].strip()


def local_query(e, by, place_words):
    """(language, edition, query) for a second search in the country's own
    language, or None. Place rundowns are searched by the place's own words
    beside the local words for a protected place or a legal act; country
    rundowns by the local words and the country's local name."""
    lang = LANG_OF.get(e.get("iso3") or "")
    if not lang or by == "law name":
        return None
    edition, kinds, acts = LANGS[lang]
    if by == "place":
        if not place_words:
            return None
        # the first distinctive word only: a second is often a region spelled the English way
        return lang, edition, '"' + place_words[0] + '" ' + acts[:-1] + " OR " + kinds[1:]



def google_news(query, edition):
    url = "https://news.google.com/rss/search?q=" + urllib.parse.quote(query + " when:30d") + "&" + edition
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        text = r.read().decode("utf-8", "replace")
    out = []
    for it in ET.fromstring(text).iter("item"):
        d = email.utils.parsedate_to_datetime(it.findtext("pubDate")).strftime("%Y%m%d") if it.findtext("pubDate") else ""
        out.append([it.findtext("title") or "", it.findtext("link") or "", d])
    return sorted(out, key=lambda r: r[2], reverse=True)


# ---- 2. words in a headline that suggest something was decided ----
DECISION = re.compile(r"""(?ix)\b(
    repeal\w* | revok\w* | rescind\w* | degazett\w* | de-gazett\w* | downsiz\w* | overturn\w* | struck\ down | strikes?\ down
  | signed\ into\ law | signs\ \w+\ (?:bill|law) | passe[sd] | approve[sd] | ruling | ruled | rules\ (?:that|against|for) | lawsuit | sues | injunction | veto\w*
  | deroga\w* | aprueba | aprobó | aprobada | promulg\w+ | sentencia | fallo | demanda | anula\w*
  | revoga\w* | aprova\w* | sanciona\w* | decisão | liminar | derruba\w*
  | abroge\w* | adopte\w* | adopté\w* | annule\w* | arrêt | déclasse\w*
  | aufgehoben | beschlossen | verabschiedet | Urteil | Klage | gekippt
  | abroga\w* | approva\w* | sentenza | ricorso
  | dicabut | disahkan | putusan | gugatan | membatalkan
)\b""")


def decision_words(title):
    return sorted({m.group(1).lower() for m in DECISION.finditer(title)})[:3]


# ---- 3. an archived copy for a source link that has stopped loading ----
def archived(url):
    """The Internet Archive's closest saved copy of a page, or None."""
    try:
        req = urllib.request.Request("https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe=""), headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=25) as r:
            snap = json.loads(r.read().decode("utf-8", "replace")).get("archived_snapshots", {}).get("closest") or {}
        return snap.get("url", "").replace("http://web.archive.org", "https://web.archive.org") if snap.get("available") else None
    except Exception:
        return None


# ---- 4. the newest findings as one list, and as a feed to subscribe to ----
def newest(out, E, limit=100):
    """Newly catalogued laws, and headlines that name the rundown's place or,
    for a country or law-name search, carry a decision word. Newest first."""
    by_id = {e["id"]: e for e in E}
    rows = []
    for i, r in out["entries"].items():
        e = by_id[i]
        for n in r["news"]:
            names_place = n[3] if len(n) > 3 else None
            words = n[4] if len(n) > 4 else []
            if names_place is True or (names_place is None and words):
                rows.append([n[0][:4] + "-" + n[0][4:6] + "-" + n[0][6:8], "press", e["jur"], e["law"][:140], n[1], n[2], words, e.get("iso3") or ""])
        for name, year, url in r["laws"]:
            rows.append([out["generated"], "law naming a written-up law", e["jur"], e["law"][:140], name, url, [], e.get("iso3") or ""])
    for a in out["added"]:
        rows.append([a["seen"], "law not written up", a["jur"], "", a["law"], a["url"], [], a["iso3"]])
    rows.sort(key=lambda r: r[0], reverse=True)
    return rows[:limit]


def write_feed(path, rows, generated):
    stamp = lambda day: day + "T00:00:00Z"
    items = []
    for day, kind, jur, law, title, url, words, iso in rows:
        about = (jur + ": " + law) if law else jur
        items.append("<entry><title>" + escape(jur + " — " + title) + "</title><link href=\"" + escape(url or "", {'"': "&quot;"}) + "\"/>"
                     "<id>" + escape(url or (jur + title)) + "</id><updated>" + stamp(day) + "</updated><category term=\"" + escape(kind, {'"': "&quot;"}) + "\"/>"
                     "<summary>" + escape(kind.capitalize() + ". Filed under " + about + ". Found by an automatic keyword search; not read or checked by anyone."
                                          + (" Words in the headline: " + ", ".join(words) + "." if words else "")) + "</summary></entry>")
    xml = ('<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom"><title>Protected and public land law: new since the rundowns were written</title>'
           '<subtitle>From the Invasion of Non-Humans map. Collected weekly by a script with no person or AI reading anything: search results, not findings.</subtitle>'
           '<link href="https://welcometoyourgalaxy.github.io/maps/invasion-of-nonhumans.html"/><link rel="self" href="https://welcometoyourgalaxy.github.io/maps/pa-laws/feed.xml"/>'
           '<id>https://welcometoyourgalaxy.github.io/maps/pa-laws/feed.xml</id><updated>' + stamp(generated) + "</updated>" + "".join(items) + "</feed>\n")
    open(path, "w", encoding="utf-8").write(xml)
