"""Extract topic-tagged constitutional passages from Constitute Project HTML.

Usage: python3 -I cp_extract.py HTMLDIR CONSJSON OUTJSON
Writes {cons_id: {"country":..., "title":..., "topics": {key: [{"h":heading, "t":text}]}}}
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CACHE = os.environ.get('GOVPROFILE_CACHE', os.path.join(HERE, '.cache'))
import json, os, re, sys
from bs4 import BeautifulSoup

KEEP = {'legapp', 'legini', 'override', 'initiat', 'referen', 'hosdec', 'hogdec', 'uncon',
        'judcrts2', 'conpow', 'ombuds', 'petition', 'mun', 'partprh', 'partrght', 'partreg',
        'lhselect', 'uhselect', 'housenum', 'hoselect', 'hogelect', 'hospow', 'hogpow',
        'fedsep', 'fedrev', 'cabsel', 'commit', 'legdiss', 'hosstaff', 'emerg'}

def clean(t):
    return re.sub(r'\s+', ' ', t).strip()

def main(hdir, consjson, out):
    cons = {c['id']: c for c in json.load(open(consjson))}
    res = {}
    for cid, c in cons.items():
        fn = os.path.join(hdir, cid + '.json')
        if not os.path.exists(fn):
            continue
        html = json.load(open(fn)).get('html', '')
        soup = BeautifulSoup(html, 'lxml')
        topics = {}
        for el in soup.select('[data-topics]'):
            keys = [u.rsplit('/', 1)[-1] for u in el['data-topics'].split(',')]
            keys = [k for k in keys if k in KEEP]
            if not keys:
                continue
            h = el.find(['h3', 'h2', 'h4'])
            head = clean(h.get_text(' ')) if h else ''
            txt = clean(' '.join(p.get_text(' ') for p in el.select('p.content')))
            if not txt:
                continue
            for k in keys:
                topics.setdefault(k, []).append({'h': head, 'id': el.get('id', ''), 't': txt[:2500]})
        res[cid] = {'country': c['country'], 'country_id': c['country_id'], 'title': c['title'],
                    'year': c.get('year_enacted'), 'rev': c.get('year_revised') or c.get('year_updated'),
                    'topics': topics}
    json.dump(res, open(out, 'w'))
    print(len(res), 'constitutions')

if __name__ == '__main__':
    main(*sys.argv[1:4])
