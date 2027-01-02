# investors placed from the U.S. adviser register (Form ADV, adviserinfo.sec.gov, compiled 1 January 2027); matched on website domain or exact name
import gzip,json,re,collections,urllib.parse,zipfile
import geo1,natl
import sys; sys.path.insert(0, '..')
from wd import norm
FIN=re.compile(r'\b(llc|lp|llp|inc|ltd|limited|management|company|co|corp|l p|l l c|gp|plc|pbc)\b')
nz=lambda s: re.sub(r'\s+',' ',FIN.sub(' ',norm(s))).strip()
def dom(u):
    h=urllib.parse.urlsplit(u if '//' in u else 'http://'+u).netloc.lower().split(':')[0]; return re.sub(r'^www\.','',h)
BAD=('linkedin.com','twitter.com','facebook.com','medium.com','x.com','instagram.com','youtube.com','crunchbase.com','angel.co','sites.google.com')
byd=collections.defaultdict(list); byn=collections.defaultdict(list)
for f in('SEC','STATE'):
    t=gzip.open(f'adv/{f}.gz').read().decode('latin1')
    for b in re.findall(r'<Firm>.*?</Firm>',t,re.S):
        g=lambda a,s: (lambda m: m[1].replace('&amp;','&').replace('&apos;',"'") if m else '')(re.search(a+r'="([^"]*)"',s))
        I=re.search(r'<Info[^>]*>',b)[0]; M=re.search(r'<MainAddr[^>]*>',b)[0]
        r=dict(n=g('BusNm',I),l=g('LegalNm',I),crd=g('FirmCrdNb',I),a=g('Strt1',M),a2=g('Strt2',M),c=g('City',M),s=g('State',M),z=g('PostlCd',M),k=g('Cntry',M))
        if not r['a']: continue
        for w in re.findall(r'<WebAddr>([^<]*)',b):
            d=dom(w.strip().lower())
            if d and d not in BAD and dom(w)==d: byd[d].append(r)
        for x in {nz(r['n']),nz(r['l'])}: byn[x].append(r)
D=json.load(open('../data.json')); out={}; hit=[]
for r in D['R'][D['NG']:]:
    if 10 not in r['rl'] or r.get('pc') in('b','s'): continue
    L=byd.get(dom(r['u']),[]) if r.get('u') else []; how='website'
    if not L: L=byn.get(nz(r['n']),[]); how='name'
    if not L: continue
    L.sort(key=lambda x:(nz(x['n'])!=nz(r['n']),x['crd'])); v=L[0]
    if r.get('cn') and r['cn']!=v['k']: print('country differs',r['n'],r['cn'],v['k']); continue
    hit.append((r['n'],how,v))
print(len(hit),collections.Counter(h[1] for h in hit),collections.Counter(h[2]['k'] for h in hit))
for h in hit:
    if h[1]=='name' : print(h[0],'|',h[2]['n'],'|',h[2]['c'],h[2]['s'],h[2]['k'])
geo1.census([(geo1.key(v['a'],v['c'],v['s'],v['z']),v['a'],v['c'],v['s'],v['z']) for n,h,v in hit if v['k']=='United States'])
geo1.ukpc(sorted({v['z'].upper().strip() for n,h,v in hit if v['k']=='United Kingdom'}))
PC={}; PX={}
for l in zipfile.ZipFile('downloads/gn_allCountries.zip').open('allCountries.txt'):
    f=l.decode().split('\t')
    if f[0]=='US': PC[f[1]]=(float(f[10]),float(f[9]))
    elif f[0] in('DE','AU','IN','UY','SG','LU','JP','CH','FR'): PX.setdefault((f[0],f[1].replace(' ','')),(float(f[10]),float(f[9])))
CC={'Uruguay':'UY','Germany':'DE','Switzerland':'CH','France':'FR','Singapore':'SG','Israel':'IL','Canada':'CA','Japan':'JP','Luxembourg':'LU','Netherlands':'NL','India':'IN','Australia':'AU','Sweden':'SE','Ireland':'IE','Spain':'ES','Portugal':'PT','Hong Kong':'HK','China':'CN','Cayman Islands':'KY','Korea, South':'KR'}
CT={}
for l in zipfile.ZipFile('downloads/gn_cities500.zip').open('cities500.txt'):
    f=l.decode().split('\t'); CT.setdefault((f[8],norm(f[2])),(float(f[5]),float(f[4])))
for n,h,v in hit:
    u='https://adviserinfo.sec.gov/firm/summary/'+v['crd']; ad=', '.join(x for x in(v['a'],v['a2'],v['c'],v['s'],v['z'],'' if v['k']=='United States' else v['k']) if x)
    if v['k']=='United States':
        g=geo1.GC.get(geo1.key(v['a'],v['c'],v['s'],v['z']))
        if g: out['E|'+n]=[g[:2],'s','adv',u,ad,1]
        elif v['z'][:5] in PC: out['E|'+n]=[list(PC[v['z'][:5]]),'p','adv',u,ad,1]
    elif v['k']=='United Kingdom' and geo1.GC.get('UK|'+v['z'].upper().strip()): out['E|'+n]=[geo1.GC['UK|'+v['z'].upper().strip()][:2],'p','adv',u,ad,1]
    elif (CC.get(v['k']),v['z'].replace(' ','')) in PX: out['E|'+n]=[list(PX[CC[v['k']],v['z'].replace(' ','')]),'p','adv',u,ad,1]
    elif (CC.get(v['k']),norm(v['c'])) in CT: out['E|'+n]=[list(CT[CC[v['k']],norm(v['c'])]),'t','adv',u,ad,1]
    else: print('not placed',n,ad)
json.dump(out,open('adv_pos.json','w'),ensure_ascii=False); print(len(out),collections.Counter(x[1] for x in out.values()))
