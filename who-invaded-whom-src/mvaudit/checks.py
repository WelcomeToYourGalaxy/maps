"""Round eighty-three: mechanical checks over the parts of the map the border work has not touched. Reports only; the fixes it
leads to are made in the data and in app.js. Nothing is dropped from any dataset."""
import json,re,glob,math,collections
B=json.load(open('borders.json'));E=json.load(open('extra.json'));P=json.load(open('places.json'))
C=json.loads(re.search(r'WI\.cities = (\[.*\]);',open('data/cities.js').read(),re.S).group(1))
out=collections.OrderedDict()
# --- cities ---
nm=collections.Counter(c[0] for c in C)
dupnames=sorted(n for n,v in nm.items() if v>1)
out['city names used for more than one place']=(len(dupnames),dupnames)
# a figure out of line with both its neighbours by a factor of 8 (a misprint or two tables mixed)
spikes=[]
for c in C:
    yp=list(zip(c[6][::2],c[6][1::2]))
    for a,b,d in zip(yp,yp[1:],yp[2:]):
        if a[1] and b[1] and d[1] and ((b[1]*8<=a[1] and b[1]*8<=d[1]) or (b[1]>=8*a[1] and b[1]>=8*d[1])):
            spikes.append((c[0],c[3],b[0],b[1],a[1],d[1]))
out['city figures out of line with both neighbours']=(len(spikes),spikes)
# years out of order, or figures in the wrong era
bad=[(c[0],c[6][:6]) for c in C if any(y2<=y1 for y1,y2 in zip(c[6][::2],c[6][2::2]))]
out['city series with years out of order']=(len(bad),bad[:10])
# --- battles ---
W={w['n']:w for w in E['wars']}
sea=[];early=[];late=[];outw=[]
for b in E['battles']:
    lng,lat,y0,y1,name=b[0],b[1],b[2],b[3],b[4]
    if y1<y0: early.append((name,y0,y1))
    if y0<-3000 or y0>2026: late.append((name,y0))
out['battles with the end year before the start']=(len(early),early[:10])
out['battles dated outside 3000 BCE to 2026']=(len(late),late[:10])
# battles whose own name carries a year far from the dated year
yrn=[]
for b in E['battles']:
    m=re.search(r'\((\d{3,4})\)',b[4]) or re.search(r'\b(1[0-9]{3}|20[0-2][0-9])\b',b[4])
    if m and abs(int(m.group(1))-b[2])>2 and b[2]>0: yrn.append((b[4],b[2],int(m.group(1))))
out['battles whose name carries a year unlike the dated year']=(len(yrn),yrn[:14])
# --- records (forts, bases, tests, units) ---
rec=P['rec'];r_bad=[]
for r in rec:
    if r[3] is None: continue
    if r[4] is not None and r[4]<r[3]: r_bad.append((r[5],r[3],r[4]))
out['records that end before they begin']=(len(r_bad),r_bad[:10])
# --- routes against their account's years ---
EVJ={}
for f in sorted(glob.glob('data/events*.js'))+sorted(glob.glob('data/revise*.js')):
    t=open(f).read()
    for m in re.finditer(r'\n([a-z0-9_]+): \{(.*?)\n\},',t,re.S):
        d=m.group(2);y=re.search(r'\by0: (-?\d+)',d);y1=re.search(r'\by1: (-?\d+)',d)
        if y: EVJ.setdefault(m.group(1),{})['y0']=int(y.group(1))
        if y1: EVJ.setdefault(m.group(1),{})['y1']=int(y1.group(1))
    for m in re.finditer(r'\n([a-z0-9_]+): \{(.*?)\n\},',t,re.S):
        d=m.group(2);ys=[int(x) for x in re.findall(r'\[\s*"[^"]*",\s*(-?\d+)',d)]
        if ys: EVJ.setdefault(m.group(1),{}).setdefault('stops',[]).extend(ys)
off=[]
for k,v in EVJ.items():
    if 'y0' in v and 'y1' in v and v.get('stops'):
        for y in v['stops']:
            if y<v['y0']-50 or y>v['y1']+50: off.append((k,v['y0'],v['y1'],y))
out['route stops dated outside their account by more than 50 years']=(len(off),off[:14])
for k,(n,ex) in out.items():
    print('%-62s %5d' % (k,n))
    for e in (ex if isinstance(ex,list) else []): print('      ',e)
