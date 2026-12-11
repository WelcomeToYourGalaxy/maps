"""Check that each hand-written lead belongs to the party its index names: the party's own name
must score best against the lead text among all parties. Prints the mismatches."""
import json,re,os,unicodedata,sys
H='agents/work/r82'
N=json.load(open('out/net.json'))['nodes']
def norm(s): return unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
STOP=set('the of and de del la le des du di da e et y for in on at bank company group limited ltd inc plc corp corporation sa s.a. a.s. ag gmbh llc lp'.split())
def toks(s): return [w for w in re.findall(r"[a-z0-9][a-z0-9'&\.\-]*",norm(s)) if w not in STOP and len(w)>1]
NT=[set(toks(n['name'])) for n in N]
def score(i,tn):
    t=NT[i]
    return (sum(1 for w in t if re.search(r'(?<![a-z0-9])'+re.escape(w)+r'(?![a-z0-9])',tn))/len(t)) if t else 0
out=[]
for f in sorted(x for x in os.listdir(H) if re.match(r'leads_\d+\.txt$',x)):
    for ln,line in enumerate(open(os.path.join(H,f))):
        if '|' not in line: continue
        i,t=line.rstrip('\n').split('|',1); i=int(i); tn=norm(t)
        s=score(i,tn)
        best=max(range(len(N)),key=lambda j:(score(j,tn),len(NT[j])))
        bs=score(best,tn)
        if best!=i and bs>s: out.append((f,ln,i,N[i]['name'],best,N[best]['name'],round(s,2),round(bs,2)))
for o in out: print(o)
print(len(out))
