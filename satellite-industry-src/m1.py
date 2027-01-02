import json, re, collections
from g1 import rd
from wd import norm
org=rd('orgs.tsv'); ORG={r['Code']:r for r in org}
GD=json.load(open('gcat_orgs.json')); G=GD['rows']
W=json.load(open('wd_props.json')); CAND=json.load(open('wd_cand.json'))
ISO={'UK':'GB','J':'JP','D':'DE','F':'FR','I':'IT','E':'ES','S':'SE','L':'LU','N':'NO','T':'TH','B':'BE','P':'PT','UAE':'AE','SU':'RU','BGN':'BG','MYM':'MM','ESIB':'ES','KORS':'CW','HK':'HK','PR':'PR','CZ':'CZ'}
def iso(st): return ISO.get(st,st if len(st)==2 else '')
BAD=('human','family name','given name','disambiguation','film','album','song','taxon','asteroid','satellite','artificial satellite','spacecraft','communications satellite','Earth observation satellite','village','city','town','ship','book','scholarly article','television series','band','video game','mountain','river','street','racehorse')
name2q=collections.defaultdict(set)
for q,names in CAND.items():
    for n in names: name2q[n].add(q)
def good(q,st):
    w=W.get(q)
    if not w: return 0
    ty=set((w.get('types') or '').split('|'))
    if ty & set(BAD): return 0
    cc=w.get('cc','')
    want=iso(st)
    sc=1
    if want and cc:
        if cc==want or (st=='SU' and cc in('RU','SU','UA','KZ')) or (want=='HK' and cc=='CN'): sc+=2
        else: return 0
    elif st.startswith('I-'): sc+=1
    else: sc+=0
    if w.get('w') or w.get('hq') or w.get('y'): sc+=1
    return sc
match={}; amb=[]
for r in G:
    names=[r['nm'],r['un'],r.get('hn','')]+[p[1] for p in r['phases'][::-1]]+[p[4] for p in r['phases'][::-1]]
    qs=collections.Counter()
    for i,n in enumerate(names):
        for q in name2q.get(n,()):
            s=good(q,r['st'])
            if s>=3: qs[q]=max(qs[q],s*10-(0 if i==0 else 1))
    if qs:
        top=qs.most_common()
        if len(top)>1 and top[0][1]==top[1][1]:
            # tie: prefer one with en wiki article and types company/agency
            t2=sorted(top,key=lambda x:(-x[1],-(1 if W[x[0]].get('wp') else 0),-len(W[x[0]].get('types',''))))
            amb.append((r['u'],r['nm'],[(q,W[q]['itemLabel'],W[q].get('types','')[:40]) for q,_ in t2[:3]]))
            match[r['u']]=t2[0][0] if (W[t2[0][0]].get('wp') and not W[t2[1][0]].get('wp')) else None
        else: match[r['u']]=top[0][0]
match={k:v for k,v in match.items() if v}
# a Q matched to several orgs: keep (divisions of same company) but note
byq=collections.defaultdict(list)
for u,q in match.items(): byq[q].append(u)
print('matched',len(match),'of',len(G),'ambiguous',len(amb))
top=[r for r in G[:120]]
print('TOP unmatched:',[(r['u'],r['nm'] if r['nm']!='-' else r['phases'][-1][1]) for r in top if r['u'] not in match][:70])
print('multi',[(W[q]['itemLabel'],us) for q,us in byq.items() if len(us)>2][:12])
for a in amb[:12]: print('AMB',a)
json.dump(match,open('wd_match.json','w'))
# name check
print([ (r['u'],r['nm'],r['sn'],r['phases'][-1][1]) for r in G[:12]])
