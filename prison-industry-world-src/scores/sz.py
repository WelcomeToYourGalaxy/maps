import json,sys,time
sys.path.insert(0,'/home/claude/glob')
from tedcount import q
pn=list(json.load(open('/home/claude/glob/ted_raw.json')));out={}
for i in range(0,len(pn),100):
    b=pn[i:i+100]
    for k in range(5):
        try:
            d=q('publication-number IN (%s)'%' '.join(b),["publication-number","winner-name","winner-size","organisation-name-tenderer"],100,1);break
        except Exception as e: print(i,e,getattr(e,'read',lambda:b'')()[:200],flush=True);time.sleep(5*(k+1));d={}
    for n in d.get('notices',[]): n.pop('links',None); out[n['publication-number']]=n
json.dump(out,open('/home/claude/score/sz.json','w'),ensure_ascii=False);print(len(out),sum('winner-size' in x for x in out.values()))
