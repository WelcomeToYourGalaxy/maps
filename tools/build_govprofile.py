"""Build govprofile.json: how each country's government is organised, for how_to_reach_them.html.

Sources, all free and openly licensed or public domain:
  - CIA World Factbook, Government section (public domain), via github.com/factbook/factbook.json
  - each country's constitution as tagged by topic by the Constitute Project (constituteproject.org)
  - Wikidata country codes and office names (CC0)
  - the IPU Parline chamber list already in this repo (parline.json)
  - tools/govprofile/hand_profiles.py: hand-written texts for the systems the sources describe
    out of date or too generally (absolute monarchies, one-party states, military and
    transitional governments), and named corrections. Every hand entry says what it rests on.
  - tools/govprofile/upper_houses.json: how each second chamber is filled ("src": "cons" where the
    constitution's own clause says so, "known" where it is established fact with no tagged clause).

Run from the repo root:  python3 tools/build_govprofile.py
Downloads go to tools/govprofile/.cache (about 60 MB; not committed).
"""
import json, os, subprocess, sys, time, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
GP = os.path.join(HERE, 'govprofile')
ROOT = os.path.abspath(os.path.join(HERE, '..'))
CACHE = os.environ.get('GOVPROFILE_CACHE', os.path.join(GP, '.cache'))
UA = 'HowToReachThem/1.0 (https://welcometoyourgalaxy.com)'

def sh(*a, **k):
    print('+', ' '.join(a)[:160]); return subprocess.run(a, check=True, **k)

def curl(url, out):
    sh('curl', '-sS', '--max-time', '120', '-A', UA, '-o', out, url)

def wdq(q, out):
    curl('https://query.wikidata.org/sparql?format=json&query=' + urllib.parse.quote(q), out)

def fetch():
    os.makedirs(os.path.join(CACHE, 'cp', 'html'), exist_ok=True)
    os.makedirs(os.path.join(CACHE, 'wd'), exist_ok=True)
    fb = os.path.join(CACHE, 'fbjson')
    if not os.path.isdir(fb):
        sh('git', 'clone', '--depth', '1', 'https://github.com/factbook/factbook.json', fb)
    else:
        sh('git', '-C', fb, 'pull', '--ff-only')
    cons = os.path.join(CACHE, 'cp', 'cons.json')
    curl('https://www.constituteproject.org/service/constitutions?in_force=true&lang=en', cons)
    for c in json.load(open(cons)):
        fn = os.path.join(CACHE, 'cp', 'html', c['id'] + '.json')
        if os.path.exists(fn) and os.path.getsize(fn) > 1000 and '--refresh' not in sys.argv:
            continue
        curl('https://www.constituteproject.org/service/html?cons_id=' + c['id'] + '&lang=en', fn)
        time.sleep(0.6)
    raw = os.path.join(CACHE, 'wd', 'countries_raw.json')
    wdq('''SELECT ?c ?cLabel ?iso2 ?iso3 ?fips WHERE { { ?c wdt:P31 wd:Q3624078 } UNION { ?c wdt:P31 wd:Q6256 }
 ?c wdt:P298 ?iso3 . OPTIONAL{?c wdt:P297 ?iso2} OPTIONAL{?c wdt:P901 ?fips} FILTER NOT EXISTS{?c wdt:P576 []}
 SERVICE wikibase:label{bd:serviceParam wikibase:language "en"} }''', raw)
    out = {}
    for b in json.load(open(raw))['results']['bindings']:
        iso3 = b['iso3']['value']
        o = out.setdefault(iso3, {'q': b['c']['value'].split('/')[-1], 'name': b['cLabel']['value'],
                                  'iso2': b.get('iso2', {}).get('value'), 'fips': []})
        if 'fips' in b and b['fips']['value'] not in o['fips']: o['fips'].append(b['fips']['value'])
    json.dump(out, open(os.path.join(CACHE, 'wd', 'countries.json'), 'w'))
    raw = os.path.join(CACHE, 'wd', 'offices_raw.json')
    wdq('''SELECT ?c ?iso3 ?hosLabel ?hogLabel ?legLabel ?courtLabel WHERE { { ?c wdt:P31 wd:Q3624078 } UNION { ?c wdt:P31 wd:Q6256 }
 ?c wdt:P298 ?iso3 . FILTER NOT EXISTS{?c wdt:P576 []} OPTIONAL{?c wdt:P1906 ?hos} OPTIONAL{?c wdt:P1313 ?hog}
 OPTIONAL{?c wdt:P194 ?leg} OPTIONAL{?c wdt:P209 ?court} SERVICE wikibase:label{bd:serviceParam wikibase:language "en"} }''', raw)
    off = {}
    for b in json.load(open(raw))['results']['bindings']:
        o = off.setdefault(b['iso3']['value'], {'hos': [], 'hog': [], 'leg': [], 'court': []})
        for k in o:
            v = b.get(k + 'Label', {}).get('value')
            if v and v not in o[k]: o[k].append(v)
    json.dump(off, open(os.path.join(CACHE, 'wd', 'offices.json'), 'w'))

def build():
    py = [sys.executable, '-I']
    sh(*py, os.path.join(GP, 'cp_extract.py'), os.path.join(CACHE, 'cp', 'html'), os.path.join(CACHE, 'cp', 'cons.json'),
       os.path.join(CACHE, 'cp', 'topics_by_cons.json'))
    sh(*py, os.path.join(GP, 'join_sources.py'), os.path.join(CACHE, 'joined.json'))
    sh(*py, os.path.join(GP, 'features.py'), os.path.join(CACHE, 'features.json'))
    sh(*py, os.path.join(GP, 'hand_profiles.py'))
    sh(*py, os.path.join(GP, 'compose.py'), os.path.join(GP, 'hand.json'), os.path.join(CACHE, 'govprofile.json'))
    sh(*py, os.path.join(GP, 'emit_profile.py'), os.path.join(ROOT, 'govprofile.json'))

if __name__ == '__main__':
    if '--no-fetch' not in sys.argv:
        fetch()
    build()
