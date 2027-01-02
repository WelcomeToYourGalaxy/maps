# how much of each independent list was on the map before this round, and an estimate of what is still missing now
import json,re,sys,os; sys.path.insert(0,'round5/lists'); os.environ['MAPD']='data_stage2.json'
from match import find,R,norm
from ov1 import nz
exec(re.search(r"DUP=\{.*?\n",open('round5/mk5.py').read())[0]); X=json.load(open('round5/new5.json'))['new']
NEW={}
for e in X:
    for a in (e['n'],e.get('on') or '',*e['al']):
        if a: NEW[nz(a)]=e['n']; NEW[norm(a)]=e['n']
ALIAS={'L3','Danish Technical University','NASA MSFC','JPL','NASA Ames','Utah State Univ.','UTIAS/SFL','C3S Electronics Development','C3S Electronics Development LLC','Ariane Group','OHB LuxSpace','SFL Missions Inc.','Spire Global','Sierra Space','Sierra Space Corp','Impulse Space','IHI Aerospace','Space Dynamics Laboratory','APL','General Dynamics','NovAtel','NovaTel','Honeybee and MMA Design','MMA Design','Argotech','SPiN USA','Agencia Espacial Civil Ecuatoriana','MEISEI'}
def st(n,u=''):
    n=n.strip(' :•'); k,h=find(n,u)
    if k is not None and h in('site','name','stem','prefix'): return 'old'
    if n in DUP or n in ALIAS: return 'old'
    for v in (nz(n),norm(n),nz(re.sub(r'\(.*?\)','',n))):
        if v in NEW: return 'new'
    return None
L=json.load(open('round5/lists/lists.json')); T={}
for l,n,u,cc,nt in L:
    if l in('EARSC','GSOA','WTA','LyngSat','SME4SPACE','SIAA','UKspace','Space Bandits') and not(l=='GSOA' and re.search('gmpg|cdn|api.w',n)): T.setdefault(l,{})[n]=(u if l!='LyngSat' else '')
s=open('round5/lists/rcvr.tab',errors='ignore').read()
T['IGS']={n:u for u,n in re.findall(r'(?m)^(https?://\S+)\s{2,}\(([^)\n]+)\)?',s[s.find('http://www.3coretel'):])}
T['NASA']={a[0]:'' for a in json.load(open('round5/soa_list.json'))}
SK=re.compile(r'(?i)statement|agenc|air canada|alixpartners|book hotel|carnival|settings|^delta|diversity|sponsor|fedex|john deere|privacy|register now')
T['SATELLITE show']={re.sub(r',? (Inc\.?|Corp\.?|LLC|s\.r\.l\.|Co\., Ltd\.|inc\.)$','',n):'' for n in json.load(open('round5/lists/satshow.json')) if not SK.search(n)}
c=open('round5/lists/c_29.html',errors='ignore').read(); import html
T['SME4SPACE']={re.match(r'(.*) \(',html.unescape(t))[1]:u for u,t in re.findall(r'href="([^"]+)" target="_blank" data-id="\d+" data-order-default="([^"]+)"',c) if re.match(r'(.*) \(',html.unescape(t))}
GS={'securecommunications':'new'}
dn={re.sub(r'^https?://(www\.)?','',e['u']).split('/')[0]:e['n'] for e in X if e['u']}
DG={'ssi-monaco.com','elveo.com','rivadaspace.com','intersputnik.int'}
res={}
for l,d in T.items():
    o=dict(old=0,new=0,no=[])
    for n,u in d.items():
        if l=='GSOA':
            h=re.sub(r'^https?://(www\.)?','',n).split('/')[0]; r='old' if find('',n)[0] is not None or h in DG or h in('spacenorway.com','nilesat.org','space42.ai','arianespace.com','leo.amazon.com') else 'new' if h in dn or h in('elveo.com','iii.org.tw','securecommunications.airbus.com','saudinetlink.com','kratosdefense.com','globalinvacom.com') else None
        else: r=st(n,u)
        if r: o[r]+=1
        else: o['no'].append(n)
    res[l]=o; print(f"{l:16} before {o['old']:4} / {o['old']+o['new']:4} = {o['old']/max(1,o['old']+o['new']):.0%}   left out {len(o['no'])}: {o['no'][:60]}")
a=sum(o['old'] for o in res.values()); b=a+sum(o['new'] for o in res.values()); print('all',a,b,a/b)
json.dump({k:[v['old'],v['old']+v['new']] for k,v in res.items()},open('round5/cover_lists.json','w'))
