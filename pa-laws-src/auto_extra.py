#!/usr/bin/env python3
"""Helpers for auto_update.py: searches in the country's own language, words
that suggest a decision, archived copies of failing links, and the feed.
No person and no AI is involved in any of it."""
import datetime, email.utils, json, re, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

UA = "Mozilla/5.0 (pa-laws-auto; github.com/WelcomeToYourGalaxy/maps)"

# ---- 1. the press in the country's own language (Google News editions) ----
# Each language: Google's language code, the edition suffix, the words for a
# kind of protected place, and the words for a legal act. The edition is asked
# for the rundown's own country (gl=), so a country search is not answered
# with another country's news in the same language.
LANGS = {
    "es": ("es-419", "es-419", '("parque nacional" OR "área protegida" OR "áreas protegidas" OR "reserva natural" OR "reserva forestal" OR "tierras públicas")',
           '(ley OR decreto OR "proyecto de ley" OR tribunal OR corte OR minería OR deroga OR concesión)'),
    "pt": ("pt-BR", "pt-419", '("parque nacional" OR "unidade de conservação" OR "área protegida" OR "reserva natural" OR "terra indígena" OR "terras públicas")',
           '(lei OR decreto OR "projeto de lei" OR tribunal OR STF OR mineração OR revoga OR concessão)'),
    "fr": ("fr", "fr", '("parc national" OR "aire protégée" OR "aires protégées" OR "réserve naturelle" OR "forêt classée" OR "domaine public")',
           '(loi OR décret OR "projet de loi" OR tribunal OR "Conseil d\'État" OR minier OR abroge OR déclassement)'),
    "de": ("de", "de", '(Nationalpark OR Naturschutzgebiet OR Schutzgebiet OR Biosphärenreservat OR Staatswald)',
           '(Gesetz OR Verordnung OR Gesetzentwurf OR Gericht OR Urteil OR Bergbau OR Klage)'),
    "it": ("it", "it", '("parco nazionale" OR "area protetta" OR "aree protette" OR "riserva naturale" OR demanio)',
           '(legge OR decreto OR "disegno di legge" OR tribunale OR TAR OR sentenza OR cava)'),
    "id": ("id", "id", '("taman nasional" OR "kawasan konservasi" OR "hutan lindung" OR "cagar alam" OR "kawasan hutan")',
           '(undang-undang OR peraturan OR RUU OR pengadilan OR "Mahkamah Konstitusi" OR tambang OR gugatan)'),
    "nl": ("nl", "nl", '("nationaal park" OR natuurgebied OR "Natura 2000" OR "beschermd gebied")',
           '(wet OR wetsvoorstel OR rechtbank OR "Raad van State" OR vergunning OR stikstof)'),
    "pl": ("pl", "pl", '("park narodowy" OR "rezerwat przyrody" OR "obszar chroniony" OR "Lasy Państwowe")',
           '(ustawa OR projekt OR sąd OR rozporządzenie OR kopalnia OR wycinka)'),
    "sv": ("sv", "sv", '(nationalpark OR naturreservat OR "skyddat område" OR strandskydd)', '(lag OR proposition OR domstol OR gruva OR upphävs)'),
    "no": ("no", "no", '(nasjonalpark OR verneområde OR naturreservat OR landskapsvernområde)', '(lov OR lovforslag OR Stortinget OR domstol OR gruve OR vedtak)'),
    "da": ("da", "da", '(nationalpark OR naturnationalpark OR fredning OR "beskyttet natur")', '(lov OR lovforslag OR Folketinget OR domstol OR råstof)'),
    "fi": ("fi", "fi", '(kansallispuisto OR luonnonsuojelualue OR suojelualue)', '(laki OR lakiesitys OR "hallituksen esitys" OR tuomioistuin OR kaivos)'),
    "tr": ("tr", "tr", '("milli park" OR "korunan alan" OR "tabiat parkı" OR "orman alanı")', '(kanun OR yasa OR "kanun teklifi" OR mahkeme OR Danıştay OR maden OR iptal)'),
    "vi": ("vi", "vi", '("vườn quốc gia" OR "khu bảo tồn" OR "rừng đặc dụng" OR "rừng phòng hộ")', '(luật OR "nghị định" OR "dự thảo" OR "tòa án" OR "khai thác" OR "chuyển mục đích")'),
    "ro": ("ro", "ro", '("parc național" OR "arie protejată" OR "arii protejate" OR "rezervație naturală")', '(lege OR "proiect de lege" OR instanță OR "Curtea Constituțională" OR minerit OR defrișare)'),
    "cs": ("cs", "cs", '("národní park" OR "chráněná krajinná oblast" OR "přírodní rezervace")', '(zákon OR novela OR soud OR těžba)'),
    "hu": ("hu", "hu", '("nemzeti park" OR "védett terület" OR természetvédelmi)', '(törvény OR törvényjavaslat OR bíróság OR bánya OR rendelet)'),
    "sr": ("sr", "sr", '("nacionalni park" OR "zaštićeno područje" OR "zaštićena područja" OR "park prirode")', '(zakon OR "nacrt zakona" OR sud OR rudnik OR hidroelektrana)'),
    # added 6 December 2026. Google News was tested for each: these ten return
    # current headlines. Swahili, Urdu, Burmese, Khmer, Lao, Sinhala, Amharic,
    # Mongolian, Georgian, Armenian, Albanian and Macedonian were tested too and
    # returned nothing dated this year, so no search is made in them.
    "ms": ("ms", "ms", '("taman negara" OR "hutan simpan" OR "kawasan perlindungan" OR "rizab hidupan liar" OR "taman negeri")', '(akta OR "rang undang-undang" OR enakmen OR mahkamah OR perlombongan OR pewartaan)'),
    "sk": ("sk", "sk", '("národný park" OR "chránená krajinná oblasť" OR "chránené územie" OR "prírodná rezervácia")', '(zákon OR novela OR súd OR ťažba OR vyhláška)'),
    "sl": ("sl", "sl", '("narodni park" OR "zavarovano območje" OR "krajinski park" OR "naravni rezervat")', '(zakon OR "predlog zakona" OR sodišče OR uredba)'),
    "lt": ("lt", "lt", '("nacionalinis parkas" OR "saugoma teritorija" OR "saugomos teritorijos" OR "regioninis parkas" OR draustinis)', '(įstatymas OR projektas OR teismas OR Seimas)'),
    "lv": ("lv", "lv", '("nacionālais parks" OR "aizsargājamā teritorija" OR "dabas liegums" OR "dabas parks")', '(likums OR likumprojekts OR tiesa OR Saeima)'),
    "et": ("et", "et", '(rahvuspark OR looduskaitseala OR kaitseala OR maastikukaitseala)', '(seadus OR eelnõu OR kohus OR Riigikogu)'),
    "is": ("is", "is", '(þjóðgarður OR friðland OR "friðlýst svæði" OR náttúruvernd)', '(lög OR frumvarp OR dómstóll OR Alþingi OR virkjun)'),
    # written in other scripts: a place rundown is searched by the place's
    # name in that language, taken from Wikidata (place_names below)
    "ru": ("ru", "ru", '("национальный парк" OR заповедник OR заказник OR ООПТ OR "охраняемые территории")', '(закон OR законопроект OR постановление OR суд OR добыча OR отмена)'),
    "uk": ("uk", "uk", '("національний парк" OR заповідник OR заказник OR "природно-заповідний фонд")', '(закон OR законопроект OR постанова OR суд OR видобуток OR скасування)'),
    "bg": ("bg", "bg", '("национален парк" OR "защитена територия" OR "защитени територии" OR резерват)', '(закон OR законопроект OR съд OR добив)'),
    "el": ("el", "el", '("εθνικό πάρκο" OR "προστατευόμενη περιοχή" OR "προστατευόμενες περιοχές" OR Natura)', '(νόμος OR νομοσχέδιο OR ΣτΕ OR δικαστήριο OR εξόρυξη)'),
    "ar": ("ar", "ar", '("محمية طبيعية" OR "المحميات الطبيعية" OR "حديقة وطنية" OR "منتزه وطني" OR "أراضي الدولة")', '(قانون OR مرسوم OR "مشروع قانون" OR محكمة OR تعدين OR إلغاء)'),
    "he": ("he", "he", '("שמורת טבע" OR "גן לאומי" OR "שמורות טבע" OR "שטח מוגן")', '(חוק OR "הצעת חוק" OR "בית המשפט" OR כרייה)'),
    "fa": ("fa", "fa", '("پارک ملی" OR "منطقه حفاظت شده" OR "مناطق حفاظت شده" OR "پناهگاه حیات وحش")', '(قانون OR لایحه OR دادگاه OR معدن OR مجلس)'),
    "zh-CN": ("zh-CN", "zh-Hans", '("国家公园" OR "自然保护区" OR "自然保护地" OR "生态保护红线")', '(法 OR 条例 OR 草案 OR 法院 OR 采矿 OR 撤销)'),
    "zh-TW": ("zh-TW", "zh-Hant", '("國家公園" OR "自然保留區" OR "保護區" OR "郊野公園")', '(法 OR 條例 OR 草案 OR 法院 OR 採礦 OR 撤銷)'),
    "ja": ("ja", "ja", '("国立公園" OR "自然保護区" OR "国有林" OR "保護林")', '(法 OR 法案 OR 条例 OR 裁判 OR 訴訟 OR 開発)'),
    "ko": ("ko", "ko", '("국립공원" OR "보호구역" OR "자연보호" OR "국유림")', '(법 OR 법안 OR 개정 OR 법원 OR 소송 OR 개발)'),
    "th": ("th", "th", '("อุทยานแห่งชาติ" OR "เขตรักษาพันธุ์สัตว์ป่า" OR "ป่าสงวน" OR "พื้นที่คุ้มครอง")', '(กฎหมาย OR "พระราชบัญญัติ" OR ศาล OR เหมือง OR เพิกถอน)'),
    "hi": ("hi", "hi", '("राष्ट्रीय उद्यान" OR "वन्यजीव अभयारण्य" OR "टाइगर रिजर्व" OR "संरक्षित क्षेत्र" OR "वन भूमि")', '(कानून OR विधेयक OR अधिनियम OR अदालत OR "सुप्रीम कोर्ट" OR खनन OR अधिसूचना)'),
    "bn": ("bn", "bn", '("জাতীয় উদ্যান" OR "সংরক্ষিত বন" OR "বন্যপ্রাণী অভয়ারণ্য" OR "সংরক্ষিত এলাকা")', '(আইন OR বিল OR আদালত OR হাইকোর্ট OR খনি OR প্রজ্ঞাপন)'),
    "ne": ("ne", "ne", '("राष्ट्रिय निकुञ्ज" OR "संरक्षण क्षेत्र" OR "वन्यजन्तु आरक्ष" OR "मध्यवर्ती क्षेत्र")', '(ऐन OR विधेयक OR अदालत OR नियमावली OR खानी)'),
}
OTHER_SCRIPT = {"ru", "uk", "bg", "el", "ar", "he", "fa", "zh-CN", "zh-TW", "ja", "ko", "th", "hi", "bn", "ne"}
WIKIDATA_LANG = {"zh-CN": ["zh-hans", "zh-cn", "zh"], "zh-TW": ["zh-hant", "zh-tw", "zh"]}
# ISO3: (language, ISO2 for the edition, the country's name in that language)
COUNTRY = {}
for lang, rows in {
    "es": "ARG AR Argentina|BOL BO Bolivia|CHL CL Chile|COL CO Colombia|CRI CR Costa Rica|CUB CU Cuba|DOM DO República Dominicana|ECU EC Ecuador|SLV SV El Salvador|GTM GT Guatemala|HND HN Honduras|MEX MX México|NIC NI Nicaragua|PAN PA Panamá|PRY PY Paraguay|PER PE Perú|ESP ES España|URY UY Uruguay|VEN VE Venezuela|GNQ GQ Guinea Ecuatorial|PRI PR Puerto Rico",
    "pt": "BRA BR Brasil|PRT PT Portugal|AGO AO Angola|MOZ MZ Moçambique|CPV CV Cabo Verde|GNB GW Guiné-Bissau|STP ST São Tomé e Príncipe|TLS TL Timor-Leste",
    "fr": "FRA FR France|SEN SN Sénégal|MLI ML Mali|BFA BF Burkina Faso|NER NE Niger|TCD TD Tchad|CIV CI Côte d'Ivoire|CMR CM Cameroun|GAB GA Gabon|COG CG Congo-Brazzaville|COD CD RDC|MDG MG Madagascar|BEN BJ Bénin|TGO TG Togo|GIN GN Guinée|HTI HT Haïti|DJI DJ Djibouti|COM KM Comores|MRT MR Mauritanie|TUN TN Tunisie|MAR MA Maroc|DZA DZ Algérie|LUX LU Luxembourg|MCO MC Monaco|BDI BI Burundi|CAF CF Centrafrique|PYF PF Polynésie française|NCL NC Nouvelle-Calédonie|GUF GF Guyane|MAF MF Saint-Martin",
    "de": "DEU DE Deutschland|AUT AT Österreich|CHE CH Schweiz|LIE LI Liechtenstein", "it": "ITA IT Italia", "id": "IDN ID Indonesia",
    "nl": "NLD NL Nederland|SUR SR Suriname|ABW AW Aruba|CUW CW Curaçao|SXM SX Sint Maarten", "pl": "POL PL Polska", "sv": "SWE SE Sverige", "no": "NOR NO Norge",
    "da": "DNK DK Danmark", "fi": "FIN FI Suomi", "tr": "TUR TR Türkiye", "vi": "VNM VN Việt Nam", "ro": "ROU RO România|MDA MD Moldova", "cs": "CZE CZ Česko",
    "hu": "HUN HU Magyarország", "sr": "SRB RS Srbija|HRV HR Hrvatska|BIH BA Bosna i Hercegovina|MNE ME Crna Gora",
    "ru": "RUS RU Россия|BLR BY Беларусь|KAZ KZ Казахстан|KGZ KG Кыргызстан|TJK TJ Таджикистан|UZB UZ Узбекистан|TKM TM Туркменистан",
    "uk": "UKR UA Україна", "bg": "BGR BG България", "el": "GRC GR Ελλάδα|CYP CY Κύπρος",
    "ar": "EGY EG مصر|SAU SA السعودية|ARE AE الإمارات|JOR JO الأردن|IRQ IQ العراق|SYR SY سوريا|LBN LB لبنان|LBY LY ليبيا|SDN SD السودان|YEM YE اليمن|OMN OM عُمان|KWT KW الكويت|QAT QA قطر|BHR BH البحرين|PSE PS فلسطين",
    "he": "ISR IL ישראל", "fa": "IRN IR ایران", "zh-CN": "CHN CN 中国", "zh-TW": "TWN TW 台灣|HKG HK 香港", "ja": "JPN JP 日本", "ko": "KOR KR 韓國", "th": "THA TH ไทย",
    "hi": "IND IN भारत", "bn": "BGD BD বাংলাদেশ", "ne": "NPL NP नेपाल", "ms": "MYS MY Malaysia", "sk": "SVK SK Slovensko", "sl": "SVN SI Slovenija",
    "lt": "LTU LT Lietuva", "lv": "LVA LV Latvija", "et": "EST EE Eesti", "is": "ISL IS Ísland"}.items():
    for row in rows.split("|"):
        iso3, iso2, name = row.split(" ", 2)
        COUNTRY[iso3] = (lang, iso2, name)
