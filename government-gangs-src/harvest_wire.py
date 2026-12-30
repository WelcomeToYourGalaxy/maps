#!/usr/bin/env python3
"""Harvest the live wire for the Government Gangs map.

    python3 government-gangs-src/harvest_wire.py     -> writes government_gangs_wire.json (repo root)

Pulls Google News search feeds in eleven languages for words that name the subject of the map
(nepotism, cronyism, patronage, clientelism, dynasties and their equivalents), keeps a headline
only when it carries one of those words together with a public office, tags it with a country,
merges it into the archive and drops anything older than KEEP_DAYS.

The output is the list the page reads:
    [{"title", "link", "date" (ISO 8601 UTC), "source", "iso", "country", "lang", "snippet", "v": 2}, ...]

Nothing here decides what is true. Headlines are leads for a reader, and none enters a record
or a figure on the map.
"""
import json, re, html, sys, os, time, random
from datetime import datetime, timezone, timedelta
from urllib.parse import quote_plus
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'government_gangs_wire.json')
KEEP_DAYS, CAP = 60, 900

OFFICE_EN = '(minister OR president OR governor OR mayor OR senator OR MP OR cabinet OR appointed OR appointment)'
QUERIES = {
    'en': ['(nepotism OR cronyism OR "political patronage" OR "jobs for the boys" OR "jobs for mates") ' + OFFICE_EN,
           '("appoints son" OR "appoints daughter" OR "appoints brother" OR "appoints wife" OR "appointed his son" OR "appointed his brother" OR "appointed her son" OR "son-in-law" OR "brother-in-law") (minister OR president OR governor OR cabinet)',
           '("political dynasty" OR "political dynasties" OR "family rule" OR godfatherism OR "cadre deployment" OR "patronage appointments" OR clientelism)'],
    'es': ['(nepotismo OR amiguismo OR clientelismo OR enchufismo) (ministro OR presidente OR gobernador OR alcalde OR nombramiento OR diputado)'],
    'pt': ['(nepotismo OR clientelismo OR apadrinhamento OR "cabide de emprego") (ministro OR prefeito OR governador OR nomeação OR deputado)'],
    'fr': ['(népotisme OR clientélisme OR copinage OR favoritisme) (ministre OR président OR maire OR nomination OR député)'],
    'de': ['(Vetternwirtschaft OR Postenschacher OR Günstlingswirtschaft OR Nepotismus OR Freunderlwirtschaft)'],
    'it': ['(nepotismo OR clientelismo OR lottizzazione OR parentopoli) (ministro OR sindaco OR presidente OR nomina OR regione)'],
    'ru': ['(кумовство OR непотизм OR семейственность OR клановость) (министр OR губернатор OR президент OR назначен OR чиновник)'],
    'ar': ['(المحسوبية OR الواسطة OR "تعيين أقارب" OR "توريث الحكم")'],
    'id': ['(nepotisme OR "politik dinasti" OR "dinasti politik") (menteri OR gubernur OR bupati OR presiden OR wali kota)'],
    'tr': ['(nepotizm OR "akraba kayırmacılığı" OR "adam kayırma" OR torpil) (bakan OR belediye OR atama OR milletvekili)'],
    'ja': ['(世襲 OR 天下り OR 縁故採用) (議員 OR 大臣 OR 知事 OR 官僚)'],
}
# (language, hl, gl, ceid, default country for an item that names none)
EDITIONS = [
    ('en', 'en-US', 'US', 'US:en', 'United States'), ('en', 'en-GB', 'GB', 'GB:en', 'United Kingdom'), ('en', 'en-IN', 'IN', 'IN:en', 'India'),
    ('en', 'en-NG', 'NG', 'NG:en', 'Nigeria'), ('en', 'en-KE', 'KE', 'KE:en', 'Kenya'), ('en', 'en-ZA', 'ZA', 'ZA:en', 'South Africa'),
    ('en', 'en-PH', 'PH', 'PH:en', 'Philippines'), ('en', 'en-AU', 'AU', 'AU:en', 'Australia'), ('en', 'en-CA', 'CA', 'CA:en', 'Canada'),
    ('en', 'en-PK', 'PK', 'PK:en', 'Pakistan'), ('en', 'en-GH', 'GH', 'GH:en', 'Ghana'), ('en', 'en-UG', 'UG', 'UG:en', 'Uganda'),
    ('en', 'en-MY', 'MY', 'MY:en', 'Malaysia'), ('en', 'en-SG', 'SG', 'SG:en', 'Singapore'), ('en', 'en-IE', 'IE', 'IE:en', 'Ireland'),
    ('es', 'es-419', 'MX', 'MX:es-419', 'Mexico'), ('es', 'es-419', 'AR', 'AR:es-419', 'Argentina'), ('es', 'es-419', 'CO', 'CO:es-419', 'Colombia'),
    ('es', 'es', 'ES', 'ES:es', 'Spain'), ('es', 'es-419', 'PE', 'PE:es-419', 'Peru'), ('es', 'es-419', 'CL', 'CL:es-419', 'Chile'),
    ('pt', 'pt-BR', 'BR', 'BR:pt-419', 'Brazil'), ('pt', 'pt-PT', 'PT', 'PT:pt-150', 'Portugal'),
    ('fr', 'fr', 'FR', 'FR:fr', 'France'), ('fr', 'fr', 'SN', 'SN:fr', 'Senegal'), ('fr', 'fr', 'BE', 'BE:fr', 'Belgium'), ('fr', 'fr', 'MA', 'MA:fr', 'Morocco'),
    ('de', 'de', 'DE', 'DE:de', 'Germany'), ('de', 'de', 'AT', 'AT:de', 'Austria'),
    ('it', 'it', 'IT', 'IT:it', 'Italy'), ('ru', 'ru', 'RU', 'RU:ru', 'Russia'), ('ru', 'ru', 'UA', 'UA:ru', 'Ukraine'),
    ('ar', 'ar', 'EG', 'EG:ar', 'Egypt'), ('ar', 'ar', 'LB', 'LB:ar', 'Lebanon'), ('ar', 'ar', 'SA', 'SA:ar', 'Saudi Arabia'),
    ('id', 'id', 'ID', 'ID:id', 'Indonesia'), ('tr', 'tr', 'TR', 'TR:tr', 'Turkiye'), ('ja', 'ja', 'JP', 'JP:ja', 'Japan'),
]
# An edition's own country is a safe default only where the language belongs to one country:
# the English, Spanish, French and Arabic editions carry each other's stories.
ONE_COUNTRY = {'id', 'tr', 'ja', 'it'}
TIE = re.compile(r"nepotis|cronyis|\bcron(?:y|ies)\b|patronage|clientelis|jobs for (?:the boys|mates)|dynast|family rule|godfather|cadre deployment|"
                 r"\b(?:son|daughter|brother|sister|father|mother)-in-law\b|\bappoint\w* (?:his|her|own)? ?(?:son|daughter|brother|sister|wife|husband|nephew|niece|cousin)\b|"
                 r"amiguismo|enchufismo|clientelismo|apadrinhamento|cabide de emprego|népotisme|clientélisme|copinage|favoritisme|"
                 r"vetternwirtschaft|postenschacher|günstlingswirtschaft|freunderlwirtschaft|lottizzazione|parentopoli|"
                 r"кумовств|непотизм|семейственност|клановост|المحسوبية|الواسطة|تعيين أقارب|توريث|nepotisme|politik dinasti|dinasti politik|"
                 r"nepotizm|kayırmacılığı|adam kayırma|torpil|世襲|天下り|縁故", re.I)
