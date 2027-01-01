import re,html,glob,json,os
out={}
for f in sorted(glob.glob('fh/*.html')):
    t=open(f,encoding='utf-8').read(); t=re.sub(r'(?s)<(script|style).*?</\1>','',t); t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
    k=os.path.basename(f)[:-5]
    q={'F1':'Is there an independent judiciary?','F2':'Does due process prevail in civil and criminal matters?','F3':'Is there protection from the illegitimate use of physical force and freedom from war and insurgencies?','F4':'Do laws, policies, and practices guarantee equal treatment of various segments of the population?'}
    pos={a:t.find(b) for a,b in q.items()}
    if min(pos.values())<0: print('missing',k,pos); continue
    r={}
    ks=list(q)
    for n,a in enumerate(ks):
        s=pos[a]+len(q[a]); e=pos[ks[n+1]] if n<3 else t.find('Personal Autonomy',s)
        x=t[s:e]; m=re.match(r'\s*(-?\d)\.00 -?\d 4\.00 4 (.*)',x); 
        x=m.group(2) if m else x; r[a]=[int(m.group(1)) if m else None, re.sub(r'\s*F[234] \d\.00-4\.00 pts 0-4 pts\s*$','',x).replace(' G ','').strip()]
    out[k]=r
json.dump(out,open('fh.json','w'),ensure_ascii=False,indent=0)
print(len(out),{a:sum(len(r[a][1].split()) for r in out.values()) for a in q})
print([k for k in out if len(out[k]['F2'][1].split())<25])
