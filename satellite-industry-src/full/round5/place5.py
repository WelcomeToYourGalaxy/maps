import json,re,sys,collections as C; sys.path.insert(0,'.')
from ov1 import nz,dom,SOC
from wd import norm
from res2 import ISO
import geo1,zipfile
N=json.load(open('round5/new5.json'))['new']; W=json.load(open('round5/web5.json'))
BYN=C.defaultdict(list); BYD=C.defaultdict(list)
for o_ in ('ov_a','ov_b'):
  for i in range(16):
    for r in json.load(open(f'round5/{o_}/{i}.json')): BYN[r[11]].append(r); BYD[r[12]].append(r)
def km(a,b):
    import math
    p=math.radians; d=math.sin(p(a[1]-b[1])/2)**2+math.cos(p(a[1]))*math.cos(p(b[1]))*math.sin(p(a[0]-b[0])/2)**2; return 12742*math.asin(min(1,d**.5))
CITY=C.defaultdict(list)
with zipfile.ZipFile('downloads/gn_cities500.zip') as z:
    for l in z.open('cities500.txt'):
        p=l.decode().split('\t')
        for n in {p[1],p[2],*p[3].split(',')}: CITY[(p[8],norm(n))].append((int(p[14] or 0),float(p[5]),float(p[4]),p[1]))
PX={}
for l in zipfile.ZipFile('downloads/gn_allCountries.zip').open('allCountries.txt'):
    f=l.decode().split('\t'); PX.setdefault((f[0],re.sub(r'[\s-]','',f[1]).upper()),(float(f[10]),float(f[9]),f[2]))
BADP=set(open('round5/badp.txt').read().split('\n'))
SHOPC=re.compile(r'electronics_store|home_service|event_or_party|fashion|^shopping$|hardware_home|elementary|auto_dealer|warehouse_club')
HR=re.compile(r'(?i)head ?quarter|\bhq\b|corporate|main office|headoffice')
OUT={}; REV=[]
# address services for the registers
rows=[]
for e in N:
    a=e.get('addr')
    if a and a.get('us') and a['a']: e['gk']=geo1.key(a['a'],a['city'],a['st'],a['zip']); rows.append((e['gk'],a['a'],a['city'],a['st'],a['zip']))
geo1.census(rows); geo1.ukpc(sorted({e['addr']['zip'].upper() for e in N if (e.get('addr') or {}).get('uk')}|{(x.get('zip') or '').upper() for e in N if e['cc']=='GB' for x in (W.get(e.get('on'),{}).get('w') or {}).get('ad',[]) if x.get('zip')}))
def town(e):
    if e.get('cat'): return e['cat'],e['town']
    c=e['cc']; c={'USA':'US'}.get(c,c)
    v=CITY.get((c,norm(e['town']))) if e['town'] and len(c)==2 else None
    return ([max(v)[1],max(v)[2]],max(v)[3]) if v else None