COUNTRY["KOR"] = ("ko", "KR", "한국")
LANG_OF = {k: v[0] for k, v in COUNTRY.items()}


def local_name(e):
    c = COUNTRY.get(e.get("iso3") or "")
    return c[2] if c else e["jur"].split(",")[-1].strip()


def edition(iso3):
    lang, iso2, _ = COUNTRY[iso3]
    hl, suffix = LANGS[lang][0], LANGS[lang][1]
    if lang == "es" and iso3 == "ESP":
        hl, suffix = "es", "es"
    if lang == "pt" and iso3 != "BRA":
        hl, suffix = "pt-PT", "pt-150"
    if iso3 == "HKG":
        hl = "zh-HK"
    return "hl=%s&gl=%s&ceid=%s:%s" % (hl, iso2, iso2, suffix)


def local_query(e, by, place_words, place_local=None):
    """(language, edition, query, the words a headline must hold to "name the
    place") for a second search in the country's own language, or None.
    Place rundowns are searched by the place's own name beside the local
    words for a legal act or a protected place; country rundowns by the
    local words and the country's local name."""
    iso3 = e.get("iso3") or ""
    lang = LANG_OF.get(iso3)
    if not lang or by == "law name":
        return None
    kinds, acts = LANGS[lang][2], LANGS[lang][3]
    if by == "place":
        if lang in OTHER_SCRIPT:
            if not place_local:          # no name in that script is known: nothing to search by
                return None
            return lang, edition(iso3), '"' + place_local + '" ' + acts[:-1] + " OR " + kinds[1:], [place_local.lower()]
        if not place_words:
            return None
        # the first distinctive word only: a second is often a region spelled the English way
        return lang, edition(iso3), '"' + place_words[0] + '" ' + acts[:-1] + " OR " + kinds[1:], place_words
    return lang, edition(iso3), kinds + " " + acts + ' "' + local_name(e) + '"', [local_name(e).lower()]


