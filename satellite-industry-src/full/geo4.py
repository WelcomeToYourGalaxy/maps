import json,re,zipfile,duckdb
import natl
from geo2 import M,R,n_
from ov2 import dist
from res2 import ISO
import sys; sys.path.insert(0, '..')
from wd import norm
o={int(k):v for k,v in json.load(open('manpos.json')).items()}
CT={}
for l in zipfile.ZipFile('downloads/gn_cities500.zip').open('cities500.txt'):
    f=l.decode().split('\t'); 
    for n in {f[1],f[2]}:
        q=(f[8],norm(n)); v=(float(f[5]),float(f[4]),int(f[14] or 0))
        if q not in CT or CT[q][2]<v[2]: CT[q]=v
EXO={'munchen':'munich','praha':'prague','milano':'milan','warszawa':'warsaw','torino':'turin','lisboa':'lisbon','gurgaon':'gurugram','beograd':'belgrade','zhubei city':'zhubei','napoli':'naples','koln':'koln'}
CYR={'Тюмень':'tyumen','Москва':'moscow','安徽省合肥市金寨路96号':'hefei'}
def city(k):
    m=M[k]
    for p in reversed([x.strip() for x in m['t'].split(',')]):
        q=CYR.get(p) or EXO.get(norm(re.sub(r'[-\w]*\d[-\w]*','',p)).split(' 7')[0])
        if q and (m['cc'],q) in CT: return CT[m['cc'],q]
    for p in reversed([x.strip() for x in m['t'].split(',')]):
        p=re.sub(r'\d+[-\w]*','',p).strip()
        if norm(p) and (m['cc'],norm(p)) in CT: return CT[m['cc'],norm(p)]
for k,m in M.items():
    if m['src']!='man': continue
    v=o.get(k)
    if m['cc']=='JP':
        g=(natl.JP(m['t'].split(' ')[0]) or [None])[0]; print('JP',k,R[k]['n'],g and g[6])
        if g: o[k]=dict(x=g[0],y=g[1],pc='s',how='gsi'); continue
    if m['cc']=='ES' and (not v or v['how']=='gn'):
        try: g=(natl.ES(m['t']) or [None])[0]
        except Exception as e: g=None
        print('ES',k,m['t'][:40],g)
        c=city(k)
        if g and (not c or dist(g[:2],c[:2])<20): o[k]=dict(x=g[0],y=g[1],pc='s',how='carto'); continue
    if m['cc']=='FR' and (not v or v['how']=='gn'):
        g=(natl.FR(m['t']+' '+m['z']) or natl.FR(m['t']) or [None])[0]; print('FR',k,m['t'],g and g[6])
        if g and g[3]=='house': o[k]=dict(x=g[0],y=g[1],pc='s',how='ban'); continue
    if m['cc']=='NO' and v and v['how']!='ova':
        g=(natl.NO(m['t']) or [None])[0]; print('NO',k,g)
    if m['cc']=='CA' and not v:
        g=(natl.CA(m['t']) or [None])[0]; print('CA',k,g and g[6])
        if g: o[k]=dict(x=g[0],y=g[1],pc='s',how='geogratis'); continue
    c=city(k)
    if v and v['how']=='gn':
        if m['cc']=='IN' or c and dist(c[:2],(v['x'],v['y']))>20 or not c:
            print('gn bad',k,R[k]['n'],m['t'][-40:],c and round(dist(c[:2],(v['x'],v['y']))))
            o.pop(k)
            if c: o[k]=dict(x=c[0],y=c[1],pc='t',how='city')
    elif not v:
        if c: o[k]=dict(x=c[0],y=c[1],pc='t',how='city')
        else: print('no city',k,m)
json.dump(o,open('manpos2.json','w'),ensure_ascii=False)
for k in (1127,995,1870): print(R[k]['n'],R[k].get('x'),R[k].get('y'),R[k].get('ps'),o.get(k))

# every older postcode point against the town named in its address
bad=[]
for r in R:
    if r.get('pc')=='p' and r.get('ad'):
        cc=ISO.get(r['cn'],''); L=[]
        for p in re.split(r'[,|]',r['ad']):
            p=norm(re.sub(r'\b[\w-]*\d[\w-]*\b','',p)); w=p.split()
            for n in {p,' '.join(w[-1:]),' '.join(w[-2:]),' '.join(w[-3:])}:
                if n and (cc,n) in CT: L.append((n,)+CT[cc,n])
        if L:
            d=min(dist(x[1:3],(r['x'],r['y'])) for x in L)
            if d>15: bad.append((r['k'],r['n'],r['cn'],r['ad'],r['ps'],round(d),max(L,key=lambda x:x[3])))
print(sum(r.get('pc')=='p' for r in R),'old postcode points; far from their town:',len(bad)); print(*bad,sep='\n')
