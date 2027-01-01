"""Full audit of the map's data, January 2027. Reads the page as published on 1 January 2027 and writes combined.json for build_c.py.
   python3 audit/audit_fix.py OLD_PAGE.html combined.json        (run from prison-industry-world-src)
Removes contracts that are not about prisons and records that are not companies, merges one company listed under several spellings,
clears or repairs figures that belong to another firm, adds facility updates, and works both scores out again."""
import sys,json,re,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lists import *
H=open(sys.argv[1],encoding='utf-8').read()
D=json.loads(re.search(r'^var DATA = (.*);$',H,re.M).group(1))
R,B,T,F=D['R'],D['B'],D['T'],D['F']
HERE=os.path.dirname(os.path.abspath(__file__)); J=lambda f:json.load(open(os.path.join(HERE,f),encoding='utf-8'))
log=collections.Counter()
band=lambda v,c:1+sum(v>=x for x in c)
FD=(1,1e6,5e7,5e8); TI=(1,3,6,11); LB=(1,1e5,1e6,5e6); RB=(10,100,1000,10000); SB=(50,250,5000,50000)
num=lambda x:float(x) if isinstance(x,(int,float)) or re.fullmatch(r'-?\d+(\.\d+)?',str(x or '')) else 0
SUBOP={i for i,s in enumerate(D['WSUBS']) if s in('Private Prison Operator','Immigration Detention Operator')}
def sc(a,b):
    v=[x for x in(a,b) if x]; return int(3*sum(v)/len(v)+.5) if v else 0
# ---- scores worked out again from their evidence ----
def ties(R):
    T=collections.defaultdict(set); g=collections.defaultdict(list)
    for i,r in enumerate(R):
        w=r.get('w') or {}
        for f in('pa','ch','iv'):
            for x in w.get(f,[]):
                if x[0]>=0 and x[0]!=i: T[i].add(x[0]); T[x[0]].add(i)
        if r.get('g'): g[r['g']].append(i)
    for v in g.values():
        for a in v: T[a]|=set(v)-{a}
    return T
def gov(r,d):
    m=[]
    if 'f' in d: m.append(1 if len(d['f'])>2 and d['f'][2]==2 else d['f'][0])
    if 'ca' in d: m.append(d['ca'][0]*.72)
    if 't' in d: m.append(d['t'][0]*1.1)
    if 'a' in d: m.append(d['a'][0]*.65)
    g=band(sum(m),FD) if m else 1
    if r.get('nC') or r['s']!=['WR']: g=max(g,2)
    return max(g,3 if len(r.get('b',[]))>=10 else 1,4 if d.get('r') else 1)
def own(d): return band(max(d.get('n',0),(d.get('g') or [0])[0]),TI)
if '--check' in sys.argv:
    Ti=ties(R); bad=collections.Counter()
    for i,r in enumerate(R):
        u=r.get('u') or [3,1,1,1,{}]; d=u[4] if len(u)>4 else {}
        if gov(r,d)!=u[3]: bad['gov']+=1; print('gov',i,r['n'],u,gov(r,d),len(r.get('b',[]))) if bad['gov']<9 else 0
        if own(d)!=u[2]: bad['own']+=1; print('own',i,r['n'],u) if bad['own']<9 else 0
        if d.get('n',0)!=len(Ti.get(i,())): bad['n']+=1; print('n',i,r['n'],u,len(Ti.get(i,()))) if bad['n']<9 else 0
        if d.get('b',0)!=(len(r.get('b',[])) if len(r.get('b',[]))>1 else 0): bad['b']+=1; print('b',i,r['n'],u,len(r.get('b',[]))) if bad['b']<9 else 0
    print(bad); sys.exit()
