#!/usr/bin/env python3
"""Harvest the Watched Ground live wire -> ../watched_ground_wire.json

Reads wire_feeds.json. Direct feeds are filtered by a surveillance keyword gate; Google News searches
are already on subject. Items are tagged with topics, de-duplicated by title, capped, newest first.
Nothing here decides what is true: the page shows headlines as published and links to the publisher.

Each item is also given a map position where its headline allows one (wire_places.py, the same placer
the other news feeds on this site use): "ll" [lat, lon], "place", and "lvl", which says how the point
was arrived at: town, region or country named in the headline, or edition, meaning the headline names
no place and the point is the country whose Google News edition carried it. Items from the direct
feeds, and from editions whose language is spoken across many countries, get no edition point.

    pip install feedparser && python watched-ground-src/harvest_wire.py
"""
import json, re, html, sys, socket, pathlib
from datetime import datetime, timezone, timedelta
from urllib.parse import quote_plus
from concurrent.futures import ThreadPoolExecutor
try:
    import feedparser
except ImportError:
    sys.exit("pip install feedparser")

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import wire_places
# Google News edition -> country, used to settle same-name towns and as the fallback point.
# Russian (run in the Ukraine edition), Arabic (Egypt) and Chinese (Hong Kong) are left out: those
# editions carry stories from many countries, so the edition says little about where a story is.
EDITION = {"US": "USA", "GB": "GBR", "IN": "IND", "MX": "MEX", "ES": "ESP", "FR": "FRA", "DE": "DEU", "BR": "BRA",
           "IT": "ITA", "JP": "JPN", "KR": "KOR", "TR": "TUR", "ID": "IDN"}
# words that are a number or a common noun in one language and a city in another
LANG_STOP = {"id": {"lima", "dua", "tiga"}, "en": {"flock", "ring", "meta"}}

def locate(item, edition):
    t = item["title"]
    for w in LANG_STOP.get(item["lang"], ()):
        t = re.sub(r"\b%s\b" % w, "\u0001" * len(w), t, flags=re.I)
    try:
        p = wire_places.place(t, "", edition, item["source"], item["lang"])   # the headline only
    except Exception:
        p = None
    if p and p.get("ll"):
        item["ll"] = [round(p["ll"][0], 3), round(p["ll"][1], 3)]; item["place"] = p["place"]; item["lvl"] = p["level"]
    return item
OUT = HERE.parent / "watched_ground_wire.json"
MAX_AGE_DAYS, MAX_ITEMS, PER_SOURCE = 45, 600, 40
UA = "watched-ground-wire/1.0 (+https://welcometoyourgalaxy.com)"
socket.setdefaulttimeout(30)

