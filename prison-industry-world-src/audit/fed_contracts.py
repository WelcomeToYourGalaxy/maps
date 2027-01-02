"""Fifth pass, January 2027: U.S. federal contract figures checked. Run from the repository root:
   python3 prison-industry-world-src/audit/fed_contracts.py prison_industry_world.html prison-industry-world-src/combined.json
Reads the published page, applies fed_contracts.json and writes combined.json for build_c.py.
The first figures came from a USAspending.gov search by name that counted every kind of award, loans and grants included, in any
state. Each company was searched again for contracts only (award types A to D), in the state Worth Rises records. Where the name
had no contract there, the matches in other states were read by hand. Each entry gives the old figure, the new one (null: removed)
and why; 'size' replaces or removes a rough size that rested on the same recipient. Figures: [US$, recipient, 0 yearly average
October 2023 to September 2026 | 1 latest 12 months, all awards | 2 total since October 2007, none of it since October 2023]."""
import sys,json,os,collections
H=open(sys.argv[1],encoding='utf-8').read(); i=H.index('var DATA = ')+11
D,_=json.JSONDecoder().raw_decode(H,i); R=D['R']
L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fed_contracts.json'),encoding='utf-8'))
band=lambda v,c:1+sum(v>=x for x in c); FD=(1,1e6,5e7,5e8); RB=(10,100,1000,10000)
def sc(a,b):
    v=[x for x in(a,b) if x]; return int(3*sum(v)/len(v)+.5) if v else 0
def gov(r,d):  # as in audit_fix.py
    m=[]
    if 'f' in d: m.append(1 if d['f'][2]==2 else d['f'][0])
    for k,rate in(('ca',.72),('t',1.1),('a',.65)):
        if k in d: m.append(d[k][0]*rate)
    g=band(sum(m),FD) if m else 1
    if r.get('nC') or r['s']!=['WR']: g=max(g,2)
    return max(g,3 if len(r.get('b',[]))>=10 else 1,4 if d.get('r') else 1)
by={}
for r in R:
    f=len(r.get('u') or [])>4 and r['u'][4].get('f')
    if f: by.setdefault((r['n'],r['cc'],f[1]),[]).append(r); assert gov(r,r['u'][4])==r['u'][3],(r['n'],r['u'],gov(r,r['u'][4]))
log=collections.Counter()
for x in L:
    l=by.get((x['name'],x['cc'],x['old'][1]),[]); assert len(l)==1,(x['name'],len(l)); r=l[0]; u=r['u']; d=u[4]; assert d['f']==x['old'],x['name']
    if x['new']: d['f']=x['new']
    else: del d['f']
    g=gov(r,d); log['government points '+('down' if g<u[3] else 'up' if g>u[3] else 'same')]+=1
    u[3]=g; u[0]=u[1]+u[2]+g
    if u[0]<=3: del r['u']
    z=r.get('z'); s=x.get('size'); m=(x['new'][0] if x['new'] and x['new'][2]==0 else 0)/1e6
    if s=='remove': del r['z']; log['rough sizes removed']+=1
    elif s: r['z']=[5 if s[0]=='small' else 9,0,0,'SB',s[0],s[1]]
    elif z and z[3]=='PC' and z[4]=='f':
        if m<10: del r['z']; log['rough sizes removed']+=1
        else: a=band(m,RB); r['z']=[sc(a,0),a,0,'PC','f']
    elif z and z[3]=='WR' and len(z)>4 and z[4].get('fl'):
        w=r['w']; ig=z[4].get('ig',[]); a=0 if 'rv' in ig or not w.get('rv') else band(w['rv'],RB); e=dict(z[4]); e.pop('fl')
        if m>=10 and band(m,RB)>a: a=band(m,RB); e['fl']=1
        if sc(a,z[2]): r['z']=[sc(a,z[2]),a,z[2],'WR']+([e] if e else [])
        else: del r['z']
        log['revenue floor worked out again']+=1
json.dump(D,open(sys.argv[2],'w',encoding='utf-8'),separators=(',',':'),ensure_ascii=False)
print(len(R),'records;',len(L),'figures changed,',sum(not x['new'] for x in L),'removed;',dict(log))