OLD=[dict(n=r['n'],cc=r['cc'],has=bool(r.get('z'))) for r in R]
for i,r in enumerate(R): r['_i']=i
# ==== 1. contracts that are not about prisons ====
OFF=set(J('offtopic.json'))|DROP_EU
bad=lambda c:c[5] in OFF or (c[6]=='UK' and c[5].startswith(DROP_UK))
seen=collections.defaultdict(lambda:[0,0])
for r in R:
    for c in r.get('C',[]): seen[c[2]][bad(c)]+=1
WHOLE={b for b,(ok,no) in seen.items() if no and not ok}      # a buyer whose every listed contract was off topic
def recount(r):
    C=r.get('C',[])
    d=[c[0] for c in C if c[0]]
    if C and r['nC']<=len(C):
        for k in('y0','y1'): r.pop(k,None)
        if d: r['y0'],r['y1']=min(d)[:4],max(d)[:4]
        m=max(((num(c[3]),c[4]) for c in C if num(c[3])>0),default=None)
        r.pop('mx',None)
        if m: r['mx']=[m[0],m[1]]
    r['s']=[s for s in r['s'] if s in('WR','OP') or any(c[6]==s for c in C) or r['nC']>len(C)]
for r in R:
    C=r.get('C',[]); x=[c for c in C if bad(c)]
    if not x: continue
    n=collections.Counter(c[2] for c in x); b=[]
    for bi,k in r.get('b',[]):
        k=0 if bi in WHOLE else k-n.get(bi,0)
        if k>0: b.append([bi,k])
    r['b']=b; r['C']=[c for c in C if not bad(c)]; log['off-topic contracts']+=r['nC']-sum(k for _,k in b); r['nC']=sum(k for _,k in b)
    for c in x:
        if r.get('v') and c[4] in r['v']: r['v'][c[4]]=max(0,r['v'][c[4]]-num(c[3]))
    recount(r)
dead={r['_i'] for r in R if not r['nC'] and not r.get('w') and not r.get('op')}
log['companies left with no prison contract']=len(dead)
dead|=set(NOT_CO); log['entries that are not companies']=len(NOT_CO)
# ==== 2. one company under several spellings ====
P=list(range(len(R)))
def fd(x):
    while P[x]!=x: P[x]=P[P[x]]; x=P[x]
    return x
def join(l):
    l=[x for x in l if x not in dead]
    for x in l[1:]: P[fd(x)]=fd(l[0])
wn=lambda l:sum(1 for x in l if R[x].get('w'))
for g in J('dups_exact.json'):
    if wn(g)>1 or g in NOT_SAME_EXACT: continue
    join(g)
for p in J('dups_near.json')+SAME: join(p)
ix={(r['cc'],r['n']):r['_i'] for r in R}
for cc,n,l in BY_NAME:
    if (cc,n) in ix: join([ix[cc,n]]+l)
    else: print('no such name',cc,n)
G=collections.defaultdict(list)
for i in range(len(R)):
    if i not in dead: G[fd(i)].append(i)
