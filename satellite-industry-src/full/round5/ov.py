import json,re,os,sys,time; sys.path.insert(0,'.')
import duckdb
from ov1 import nz,dom,SOC
N=json.load(open('round5/new5.json'))['new']
names=set(); doms=set(); W=json.load(open('round5/web5.json'))
for r in N:
    if r.get('xy') : continue
    for n in [r['n'],r.get('on') or '']+r['al']:
        for v in {nz(n),nz(re.sub(r'\(.*?\)','',n))}:
            if len(v)>=4: names.add(v)
    if r['u'] and dom(r['u']) not in SOC: doms.add(dom(r['u']))
print(len(names),len(doms))
keys=[k for k,_ in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)',open('ovl.xml').read(),re.S)]
c=duckdb.connect(); c.execute("LOAD httpfs; SET threads=8; SET http_timeout=120000; SET memory_limit='5GB'")
c.execute("create table nn(v varchar)"); c.executemany("insert into nn values(?)",[[x] for x in names]); c.execute("create table dd(v varchar)"); c.executemany("insert into dd values(?)",[[x] for x in doms])
os.makedirs('round5/ov',exist_ok=True); t0=time.time()
rx=r"\b(llc|lp|llp|inc|ltd|limited|company|co|corp|corporation|incorporated|gmbh|ag|sa|sas|sarl|srl|spa|bv|nv|ab|oy|as|aps|pty|plc|pte|pvt|private|kk|s l|sl|s a|ltda|ooo|the|jsc|ojsc|pjsc|holdings|holding|group)\b"
for i,k in enumerate(keys):
    o=f'round5/ov/{i}.json'
    if os.path.exists(o) or time.time()-t0>float(sys.argv[1]): continue
    q=f"""with p as (select names.primary nm,websites ws,addresses ad,bbox.xmin x,bbox.ymin y,confidence cf,basic_category ct,
      trim(regexp_replace(regexp_replace(regexp_replace(strip_accents(lower(names.primary)),'[^a-z0-9]+',' ','g'),'{rx}',' ','g'),' +',' ','g')) v,
      regexp_extract(lower(websites[1]),'^(?:https?://)?(?:www\\.)?([^/:?#]+)',1) h
      from read_parquet('https://overturemaps-us-west-2.s3.amazonaws.com/{k}'))
      select nm,ws[1],ad[1].freeform,ad[1].locality,ad[1].postcode,ad[1].region,ad[1].country,x,y,cf,ct,v,h from p where v in (select v from nn) or h in (select v from dd)"""
    R=c.execute(q).fetchall(); json.dump(R,open(o,'w'),ensure_ascii=False); print(i,len(R),round(time.time()-t0),flush=True)