def google_news(query, ed):
    url = "https://news.google.com/rss/search?q=" + urllib.parse.quote(query + " when:30d") + "&" + ed
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in (1, 2, 3):                   # "too many requests" is asked again after a wait, twice
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                text = r.read().decode("utf-8", "replace")
            break
        except urllib.error.HTTPError as err:
            if err.code != 429 or attempt == 3:
                raise
            time.sleep(60 * attempt)
    out = []
    for it in ET.fromstring(text).iter("item"):
        d = email.utils.parsedate_to_datetime(it.findtext("pubDate")).strftime("%Y%m%d") if it.findtext("pubDate") else ""
        out.append([it.findtext("title") or "", it.findtext("link") or "", d])
    return sorted(out, key=lambda r: r[2], reverse=True)


# A place's name in another script, from Wikidata. A candidate is accepted
# only if Wikidata places it in the rundown's own country (its "country"
# statement, P17, resolves to the same ISO code), so a namesake elsewhere is
# not taken. Kept in pa-laws/place_names.json; looked up once per rundown.
def _wd(params):
    import time
    url = "https://www.wikidata.org/w/api.php?format=json&" + urllib.parse.urlencode(params)
    for attempt in (1, 2, 3):                   # Wikidata asks for a slow pace and says so with a 429
        time.sleep(1.5)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            if err.code != 429 or attempt == 3:
                raise
            time.sleep(30)


