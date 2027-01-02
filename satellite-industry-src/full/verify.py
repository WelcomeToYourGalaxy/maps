import re,json,urllib.parse
from concurrent.futures import ThreadPoolExecutor
from web_addr import fetch,text,jsonld,find
L=[l.rstrip('\n').split('|') for l in open('curated.txt') if l.strip()]
RX=re.compile(r'(?i)satellit|satcom|earth station|ground station|GNSS|teleport|space (insurance|risk)|aviation (and|&) space|spacecraft|earth observation|спутник|космич|卫星|衛星|위성')
def one(x):
    kd,n,cc,w=x; h,u=fetch(w); r=dict(kind=kd,n=n,cc=cc,web=w,live=bool(h),hits=0,ev='')
    if not h: return r
    p=urllib.parse.urlsplit(u); base=p.scheme+'://'+p.netloc; ls=[]
    for l in re.findall(r'href="([^"#]+)"',h):
        l=urllib.parse.urljoin(u,l)
        if l.startswith(base) and l not in ls and l!=u: ls.append(l)
    pr=sorted(ls,key=lambda l:0 if re.search(r'(?i)space|satel|contact|about|aviation|kontakt|impressum',l) else 1)[:9]
    for l in [u]+pr:
        if l!=u: h,_=fetch(l)
        t=text(h); m=RX.search(t)
        r['hits']+=len(RX.findall(t))
        if m and not r['ev']: r['ev']=re.sub(r'\s+',' ',t[max(0,m.start()-80):m.start()+120]); r['evurl']=l
        if 'addr' not in r:
            a=jsonld(h) or find(t,cc)
            if a: a['url']=l; r['addr']=a
    return r
with ThreadPoolExecutor(16) as ex: O=list(ex.map(one,L))
json.dump(O,open('curated.json','w'),ensure_ascii=False)
print(len(O),'live',sum(o['live'] for o in O),'confirmed',sum(o['hits']>0 for o in O),'addr',sum('addr' in o for o in O))
print('NOT:',[(o['n'],'dead' if not o['live'] else 'nohit') for o in O if not o['hits']])
