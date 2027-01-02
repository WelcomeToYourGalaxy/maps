import json,subprocess,re,html,sys,collections as C,concurrent.futures as F
sys.path.insert(0,'round5'); from web5 import KW
W=json.load(open('round5/web5.json')); CD={c['n']:c for c in json.load(open('round5/cand.json'))}
ALT={'Spirent Communications':'https://www.spirent.com/products','Canal+ Calédonie':'https://www.canalplus-caledonie.com/','Hexagon':'https://hexagon.com/','Saft':'https://saft.com/','SupremeSAT':'https://www.supremesat.com/','Planetcast':'https://www.planetc.net/','Microspace Communications':'https://www.microspace.com/','TV3 Group (Home3)':'https://tv3.lt/','Orange':'','McMurdo':'https://www.mcmurdomarine.com/','Satellite Mediaport Services':'https://www.satellitemediaport.co.uk/','Horizon Teleports':'https://www.horizon-teleports.com/','Mio Technology':'https://www.mio.com/','Applied Satellite Technology':'https://www.ast-networks.com/','Skyware Technologies':'https://www.globalskyware.com/','Navman':'https://www.navman.com.au/','Nex Parabola':'https://www.nexparabola.com/','Japan Space Imaging':'https://www.jsicorp.jp/','Sharp':'https://global.sharp/','Telekom Srbija (m:SAT TV)':'https://mts.rs/'}
def c(n):
    u=ALT.get(n) or CD[n]['u']; u=u if '//' in u else 'https://'+u; best=None
    for v in dict.fromkeys([u,u.replace('https://','https://www.') if '://www.' not in u else u.replace('www.',''),u.replace('https://','http://')]):
        r=subprocess.run(['curl','-sL','--compressed','-m','25','-A','Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:128.0) Gecko/20100101 Firefox/128.0','-H','Accept-Language: en-US,en;q=0.8','-w','\n%{http_code} %{url_effective}',v],capture_output=True); t=r.stdout.decode('utf8','ignore'); b,_,e=t.rpartition('\n')
        code=e.split(' ')[0]; best=best or (code,e); 
        if code=='200' and len(b)>300: 
            x=re.sub(r'\s+',' ',html.unescape(re.sub(r'(?s)<(script|style).*?</\1>|<[^>]+>',' ',b))); ti=re.search(r'(?is)<title[^>]*>(.*?)</title>',b)
            return n,dict(fu=e.split(' ',1)[1],ti=(ti[1].strip()[:100] if ti else ''),de='',n=len(x),kw=C.Counter(m.lower().strip() for m in KW.findall(x)).most_common(6),h=b[:0])
    return n,dict(dead=1,code=best[0] if best else '')
D=[n for n,v in W.items() if 'dead' in v]+[n for n in('Sharp',) if n in W]
with F.ThreadPoolExecutor(20) as p: res=dict(p.map(c,D))
for n,v in res.items():
    if 'dead' in v: W[n]['code']=v['code']
    else: W[n]=v; print(n,'|',v['fu'][:50],'|',v['ti'][:60],'|',v['kw'][:3])
json.dump(W,open('round5/web5.json','w'),ensure_ascii=False); print('\nSTILL',[(n,v['code']) for n,v in res.items() if 'dead' in v])
