import sys,os,re,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from g import fetch
KW=r'pretrial|pre-trial|remand|overcrowd|prison population|prisons? (held|hold)|occupancy|in custody|military court|military tribunal|judges? (were|was)|judicial independence|without charge|administrative detention|death row|mass trial|awaiting trial|solitary|detainees died|died in (custody|prison|detention)|age of criminal responsibility|incarcerat'
for c in sys.argv[2:]:
    u=f'https://www.hrw.org/world-report/{sys.argv[1]}/country-chapters/{c}'
    t=fetch(u); meta,_,body=t.partition('\n')
    flat=re.sub(r'\s+',' ',body)
    i=flat.find('Events of 20'); flat=flat[i:] if i>0 else flat
    sents=re.split(r'(?<=[.!?])\s+(?=[A-Z“"])',flat)
    hits=[s for s in sents if re.search(KW,s,flags=re.I) and 60<len(s)<520]
    seen=set();out=[]
    for s in hits:
        k=s[:60]
        if k in seen: continue
        seen.add(k); out.append(s)
    print(f'## {c} [{meta.split()[0]}] {len(hits)}')
    for s in out[:4]: print(' -',s[:430])
