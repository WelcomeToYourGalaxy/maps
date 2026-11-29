#!/usr/bin/env python3
"""Harvest the live news wire for the No War Declared map (us_interventions.html).

Modelled on the Secret Society Infiltration Map harvester in this repository: Google
News country editions are read with a query set written in each edition's language,
every headline passes a subject gate, is tagged with the country it is about, and the
result is merged into an archive.

Output, ../us_interventions_wire.json, is a flat list the page reads directly:

    [{"title": str,     # headline, without the trailing " - Publisher"
      "link":  str,     # URL
      "date":  str,     # ISO 8601 UTC
      "source": str,    # publication
      "iso":   str,     # ISO3 of the country the headline is about, "" if none found
      "country": str,   # display name for iso
      "region": str,    # region of that country
      "lang":  str,     # language of the edition it came from
      "pub":   str,     # ISO3 of the Google News edition (where it was published)
      "pubregion": str, # region of that edition
      "sig":   int}]    # how strongly the headline matched, 1 to 10

Nothing here decides what is true. It collects headlines on one subject: American
armed forces and the CIA acting in other countries.

    python us-interventions-src/harvest_wire.py            # harvest
    python us-interventions-src/harvest_wire.py --selftest # gate and tag samples only
"""
import json, re, html, hashlib, sys, time, socket, random, os
from datetime import datetime, timezone, timedelta
from urllib.parse import quote_plus, urlparse
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "us_interventions_wire.json")
MAX_AGE_DAYS = 90
MAX_ITEMS = 2500
WORKERS = 8
UA = "no-war-declared-wire/1.0 (+https://welcometoyourgalaxy.com)"
socket.setdefaulttimeout(30)

_LAT = "a-zà-öø-ÿ"


def _rx(terms):
    """Latin terms match on word boundaries; other scripts match as substrings."""
    lat, other = [], []
    for t in terms:
        t = t.lower()
        (lat if re.search(r"[a-zà-öø-ÿ]", t) else other).append(re.escape(t))
    parts = []
    if lat:
        parts.append(r"(?<![%s])(?:%s)(?![%s])" % (_LAT, "|".join(sorted(lat, key=len, reverse=True)), _LAT))
    if other:
        parts.append(r"(?:%s)" % "|".join(sorted(other, key=len, reverse=True)))
    return re.compile("|".join(parts), re.I | re.U)