OFFICE = re.compile(r"minist|president|presiden|premier|governor|gubern|gobern|governad|mayor|alcald|prefeit|sindaco|maire|bürgermeister|senat|"
                    r"parliament|parlament|congress|congreso|\bmps?\b|lawmaker|cabinet|government|gobierno|governo|gouvernement|regierung|"
                    r"appoint|nombra|nomea|nomin|ernenn|state|council|party|partido|partei|parti\b|civil serv|public serv|judge|court|"
                    r"министр|губернатор|президент|чиновник|депутат|وزير|رئيس|حكومة|menteri|bupati|bakan|belediye|議員|大臣|知事|官僚|首相", re.I)
SKIP = re.compile(r"bollywood|hollywood|nepo bab|star kid|actor|actress|film|movie|netflix|cricket|football|soccer|\bnba\b|\bnfl\b|coach|"
                  r"box office|album|singer|fashion|royal family|\bking charles\b|godfather (?:part|trilogy|movie)|fantasy|anime|cartel de", re.I)


def countries():
    iso = json.load(open(os.path.join(HERE, 'data', 'iso3.json')))
    extra = {'Turkey': 'Turkiye', 'Türkiye': 'Turkiye', 'DRC': 'Congo, Dem. Rep.', 'Ivory Coast': "Cote d'Ivoire", 'South Korea': 'Korea, Rep.',
             'North Korea': 'Korea, DPR', 'UK': 'United Kingdom', 'Britain': 'United Kingdom', 'U.S.': 'United States', 'America': 'United States',
             'UAE': 'United Arab Emirates', 'México': 'Mexico', 'Brasil': 'Brazil', 'España': 'Spain', 'Perú': 'Peru', 'Deutschland': 'Germany',
             'Österreich': 'Austria', 'Italia': 'Italy', 'Россия': 'Russia', 'Украин': 'Ukraine', 'Sénégal': 'Senegal', 'Maroc': 'Morocco',
             'Cameroun': 'Cameroon', 'Filipinas': 'Philippines', 'Czechia': 'Czech Republic'}
    names = [(k, k) for k in iso if ',' not in k and len(k) > 3] + [(a, b) for a, b in extra.items() if b in iso]
    names.sort(key=lambda t: -len(t[0]))
    return iso, [(re.compile(r'(?<!\w)' + re.escape(a) + r'(?!\w)' if a.isascii() else re.escape(a), 0 if a.isupper() else re.I), b) for a, b in names]


