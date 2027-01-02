# street addresses to exact points with the Overture Maps address layer: same postcode, street name and house number all in the written address
import duckdb,json,re,unicodedata,time,os,collections as C
from ov1 import D
from res2 import ISO
R=D['R']
def n_(s):
    s=unicodedata.normalize('NFKD',(s or '').lower().replace('ß','ss').replace('ł','l').replace('ø','o').replace('đ','d')); s=''.join(c for c in s if not unicodedata.combining(c))
    s=re.sub(r'[^\w]+',' ',s); s=re.sub(r'(\w)str\b',r'\1strasse',s); 
    for a,b in (('street','st'),('road','rd'),('avenue','ave'),('drive','dr'),('boulevard','blvd'),('lane','ln'),('place','pl'),('parkway','pkwy'),('court','ct'),('north','n'),('south','s'),('east','e'),('west','w'),('suite','ste'),('highway','hwy'),('terrace','ter'),('circle','cir'),('square','sq'),('calle','c'),('carrer','c')): s=re.sub(rf'\b{a}\b',b,s)
    return ' '+re.sub(r' +',' ',s).strip()+' '
M={}
for l in open('man.txt'):
    p=l.rstrip('\n').split('|')
    if len(p)>4 and p[4]=='no': continue
    M[int(p[0])]=dict(cc=p[1],z=p[2],t=p[3],src='man')
for r in R:
    if r['k'] in M or r.get('pc') not in('p','t') or not r.get('ad') or not re.search(r'\d',r['ad']): continue
    cc=ISO.get(r.get('cn'),''); 
    zs=re.findall(r'\b(?:\d{3}-\d{4}|\d{5}-\d{3}|\d{3} \d{2}|\d{2}-\d{3}|\d{4}-\d{3}|\d{4} ?[A-Z]{2}|[A-Z]\d[A-Z] ?\d[A-Z]\d|[A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2}|\d{4,7})\b',r['ad'])
    if zs: M[r['k']]=dict(cc=cc,z=zs,t=r['ad'],src='old')
if __name__=='__main__':
    c=duckdb.connect(); c.execute("LOAD httpfs; SET threads=8; SET http_timeout=120000; SET memory_limit='5GB'; create table zz(k int,cc varchar,z varchar)")
    sq=lambda z: re.sub(r'[\s-]','',z).upper(); Z=[(k,m['cc'],sq(z)) for k,m in M.items() for z in ([m['z']] if isinstance(m['z'],str) else m['z']) if z]
    c.executemany('insert into zz values(?,?,?)',Z); print(len(M),len(Z),C.Counter(m['src'] for m in M.values()))
    keys=re.findall(r'<Key>([^<]*)</Key>',open('ova.xml').read()); os.makedirs('ova',exist_ok=True); t0=time.time(); cs="','".join(sorted({z[1] for z in Z if z[1]}))
    for i,k in enumerate(keys):
        o=f'ova/{i}.json'
        if os.path.exists(o) or time.time()-t0>550: continue
        q=c.execute(f"""select zz.k,a.street,a.number,a.postcode,a.postal_city,a.bbox.xmin,a.bbox.ymin from read_parquet('https://overturemaps-us-west-2.s3.amazonaws.com/{k}') a join zz on a.country=zz.cc and upper(regexp_replace(a.postcode,'[ -]','','g'))=zz.z where a.country in ('{cs}')""").fetchall()
        json.dump(q,open(o,'w'),ensure_ascii=False)
    print(len(os.listdir('ova')),round(time.time()-t0))