_ISO_OF = {}


def _iso3_of(qid):
    if qid not in _ISO_OF:
        c = _wd({"action": "wbgetclaims", "entity": qid, "property": "P298"}).get("claims", {}).get("P298", [])
        _ISO_OF[qid] = c[0]["mainsnak"]["datavalue"]["value"] if c and c[0]["mainsnak"].get("datavalue") else None
    return _ISO_OF[qid]


def place_name(place, iso3, lang):
    """{"q": Wikidata id, "name": label in lang} or {"none": why}."""
    codes = WIKIDATA_LANG.get(lang, [lang])
    try:
        hits = _wd({"action": "wbsearchentities", "search": place, "language": "en", "limit": 6}).get("search", [])
        for h in hits:
            ent = _wd({"action": "wbgetentities", "ids": h["id"], "props": "labels|claims", "languages": "|".join(codes + ["en"])})["entities"][h["id"]]
            countries = [c["mainsnak"]["datavalue"]["value"]["id"] for c in ent.get("claims", {}).get("P17", []) if c["mainsnak"].get("datavalue")]
            if iso3 not in [_iso3_of(q) for q in countries]:
                continue
            for code in codes:
                if code in ent.get("labels", {}):
                    return {"q": h["id"], "name": ent["labels"][code]["value"]}
            return {"none": "Wikidata has no name in this language", "q": h["id"]}
        return {"none": "no Wikidata entry of this name in this country"}
    except Exception as err:
        return {"error": str(err)[:100]}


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


