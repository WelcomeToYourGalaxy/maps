import json,re,os,sys,time; sys.path.insert(0,'.'); os.chdir('.')
import duckdb
D=json.load(open('../data.json'))['R']; A={}
for f in('alias','alcn'):
    for l in open(f'round5/{f}.txt'):
        k,n=l.rstrip('\n').split('|',1)
        for x in n.split(';'):
            if x.strip(): A.setdefault(x.strip().lower(),set()).add(int(k))
pts=[(a,k,D[k].get('x'),D[k].get('y')) for a,ks in A.items() for k in ks if D[k].get('x') is not None]
c=duckdb.connect(); c.execute("LOAD httpfs; SET threads=8; SET http_timeout=120000; SET memory_limit='5GB'"); c.execute("create table a(v varchar,k int,x double,y double)"); c.executemany("insert into a values(?,?,?,?)",pts)
print(len(pts)); keys=[k for k,_ in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)',open('ovl.xml').read(),re.S)]; os.makedirs('round5/al',exist_ok=True); t0=time.time()
for i,k in enumerate(keys):
    o=f'round5/al/{i}.json'
    if os.path.exists(o) or time.time()-t0>540: continue
    R=c.execute(f"""with p as (select names.primary nm,names.common cm,websites[1] w,addresses[1] ad,bbox.xmin x,bbox.ymin y,confidence cf,basic_category ct from read_parquet('https://overturemaps-us-west-2.s3.amazonaws.com/{k}'))
     select a.k,p.nm,p.w,p.ad.freeform,p.ad.locality,p.ad.postcode,p.ad.country,p.x,p.y,p.cf,p.ct,a.v from p join a on (lower(p.nm)=a.v or (strlen(a.v)>14 and contains(lower(p.nm),a.v))) where abs(p.x-a.x)<.9 and abs(p.y-a.y)<.7""").fetchall(); json.dump(R,open(o,'w'),ensure_ascii=False); print(i,len(R),round(time.time()-t0),flush=True)