# --- 1. terms that are on subject by themselves ------------------------------
STRONG = [
    "cia", "pentagon", "centcom", "africom", "southcom", "us military", "u.s. military",
    "us forces", "u.s. forces", "american forces", "us troops", "u.s. troops", "american troops",
    "us airstrike", "us airstrikes", "u.s. airstrike", "u.s. airstrikes", "us strike", "us strikes",
    "u.s. strike", "u.s. strikes", "american airstrike", "us drone", "u.s. drone", "us navy",
    "u.s. navy", "us warship", "us warships", "covert action", "covert operation",
    "covert operations", "regime change", "us-backed coup", "extraordinary rendition",
    # Spanish, Portuguese, French, Italian, German, Dutch, Polish, Swedish, Greek
    "pentágono", "ejército de estados unidos", "fuerzas estadounidenses", "tropas estadounidenses",
    "militares estadounidenses", "operación encubierta", "cambio de régimen",
    "forças americanas", "militares dos eua", "tropas americanas", "operação secreta", "mudança de regime",
    "pentagone", "armée américaine", "forces américaines", "troupes américaines", "frappe américaine",
    "frappes américaines", "opération secrète", "changement de régime",
    "pentagono", "forze americane", "esercito americano", "truppe americane", "militari statunitensi",
    "raid americano", "operazione segreta", "cambio di regime",
    "us-militär", "us-streitkräfte", "us-truppen", "us-armee", "us-luftangriff", "us-angriff",
    "geheimoperation", "regimewechsel", "amerikaanse leger", "amerikaanse troepen",
    "amerikaanse luchtaanval", "wojsko usa", "siły amerykańskie", "amerykański nalot",
    "amerikansk militär", "amerikanska styrkor", "πεντάγωνο", "αμερικανικές δυνάμεις",
    # Russian, Ukrainian, Turkish
    "цру", "пентагон", "армия сша", "войска сша", "американские военные", "удар сша", "удары сша",
    "смена режима", "армія сша", "війська сша", "американські військові",
    "abd ordusu", "abd güçleri", "abd askerleri", "abd hava saldırısı", "gizli operasyon",
    # Arabic, Persian, Hebrew, Urdu
    "البنتاغون", "الجيش الأمريكي", "الجيش الأميركي", "القوات الأمريكية", "القوات الأميركية",
    "غارة أمريكية", "غارة أميركية", "ضربة أمريكية", "ضربة أميركية", "المخابرات المركزية",
    "الاستخبارات الأمريكية", "سي آي إيه", "ارتش آمریکا", "نیروهای آمریکایی", "پنتاگون",
    "הפנטגון", "כוחות אמריקאיים", "הצבא האמריקאי", "צבא ארצות הברית", "امریکی فوج", "امریکی افواج", "پینٹاگون", "سی آئی اے",
    # Hindi, Bengali, Indonesian, Vietnamese, Thai, Swahili
    "अमेरिकी सेना", "अमेरिकी सैनिक", "पेंटागन", "सीआईए", "মার্কিন সেনা", "মার্কিন বাহিনী",
    "পেন্টাগন", "সিআইএ", "militer as", "pasukan as", "tentara as", "serangan udara as",
    "quân đội mỹ", "lực lượng mỹ", "lầu năm góc", "กองทัพสหรัฐ", "ทหารสหรัฐ", "เพนตากอน",
    "ซีไอเอ", "jeshi la marekani", "wanajeshi wa marekani",
    # Chinese, Japanese, Korean
    "美军", "美軍", "五角大楼", "五角大廈", "中情局", "中央情报局", "中央情報局", "美国军方",
    "米軍", "国防総省", "ペンタゴン", "미군", "펜타곤", "중앙정보국",
]

# --- 2. otherwise: an American actor and a military or covert act -------------
US = [
    "american", "americans", "washington", "white house", "united states", "trump",
    "estados unidos", "ee.uu.", "eeuu", "estadounidense", "estadounidenses", "eua", "americano",
    "americana", "états-unis", "etats-unis", "américain", "américaine", "américains", "stati uniti",
    "statunitense", "usa", "amerikanisch", "amerikanische", "amerikaanse", "amerykański",
    "amerikansk", "abd", "сша", "американск", "أمريك", "أميرك", "واشنطن", "آمریکا", "امریکا",
    "امریکی", "ארה\"ב", "אמריקאי", "अमेरिका", "अमेरिकी", "মার্কিন", "marekani", "mỹ", "สหรัฐ",
    "美国", "美國", "米国", "アメリカ", "미국",
]
ACT = [
    "airstrike", "airstrikes", "air strike", "air strikes", "strike", "strikes", "drone", "drones",
    "bombing", "bombs", "bombed", "missile", "missiles", "raid", "invasion", "invade", "intervention",
    "blockade", "coup", "troops", "warship", "warships", "special forces", "assassination", "rendition",
    "bombardea", "bombardeó", "bombardean", "ataca", "atacan", "atacó", "invade", "invadió",
    "bombardeia", "bombardeou", "atacou", "bombarde", "bombardent", "attaque", "attaquent",
    "bombarda", "attacca", "colpisce", "bombardiert", "angegriffen", "greift",
    "ataque", "ataques", "bombardeo", "bombardeos", "dron", "drones", "invasión", "intervención",
    "bloqueo", "golpe", "tropas", "bombardeio", "invasão", "intervenção", "bloqueio",
    "frappe", "frappes", "bombardement", "blocus", "coup d'état", "troupes", "attacco", "bombardamento",
    "invasione", "intervento", "golpe", "truppe", "luftangriff", "angriff", "drohne", "bombardierung",
    "putsch", "truppen", "luchtaanval", "staatsgreep", "nalot", "inwazja", "zamach", "flygattack",
    "kupp", "επιδρομή", "βομβαρδισμός", "εισβολή", "πραξικόπημα",
    "удар", "авиаудар", "беспилотник", "бомбардировк", "вторжени", "интервенци", "блокад", "переворот",
    "авіаудар", "безпілотник", "бомбардуванн", "вторгненн",
    "hava saldırısı", "saldırı", "bombardıman", "işgal", "müdahale", "darbe",
    "غارة", "غارات", "ضربة", "ضربات", "قصف", "مسيرة", "غزو", "تدخل", "حصار", "انقلاب", "اغتيال",
    "حمله", "پهپاد", "بمباران", "تهاجم", "مداخله", "کودتا", "תקיפה", "הפצצה", "פלישה", "הפיכה",
    "حملہ", "ڈرون", "بمباری", "مداخلت", "हमला", "हमले", "ड्रोन", "बमबारी", "आक्रमण", "हस्तक्षेप",
    "तख्तापलट", "হামলা", "ড্রোন", "আগ্রাসন", "হস্তক্ষেপ", "অভ্যুত্থান",
    "serangan", "pengeboman", "invasi", "intervensi", "kudeta", "không kích", "tấn công", "ném bom",
    "xâm lược", "can thiệp", "đảo chính", "โจมตี", "โดรน", "ทิ้งระเบิด", "รุกราน", "แทรกแซง",
    "รัฐประหาร", "shambulio", "mashambulizi", "uvamizi", "mapinduzi",
    "空袭", "空襲", "袭击", "襲擊", "无人机", "無人機", "轰炸", "轟炸", "入侵", "干预", "干預", "政变",
    "政變", "秘密行动", "秘密行動", "空爆", "攻撃", "ドローン", "爆撃", "侵攻", "軍事介入", "クーデター",
    "秘密工作", "공습", "공격", "드론", "폭격", "침공", "군사개입", "쿠데타", "비밀공작",
]