LO=['none','country','state','registry','town','zip','postcode','facility','street']
ZP=['FL','PE','SB','CH','S2','VA','OD','QC','CB','WD','PP','55','IR','CR','WG','GP','CZ','NO','RO','FR','WR']
to={}
for root,l in G.items():
    l.sort(key=lambda i:(-bool(R[i].get('w')),-bool(R[i].get('op')),-(R[i].get('nC') or 0),i)); p=R[l[0]]
    for i in l: to[i]=l[0]
    if len(l)==1: continue
    M=[R[i] for i in l]; log['duplicate entries merged']+=len(l)-1
    assert sum(bool(r.get('w')) for r in M)<=1,[r['n'] for r in M]
    best=max(M,key=lambda r:LO.index(r['lo']) if r['lo'] in LO else 0)
    if not p.get('w') and LO.index(best['lo'])>LO.index(p['lo']):
        for k in('x','y','lo','ci','st'):
            p.pop(k,None)
            if k in best: p[k]=best[k]
    if p.get('w') and not p.get('n2') and p['nC']==0: p['n2']=max(M[1:],key=lambda r:r['nC'])['n']
    p['s']=list(dict.fromkeys(s for r in M for s in r['s']))
    sec=collections.Counter()
    for r in M:
        for q,s in enumerate(r['sec']): sec[s]+=(r['nC'] or 1)/(q+1)
    p['sec']=p['sec']+[s for s,_ in sec.most_common() if s not in p['sec']]
    other=next((i for i,s in enumerate(D['SECT']) if s=='Other'),None)
    if p['sec'][0]==other and len(p['sec'])>1: p['sec']=p['sec'][1:]
    b=collections.Counter()
    for r in M:
        for k,n in r.get('b',[]): b[k]+=n
    if b: p['b']=[[k,n] for k,n in b.most_common()]
    C={}; tot=sum(r['nC'] for r in M); all_=[c for r in M for c in r.get('C',[])]
    for c in all_: C.setdefault(tuple(map(str,c[:6])),c)
    dup=len(all_)-len(C); y=[r[k] for r in M for k in('y0','y1') if r.get(k)]
    C=sorted(C.values(),key=lambda c:str(c[0]),reverse=True); p['C']=C[:max(12,len(p.get('C',[])))] ; p['nC']=max(tot-dup,len(p['C']))
    if y: p['y0'],p['y1']=min(y),max(y)
    m=max((r['mx'] for r in M if r.get('mx')),key=lambda m:m[0],default=None)
    if m: p['mx']=m
    v=collections.Counter()
    for r in M:
        for k,n in (r.get('v') or {}).items(): v[k]+=n
    if v: p['v']=dict(v)
    if not p.get('g'):
        g=next((r['g'] for r in M if r.get('g')),None)
        if g: p['g']=g
    op=[]; 
    for r in M:
        for o in r.get('op',[]):
            if o[0] not in [q[0] for q in op]: op.append(o)
    if op: p['op']=op
    z=[r['z'] for r in M if r.get('z') and r['_i'] not in CLEAR_Z]
    if z and not p.get('w') or (z and not p.get('z')): p['z']=max(z,key=lambda z:(ZP.index(z[3]) if z[3] in ZP else -1,z[0]))
    elif p.get('z') and p['_i'] in CLEAR_Z and not z: p.pop('z')
    U=[r['u'][4] for r in M if r.get('u') and len(r['u'])>4 and r['u'][4]]; d={}
    pol=1
    for r in M:
        if r.get('u'): pol=max(pol,r['u'][1])
    for e in U:
        for k,x in e.items():
            if k not in d: d[k]=x
            elif isinstance(x,list) and x and isinstance(x[0],(int,float)) and x[0]>(d[k][0] if d[k] else 0): d[k]=x
            elif isinstance(x,(int,float)) and not isinstance(x,bool) and x>d[k]: d[k]=x
    p['u']=[0,pol,1,1,d]
gone=dead|{i for i in to if to[i]!=i}
# a facility names its companies; make each name lead to its record (Serco's 12 facilities did not)
for q,f in enumerate(F):
    for k,c in enumerate(f['co']):
        l=[r for r in R if r['_i'] not in gone and any(o[0]==q for o in r.get('op',[]))]
        if any(c in(r['n'],r.get('n2')) for r in l): continue
        m=[r for r in l if r['n'].startswith(c) or c in [R[i]['n'] for i in to if to[i]==r['_i']]]
        if len(m)==1: f['co'][k]=m[0]['n']; log['facility links repaired']+=1
        else: print('no company record for',f['n'],c)
# ==== 3. size and influence figures ====
by={}
for r in R:
    if r['_i'] not in gone: by.setdefault(r['n'],[]).append(r)
for i in CLEAR_Z:
    r=R[to.get(i,i)]
    if r is R[i] and r.get('z') and len(G[fd(i)])==1: r.pop('z'); log['size figures cleared']+=1
