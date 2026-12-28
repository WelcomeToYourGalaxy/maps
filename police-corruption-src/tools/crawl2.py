import json, re, time, sys
from wdq import cat
BAD=re.compile(r'fiction|film|television|novel|video game|song|comic|episode|\bplays\b|documentar|books|album|music|anime|manga|characters|stubs|templates|in popular culture|podcast|images|wikipedia|user ', re.I)
INC=re.compile(r'police|law enforcement|sheriff|constab|gendarm|rampart|false confession|in custody|officers|carabin|militsiya|\bcops?\b|planting evidence', re.I)
EXC=re.compile(r'oversight|works about|criticism|organi[sz]ations|unions|espionage|^torture$|protest(s|ers)?\b(?!.*police)|riots? (in|of)|police riots', re.I)
ROOTS=sys.argv[1:] or ['Police misconduct']
seen={}; arts={}; queue=[(r,0,r) for r in ROOTS]
while queue:
    c,d,path=queue.pop(0)
    if c in seen: continue
    seen[c]=d
    r=cat(c, 5000)
    if r is None: print('FAIL',c,flush=True); continue
    na=0
    for b in r:
        t=b['title']['value']; ns=b.get('ns',{}).get('value'); q=b.get('item',{}).get('value','').rsplit('/',1)[-1]
        if ns=='14':
            sub=t.split(':',1)[1]
            if d<6 and not BAD.search(sub) and INC.search(sub) and not EXC.search(sub) and sub not in seen: queue.append((sub,d+1,path+' > '+sub))
        elif ns=='0':
            na+=1
            if t not in arts: arts[t]={'q':q,'cats':[c]}
            elif c not in arts[t]['cats']: arts[t]['cats'].append(c)
    print(d,c,na,len(arts),len(queue),flush=True)
    json.dump({'seen':seen,'arts':arts},open('crawl2.json','w'))
    time.sleep(1.2)
print('DONE',len(seen),len(arts))
