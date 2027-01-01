from common import *
import zipfile,io
A,B,P=index(lambda r:r['cc'] not in('US','CA','AU',''))
ids=collections.defaultdict(collections.Counter); sme=collections.defaultdict(collections.Counter); val=collections.defaultdict(lambda:collections.defaultdict(float)); cnt=collections.Counter(); buyers=collections.defaultdict(set)
cache={}
def look(n,c):
    k=(n,c)
    if k not in cache: cache[k]=[i for i in A.get(k1(n),()) if R[i]['cc']==c or (c=='UK' and R[i]['cc']=='GB')] if pre(n) in P else []
    return cache[k]
for y in range(2016,2023):
    z=zipfile.ZipFile(f'/home/claude/tedcsv/{y}.zip')
    with z.open(z.namelist()[0]) as f:
        rd=csv.reader(io.TextIOWrapper(f,encoding='utf-8',errors='ignore')); H=next(rd)
        ix=[H.index(x) for x in ('WIN_NAME','WIN_COUNTRY_CODE','B_CONTRACTOR_SME','AWARD_VALUE_EURO_FIN_1','CAE_NAME','WIN_NATIONALID','CANCELLED')]
        for x in rd:
            if len(x)<len(H)-2: continue
            n,c,s,v,b,d,ca=[x[i] for i in ix]
            if not n or ca=='1': continue
            N=n.split('---'); CC=c.split('---'); S=s.split('---'); D=d.split('---')
            for j,a in enumerate(N):
                cc=CC[j] if len(CC)==len(N) else CC[0]
                for i in look(a,cc):
                    cnt[i]+=1; buyers[i].add(b[:40])
                    if len(S)==len(N) and S[j]: sme[i][S[j]]+=1
                    if len(D)==len(N) and D[j]: ids[i][D[j]]+=1
                    try: vv=float(v)
                    except: vv=0
                    if len(N)==1 and 0<vv<=5e7: val[i][y]+=vv
    print(y,len(cnt),flush=True)
json.dump({i:dict(n=cnt[i],b=len(buyers[i]),ids=ids[i].most_common(3),sme=sme[i],val=val[i]) for i in cnt},open('tedcsv.json','w'))
need={i for i,r in enumerate(R) if r['cc'] not in('US','CA','AU') and not r.get('z')}
p=json.load(open('tedp.json')); need={i for i in need if not (str(i) in p and p[str(i)]['f'])}
print(len(need),'sme',sum(bool(sme[i]) for i in need),'ids',sum(bool(ids[i]) for i in need), collections.Counter(R[i]['cc'] for i in need if ids[i]))
