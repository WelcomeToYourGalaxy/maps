import json,re,collections as C,zipfile,os
from geo2 import M,n_,R
import geo1
best={}
for i in range(64):
    for k,st,nu,pc,ct,x,y in json.load(open(f'ova/{i}.json')):
        if not st or not nu: continue
        t=n_(M[k]['t']); s=n_(st); nn=n_(nu).strip()
        # the street with any direction word kept; number as a whole word
        core=s.strip()
        ok=(' '+core+' ') in t or core.replace(' ','') in t.replace(' ','') and len(core)>6
        if not ok: continue
        nums=set(re.findall(r'\d+[a-z]?(?: [a-z]\b)?',t)); nl={nn,nn.split()[0]} if nn else set()
        ex=nn in t.split() or nn.replace(' ','') in t.replace(' ','').split() or (' '+nn+' ') in t
        b0=re.match(r'\d+',nn); part=b0 and re.search(r'(?<!\d)'+b0[0]+r'(?!\d)',t.replace(core,' ',1))
        sc=3 if ex else 2 if part else 0
        if sc and (k not in best or (sc,len(core))>best[k][0]): best[k]=((sc,len(core)),x,y,st,nu)
# U.S. addresses through the Census geocoder
US=[(k,re.match(r'(.*?),?\s*(?:Suite [^,]*,|Floor[^,]*,)?\s*([A-Za-z. ]+), ([A-Z]{2})$',m['t'])) for k,m in M.items() if m['cc']=='US' and m['src']=='man']
rows=[]; km={}
for k,g in US:
    if not g: continue
    a=g[1].split(',')[0]; key=geo1.key(a,g[2].strip(),g[3],M[k]['z']); km[k]=key; rows.append((key,a,g[2].strip(),g[3],M[k]['z']))
geo1.census(rows)
geo1.ukpc(sorted({m['z'].upper() for m in M.values() if m['cc']=='GB' and m['src']=='man'}))
PX={}
for l in zipfile.ZipFile('downloads/gn_allCountries.zip').open('allCountries.txt'):
    f=l.decode().split('\t'); PX.setdefault((f[0],re.sub(r'[\s-]','',f[1]).upper()),(float(f[10]),float(f[9]),f[2]))
out={}; miss=[]
for k,m in M.items():
    r=R[k]; z=m['z'] if isinstance(m['z'],str) else ''
    if k in best: out[k]=dict(x=best[k][1],y=best[k][2],pc='b' if best[k][0][0]==3 else 's',how='ova',m=f'{best[k][3]} {best[k][4]}'); continue
    if m['src']=='old': continue
    g=geo1.GC.get(km.get(k,'')) 
    if g: out[k]=dict(x=g[0],y=g[1],pc='s',how='census'); continue
    g=geo1.GC.get('UK|'+z.upper()) if m['cc']=='GB' else None
    if g: out[k]=dict(x=g[0],y=g[1],pc='p',how='ukpc'); continue
    g=PX.get((m['cc'],re.sub(r'[\s-]','',z).upper()))
    if g: out[k]=dict(x=g[0],y=g[1],pc='p',how='gn',m=g[2]); continue
    miss.append((k,r['n'],m['cc'],m['t']))
for l in open('pin.txt'):
    p=l.rstrip('\n').split('|')
    if len(p)==4: out[int(p[0])]=dict(x=float(p[1]),y=float(p[2]),pc='b',how='pin',t=p[3])
json.dump(out,open('manpos.json','w'),ensure_ascii=False)
print(len(out),C.Counter((v['how'],v['pc']) for v in out.values())); print('MISS',*miss,sep='\n')
print([(R[k]['n'],M[k]['t'][:50],v['m']) for k,v in out.items() if v['how']=='ova'][::9])
# distance check against the town or the old point
for k,v in out.items():
    r=R[int(k)]
    if 'x' in r:
        from ov2 import dist
        d=dist((r['x'],r['y']),(v['x'],v['y']))
        if d>12: print('far',k,r['n'],r.get('loc'),r['pc'],M.get(k,{}).get('t'),round(d),v['how'])