# topic -> terms (lower case; substring match, so stems cover plurals and several languages)
TOPICS = {
 "Face recognition": ["facial recognition", "face recognition", "face-scan", "face scan", "reconocimiento facial", "reconnaissance faciale", "gesichtserkennung", "reconhecimento facial", "riconoscimento facciale", "распознавани", "顔認証", "人脸识别", "안면인식", "yüz tanıma", "pengenalan wajah", "التعرف على الوج", "clearview", "mobile fortify"],
 "Plate readers": ["license plate", "licence plate", "plate reader", "alpr", "anpr", "flock", "lectores de placas", "kennzeichen"],
 "Drones and aircraft": ["drone", "dron ", "drones", "drohne", "uav", "aerial surveillance", "spy plane", "balloon", "беспилот", "ドローン", "无人机"],
 "Cameras": ["cctv", "surveillance camera", "video surveillance", "videovigilancia", "vidéosurveillance", "videoüberwachung", "videosorveglianza", "видеонаблюд", "監視カメラ", "监控", "doorbell", "ring ", "body camera", "bodycam", "mobese"],
 "Spyware and phones": ["spyware", "pegasus", "paragon", "graphite", "predator", "cellebrite", "stingray", "cell-site", "imsi", "phone hacking", "staatstrojaner", "logiciel espion", "programa espía", "software espião", "шпионск", "スパイウェア", "间谍软件", "스파이웨어", "casus yazılım", "برامج تجسس", "wiretap", "penyadapan"],
 "Data and AI": ["data broker", "location data", "palantir", "predictive policing", "algorithm", "artificial intelligence", " ai ", "ai-powered", "biometric", "biométr", "biometr", "aadhaar", "digital id", "social media monitoring", "fusion center", "real-time crime"],
 "Body and brain": ["gait recognition", "wi-fi sensing", "wifi sensing", "through walls", "heartbeat", "brain-computer", "neural data", "emotion recognition", "iris scan", "dna"],
 "Law and courts": ["court", "ruling", "lawsuit", "warrant", "fourth amendment", "section 702", "fisa", "ban ", "bill ", "regulation", "tribunal", "gericht", "裁判", "法院", "суд"],
}
GATE = sorted({t for ts in TOPICS.values() for t in ts if t not in (" ai ", "algorithm", "court", "ruling", "lawsuit", "warrant", "ban ", "bill ", "regulation", "tribunal", "gericht", "裁判", "法院", "суд", "dna", "ring ", "artificial intelligence", "balloon", "predator", "graphite", "drone", "drones", "dron ", "drohne", "uav", "flock", "ドローン", "无人机", "беспилот")}
              | {"surveillance", "surveil", "vigilancia", "vigilância", "überwachung", "sorveglianza", "слежк", "監視", "监视", "감시", "gözetim", "pengawasan", "مراقبة", "निगरानी", "police drone", "drone as first responder", "flock safety"})

# "surveillance" in the sense of disease, markets, food, weather or sport: not this wire's subject
NOISE = ["sanitaria", "epidemiol", "epidémiol", "disease surveillance", "health surveillance", "dengue", "influenza", "gripe", "vacun", "vaccin", "market surveillance",
         "vigilancia de la salud", "vigilância sanit", "vigilância em saúde", "sorveglianza sanitaria", "sous surveillance médicale", "météo", "weather", "volcan", "glucose",
         "pharmacovigil", "farmacovigil", "wildfire", "incendi", "seguridad privada", "vigilante de seguridad", "blood pressure", "cancer", "covid", "bird flu", "avian", "aviar"]

def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()

def when(e):
    for k in ("published_parsed", "updated_parsed"):
        t = e.get(k)
        if t:
            try: return datetime(*t[:6], tzinfo=timezone.utc)
            except Exception: pass
    return None

def topics(text):
    t = " " + text.lower() + " "
    return [k for k, terms in TOPICS.items() if any(x in t for x in terms)]

DRONE = ["drone", "dron ", "drones", "droni", "drohne", "uav", "unmanned aerial", "quadcopter", "беспилот", "дрон", "مسير", "درون", "ドローン", "无人机", "드론", "iha", "i̇ha", "siha", "nirawak", "ड्रोन"]

def read_feed(name, url, lang, gate, edition="", drone=False):
    out = []
    try:
        d = feedparser.parse(url, agent=UA)
    except Exception as ex:
        print("  fail", name, ex); return out
    cutoff = datetime.now(timezone.utc) - timedelta(days=MAX_AGE_DAYS)
    for e in d.entries[:120]:
        title = clean(e.get("title")); link = e.get("link") or ""
        dt = when(e)
        if not title or not link.startswith("http") or not dt or dt < cutoff or dt > datetime.now(timezone.utc) + timedelta(days=1):
            continue
        text = title + " " + clean(e.get("summary"))[:400]
        low = " " + text.lower() + " "
        if drone:
            if not any(g in low for g in DRONE):
                continue
        elif not any(g in low for g in GATE) or any(x in low for x in NOISE):
            continue
        src = name
        if not gate:  # Google News: publisher is in <source> and at the end of the title
            s = e.get("source") or {}
            src = clean(s.get("title") if hasattr(s, "get") else "") or name
            if src and title.endswith(" - " + src): title = title[: -len(src) - 3]
        tp = topics(text)
        if drone:
            tp = ["Drones and aircraft"]
        elif not tp or tp == ["Law and courts"]:
            continue   # names no surveillance technology: leave it out
        out.append(locate({"title": title[:240], "link": link, "date": dt.strftime("%Y-%m-%dT%H:%M:%SZ"), "source": src[:80], "lang": lang.split("-")[0], "topics": tp}, edition))
        if len(out) >= PER_SOURCE: break
    print("  %3d  %s" % (len(out), name))
    return out

