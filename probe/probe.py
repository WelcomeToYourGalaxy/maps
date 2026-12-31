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
X="""AUT|https://www.parlament.gv.at/recherchieren/ausschuesse/
AUT2|https://www.parlament.gv.at/recherchieren/ausschuesse/index.html
LKA1|https://www.parliament.lk/en/business-of-parliament/committees-type/ministerial-consultative-committees
LKA2|https://www.parliament.lk/en/business-of-parliament/committees-type/sectoral-oversight-committees
LKA3|https://www.parliament.lk/en/business-of-parliament/committees-type/committees-for-special-purposes
LVA|https://www.saeima.lv/lv/par-saeimu/saeimas-uzbuve/komisijas
LVA2|https://www.saeima.lv/lv/komisijas
RUS|http://council.gov.ru/structure/committees/
PAK|https://senate.gov.pk/en/all_committees.php?id=-1&catid=90&subcatid=85&cattitle=Committees
BIH|https://www.parlament.ba/committee/read/34?lang=en
DOM|https://www.senadord.gob.do/comisiones/lista-de-comisiones/
DOM2|https://www.senadord.gob.do/comisiones/comisiones-permanentes/
DOM3|https://camaradediputados.gob.do/comisiones/
JAM|https://japarliament.gov.jm/index.php/committees
CAN|https://www.ourcommons.ca/Committees/en/List
CANS|https://sencanada.ca/en/committees/
HCDN|https://www.hcdn.gob.ar/comisiones/permanentes/
TUN|https://www.arp.tn/commissions/fixe
GTM|https://www.congreso.gob.gt/comisiones_ordinarias
NGA|https://nass.gov.ng/committees.html
COL|https://www.senado.gov.co/index.php/comisiones
COL2|https://www.camara.gov.co/
SRB|https://www.parlament.gov.rs/народна-скупштина-/састав/радна-тела.904.html
TUR|https://www.tbmm.gov.tr/ihtisas-komisyonlari/liste
TUR2|https://www.tbmm.gov.tr/Tutanaklar/KomisyonTutanaklari
KEN2|https://www.parliament.go.ke/the-senate/committees
THAS|https://www.senate.go.th/
UZB|https://parliament.gov.uz/committees
TTO|https://www.ttparliament.org/committees/find-committees/?page=2"""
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
