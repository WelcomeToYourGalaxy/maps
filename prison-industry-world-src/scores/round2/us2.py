# second pass for U.S. companies: prefix and word-order matches (same state), and nonprofit revenue from the IRS
from us import *
need={i for i,r in enumerate(R) if r.get('w') and r['cc']=='US' and not r.get('z')}
T=collections.defaultdict(set); PX=collections.defaultdict(list)
for i in need:
    for n in alts(R[i]):
        if k3(n): T[k3(n)].add(i)
        a=k2(n)
        if len(a)>=10: PX[a[:8]].append((a,i))
def t2(n,sts,v,out,src):
    s=set(sts)
    for i in T.get(k3(n),()):
        if stt[i] and stt[i] in s: out.append((i,3,src,n,v))
    a=k2(n)
    if len(a)>=10:
        for b,i in PX.get(a[:8],()):
            if stt[i] and stt[i] in s and a!=b and (a.startswith(b) or (b.startswith(a) and len(a)>=12)): out.append((i,4,src,n,v))
import us
def job2(f):
    us.test=t2; return us.job(f)
if __name__=='__main__':
    irs=[]
    for k in range(1,5):
        for x in csv.DictReader(open(f'eo{k}.csv',encoding='latin-1')):
            if x['REVENUE_AMT'] and x['REVENUE_AMT'] not in('0',''): 
                test(x['NAME'],(x['STATE'],),int(x['REVENUE_AMT']),irs,'IRS'); 
                t2(x['NAME'],(x['STATE'],),int(x['REVENUE_AMT']),irs,'IRS')
    fs=['f5500.zip','f5500sf.zip','ppp_big.csv']+[f'ppp_{i}.csv' for i in range(1,13)]
    with Pool(2) as p: o=[y for x in p.imap_unordered(job2,fs) for y in x]
    json.dump(irs,open('irs_m.json','w')); json.dump(o,open('us_m2.json','w'))
    g0={y[0] for y in json.load(open('us_m.json'))}; g=need-g0
    print('irs',len({y[0] for y in irs}&g),'l3',len({y[0] for y in o if y[1]==3}&g),'l4',len({y[0] for y in o if y[1]==4}&g),'all',len(({y[0] for y in irs}|{y[0] for y in o})&g),'of',len(g))
    import random; random.seed(2); z=[y for y in o if y[0] in g]; 
    for y in random.sample(z,min(45,len(z))): print(R[y[0]]['n'],'|',R[y[0]].get('ci'),stt[y[0]],'|',y[3],y[4],y[1])
    print([ (R[y[0]]['n'],y[3],y[4]) for y in irs if y[0] in g][:30])