# --- 3. what never belongs here ------------------------------------------------
VETO = [
    "culinary institute", "internal auditor", "box office", "netflix", "trailer", "video game",
    "tv series", "season finale", "movie review", "film review", "strikeout", "strikeouts",
    "writers strike", "labor strike", "labour strike", "strike vote", "union strike", "on strike",
    "nurses strike", "teachers strike", "nfl", "nba", "mlb", "premier league", "world cup",
    "lightning strike", "lightning strikes", "huelga", "grève", "streik", "sciopero",
]

RX_STRONG, RX_US, RX_ACT, RX_VETO = _rx(STRONG), _rx(US), _rx(ACT), _rx(VETO)
NEED_PLACE = {"en", "es", "pt", "fr", "de", "it", "nl", "sv", "id"}
RX_COVERT = _rx(["covert action", "covert operation", "covert operations", "regime change", "us-backed coup",
                 "extraordinary rendition", "operación encubierta", "cambio de régimen", "operação secreta",
                 "mudança de regime", "opération secrète", "changement de régime", "operazione segreta",
                 "cambio di regime", "geheimoperation", "regimewechsel"])
RX_US_CAPS = re.compile(r"(?<![A-Za-z])U\.?S\.?(?![A-Za-z])")     # "US", "U.S." but not "us"


def clean(t):
    t = html.unescape(t or "")
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def gate(title):
    """Return sig, 0 meaning the headline is off subject. Headline only: Google News
    summaries repeat the headline, and body text is not available."""
    low = title.lower()
    if RX_VETO.search(low):
        return 0
    strong = len({m.group(0).lower() for m in RX_STRONG.finditer(low)})
    us = bool(RX_US.search(low)) or bool(RX_US_CAPS.search(title))
    act = len({m.group(0).lower() for m in RX_ACT.finditer(low)})
    if strong:
        return min(10, 4 + 2 * strong + (1 if act else 0) + (1 if us else 0))
    if us and act:
        return min(10, 2 + act)
    return 0


