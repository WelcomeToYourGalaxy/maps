"""Second round of size and influence scores: adds national registers to the first round. Writes into combined.json."""
from common import *
import math,statistics,html as _h
COMB='/home/claude/glob/combined.json'; G=json.load(open(COMB)); RR=G['R']; assert len(RR)==len(R)
J=lambda f:json.load(open(f)); ii=lambda d:{int(k):v for k,v in d.items()}
band=lambda v,c:1+sum(v>=x for x in c)
RV=(10,100,1000,10000); EM=(50,250,5000,50000); up=lambda x:int(math.floor(x+0.5))
FX={'USD':1,'CAD':.72,'EUR':1.1,'RON':.22,'GBP':1.3,'AUD':.65}
multi=lambda n:len([t for t in base(cl(n)).split() if t not in GENT])>=2
ok=lambda l,n:l in(1,3) or (l==2 and multi(n))
S={}  # i -> [src, staff lo, staff hi, staff band, revenue $M, year, ref]
def put(i,src,sb=0,txt='',rev=None,yr='',ref=''):
    S.setdefault(i,[]).append((src,sb,txt,rev,yr,ref))
# Romania, France, Norway, Czechia
FRT={'00':(0,0),'01':(1,2),'02':(3,5),'03':(6,9),'11':(10,19),'12':(20,49),'21':(50,99),'22':(100,199),'31':(200,249),'32':(250,499),'41':(500,999),'42':(1000,1999),'51':(2000,4999),'52':(5000,9999),'53':(10000,0)}
CZT={'110':(0,0),'120':(1,5),'130':(6,9),'210':(10,19),'220':(20,24),'230':(25,49),'240':(50,99),'310':(100,199),'320':(200,249),'330':(250,499),'340':(500,999),'410':(1000,1499),'420':(1500,1999),'430':(2000,2499),'440':(2500,2999),'450':(3000,3999),'460':(4000,4999),'470':(5000,9999),'510':(10000,0)}
rng=lambda a,b:(f'{a:,} or more' if b==0 and a else 'no' if b==0 else f'{a:,} to {b:,}')
for x in J('natl.json'):
    if not x[2] or str(x[2]).startswith('ERR'): continue
    i,c,nm,idn,yr,e,rv,ex=x
    if c=='RO':
        if k1(nm or '') not in {k1(a) for a in alts(R[i])}: continue
        e=e or 0; rv=rv or 0
        if e or rv: put(i,'RO',band(e,EM) if e else 0,f'{e:,}' if e else '',rv*FX['RON']/1e6 if rv else None,yr,idn)
    elif c=='FR':
        t=FRT.get(e or ''); rm=rv*FX['EUR']/1e6 if rv and rv>0 else None
        if t or rm: put(i,'FR',band(t[0],EM) if t else 0,rng(*t) if t else '',rm,yr if rm else '',idn)
    elif c=='CZ':
        t=CZT.get(e or ''); 
        if t: put(i,'CZ',band(t[0],EM),rng(*t),None,'',idn)
    elif c=='NO' and e: put(i,'NO',band(e,EM),f'{e:,}',None,'',idn)
# Canada
c=J('ca_m.json')
CB={'Self-employed':(1,'1, self-employed'),'200 to 499 employees':(3,'200 to 499'),'5000 employees and over':(4,'5,000 or more')}
def cbb(e):
    if e in CB: return CB[e]
    m=re.findall(r'\d+',e.replace(',',''))
    if not m: return None
    n=int(m[0]); return (band(n,EM),e.replace(' employees','') if len(m)>1 else f'{n:,}') if n else None
for i,v in ii(c['CB']).items():
    v=[x for x in v if ok(x[0],x[2])]; 
    if not v: continue
    b=min(x[0] for x in v); v=sorted([x for x in v if x[0]==b],key=lambda x:x[1][0])[-6:]
    d=collections.Counter(x[1][1] for x in v).most_common(1)[0][0]; t=cbb(d)
    if t: put(i,'CB',t[0],t[1],None,max(x[1][0] for x in v if x[1][1]==d))
QC=dict(A=(1,'1 to 5'),B=(1,'6 to 10'),C=(1,'11 to 25'),D=(1,'26 to 49'),E=(2,'50 to 99'),F=(2,'100 to 249'),G=(3,'250 to 499'),H=(3,'500 to 749'),I=(3,'750 to 999'),J=(3,'1,000 to 2,499'),K=(3,'2,500 to 4,999'),L=(4,'more than 5,000'))
for i,v in ii(c['QC']).items():
    v=[x for x in v if ok(x[0],x[2])]
    if not v: continue
    b=min(x[0] for x in v); v=[x for x in v if x[0]==b]; a=[x for x in v if x[1][2]=='IM'] or v
    bs={QC[x[1][1]][0] for x in a}
    if len({x[1][0] for x in a})>1 and len(bs)>1: continue      # several different firms share the name
    x=max(a,key=lambda x:x[1][1]); put(i,'QC',*QC[x[1][1]],None,'',x[1][0])
