from common import *
import urllib.request,urllib.parse,time
from concurrent.futures import ThreadPoolExecutor
p=json.load(open('tedp.json')); t=json.load(open('tedcsv.json'))
need=[i for i,r in enumerate(R) if r['cc'] in('RO','FR','NO','CZ') and not r.get('z') and not (str(i) in p and p[str(i)]['f']) and not (str(i) in t and t[str(i)]['sme'])]
# also companies known only by a label, where a real figure is better
lab=[i for i,r in enumerate(R) if r['cc'] in('RO','FR','NO','CZ') and r.get('z') and r['z'][3]=='FL' or (r['cc'] in('RO','FR','NO','CZ') and not r.get('z') and i not in set(need))]
def get(u,h={}):
    for k in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'CaptiveMarketMap/1.0',**h}),timeout=40))
        except urllib.error.HTTPError as e:
            if e.code in(404,400): return None
            time.sleep(3*(k+1))
        except Exception as e: time.sleep(3*(k+1))
def idsof(i):
    o=[]
    for s in (p,t):
        o+=[x[0] for x in s.get(str(i),{}).get('ids',[])]
    return o
def f(i):
    r=R[i]; c=r['cc']; n=re.sub(r'\(.*?\)','',r.get('n2') or r['n'])
    try:
        if c=='RO':
            for d in idsof(i):
                cu=re.sub(r'\D','',d)
                if not 2<=len(cu)<=10: continue
                for y in (2025,2024,2023,2020,2017):
                    x=get(f'https://webservicesp.anaf.ro/bilant?an={y}&cui={cu}')
                    if x and x.get('i'):
                        v={a['indicator']:a['val_indicator'] for a in x['i']}
                        return i,c,x.get('deni'),cu,y,v.get('I20'),v.get('I13'),'RON'
                break
        if c=='FR':
            x=get('https://recherche-entreprises.api.gouv.fr/search?per_page=5&q='+urllib.parse.quote(n)); time.sleep(.3)
            for z in (x or {}).get('results',[]):
                if k1(n) in {k1(z.get('nom_complet') or ''),k1(z.get('nom_raison_sociale') or ''),k1(z.get('sigle') or '')}:
                    fi=z.get('finances') or {}; y=max(fi) if fi else None
                    return i,c,z['nom_complet'],z['siren'],y,z.get('tranche_effectif_salarie'),(fi.get(y) or {}).get('ca') if y else None,z.get('categorie_entreprise')
        if c=='NO':
            x=get('https://data.brreg.no/enhetsregisteret/api/enheter?size=5&navn='+urllib.parse.quote(n))
            for z in ((x or {}).get('_embedded') or {}).get('enheter',[]):
                if k1(z['navn'])==k1(n) and z.get('antallAnsatte') is not None: return i,c,z['navn'],z['organisasjonsnummer'],2026,z['antallAnsatte'],None,None
        if c=='CZ':
            b=json.dumps({"obchodniJmeno":n,"start":0,"pocet":5}).encode()
            x=json.load(urllib.request.urlopen(urllib.request.Request('https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/vyhledat',b,{'Content-Type':'application/json'}),timeout=40))
            for z in x.get('ekonomickeSubjekty',[]):
                if k1(z['obchodniJmeno'])==k1(n):
                    w=get('https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty-res/'+z['ico']); a=w['zaznamy'][0].get('statistickeUdaje') or {}
                    return i,c,z['obchodniJmeno'],z['ico'],2026,a.get('kategoriePoctuPracovniku'),None,None
    except Exception as e: return i,c,'ERR '+str(e)[:80]
    return i,c,None
with ThreadPoolExecutor(4) as ex: o=list(ex.map(f,need+lab))
json.dump(o,open('natl.json','w'),ensure_ascii=False); N=set(need)
print(len(need),len(lab),collections.Counter((x[1],x[0] in N,x[2] is not None and not str(x[2]).startswith('ERR')) for x in o)); print([x for x in o if x[2]][:12],[x for x in o if str(x[2]).startswith('ERR')][:3])
for c in('FR','CZ'): print(c,collections.Counter(x[5] for x in o if x[1]==c and x[2] and len(x)>5))