# ------------------------------------------------------------- geo tagging ----
_GEO = json.load(open(os.path.join(HERE, "geo.json"), encoding="utf-8"))
COUNTRIES, ALIASES = _GEO["countries"], _GEO["aliases"]       # the United States is left out on purpose
_NAME_RX = {iso: _rx([v[0]]) for iso, v in COUNTRIES.items() if len(v[0]) > 3}
_ALIAS_RX = {a: _rx([a]) for a in ALIASES}


def geotag(text):
    """The foreign country a headline is about. Longest match wins, and a formal
    country name outranks a demonym or a city. The United States is never returned:
    nearly every headline on this wire names it."""
    low = " " + text.lower() + " "
    best, best_len = "", 0
    for iso, rx in _NAME_RX.items():
        if rx.search(low):
            n = len(COUNTRIES[iso][0]) + 5
            if n > best_len:
                best, best_len = iso, n
    for alias, rx in _ALIAS_RX.items():
        if len(alias) > best_len and rx.search(low):
            best, best_len = ALIASES[alias], len(alias)
    return best


def gnews(q, hl, gl, ceid):
    return ("https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s"
            % (quote_plus(q + " when:14d"), hl, gl, ceid))


def fetch(url, tries=2):
    import feedparser
    last = None
    for _ in range(tries):
        try:
            d = feedparser.parse(url, agent=UA)
            if getattr(d, "entries", None):
                return d
            last = "empty"
        except Exception as e:
            last = str(e)[:90]
        time.sleep(1.5 + random.random() * 1.5)
    return last


def make_item(title, link, source, dt, lang, pub):
    m = re.search(r"\s+-\s+([^-]{2,60})$", title)
    if m:
        source = source or m.group(1).strip()
        title = title[: m.start()].strip()
    sig = gate(title)
    if not sig:
        return None
    iso = geotag(title)
    # In languages whose place names are matched well, a headline that names no
    # foreign country is usually about procurement, budgets or home politics.
    if not iso and lang in NEED_PLACE and not RX_COVERT.search(title.lower()):
        return None
    cname, region = COUNTRIES.get(iso, ("", ""))
    return {"title": title[:300], "link": link,
            "date": dt.astimezone(timezone.utc).isoformat().replace("+00:00", "Z"),
            "source": source or urlparse(link).netloc, "iso": iso, "country": cname,
            "region": region, "lang": lang, "pub": pub,
            "pubregion": COUNTRIES.get(pub, ("", "Americas" if pub == "USA" else ""))[1], "sig": sig, "v": 2}


def read_source(src):
    d = fetch(src["url"])
    if not hasattr(d, "entries"):
        return src["name"], [], "unreachable (%s)" % d
    out, off = [], 0
    for e in d.entries:
        title, link = clean(getattr(e, "title", "")), getattr(e, "link", "") or ""
        if not title or not link:
            continue
        source = clean(e.source.title) if getattr(e, "source", None) and getattr(e.source, "title", None) else ""
        t = getattr(e, "published_parsed", None) or getattr(e, "updated_parsed", None)
        dt = datetime(*t[:6], tzinfo=timezone.utc) if t else datetime.now(timezone.utc)
        if datetime.now(timezone.utc) - dt > timedelta(days=MAX_AGE_DAYS):
            continue
        it = make_item(title, link, source, dt, src["lang"], src["iso"])
        if it:
            out.append(it)
        else:
            off += 1
    return src["name"], out, "%d kept, %d off subject" % (len(out), off)


def build_sources(cfg):
    qs, out = cfg["query_sets"], []
    for ed in cfg["editions"]:
        lang = ed["lang"]
        for i, q in enumerate(qs.get(lang, [])):
            out.append({"name": "GN %s/%s #%d" % (ed["gl"], lang, i + 1),
                        "url": gnews(q, ed["hl"], ed["gl"], ed["ceid"]),
                        "lang": "zh" if lang == "zh-tw" else lang, "iso": ed["iso"]})
    return out


