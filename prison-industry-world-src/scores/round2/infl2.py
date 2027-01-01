"""Second round of influence scores."""
from common import *
import os
G=json.load(open('comb.size2.json')); RR=G['R']; J=lambda f:json.load(open(f)); ii=lambda d:{int(k):v for k,v in d.items()}
OLD=json.load(open('/home/claude/score/comb.pre_scores.json'))
band=lambda v,c:1+sum(v>=x for x in c)
LB=(1,1e5,1e6,5e6); PS=(1,1e6,5e6,2e7); FD=(1,1e6,5e7,5e8); TI=(1,3,6,11)
NOT_SAME={'Snap','Gowan','Sabre','Emergent','Noble','Caliburn','Fountain House, The','United Solutions Company'}
L2=ii(J('lob2.json')); GL=ii(J('gl.json')); CC=ii(J('cacon.json')); TC=ii(J('tedcsv.json')); TP=ii(J('tedp.json'))
U2={x[0]:x[1] for x in map(json.loads,open('usa2.jsonl')) if not isinstance(x[1],str)}
AU=collections.defaultdict(lambda:[0,0])
if os.path.exists('aus.json'):
    K=collections.defaultdict(set)
    for i,r in enumerate(R):
        if r['cc']=='AU':
            for n in alts(r):
                if len(k1(n))>=4: K[k1(n)].add(i)
    seen={}
    for d,o in J('aus.json'):
        if isinstance(o,str): continue
        for cid,sup,v,_ in o:
            if len(sup)==1: seen[cid.split('-')[0]]=max(seen.get(cid.split('-')[0],(0,''))[0],v),sup[0][0]
    for v,n in seen.values():
        for i in K.get(k1(n),()): AU[i][0]+=v; AU[i][1]+=1
    print('AU matched',len(AU))
c=collections.Counter()
for i,r in enumerate(RR):
    w=r.get('w') or {}; same=r['n'] not in NOT_SAME; u=r.get('u') or [3,1,1,1,{}]; d={k:v for k,v in u[4].items() if k in('l','c','e','r','b')}
    p0,nmap=u[1],u[4].get('n',0) if 'gl' not in u[4] else u[4]['gl'][2]
    # politics
    x=L2.get(i,{}) if same else {}; us=d.get('l',0); p=1
    if 'PAC' in x:
        f=re.sub(r'[^a-z]','',k2(r['n']))[:5]
        if f and f in re.sub(r'[^a-z]','',x['PAC'][1].lower()) and x['PAC'][0]>0: d['pac']=[round(x['PAC'][0]),x['PAC'][2]]; us+=x['PAC'][0]/2
    if 'CA' in x: d['cs']=round(x['CA'][0]); d['csi']=x['CA'][2]; us+=x['CA'][0]
    if 'WA' in x: d['wa']=round(x['WA'][0]); us+=x['WA'][0]
    p=band(us,LB)
    if any(k in d for k in('l','cs','wa','e')): p=max(p,2)
    if 'e' in d: p=max(p,band(d['e'][0] or (d['e'][1] or 0)/2,LB))
    if 'DE' in x and x['DE'][3].lower().split()[0][:4]==re.sub(r'^the ','',r['n'].lower())[:4]: d['de']=x['DE'][:3]; p=max(p,2,band(x['DE'][0] or 0,LB))
    if 'FR' in x and k1(x['FR'][2])[:4]==k1(r['n'])[:4]:
        a=x['FR'][0]; d['fr']=[a[0],a[1]] if a and a[0] else []; p=max(p,2,band(a[0][0] if a and a[0] else 0,LB))
    if 'UK' in x and x['UK'][0]>0: d['uk']=[round(x['UK'][0]),x['UK'][2]]; p=max(p,2,band(x['UK'][0]*1.3,PS))
    if w.get('ps') and r['n']!='ABB Group': p=max(p,band(w['ps'],PS))
    # ownership
    gl=GL.get(i) if same else None; n=max(nmap,gl[0] if gl else 0); o=band(n,TI)
    if nmap: d['n']=nmap
    if gl and gl[0]>0: d['g']=[gl[0],gl[3] if k1(gl[3])!=k1(r['n']) else '',gl[1]]
    # government business, averaged per year
    m=[]
    h=U2.get(i) if same else None
    if h and h[0]:
        tot=sum(y[1] for y in h[0]); rec=sum(y[1] for y in h[1])/3 if len(h)>1 else 0
        old=(u[4].get('f') or [0,None]); rid=max(h[0],key=lambda y:y[1])[2]
        if old[0]>rec: d['f']=[old[0],old[1],1]; m.append(old[0])
        elif rec>0: d['f']=[round(rec),rid,0]; m.append(rec)
        else: d['f']=[round(tot),rid,2]; m.append(1)
    elif u[4].get('f') and same: d['f']=u[4]['f'][:2]+[1]; m.append(d['f'][0])
    if i in CC: d['ca']=[CC[i][1],CC[i][3]]; m.append(CC[i][1]*.72)
    if i in TC and TC[i]['val']:
        v=sum(TC[i]['val'].values())/7; d['t']=[round(v),TC[i]['n'],TC[i]['b']]; m.append(v*1.1)
    if i in AU: d['a']=[round(AU[i][0]/3),AU[i][1]]; m.append(AU[i][0]/3*.65)
    g=band(sum(m),FD) if m else 1
    if r.get('nC') or r['s']!=['WR']: g=max(g,2)          # every company in the contract records sells to a prison service
    nb=len(r.get('b',[])); g=max(g,3 if nb>=10 else 1,4 if d.get('r') else 1)
    if not r.get('nC') and not m and g==2: g=2
    r.pop('u',None)
    if p+o+g>3: r['u']=[p+o+g,p,o,g,d]
    c[p+o+g]+=1
json.dump(G,open('comb.new.json','w'),separators=(',',':'),ensure_ascii=False)
print('influence',sorted(c.items())); print('still 3',collections.Counter(r['cc'] for r in RR if not r.get('u')).most_common(8))
for r in sorted(RR,key=lambda r:-(r.get('u') or [0])[0])[:35]: print(r['n'],r['cc'],r['u'][:4],(r.get('z') or [0])[0])
import random; random.seed(3)
print([(r['n'],r['cc'],r['u'][:4],r['u'][4]) for r in random.sample([r for r in RR if r.get('u') and not r.get('w') and r['u'][0]>=8],14)])