# ---- 5. a saved copy of every source page, made before the page goes ----
def _save(url):
    """Asks the Internet Archive to save a page now. Returns the copy's
    address, or None; the Archive turns many such requests away."""
    try:
        req = urllib.request.Request("https://web.archive.org/save/" + url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=90) as r:
            final = r.geturl()
        return final if "/web/" in final else None
    except Exception:
        return None


def archive_all(urls, prev, today, look_n=700, save_n=40, pause=12):
    """{"saved": {url: copy}, "none": {url: day last looked}, "asked": {url: day}}.
    Each run looks up to look_n pages not yet known to have a copy (again
    after 30 days), then asks the Archive to save up to save_n of those that
    have none, oldest request first. Over the weeks every source gets a copy
    that the map can link when the page itself stops loading."""
    import concurrent.futures, time
    saved, none, asked = dict(prev.get("saved", {})), dict(prev.get("none", {})), dict(prev.get("asked", {}))
    stale = (datetime.date.fromisoformat(today) - datetime.timedelta(days=30)).isoformat()
    todo = [u for u in urls if u not in saved and none.get(u, "") <= stale][:look_n]
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for u, a in zip(todo, pool.map(archived, todo)):
            if a:
                saved[u] = a
                none.pop(u, None)
            else:
                none[u] = today
    want = sorted((u for u in urls if u not in saved), key=lambda u: asked.get(u, ""))[:save_n]
    got = 0
    for i, u in enumerate(want):
        if i:
            time.sleep(pause)
        asked[u] = today
        a = _save(u)
        if a:
            saved[u] = a
            none.pop(u, None)
            got += 1
    live = set(urls)
    return {"generated": today, "saved": {u: a for u, a in saved.items() if u in live}, "none": {u: d for u, d in none.items() if u in live},
            "asked": {u: d for u, d in asked.items() if u in live and u not in saved}}, len(todo), len(want), got
