import json,re,sys,collections as C
sys.path.insert(0,'.')
import os; os.chdir('.')
from ov1 import nz,dom,SOC
from wd import norm
D=json.load(open(os.environ.get('MAPD','data_stage2.json'))); R=D['R']
NM={}; DM={}
GEN={'space','satellite','telecom','communications','orbit','sky','one','star','fast','nova','yes','spire','planet'}
def vs(n):
    n=re.sub(r'(?i)\b(s\.?r\.?o|sp\.? ?z ?o\.? ?o|d\.?o\.?o|s\.?p\.?a|s\.?a\.?u?|s\.?l\.?u?|oü|sia|a/s|kft|zrt|e\.?k|b\.v|n\.v|ug|a\.?s|s\.?c)\b\.?',' ',n)
    o={nz(n),nz(re.sub(r'\(.*?\)','',n))}; m=re.findall(r'\(([^)]{3,})\)',n); o|={nz(x) for x in m}; o|={re.sub(r'\b(technologies|technology|systems|group|international|global|solutions|services|limited|aerospace|space|communications|satellite|networks|holdings?)\b','',x).strip() for x in list(o)} if False else set(); return {x for x in o if len(x)>=3}
for r in R:
    for n in [r['n']]+r.get('a',[]):
        for v in vs(n): NM.setdefault(v,r['k']); NM.setdefault(v.replace(' ',''),r['k'])
    if r.get('u') and dom(r['u']) not in SOC: DM.setdefault(dom(r['u']),r['k'])
TAIL=re.compile(r'\b(technologies|technology|systems|system|group|international|global|solutions|services|aerospace|space|communications|satellite|satellites|networks|network|holding|holdings|industries|europe|uk|usa|us|france|germany|deutschland|italia|italy|norway|norge|spain|espana|iberica|canada|australia|india|government|america|north america|electronics|labs|laboratories|engineering|defence|defense|security|mobile|telecommunications|telecom|telecomunicaciones|broadcast|digital|data|navigation|gnss|instruments?|instrument)\b')
ST={}
for v,k in list(NM.items()):
    s=re.sub(r'\s+',' ',TAIL.sub(' ',v)).strip()
    if len(s)>=4 and s not in GEN: ST.setdefault(s,k)
def find(n,u=''):
    if u and dom(u) in DM: return DM[dom(u)],'site'
    for v in vs(n):
        if v in NM: return NM[v],'name'
        if v.replace(' ','') in NM: return NM[v.replace(' ','')],'name'
    for v in vs(n):
        s=re.sub(r'\s+',' ',TAIL.sub(' ',v)).strip()
        if len(s)>=4 and s in ST: return ST[s],'stem'
        w=v.split()
        for i in range(len(w)-1,0,-1):
            p=' '.join(w[:i])
            if len(p)>=6 and p in NM and p not in GEN: return NM[p],'prefix'
    return None,''
if __name__=='__main__':
    L=json.load(open('round5/lists/lists.json'))
    s=open('round5/lists/rcvr.tab',errors='ignore').read()
    L=[x for x in L if x[0] not in('APSCC',)]
    for u,n in re.findall(r'(?m)^(https?://\S+)\s{2,}\(([^)]+)\)?',s): L.append(['IGS',n,u,'',''])
    SK=re.compile(r'(?i)^(youtube.*|www\..*|wgicouncil.*|linkedin|america|europe|asia|atlantic|freq\.|sid|lcn|sound planet|https?://(gmpg|cdn|api\.w|cdn-reach).*|ukspace|ngs)$')
    L=[x for x in L if not SK.match(x[1]) and not (x[0]=='SIAA' and x[1].startswith('http'))]
    for r in json.load(open('reg/us_n517410.json')): L.append(['USA517410',r['name'],'','US',str(round(r['amount']))])
    B=C.defaultdict(list)
    for x in L:
        k,h=find(x[1],x[2]); B[x[0]].append((x,k,h))
    json.dump({k:v for k,v in B.items()},open('round5/lists/matched.json','w'),ensure_ascii=False)
    for l,v in B.items():
        f=[a for a in v if a[1] is not None]; print(f'{l}: {len(f)}/{len(v)} = {len(f)/len(v):.0%}')
        print('   loose:',[(a[0][1],R[a[1]]['n']) for a in f if a[2] in('stem','prefix')][:70 if l!='USA517410' else 0])
