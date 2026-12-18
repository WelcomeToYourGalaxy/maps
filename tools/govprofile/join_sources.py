"""Join Wikidata country codes, Factbook government records and Constitute passages.
Usage: python3 -I join_sources.py OUT"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CACHE = os.environ.get('GOVPROFILE_CACHE', os.path.join(HERE, '.cache'))
import json, glob, re, sys, unicodedata
C = json.load(open(os.path.join(CACHE,'wd/countries.json')))
D = json.load(open(os.path.join(CACHE,'cp/topics_by_cons.json')))
FIX = {'Angola_2010':'AGO','Bahamas_1973':'BHS','Brunei_2006':'BRN','China_2018':'CHN','Comoros_2018':'COM',
 'Congo_2015':'COG','Cote_DIvoire_2020':'CIV','Czech_Republic_2013':'CZE','Dominican_Republic_2015':'DOM',
 'Gambia_2018':'GMB','Ireland_2019':'IRL','Iran_1989':'IRN','Laos_2025':'LAO','Macedonia_2019':'MKD','Marshall_Islands_1995':'MHL',
 'Micronesia_1990':'FSM','Moldova_2024':'MDA','Netherlands_2008':'NLD','Niger_2017':'NER',
 'Peoples_Republic_of_Korea_2016':'PRK','Philippines_1987':'PHL','Republic_of_Korea_1987':'KOR',
 'Russia_2014':'RUS','Sudan_2020':'SDN','Swaziland_2005':'SWZ','Tanzania_2005':'TZA',
 'United_Arab_Emirates_2009':'ARE','United_Kingdom_2013':'GBR','United_States_of_America_1992':'USA'}
def norm(s): s=unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower(); return re.sub(r'[^a-z]','',s)
byname = {norm(v['name']):k for k,v in C.items()}
cons_of = {}
for cid,d in D.items():
    iso = FIX.get(cid) or byname.get(norm(d['country_id'].replace('_',' ')))
    if iso: cons_of[iso] = cid
# Factbook by FIPS
fb = {}
for f in glob.glob(os.path.join(CACHE,'fbjson','*/*.json')):
    code = f.rsplit('/',1)[1][:-5].upper()
    fb[code] = f
out = {}
for iso, v in C.items():
    rec = {'iso3':iso, 'iso2':v['iso2'], 'q':v['q'], 'name':v['name'], 'cons':cons_of.get(iso), 'fb':None}
    for fp in v['fips']:
        if fp in fb: rec['fb'] = fb[fp]; break
    out[iso] = rec
json.dump(out, open(sys.argv[1],'w'), indent=0)
print(len(out), 'countries;', sum(1 for r in out.values() if r['cons']), 'with constitution;',
      sum(1 for r in out.values() if r['fb']), 'with factbook')
print('no cons:', sorted(r['name'] for r in out.values() if not r['cons']))
print('no fb:', sorted(r['name'] for r in out.values() if not r['fb']))
