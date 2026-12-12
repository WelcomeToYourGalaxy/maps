"""Per-country features from the joined sources. Usage: python3 -I features.py OUT"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CACHE = os.environ.get('GOVPROFILE_CACHE', os.path.join(HERE, '.cache'))
import json, re, sys, html as H
J = json.load(open(os.path.join(CACHE,'joined.json')))
D = json.load(open(os.path.join(CACHE,'cp/topics_by_cons.json')))
O = json.load(open(os.path.join(CACHE,'wd/offices.json')))
PL = json.load(open(os.path.join(ROOT,'parline.json')))['countries']
FBFIX = {'DNK':os.path.join(CACHE,'fbjson','europe/da.json'),'NLD':os.path.join(CACHE,'fbjson','europe/nl.json')}
def tx(x):
    if isinstance(x,dict): x=x.get('text','')
    x = H.unescape(re.sub(r'<[^>]+>',' ',str(x or '')))
    return re.sub(r'\s+',' ',x).strip()
out={}
for iso,r in J.items():
    f = r['fb'] or FBFIX.get(iso)
    g = (json.load(open(f)).get('Government') or {}) if f else {}
    ex = g.get('Executive branch') or {}; lg = g.get('Legislative branch') or {}; jd = g.get('Judicial branch') or {}
    t = (D.get(r['cons']) or {}).get('topics', {}) if r['cons'] else {}
    rec = {'iso3':iso,'iso2':r['iso2'],'q':r['q'],'name':r['name'],'cons':r['cons'],
      'cons_title':(D.get(r['cons']) or {}).get('title'),
      'govtype':tx(g.get('Government type')), 'short':tx(((g.get('Country name') or {}).get('conventional short form'))), 'legal':tx(g.get('Legal system')),
      'suffrage':tx(g.get('Suffrage')), 'parties':tx(g.get('Political parties'))[:300],
      'admin':tx(g.get('Administrative divisions'))[:400],
      'cos':tx(ex.get('chief of state')), 'hog':tx(ex.get('head of government')),
      'cabinet':tx(ex.get('cabinet')), 'elect':tx(ex.get('election/appointment process')),
      'legname':tx(lg.get('legislature name')), 'legstruct':tx(lg.get('legislative structure')),
      'seats':tx(lg.get('number of seats')), 'electoral':tx(lg.get('electoral system'))[:300], 'judsel':tx(jd.get('judge selection and term of office'))[:400], 'io':tx(g.get('International organization participation')), 'legnote':tx(lg.get('note'))[:600],
      'court':tx(jd.get('highest court(s)'))[:300],
      'amend':tx((g.get('Constitution') or {}).get('amendment process'))[:500],
      'wd':O.get(iso,{}), 'parline':[{'name':c.get('name'),'seats':c.get('seats')} for c in PL.get(r['iso2'] or '',[])],
      'has':{k:len(v) for k,v in t.items()}}
    out[iso]=rec
json.dump(out, open(sys.argv[1],'w'), indent=0)
print(len(out))