NP=[r for r in R if r.get('z') and r['z'][3]=='PE' and r['n'].startswith(tuple(NOT_PERSON))]
for r in NP: r.pop('z'); log['wrongly scored as one person']+=1
ev=lambda r:r.setdefault('u',[3,1,1,1,{}])[4]
def one(n,cc): 
    l=[r for r in by[n] if r['cc']==cc]; assert len(l)==1,(n,cc,len(l)); return l[0]
r=one('Clark Construction','US'); [ev(r).pop(k,None) for k in('f','l','c')]; r['u'][1]=1
r=one('Volvo','SE'); [ev(r).pop(k,None) for k in('e','l','c')]; r['u'][1]=1
r=one('Pioneer Industries','US'); ev(r).pop('f',None)
r=one('Key Systems','US'); ev(r).pop('g',None)
r=next(r for r in by['MTC Australia'] if r['cc']=='AU'); r.pop('z',None); ev(r).pop('a',None); MTCAU=r
# Secure Journeys is the local subsidiary that holds the immigration detention contract
SJ=one('SECURE JOURNEYS PTY LTD','AU'); SJ['g']='MTC'; SJ['op']=[[27,'holds the contract; a subsidiary of MTC']]; ev(SJ)['r']=1
if 'OP' not in SJ['s']: SJ['s'].append('OP')
BIGG=J('large_groups.json'); EXTRA=J('looked_up.json') if os.path.exists(os.path.join(HERE,'looked_up.json')) else {}
for i,g in BIGG.items():
    i=int(i)
    if i in dead: continue
    r=R[to.get(i,i)]
    if r.get('z') and r['z'][3] not in('FL','PE'): continue
    r['z']=[9,0,0,'LG',g]; log['scored as part of a large group']+=1
for i,z in EXTRA.items():
    r=R[to.get(int(i),int(i))]
    if r.get('z') and r['z'][3] not in('FL','LG') : print('already scored',r['n'],r['z']); continue
    r['z']=z; log['sizes looked up by hand']+=1
for i in J('persons.json'):
    r=R[to.get(i,i)]
    if not r.get('z') and i not in dead: r['z']=[3,0,0,'PE','p']; log['contracts in one person\'s name']+=1
for r in R:
    if r['cc']=='CA' and not r.get('z') and r['_i'] not in dead and to.get(r['_i'])==r['_i'] and re.search(r"^(DR|DRA|DRE)\.? [A-Z]|, ?(MD|PH\.?D|OD|DDS)\b|\bDR\.?$|\b(OD|DDS|DMD)$",r['n'],re.I) and not re.search(r'INC|LTD|CORP',r['n'].upper()): r['z']=[3,0,0,'PE','dr']; log['one professional']+=1; print('dr',r['n'])
# Worth Rises figures that contradict each other, and public contracts as the least a company can earn
def floor(r):
    d=(r.get('u') or [0]*4+[{}])[4]; m=[]
    if 'f' in d and not(len(d['f'])>2 and d['f'][2]==2): m.append((d['f'][0],'f'))
    if 'ca' in d: m.append((d['ca'][0]*.72,'ca'))
    if 'a' in d: m.append((d['a'][0]*.65,'a'))
    return max(m,default=(0,''))
for r in R:
    if r['_i'] in gone: continue
    w=r.get('w') or {}; z=r.get('z'); f,src=floor(r)
    if z and z[3]=='WR':
        ig=IGNORE.get(r['n'].split(' (')[0],'').split() if r['cc'] in('US','GB','SE') else []
        a=0 if 'rv' in ig or not w.get('rv') else band(w['rv'],RB); b=0 if 'em' in ig or not w.get('em') else band(w['em'],SB)
        x={}
        if ig: x['ig']=ig; log['contradictory Worth Rises figures set aside']+=1
        if f>=1e7 and band(f/1e6,RB)>(a or 0) and (a or 'rv' in ig): a=band(f/1e6,RB); x['fl']=1; log['revenue raised to the level of federal contracts']+=1
        if r['n']=='Volvo' and r['cc']=='SE': r['z']=[9,0,0,'LG','Geely']; continue
        r['z']=[sc(a,b),a,b,'WR']+([x] if x else [])
    elif (not z or z[3] in('FL','PE','SB')) and f>=1e7:
        a=band(f/1e6,RB)
        if not z or sc(a,0)>z[0]: r['z']=[sc(a,0),a,0,'PC',src]; log['scored from the size of its public contracts']+=1