def dedupe(items):
    seen = {}
    for it in sorted(items, key=lambda x: (-x["sig"], x["date"])):
        u = urlparse(it["link"])
        norm = re.sub(r"[\W_]+", " ", it["title"].lower(), flags=re.U).strip()[:110]
        keys = [hashlib.sha1(norm.encode("utf-8")).hexdigest(), (u.netloc + u.path).lower()]
        if any(k in seen for k in keys):
            continue
        for k in keys:
            seen[k] = it
    return list({id(v): v for v in seen.values()}.values())


def selftest():
    samples = [
        ("US airstrike kills 12 in Somalia, AFRICOM says - Reuters", "en", "SOM"),
        ("Pentagon confirms strikes on boats off Venezuela", "en", "VEN"),
        ("Declassified files show CIA plot against Cuba's Castro", "en", "CUB"),
        ("Nurses strike enters second week in Minnesota", "en", None),
        ("Yankees pitcher records ten strikeouts", "en", None),
        ("Let us talk about the strike in the port", "en", None),
        ("EE.UU. bombardea posiciones en Yemen", "es", "YEM"),
        ("L'armée américaine frappe en Syrie", "fr", "SYR"),
        ("Удар США по Ирану: что известно", "ru", "IRN"),
        ("الجيش الأمريكي يعلن تنفيذ غارة في اليمن", "ar", "YEM"),
        ("美军空袭叙利亚目标", "zh", "SYR"),
        ("米軍、イエメンを空爆", "ja", "YEM"),
        ("미군, 이라크 공습", "ko", "IRQ"),
        ("CIA: Culinary Institute of America opens new campus", "en", None),
    ]
    bad = 0
    for title, lang, want in samples:
        it = make_item(title, "https://example.org/x", "", datetime.now(timezone.utc), lang, "USA")
        got = it["iso"] if it else None
        ok = (got == want) if want else (it is None)
        bad += not ok
        print("%s  %-4s sig=%-2s iso=%-4s %s" % ("ok " if ok else "BAD", lang, it["sig"] if it else 0, got, title[:60]))
    sys.exit(1 if bad else 0)


def main():
    cfg = json.load(open(os.path.join(HERE, "wire_feeds.json"), encoding="utf-8"))
    sources = build_sources(cfg)
    print("reading %d sources with %d workers\n" % (len(sources), WORKERS))
    items, report = [], []
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        for name, got, note in ex.map(read_source, sources):
            items += got
            report.append((name, len(got), note))
    # merge with the archive, so one failed run cannot empty the wire
    try:
        old = json.load(open(OUT, encoding="utf-8"))
    except Exception:
        old = []
    cut = (datetime.now(timezone.utc) - timedelta(days=MAX_AGE_DAYS)).isoformat()
    old = [o for o in old if isinstance(o, dict) and o.get("date", "") >= cut[:19]]
    regated = []
    for o in old:
        if o.get("v") == 2:
            regated.append(o); continue
        it = make_item(o["title"], o["link"], o.get("source", ""), datetime.fromisoformat(o["date"].replace("Z", "+00:00")), o.get("lang", "en"), o.get("pub", ""))
        if it:
            regated.append(it)
    old = regated
    out = sorted(dedupe(items + old), key=lambda x: x["date"], reverse=True)[:MAX_ITEMS]
    if not items and old:
        print("nothing fetched; keeping the archive of %d items" % len(old))
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)

    for name, n, note in sorted(report, key=lambda r: -r[1]):
        print("  %-18s %s" % (name, note))
    dead = [r for r in report if "unreachable" in r[2]]
    if dead:
        print("\nunreachable this run:")
        for name, _n, note in dead:
            print("  %-18s %s" % (name, note))
    langs = {}
    for i in out:
        langs[i["lang"]] = langs.get(i["lang"], 0) + 1
    print("\n%d new, %d in the wire (%d tagged with a country, %d countries, %d languages)"
          % (len(items), len(out), sum(1 for i in out if i["iso"]), len({i["iso"] for i in out if i["iso"]}), len(langs)))
    print("languages: " + ", ".join("%s %d" % kv for kv in sorted(langs.items(), key=lambda kv: -kv[1])))


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
