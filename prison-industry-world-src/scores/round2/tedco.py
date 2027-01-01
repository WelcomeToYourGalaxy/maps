import json,sys,time,re,os
sys.path.insert(0,'/home/claude/glob')
from tedcount import q
from concurrent.futures import ThreadPoolExecutor
R=json.load(open('/home/claude/glob/combined.json'))['R']
F=["publication-number","publication-date","winner-name","winner-size","winner-identifier","winner-country","buyer-name","total-value","total-value-cur","tender-value","tender-value-cur"]
def f(i):
    r=R[i]; n=re.sub(r'["\\]',' ',r.get('n2') or r['n']); n=re.split(r'[,;(]',n)[0].strip() if len(re.split(r'[,;(]',n)[0].strip())>=5 else n.strip()
    n=re.sub(r'[^\w\s.&-]',' ',n); n=re.sub(r'\s+',' ',n).strip()
    for k in range(6):
        try:
            d=q(f'winner-name ~ "{n}"',F,100,1)
            o=[]
            for x in d.get('notices',[]):
                x.pop('links',None)
                for a in ('winner-name','buyer-name'):
                    v=x.get(a); x[a]=sorted({z for l in v.values() for z in (l if isinstance(l,list) else [l])}) if isinstance(v,dict) else v
                o.append(x)
            return i,n,d.get('totalNoticeCount'),o
        except Exception as e:
            err=str(e)+getattr(e,'read',lambda:b'')()[:150].decode('utf8','ignore'); time.sleep(4*(k+1))
    return i,n,None,err
I=[i for i,r in enumerate(R) if 'EU' in r['s']]
print(len(I),flush=True)
t=time.time()
with open('tedco.jsonl','w') as fo, ThreadPoolExecutor(4) as ex:
    for c,o in enumerate(ex.map(f,I)):
        fo.write(json.dumps(o,ensure_ascii=False)+'\n')
        if c%200==0: print(c,int(time.time()-t),str(o)[:120] if o[2] is None else '',flush=True); fo.flush()
print('DONE')
