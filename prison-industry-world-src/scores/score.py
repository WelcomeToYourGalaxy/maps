"""Size and influence scores for The Captive Market. Reads combined.json plus the files fetched from the U.S. lobbying
disclosures, the EU Transparency Register, USAspending.gov, TED, Contracts Finder and Wikidata; writes the scores into combined.json."""
from m2 import *            # Wikidata staff matches
from lob import lobby
NOT_SAME={'Snap','Gowan','Sabre','Emergent','Noble','Caliburn','Fountain House, The','United Solutions Company','EQT AB'}  # other firms with the same name
COMB='/home/claude/glob/combined.json'; G=json.load(open(COMB)); R=G['R']
up=lambda x:int(math.floor(x+0.5))
import math
band=lambda v,cuts:1+sum(v>=c for c in cuts)
RV=(10,100,1000,10000); EM=(50,250,5000,50000); LB=(1,1e5,1e6,5e6); PS=(1,1e6,5e6,2e7); FD=(1,1e6,5e7,5e8); TI=(1,3,6,11)
wd={int(k):v for k,v in json.load(open('wdm.json')).items()}; flag={int(k):v for k,v in json.load(open('flag.json')).items()}
# ---- size ----
FL={'micro':3,'small':3,'sme':5,'medium':6,'large':9}
for i,r in enumerate(R):
    w=r.get('w') or {}; r.pop('z',None); r.pop('u',None)
    em,rv=w.get('em'),w.get('rv'); z=None
    if rv or em:
        b=[band(rv,RV) if rv else 0, band(em,EM) if em else 0]; k=[x for x in b if x]
        z=[up(3*sum(k)/len(k)),b[0],b[1],'WR']
    elif i in wd and wd[i][2]=='name' and len(base(r['n']))>=5 and r['n']!='Adelaide University':
        e=int(wd[i][1]); s=band(e,EM); z=[3*s,0,s,'WD',e,wd[i][0]]
    elif i in flag: z=[FL[flag[i][0]],0,0,'FL',flag[i][0],flag[i][1]]
    if z: r['z']=z
# ---- influence: politics ----
EU={x[0]:x for x in json.load(open('eutr.json'))}
EUA={'Google':'Google Ireland Limited and its affiliates','Amazon':'Amazon Europe Core SARL','Novartis':'Novartis International AG','Shell':'Shell Companies','ABB Group':'ABB Ltd','3M':'3M',
'Honeywell Technologies':'Honeywell Europe NV','Abbott Laboratories':'Abbott','Goldman Sachs':'The Goldman Sachs Group, Inc.','HSBC':'HSBC Holdings PLC','UBS':'UBS Group AG','Henkel':'Henkel AG & Co. KGaA','Veolia':'Veolia Environnement',
'Adobe Systems':'Adobe Systems Benelux bvba','Lockheed Martin':'Lockheed Martin Global Inc.','Caterpillar':'Caterpillar Distribution Services Europe bv','Dell Technologies':'Dell Inc.','HP Inc.':'HP Inc','FedEx':'FedEx Express BE BV',
'Verizon':'Verizon Communications Inc','Canon':'Canon Europe Ltd.','Capgemini':'Capgemini Service','Linde Group, The':'Linde plc','Nordea':'Nordea Bank Abp','Bertelsmann':'Bertelsmann SE & Co. KGaA','RELX Group':'RELX','Palantir':'Palantir Technologies Inc.',
'Axon (formerly TASER)':'Axon Enterprise Inc.','IDEMIA (formerly OT-Morpho)':'IDEMIA France','Telio Communications GmbH':'Telio BidCo Germany GmbH','Bridgestone':'Bridgestone Europe','Goodyear Tire & Rubber':'Goodyear Europe B.V',
'Danaher':'Danaher Malta Limited','National Grid':'National Grid Commercial Holdings Limited','Electrolux':'Electrolux Home Products Europe','Teva Pharmaceuticals':'Teva Pharmaceuticals Europe BV','Sandoz Pharmaceuticals':'Sandoz International GmbH',
'Blackstone':'The Blackstone Group','Carlyle Group, The':'Carlyle','EQT AB':'EQT Group','Ernst & Young':'Ernst & Young Core Business Services BV'}
eum={int(k):v for k,v in json.load(open('eum.json')).items()}
for i,r in enumerate(R):
    if r['n'] in EUA and (r.get('w') or r['n'].startswith('Telio')): eum[i]=EU[EUA[r['n']]]