def gnews(hl, gl, q):
    ghl, ceid = {("es", "MX"): ("es-419", "MX:es-419"), ("pt-BR", "BR"): ("pt-BR", "BR:pt-419"), ("zh-CN", "HK"): ("zh-CN", "HK:zh-Hans"),
                 ("en", "IN"): ("en-IN", "IN:en"), ("en", "GB"): ("en-GB", "GB:en"), ("en", "US"): ("en-US", "US:en")}.get((hl, gl), (hl, "%s:%s" % (gl, hl)))
    return "https://news.google.com/rss/search?q=%s+when:14d&hl=%s&gl=%s&ceid=%s" % (quote_plus(q), ghl, gl, ceid)

def dedupe(items, cap):
    seen, uniq = set(), []
    for it in sorted(items, key=lambda x: x["date"], reverse=True):
        k = re.sub(r"\W+", "", it["title"].lower())[:70]
        if k in seen or it["link"] in seen: continue
        seen.add(k); seen.add(it["link"]); uniq.append(it)
    return uniq[:cap]

def main():
    cfg = json.loads((HERE / "wire_feeds.json").read_text(encoding="utf8"))
    jobs = [(n, u, l, True, "") for n, u, l in cfg["feeds"]]
    for hl, gl, q in cfg["searches"]:
        # Google News edition codes are irregular; these are the ones that differ from "<gl>:<language>"
        ghl, ceid = {("es", "MX"): ("es-419", "MX:es-419"), ("pt-BR", "BR"): ("pt-BR", "BR:pt-419"), ("zh-CN", "HK"): ("zh-CN", "HK:zh-Hans"),
                     ("en", "IN"): ("en-IN", "IN:en"), ("en", "GB"): ("en-GB", "GB:en"), ("en", "US"): ("en-US", "US:en")}.get((hl, gl), (hl, "%s:%s" % (gl, hl)))
        url = "https://news.google.com/rss/search?q=%s+when:14d&hl=%s&gl=%s&ceid=%s" % (quote_plus(q), ghl, gl, ceid)
        jobs.append(("Google News %s-%s" % (hl, gl), url, hl, False, EDITION.get(gl, "")))
    items = []
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(lambda j: read_feed(*j), jobs): items += r
    uniq = dedupe(items, MAX_ITEMS)
    # the separate drone-news stream: any drone story, placed by its headline
    djobs = [("Google News drones %s-%s" % (hl, gl), gnews(hl, gl, q), hl, False, EDITION.get(gl, ""), True) for hl, gl, q in cfg.get("drone_searches", [])]
    djobs += [(n + " (drones)", u, l, True, "", True) for n, u, l in cfg["feeds"] if "drone" in n.lower() or "dronexl" in u]
    ditems = []
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(lambda j: read_feed(*j), djobs): ditems += r
    drones = dedupe(ditems, 500)
    if len(uniq) < 5 and OUT.exists():
        sys.exit("only %d items harvested; keeping the previous file" % len(uniq))
    OUT.write_text(json.dumps({"updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "days": MAX_AGE_DAYS, "items": uniq, "drones": drones}, ensure_ascii=False, indent=0), encoding="utf8")
    print("wrote", OUT, len(uniq), "items,", sum(1 for i in uniq if i.get("ll")), "with a map position;", len(drones), "drone stories,", sum(1 for i in drones if i.get("ll")), "placed")

if __name__ == "__main__":
    main()
