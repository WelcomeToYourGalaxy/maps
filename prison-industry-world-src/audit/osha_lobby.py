"""Third pass, January 2027: U.S. staff counts and Canadian lobbying. Run from the repository root:
   python3 prison-industry-world-src/audit/osha_lobby.py prison_industry_world.html prison-industry-world-src/combined.json
Reads the published page, applies osha_lobby.json and writes combined.json for build_c.py.
osha:     yearly average staff in the latest 300A summary (2023 to 2025) each firm sent OSHA, added up over its sites; every match read by eye
lobby_ca: registrations in force at any time from October 2025 to December 2026 (one per lobbyist or firm and client) in the
          Commissioner of Lobbying's registrations file; the register gives no amounts, so each counts as a bare registration"""
import sys,json,os
H=open(sys.argv[1],encoding='utf-8').read(); i=H.index('var DATA = ')+11
D,_=json.JSONDecoder().raw_decode(H,i)
L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'osha_lobby.json'),encoding='utf-8'))
by={}
for r in D['R']: by.setdefault((r['n'],r['cc']),[]).append(r)
def one(x):
    l=by.get((x['name'],x['cc']),[]); assert len(l)==1,(x['name'],len(l)); return l[0]
for x in L['osha']:
    r=one(x); assert not r.get('z') or r['z'][3] in('SB','55','PP','OS'),(x['name'],r['z'])
    b=1+sum(x['staff']>=c for c in(50,250,5000,50000)); r['z']=[3*b,0,b,'OS',f"{x['staff']:,}",0,x['year'],x['filed_as']]
up=0
for x in L['lobby_ca']:
    r=one(x); u=r.get('u') or [3,1,1,1,{}]; d=u[4] if len(u)>4 else {}
    d['cl']=[x['registrations'],x['own_staff'],x['client']]
    p=max(u[1],2); up+=p>u[1]; r['u']=[p+u[2]+u[3],p,u[2],u[3],d]
json.dump(D,open(sys.argv[2],'w',encoding='utf-8'),separators=(',',':'),ensure_ascii=False)
U=[r for r in D['R'] if not r.get('z')]; print(len(D['R']),'records; influence raised',up,'; unscored',{c:sum(r['cc']==c for r in U) for c in('CA','AU','US')})