# ---- influence: federal contracts ----
fed={}
VAR2={'Amazon':['amazon com'],'Raytheon Technologies (dba RTX)':['rtx'],'Honeywell Technologies':['honeywell international'],'Axon (formerly TASER)':['axon enterprise'],'Palantir':['palantir technologies'],'Aramark':['aramark services'],'Dell Technologies':['dell'],'ManTech':['mantech international']}
ua={x[0]:x for x in json.load(open('usa.json'))}
for r in R:
    w=r.get('w')
    if not w: continue
    x=ua.get(w['i']); ks={base(r['n'])}|set(VAR2.get(r['n'],[]))
    if not x or isinstance(x[2],str) or r['n'] in NOT_SAME: continue
    h=[y for y in x[2] if y[0] and ck(y[0]) in ks and y[2]>0]
    if not h: continue
    P=[y for y in h if y[1]=='P']; y=max(P or h,key=lambda y:y[2]); fed[w['i']]=(round(y[2]),y[3],y[0])
# ---- influence: ties ----
T=collections.defaultdict(set); grp=collections.defaultdict(list)
for i,r in enumerate(R):
    w=r.get('w') or {}
    for f in ('pa','ch','iv'):
        for x in w.get(f,[]):
            if x[0]>=0 and x[0]!=i: T[i].add(x[0]); T[x[0]].add(i)
    if r.get('g'): grp[r['g']].append(i)
for v in grp.values():
    for a in v: T[a]|=set(v)-{a}
SUBOP={i for i,s in enumerate(G['WSUBS']) if s in('Private Prison Operator','Immigration Detention Operator')}
for i,r in enumerate(R):
    w=r.get('w') or {}; same=r['n'] not in NOT_SAME
    l=lobby(r) if w and same else None; e=eum.get(i) if same or r['n']=='EQT AB' else None
    lb=l[0] if l else 0; hi=0
    p=max(band(lb,LB), 2 if l else 1)
    if e: hi=e[7] or 0; p=max(p,2,band(e[6] or hi/2,LB))
    ps=w.get('ps') or 0
    if r['n']=='ABB Group': ps=0      # copied from GEO Group by mistake in the source
    p=max(p,band(ps,PS))
    n=len(T[i]); o=band(n,TI)
    fd=fed.get(w.get('i')); nb=len(r.get('b',[])); runs=bool(r.get('op')) or bool(SUBOP&set(w.get('sub',[])))
    g=max(band(fd[0],FD) if fd else 1, 3 if nb>=10 else 2 if nb>=2 else 1, 4 if runs else 1)
    u=[p+o+g,p,o,g]
    if sum(u[1:])>3:
        d={}
        if l: d['l']=round(lb); d['c']=min((re.sub(r'^\W+','',x) for x in l[1]),key=len)
        if e: d['e']=[e[6],e[7],e[8]]
        if fd: d['f']=[fd[0],fd[1]]
        if n: d['n']=n
        if nb>1: d['b']=nb
        if runs: d['r']=1
        u.append(d); r['u']=u
json.dump(G,open(COMB,'w'),separators=(',',':'),ensure_ascii=False)
print('size',sum('z' in r for r in R),collections.Counter(r['z'][0] for r in R if 'z' in r),collections.Counter(r['z'][3] for r in R if 'z' in r))
print('infl',collections.Counter((r.get('u') or [3])[0] for r in R))
for k in (1,2,3): print(k,collections.Counter((r.get('u') or [3,1,1,1])[k] for r in R))
for r in sorted(R,key=lambda r:-(r.get('u') or [0])[0])[:40]: print(r['n'],r['cc'],r['u'],r.get('z'))
