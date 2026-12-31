import sys,os,json,re
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../legislative-bodies-src/tools'); sys.argv=['x','/tmp']
import urllib.request,time
import committee_pages as C, concurrent.futures as cf
def get(u,accept=None,tries=2):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'legislature-list-reader/1.0','Accept':accept or '*/*'}),timeout=45).read()
        except Exception as e: err=e; time.sleep(3+4*k)
    raise err
C.get=get
def one(kv):
    try: return kv[0],kv[1](),''
    except Exception as e: return kv[0],[],repr(e)[:200]
out={}
wiki=[x for x in C.ADAPTERS.items() if any(r[0]==x[0][:3] and 'wikipedia' in r[2] for r in C.PAGES)]; own=[x for x in C.ADAPTERS.items() if x not in wiki]
def slow():
    r=[]
    for x in wiki: r.append(one(x)); time.sleep(2)
    return r
X="""AUT1|https://www.parlament.gv.at/verstehen/nationalrat/ausschuesse/index.html
AUT2|https://www.parlament.gv.at/verstehen/bundesrat/ausschuesse/index.html
HRV|https://www.sabor.hr/hr/radna-tijela/odbori-i-povjerenstva
ARG|https://www.senado.gob.ar/parlamentario/comisiones/?lista=comision
DOM|https://camaradediputados.gob.do/organizacion/comisiones-permanentes/
DOM2|https://www.diputadosrd.gob.do/sil/comision
SRB|https://www.parlament.gov.rs/narodna-skupstina-/sastav/radna-tela/odbori.895.html
KEN|https://www.parliament.go.ke/the-senate/committees/senate-committees
CANS|https://sencanada.ca/en/committees/45-1
JPN|https://www.sangiin.go.jp/
LKA|https://www.parliament.lk/en/business-of-parliament/committees-type/committees-for-special-purposes
LVA|https://www.saeima.lv/lv/
GTM|https://www.congreso.gob.gt/comisiones
SLB|https://parliament.gov.sb/committees/select_committees/
BEL|https://www.lachambre.be/kvvcr/showpage.cfm?section=/comm&language=fr&cfm=/site/wwwcfm/comm/LstCom.cfm
NGA1|https://nass.gov.ng/about/item/1714
NGA2|https://nass.gov.ng/about/item/1710
FSM|https://www.cfsm.gov.fm/
JAM|https://japarliament.gov.jm/index.php/committees
ZAF|https://www.parliament.gov.za/committees"""
os.makedirs(H+'/web4',exist_ok=True)
def raw(l):
    k,u=l.split('|',1)
    try: b=C.page(u); open(H+'/web4/%s.html'%k,'w',errors='replace').write(b[:900000]); return k,len(b)
    except Exception as e: return k,repr(e)[:120]
with cf.ThreadPoolExecutor(16) as ex:
    w=ex.submit(slow); r2=ex.map(raw,X.split('\n')); res=list(ex.map(one,own))+w.result()
    for k,v,e in res: out[k]=[x['n']+('|'+x['house'] if k=='ZAF-pages' else '') for x in v]; print(k,len(v),e,flush=True)
    for x in r2: print('raw',*x,flush=True)
json.dump(out,open(H+'/com.json','w'),ensure_ascii=False,indent=0)