def num(v): 
    v=[x for x in v if ok(x[0],x[2])]; 
    if not v: return None
    b=min(x[0] for x in v); return [x for x in v if x[0]==b]
for i,v in ii(c['OD']).items():
    v=num(v)
    if v:
        t=str(v[-1][1]); m=re.findall(r'\d+',t.replace(',','').replace('.0',''))
        if m: put(i,'OD',band(int(m[0]),EM),t.replace('.0','').replace('-',' to '))
for i,v in ii(c['VA']).items():
    v=num(v)
    if v: y,e=max(v,key=lambda x:x[1][0])[1]; put(i,'VA',band(e,EM),f'{int(e):,}',None,'20'+str(y)[-2:])
for i,v in ii(J('cra_m.json')).items():
    if v.get('rev') or v.get('ft'): put(i,'CR',band(v['ft'],EM) if v.get('ft') else 0,f"{v['ft']:,} full-time" if v.get('ft') else '',v['rev']*FX['CAD']/1e6 if v.get('rev',0)>0 else None,'2024')
# United States
u=collections.defaultdict(list)
for f in('us_m.json','us_m2.json'):
    for i,l,s,n,v in J(f):
        if ok(l,n) and (l!=3 or f=='us_m2.json'): u[i].append((l,s,n,v))
for i,v in u.items():
    b=min(x[0] for x in v); v=[x for x in v if x[0]==b]
    for s in('5500','PPP'):
        w=[x[3] for x in v if x[1]==s]
        if not w: continue
        e=max(w) if len({band(x,EM) for x in w})==1 or s=='5500' else int(statistics.median(w))
        put(i,'55' if s=='5500' else 'PP',band(e,EM),f'{e:,}',None,'2024' if s=='5500' else '2020'); 
for i,l,s,n,v in J('irs_m.json'):
    if l in(1,3) and v>0: put(i,'IR',0,'',v/1e6)
# United Kingdom, Australia
uk=J('uk_m.json'); GP={'Less than 250':(2,'under 250'),'250 to 499':(3,'250 to 499'),'500 to 999':(3,'500 to 999'),'1,000 to 4,999':(3,'1,000 to 4,999'),'5,000 to 19,999':(4,'5,000 to 19,999'),'20,000 or more':(4,'20,000 or more')}
for i,v in ii(uk['GPG']).items():
    v=[x for x in v if x[0]==1 or multi(x[2])]
    if v: x=max(v,key=lambda x:(-x[0],x[1])); put(i,'GP',*GP[x[3]],None,str(x[1]))
WG={'<250':(2,'under 250'),'250-499':(3,'250 to 499'),'500-999':(3,'500 to 999'),'1000-4999':(3,'1,000 to 4,999'),'5000+':(4,'5,000 or more')}
au=ii(J('au_m.json')); byn={r['n']:i for i,r in enumerate(R) if r['cc']=='AU'}
for n,t in (('Motorola Solutions Pty Ltd','500-999'),('Cleanaway Pty Ltd','5000+')):
    if n in byn: put(byn[n],'WG',*WG[t],None,'2024')
for i,v in au.items():
    v=sorted(v,key=lambda x:(x[0],{'2':0,'4':1,'3':2}[x[1]])); x=v[0]
    if isinstance(x[3],int): put(i,'WG',band(x[3],EM),f'{x[3]:,}',None,'2024')
    elif x[3] in WG: put(i,'WG',*WG[x[3]],None,'2024')
# size labels
LB=collections.defaultdict(collections.Counter)
for i,v in ii(J('tedp.json')).items():
    for k,n in v['f'].items(): LB[i][k]+=n
for i,v in ii(J('tedcsv.json')).items():
    for k,n in v['sme'].items(): LB[i]['sme' if k=='Y' else 'large']+=n
def label(c):
    big=c.get('large',0); small=sum(c.values())-big
    if big and small and max(big,small)<2*min(big,small): return None
    if big>small: return 'large',big
    e=collections.Counter({k:v for k,v in c.items() if k in('micro','small','medium')}).most_common(1)
    return (e[0][0] if e else 'sme'),small
CH={'MICRO ENTITY':'micro','SMALL':'small','TOTAL EXEMPTION FULL':'small','TOTAL EXEMPTION SMALL':'small','UNAUDITED ABRIDGED':'small','AUDITED ABRIDGED':'small','MEDIUM':'medium','FULL':'full','GROUP':'full','AUDIT EXEMPTION SUBSIDIARY':'full'}
ch={}
for i,v in ii(uk['CH']).items():
    v=[x for x in v if x[0]==1 and x[3] in CH]; 
    if len({CH[x[3]] for x in v})==1: ch[i]=(CH[v[0][3]],v[0][1])