for e in N:
    n=e['n']; t=town(e); cc={'USA':'US'}.get(e['cc'],e['cc']); a=e.get('addr') or {}
    def put(xy,pc,ps,pu,ad): OUT[n]=dict(x=round(xy[0],5),y=round(xy[1],5),pc=pc,ps=ps,pu=pu,ad=re.sub(r'\s+',' ',ad or '').strip(' ,')[:140])
    if e.get('xy'): put(e['xy'],'b','reg',e['ev'],a.get('a','')); continue
    if a.get('us'):
        g=geo1.GC.get(e.get('gk','')); full=', '.join(x for x in (a['a'].title(),a['city'].title(),a['st'],a['zip']) if x)
        if g: put(g[:2],'s','usasp',e['ev'],full); continue
        p=PX.get(('US',a['zip'])) or PX.get(('PR',a['zip'])) or PX.get(('VI',a['zip']))
        if p: put(p[:2],'p','usasp',e['ev'],full); continue
    if a.get('uk'):
        g=geo1.GC.get('UK|'+a['zip'].upper())
        if g: put(g[:2],'p','reg',e['ev'],a['zip']+' '+a['city']); continue
    if a and a.get('zip'):
        p=PX.get((cc,re.sub(r'[\s-]','',a['zip']).upper()))
        if p: put(p[:2],'p','usasp',e['ev'],a['a'].title()+', '+a['zip']); continue
    z=re.search(r'\b(\d{5})\b',a.get('a') or '') if cc=='FR' else None
    if z and PX.get(('FR',z[1])): put(PX[('FR',z[1])][:2],'p','reg',e['ev'],a['a']); continue
    # places
    w=(W.get(e.get('on') or n,{}).get('w') or {}) if n not in BADP else {}; cand=[]
    nm={nz(x) for x in [n,e.get('on') or '',re.sub(r'\(.*?\)','',n),*e['al']] if x}; d=dom(e['u']) if e['u'] else ''
    L={id(r):r for r in (BYD.get(d,[]) if d and d not in SOC else [])}; nd=len(L)
    for v in nm:
        if len(v)>=4: L.update({id(r):r for r in BYN.get(v,[])})
    for r in L.values():
        same=r[12]==d and bool(d); nmm=r[11] in nm; cok=(not cc or r[6]==cc); near=t and km((r[7],r[8]),t[0])<40
        if cc and not cok: continue
        if not same and not (nmm and near and (not r[12] or r[12] in SOC or not d)): continue
        sc=(3 if same and nmm else 2 if same else 1)+(2 if near else 0)+(1 if r[2] and re.search(r'\d',r[2]) else 0)+(1 if HR.search(r[0]) else 0)+(r[9] or 0)+((2 if r[10]=='corporate_or_business_office' else -2 if SHOPC.search(r[10] or '') else 0) if nd>6 else 0)
        cand.append((sc,r,same,nmm,near))
    if n in BADP: cand=[]
    cand.sort(key=lambda x:-x[0])
    mp=[m for m in w.get('maps',[]) if m.get('xy')]; 
    if t: mp=[m for m in mp if km(m['xy'],t[0])<60]
    best=None
    if cand:
        s,r,same,nmm,near=cand[0]
        many=nd>6 and not (nmm and near) 
        spread=len({(round(x[1][7],1),round(x[1][8],1)) for x in cand if x[2]})
        if not many and (near or (same and (spread==1 or not t))): best=r
    if best is not None:
        r=best; put((r[7],r[8]),'s' if r[2] and re.search(r'\d',r[2]) else 'b','ovm',e['u'] or '', ', '.join(x for x in (r[2],r[4],r[3]) if x)); REV.append((n,e['cc'],e['town'],r[0],r[10],r[2],r[3],r[6],(r[1] or '')[:40],nd,bool(near)))
    elif mp: put(mp[0]['xy'],'b','web',mp[0].get('url',''),mp[0].get('t','')); REV.append((n,e['cc'],e['town'],'MAP',mp[0].get('t'),mp[0]['how'],'',mp[0].get('url')))
    else:
        g=None
        for x in w.get('ad',[]):
            z=str(x.get('zip') or ''); c2=x.get('cc') or cc; c2={'UK':'GB','USA':'US'}.get(c2,c2); c2=c2 if len(c2)==2 else ISO.get(c2,cc)
            if cc and c2 and c2!=cc: continue
            p=geo1.GC.get('UK|'+z.upper()) if cc=='GB' else None; p=p or PX.get((cc or c2,re.sub(r'[\s-]','',z).upper()))
            if z and p and (not t or km(p[:2],t[0])<60): g=(p,x,z); break
        if g: put(g[0][:2],'p','web',g[1].get('url',''),f"{g[1].get('a') or ''}, {g[2]} {g[1].get('city') or ''}"); REV.append((n,e['cc'],e['town'],'AD',g[1].get('a'),g[2],g[1].get('city'),''))
        elif t: put(t[0],'t','gcat' if e.get('cat') else 'town','',t[1])
json.dump(OUT,open('round5/pos5.json','w'),ensure_ascii=False,indent=0); json.dump(REV,open('round5/rev5.json','w'),ensure_ascii=False)
print(len(N),len(OUT),C.Counter((v['pc'],v['ps']) for v in OUT.values())); print('NONE',[ (e['n'],e['cc'],e['town']) for e in N if e['n'] not in OUT])
