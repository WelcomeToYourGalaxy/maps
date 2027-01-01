import sys,os,re,json,collections,csv
_c=os.getcwd(); os.chdir('/home/claude/score'); sys.path.insert(0,'/home/claude/score')
from lob import R,base
os.chdir(_c); csv.field_size_limit(10**9)
GENT={'the','group','groups','company','companies','co','corp','corporation','inc','incorporated','llc','ltd','limited','holdings','holding','international','usa','us','america','of','services','service','enterprises','enterprise','industries','solutions','systems','products','pty','ltee','canada','australia','and','associates','technologies','lp','llp','plc','pc','pllc'}
cp=lambda s:re.sub(r'[^0-9a-z]','',s)
import html
def cl(n):
    n=html.unescape(html.unescape(n or '')); n=re.sub(r'\((uk|u\.k\.|canada|usa|us|australia|aust|pty|gb)\)',' ',n,flags=re.I)
    return re.sub(r'[()\[\]]',' ',n)
def k1(n): return cp(base(cl(n)))
def k2(n):
    t=base(cl(n)).split()
    while len(t)>1 and t[-1] in GENT: t.pop()
    while len(t)>1 and t[0]=='the': t.pop(0)
    return cp(' '.join(t))
pre=lambda n:re.sub(r'[^0-9a-z]','',(n or '').lower().replace('the ','',1) if (n or '').lower().startswith('the ') else (n or '').lower())[:4]
def alts(r):
    o={r['n'],r.get('n2') or r['n'],re.sub(r'\(.*?\)','',r['n'])}
    for m in re.findall(r'\((?:formerly|dba|aka|fka)\s+([^()]*)',r['n']): o|={x for x in re.split(r' and |,',m) if len(x)>4 and 'formerly' not in x}
    for x in list(o):
        x=html.unescape(html.unescape(x)); o.add(x)
        p=[y.strip() for y in x.split(',')]
        if len(p)>1 and len(set(p))<len(p): o.add(p[0])
        o|={y for y in re.split(r'\bT/?A\b|\btrading as\b|\bO/?A\b|\bDBA\b| / |/ ',x,flags=re.I) if len(y.strip())>5}
    return {x.strip() for x in o if x.strip()}
def index(test):
    A=collections.defaultdict(set);B=collections.defaultdict(set);P=set()
    for i,r in enumerate(R):
        if not test(r): continue
        for n in alts(r):
            a,b=k1(n),k2(n)
            if len(a)>=4: A[a].add(i)
            if len(b)>=7: B[b].add(i)
            P.add(pre(n))
    return A,B,P

STOP=GENT|{'et','les','la','le','de','des','du','l','d','ltd','enr','senc','sec','ulc','dr'}
def k3(n):
    t=sorted({x for x in base(cl(n)).split() if x not in STOP and len(x)>1})
    return ' '.join(t) if len(t)>=2 and len(''.join(t))>=10 else ''
