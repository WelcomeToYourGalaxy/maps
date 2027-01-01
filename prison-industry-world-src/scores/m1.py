import json,sys,re,collections
import unicodedata
src=open('/home/claude/glob/prep_global.py').read(); ns={'re':re,'unicodedata':unicodedata}
def grab(a,b): i=src.index(a); return src[i:src.index(b,i)]
exec(grab('def norm(s):','def pnorm'),ns); exec(grab('SUFFIX = ','GROUPS = '),ns)
key,norm=ns['key'],ns['norm']; print(ns['SUFFIX'])
R=json.load(open('/home/claude/glob/combined.json'))['R']
L=json.load(open('lda.json')); C=collections.defaultdict(list)
for x in L: C[key(re.split(r'\(|formerly|on behalf of',x[2],flags=re.I)[0])].append(x)
base=lambda n:key(re.sub(r'\(.*?\)|, The\b','',n))
hit=0;miss=[]
for r in R:
    if not r.get('w'): continue
    if base(r['n']) in C: hit+=1
    elif (r['w'].get('rv') or 0)>1500 and r['cc']=='US': miss.append((r['w']['rv'],r['n']))
print(hit); miss.sort(reverse=True); print(len(miss),[m[1] for m in miss])
