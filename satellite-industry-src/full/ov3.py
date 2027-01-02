# second pass: organisations known only to a town. Looks for places within about 20 km whose name holds the organisation's own key word, in Latin or native script
import duckdb,json,re,os,sys,time,collections as C
from ov1 import nz,dom,SOC,D
import sys; sys.path.insert(0, '..')
from wd import norm
import ov2
GR='../gcat_orgs.json'
g=json.load(open(GR))['rows']; g=g if isinstance(g,list) else list(g.values())
by=C.defaultdict(list)
for q in g:
    try: by[(round(float(q['lon']),2),round(float(q['lat']),2))].append(q)
    except: pass
STRICT=False
def native(r):
    L=[q for q in by.get((round(r['x'],2),round(r['y'],2)),[]) if q.get('un')]
    nn={norm(n) for n in [r['n']]+r.get('a',[])}
    for q in L:
        if {norm(q.get('nm') or ''),norm(q.get('hn') or ''),norm(q.get('sn') or '')}&nn or sum((z['y0'],z['y1'],z['t'])==(r.get('y0'),r.get('y1'),r.get('t')) for z in L)==1 and (q['y0'],q['y1'],q['t'])==(r.get('y0'),r.get('y1'),r.get('t')) and not STRICT: return q['un']
GEN=set('university institute technology technologies space aerospace satellite satellites systems system communications communication research center centre national international engineering science sciences school college department laboratory laboratories agency corporation telecom technical industries industry electronics network networks company services service development academy state global project team solutions aviation information data earth observation labs group ministry defense defence force command navy army government office division remote sensing orbital astro rocket launch industrial commercial applied advanced scientific physics high amateur radio club association foundation inc and for the with from der fur del des'.split())
CITY_CN='北京|上海|深圳|广州|成都|西安|武汉|长沙|杭州|南京|天津|重庆|海南|吉林|长春|哈尔滨|珠海|合肥|湖南|湖北|浙江|江苏|广东|四川|陕西|安徽|山东|济南|青岛|苏州|无锡|宁波|贵州|贵阳|云南|福建|厦门|河南|河北|省|市'
def keys(r):
    K=[]
    u=native(r)
    if u:
        u0=u; u=re.sub(r'[\u0300-\u036f]','',u.lower())
        if re.search(r'[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]',u):
            u=re.sub(r'(股份|责任)?有限(责任)?公司|株式会社|주식회사|集团|公司|[\s()（）·]','',u); 
            v=re.sub('^('+CITY_CN+')+','',u); v=re.sub(r'(科技|技术|航天科技|空间科技)$','',v)
            K.append(('u',v if len(v)>=3 else u))
        else:
            t=[w for w in re.findall(r'\w{5,}',u)]; 
            if t: K.append(('u',max(t,key=len)))
    for n in [r['n']]+r.get('a',[]):
        loc={norm(x) for x in re.findall(r'\w+',r.get('loc',''))}
        t=[w for w in nz(n).split() if len(w)>=4 and w not in GEN and w not in loc]
        if t: K.append(('l',max(t,key=len)))
        elif len(nz(n))>=10: K.append(('l',nz(n)))
    return list(dict.fromkeys(K)),u
if __name__=='__main__':
    T=[r for r in D['R'] if r.get('pc')=='t' and r['k'] not in ov2.ok]; rows=[]; nat=0
    for r in T:
        K,u=keys(r); nat+=bool(u)
        cx,cy=int(r['x']//.2),int(r['y']//.2)
        for t,k in K:
            for dx in(-1,0,1):
                for dy in(-1,0,1): rows.append((r['k'],t,k,cx+dx,cy+dy))
    print(len(T),'native',nat,len(rows))
    c=duckdb.connect(); c.execute("LOAD httpfs; SET threads=8; SET http_timeout=120000; SET memory_limit='5GB'; create table tt(k int,t varchar,w varchar,cx int,cy int)")
    import csv; csv.writer(open('tt.csv','w')).writerows(rows); c.execute("insert into tt select * from read_csv('tt.csv',header=false,columns={'k':'int','t':'varchar','w':'varchar','cx':'int','cy':'int'})")
    kk=re.findall(r'<Key>([^<]*)</Key>',open('ovl.xml').read()); t0=time.time(); os.makedirs('ov3',exist_ok=True)
    for i,k in enumerate(kk):
        o=f'ov3/{i}.json'
        if os.path.exists(o) or time.time()-t0>float(sys.argv[1]): continue
        R=c.execute(f"""with p as (select names.primary nm,websites ws,addresses ad,bbox.xmin x,bbox.ymin y,confidence cf,basic_category ct,floor(bbox.xmin/.2)::int cx,floor(bbox.ymin/.2)::int cy
          from read_parquet('https://overturemaps-us-west-2.s3.amazonaws.com/{k}')),
          q as (select p.*,tt.k,tt.t,tt.w from p join tt using(cx,cy) where contains(case when tt.t='l' then strip_accents(lower(nm)) else lower(nm) end,tt.w))
          select k,t,w,nm,ws[1],ad[1].freeform,ad[1].locality,ad[1].postcode,ad[1].region,ad[1].country,x,y,cf,ct from q""").fetchall()
        json.dump(R,open(o,'w'),ensure_ascii=False); print(i,len(R),round(time.time()-t0),flush=True)