usb={x[0]:x for x in J('usb.json') if x[1]}; ind=ii(J('indiv.json')); s2=ii(c['S2'])
FLS={'micro':3,'small':3,'sme':5,'medium':6,'large':9}
ORD=['RO','FR','55','CB','GP','WG','NO','CZ','CR','IR','PP','QC','OD','VA']
why=collections.Counter(); 
for i,r in enumerate(RR):
    z=r.get('z')
    if z and z[3]=='WR': continue
    c=sorted(S.get(i,[]),key=lambda x:ORD.index(x[0]))
    x=next((x for x in c if x[0]=='RO' or x[1] or x[3]),None)
    if x and not(z and z[3]=='WD' and x[0] not in('RO','FR','NO')):
        rb=band(x[3],RV) if x[3] else 0; k=[b for b in(rb,x[1]) if b]; r['z']=[up(3*sum(k)/len(k)),rb,x[1],x[0],x[2],round(x[3],2) if x[3] else 0,str(x[4] or ''),str(x[5] or '')]
    elif z and z[3] in('WD','FL'): pass
    elif i in LB and label(LB[i]): f,n=label(LB[i]); r['z']=[FLS[f],0,0,'FL',f,n]
    elif i in ch: f,n=ch[i]; r['z']=[6 if f=='full' else FLS[f],0,0,'CH',f,n]
    elif i in usb and ('small_business' in usb[i][1])!=('other_than_small_business' in usb[i][1]):
        sb='small_business' in usb[i][1]; r['z']=[5 if sb else 9,0,0,'SB','small' if sb else 'large',usb[i][3]]
    elif i in s2 and any(ok(a[0],a[2]) for a in s2[i]): r['z']=[9,0,0,'S2']
    elif i in ind: r['z']=[3,0,0,'PE',ind[i]]
    if r.get('z'): why[r['z'][3]]+=1
n=sum(bool(r.get('z')) for r in RR); print('scored',n,'of',len(RR),why); print('left',collections.Counter(r['cc'] for r in RR if not r.get('z')).most_common(14))
print(collections.Counter(r['z'][0] for r in RR if r.get('z')))
# check: registers against the first round's independent figures
if __name__=='__main__':
    o=json.load(open('/home/claude/score/comb.pre_scores.json'))['R']; d=collections.Counter(); ex=[]
    for i,r in enumerate(R):
        w=r.get('w') or {}
        if w.get('em') and S.get(i):
            for x in S[i]:
                if x[1]: k=abs(x[1]-band(w['em'],EM)); d[(x[0],k)]+=1; ex.append((r['n'],w['em'],x[0],x[2])) if k>=2 else 0
    print(sorted(d.items())); print(ex[:25])
#json.dump(G,open('comb.size2.json','w'),separators=(',',':'),ensure_ascii=False)
# ---- spelling variants found by postcode or near-identical name ----
DENY={'DBA PROJECT LTD','CapitalG','Paulson','Signature','A&S Builders','ECOLE DE LANGUES ABCE INC','GDI SERVICES CANADA LP','Corps of Commissionaires','Colt Service Ltd','Samuel Broome','Micro Distributing'}
g=collections.defaultdict(list)
for o in J('fz.json'):
    if R[o[0]]['n'] not in DENY and o[4]>=(90 if R[o[0]]['cc']!='US' else 84): g[o[0]].append(o)
add=0
for i,v in g.items():
    if RR[i].get('z'): continue
    m=max(x[4] for x in v); v=[x for x in v if x[4]==m]; z=None
    for s in('55','CB','PP','QC','OD','CH'):
        w=[x for x in v if x[1]==s]
        if not w: continue
        if s in('55','PP'): e=int(statistics.median(x[3] for x in w)); b=band(e,EM); z=[3*b,0,b,s,f'{e:,}',0,'2024' if s=='55' else '2020','']
        elif s=='CB':
            y=max(w,key=lambda x:x[3][0])[3]; t=cbb(y[1]); z=[3*t[0],0,t[0],'CB',t[1],0,y[0],''] if t else None
        elif s=='QC': t=QC[w[0][3][1]]; z=[3*t[0],0,t[0],'QC',t[1],0,'',w[0][3][0]]
        elif s=='OD':
            q=re.findall(r'\d+',str(w[0][3]).replace('.0','')); b=band(int(q[0]),EM); z=[3*b,0,b,'OD',' to '.join(q),0,'','']
        else:
            q={CH.get(x[3][1]) for x in w}-{None}
            if len(q)==1: f=q.pop(); z=[6 if f=='full' else FLS[f],0,0,'CH',f,next(x[3][0] for x in w if CH.get(x[3][1]))]
        if z: break
    if z: RR[i]['z']=z; add+=1
print('variants',add,'scored',sum(bool(r.get('z')) for r in RR))
json.dump(G,open('comb.size2.json','w'),separators=(',',':'),ensure_ascii=False)