def fetch(job):
    import feedparser
    lang, hl, gl, ceid, home, q = job
    url = 'https://news.google.com/rss/search?q=' + quote_plus(q + ' when:14d') + '&hl=%s&gl=%s&ceid=%s' % (hl, gl, quote_plus(ceid))
    for attempt in range(3):
        try:
            f = feedparser.parse(url, agent='Mozilla/5.0 (compatible; news-reader)')
            if f.entries or attempt == 2:
                return [(lang, home, e) for e in f.entries]
        except Exception:
            pass
        time.sleep(2 + random.random() * 3)
    return []


def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()


def gate(title, snippet):
    text = title + ' ' + snippet
    return bool(TIE.search(text)) and bool(OFFICE.search(text)) and not SKIP.search(title)


def main():
    iso, pats = countries()
    jobs = [(l, hl, gl, ce, home, q) for (l, hl, gl, ce, home) in EDITIONS for q in QUERIES[l]]
    with ThreadPoolExecutor(8) as ex:
        got = [x for r in ex.map(fetch, jobs) for x in r]
    now = datetime.now(timezone.utc)
    new = []
    for lang, home, e in got:
        title = clean(e.get('title', ''))
        src = clean((e.get('source') or {}).get('title', '')) if isinstance(e.get('source'), dict) else ''
        if src and title.endswith(' - ' + src):
            title = title[:-len(src) - 3]
        snippet = clean(e.get('summary', ''))[:240]
        if not title or not e.get('link') or not gate(title, snippet):
            continue
        t = e.get('published_parsed') or e.get('updated_parsed')
        date = datetime(*t[:6], tzinfo=timezone.utc) if t else now
        country = next((b for rx, b in pats if rx.search(title)), None) or next((b for rx, b in pats if rx.search(snippet)), None) or (home if lang in ONE_COUNTRY else '')
        new.append({'title': title, 'link': e['link'], 'date': date.strftime('%Y-%m-%dT%H:%M:%SZ'), 'source': src, 'iso': iso.get(country, ''),
                    'country': country, 'lang': lang, 'snippet': snippet, 'v': 2})
    try:
        old = json.load(open(OUT))
    except Exception:
        old = []
    seen, out = set(), []
    cut = (now - timedelta(days=KEEP_DAYS)).strftime('%Y-%m-%dT%H:%M:%SZ')
    for it in sorted(new + old, key=lambda x: x['date'], reverse=True):
        key = re.sub(r'\W+', '', it['title'].lower())[:80]
        if it['date'] < cut or key in seen or it['link'] in seen:
            continue
        seen.add(key); seen.add(it['link']); out.append(it)
    out = out[:CAP]
    if not out and old:
        sys.exit('harvest returned nothing; archive left as it was')
    json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('fetched %d entries from %d feeds; %d passed the gate; archive now %d' % (len(got), len(jobs), len(new), len(out)))


if __name__ == '__main__':
    main()