# brands, divisions and subsidiaries of a large company on this map, per Worth Rises' ownership records
INV=D['SECT'].index('Investors') if 'Investors' in D['SECT'] else 15
for r in R:
    w=r.get('w') or {}
    if r.get('z') or r['_i'] in gone: continue
    q=[R[to.get(x[0],x[0])] for x in w.get('pa',[]) if x[0]>=0]
    q=[x for x in q if INV not in x['sec'] and (x.get('z') or [0])[0]>=11]
    if q: r['z']=[9,0,0,'LG',q[0]['n'].split(' (')[0],1]; log['brands and divisions of a large company']+=1
# ==== 4. facilities ====
from facilities_update import UPDATE
for f in F:
    if f['n'] in UPDATE: f.update(UPDATE[f['n']]); log['facility records updated']+=1
F[27]['co'].append('SECURE JOURNEYS PTY LTD')
for o in MTCAU['op']:
    if o[0]==26: o[1]='operator until 30 September 2026'
# ==== 5. renumber ====
keep=[r for r in R if r['_i'] not in gone]; new={r['_i']:k for k,r in enumerate(keep)}
def m_(i): return new[to[i]] if i in to and to[i] in new else -1
for r in keep:
    w=r.get('w') or {}
    for k in('pa','ch','iv'):
        for x in w.get(k,[]):
            if x[0]>=0: x[0]=m_(x[0])
    for k in('sc','sd','sl','sf','so'):
        if isinstance(w.get(k),dict) and 'see' in w[k]: assert (w[k]['see'] in new),(r['n'],w[k]); w[k]['see']=new[w[k]['see']]
for r in keep: del r['_i']
Ti=ties(keep)
for i,r in enumerate(keep):
    u=r.get('u') or [3,1,1,1,{}]; d=u[4] if len(u)>4 else {}
    n=len(Ti.get(i,())); d.pop('n',None); d.pop('b',None)
    if n: d['n']=n
    if r.get('op') or SUBOP&set((r.get('w') or {}).get('sub',[])): d['r']=1
    if len(r.get('b',[]))>1: d['b']=len(r['b'])
    p,o,g=u[1],own(d),gov(r,d); r.pop('u',None)
    if p+o+g>3: r['u']=[p+o+g,p,o,g,d]
# unused buyers and titles go too
ub=sorted({b for r in keep for b,_ in r.get('b',[])}|{c[2] for r in keep for c in r.get('C',[])}); ut=sorted({c[1] for r in keep for c in r.get('C',[]) if isinstance(c[1],int)})
nb={b:i for i,b in enumerate(ub)}; nt={t:i for i,t in enumerate(ut)}
for r in keep:
    if 'b' in r: r['b']=[[nb[b],n] for b,n in r['b']]
    for c in r.get('C',[]):
        c[2]=nb[c[2]]
        if isinstance(c[1],int): c[1]=nt[c[1]]
D['B']=[B[b] for b in ub]; D['T']=[T[t] for t in ut]; D['R']=keep
json.dump(D,open(sys.argv[2],'w',encoding='utf-8'),separators=(',',':'),ensure_ascii=False)
if '--map' in sys.argv: json.dump({str(new[to[i]]):i for i in to if to[i]==i},open('newold.json','w'))
print(len(OLD),'->',len(keep)); [print(f'{v:6}',k) for k,v in log.items()]
U=[r for r in keep if not r.get('z')]; print('unscored',len(U),collections.Counter(r['cc'] for r in U).most_common(6))
print('sources',collections.Counter(r['z'][3] for r in keep if r.get('z')))
