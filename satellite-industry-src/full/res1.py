import json,math,re
import sys; sys.path.insert(0, '..')
from wd import norm
D=json.load(open('../data.json')); R=D['R']; W=json.load(open('web1.json')); AD=json.load(open('wd_addr.json')); GC=json.load(open('geocache.json'))
org={r['n']:r for r in R}
def dist(a,b): 
    x=math.radians(b[0]-a[0])*math.cos(math.radians((a[1]+b[1])/2)); y=math.radians(b[1]-a[1]); return 6371*math.hypot(x,y)
# true catalogue coordinates (data.json holds the fanned-out ones)
from g1 import rd
CO={}
for o in rd('orgs.tsv'):
    try: CO[(o['EName'] if o['EName'] not in('-','') else o['Name'] if o['Name'] not in('-','') else o['ShortName']).strip()]=(float(o['Longitude']),float(o['Latitude']))
    except ValueError: pass
P={}; PL=json.load(open('../../space-src/data/places.json'))
pl={norm(k[2:]):v for k,v in PL.items() if k.startswith('P:')}
def pt(s): return [float(x) for x in re.findall(r'-?\d+\.?\d*',s)][:2]
if __name__=='__main__':
    from geo1 import key
    import collections
    un=[]; c=collections.Counter()
    for r in R:
        t=CO.get(r['n']) or (r['x'],r['y']); got=None
        for n in [r['n']]+r.get('a',[]):
            v=pl.get(norm(n))
            if v and v[2] in 'bs' and dist(t,v)<60: got='space'; break
        if not got and r.get('q'):
            for z in AD.get(r['q'],[]):
                co=z.get('hco') or z.get('co')
                if co and not z.get('end') and dist(t,pt(co))<60 and len(re.sub(r'.*\.','',co.split()[0]))>=3: got='wd'; break
        if not got:
            v=W.get('G:'+r['n'],{})
            if 'a' in v: got='web?'
        c[got]+=1
        if got in(None,'web?'): un.append(r)
    print(c)
    T=[]
    for r in un:
        t=CO.get(r['n']) or (r['x'],r['y']); n=re.sub(r'\s*\([^)]*\)','',r['n']).strip(); n=re.sub(r'(?i),?\s+(inc|ltd|llc|corp|co|gmbh|s\.?a\.?|srl|b\.?v\.?)\.?$','',n).replace('Uni.','University').replace('Inst.','Institute')
        d=0.45; box='%f,%f,%f,%f'%(t[0]-d/max(.3,math.cos(math.radians(t[1]))),t[1]+d,t[0]+d/max(.3,math.cos(math.radians(t[1]))),t[1]-d)
        T.append(['N|'+r['n'],dict(q=n,viewbox=box,bounded=1)])
    json.dump(T,open('nq1.json','w'),ensure_ascii=False); print(len(T),[t[1]['q'] for t in T[:15]])
