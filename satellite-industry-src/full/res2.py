# collects every candidate position for every organisation; prints what still needs a lookup, or writes pos.json
import json,re,math,sys,collections,os
import sys; sys.path.insert(0, '..')
from wd import norm
from res1 import CO,pl,pt,dist
from geo1 import key,clean
L=lambda f: json.load(open(f)) if os.path.exists(f) else {}
D=L('base.json'); E=L('ents.json'); W={**L('web1.json'),**L('web2.json')}
for _k,_v in L('web3.json').items():
    if _v.get('a') and 'a' not in W.get(_k,{}): W[_k]=_v
D=D; GC=L('geocache.json'); N=L('nomi.json'); AD=L('wd_addr.json'); W4=L('wd4.json'); W5=L('wd5.json'); GL={**L('gleif2.json'),**L('gleif1.json')}; H=L('hints.json'); U=L('usa_addr.json'); CUR={c['n']:c.get('addr') for c in L('curated.json')}
ISO={v:k for k,v in {'US':'United States','GB':'United Kingdom','CN':'China','JP':'Japan','DE':'Germany','FR':'France','CA':'Canada','KR':'South Korea','IT':'Italy','IN':'India','ES':'Spain','AU':'Australia','BR':'Brazil','CZ':'Czech Republic','TR':'Turkey','PL':'Poland','SG':'Singapore','SE':'Sweden','LU':'Luxembourg','IL':'Israel','AE':'United Arab Emirates','AR':'Argentina','NL':'Netherlands','TW':'Taiwan','GR':'Greece','ID':'Indonesia','NO':'Norway','MX':'Mexico','DK':'Denmark','TH':'Thailand','MY':'Malaysia','BE':'Belgium','ZA':'South Africa','AT':'Austria','PT':'Portugal','CH':'Switzerland','FI':'Finland','NZ':'New Zealand','HK':'Hong Kong','HU':'Hungary','RO':'Romania','UA':'Ukraine','LT':'Lithuania','IE':'Ireland','BM':'Bermuda','BG':'Bulgaria','EE':'Estonia','MC':'Monaco','RU':'Russia','VN':'Vietnam','SA':'Saudi Arabia','QA':'Qatar','CY':'Cyprus','SI':'Slovenia','SK':'Slovakia','LV':'Latvia','IR':'Iran','PK':'Pakistan','EG':'Egypt','KE':'Kenya','NG':'Nigeria','CO':'Colombia','CL':'Chile','PE':'Peru','PH':'Philippines','HR':'Croatia','KZ':'Kazakhstan'}.items()}
NAME={v:k for k,v in ISO.items()}
MON=re.compile(r'(?i)\b(january|february|march|april|may|june|july|august|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec|effective|updated|version|series|iso|since|founded|copyright|page|vol|no\.? of|approx|over|more than|phase|horizon|windows|android|apollo|falcon|starlink)\b')
BADH={'China Satellite Communications Corp. Group (China Satcom)','Chang Guang Satellite Technology Ltd','Investigaciones Aplicads Sociedad del Estado (INVAP SE)','RCA Astro Electronics (Astro Space)'}
ROAD={'highway','place','boundary','natural','waterway'}
need=[]; 
def nq(k,p):
    if k in N: return N[k]
    need.append([k,p]); return None
def sim(a,b):
    A=set(norm(re.sub(r'\([^)]*\)','',a)).split()); B=set(norm(b).split()); return bool(A) and len(A&B)/len(A)
def cands(name,keys,cn,town=None,q=None,als=(),uid=None,loc=''):
    out=[]; cc=ISO.get(cn,'')
    ok=lambda p: p and (not town or dist(town,p)<60)
    def addr(a,src):
        if not a or not a.get('a'): return
        h=a.get('how') or ''; c=a.get('cc') or ''; c2=c if len(c)==2 else ISO.get({'US':'United States','UK':'United Kingdom','USA':'United States'}.get(c.split(',')[0].strip(),c.split(',')[0].strip()),cc)
        c2={'UK':'GB'}.get(c2,c2)
        if MON.search(a['a']) or not re.search(r'\d',a['a']+str(a.get('zip') or '')): return
        if cc and c2 and cc!=c2 and not town and h=='ld': return
        txt=', '.join(str(x) for x in (a['a'],a.get('zip'),a.get('city'),a.get('st')) if x)
        if h=='uk' or (c2=='GB' and re.match(r'^[A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2}$',str(a.get('zip') or '').upper())):
            z=str(a['zip']).upper(); v=GC.get('UK|'+z); 
            if ok(v): out.append((v[:2],'p',src,a.get('url'),z))
            return
        if h=='us' or c2=='US':
            v=GC.get(key(a['a'],a.get('city'),a.get('st'),a.get('zip')))
            if ok(v): out.append((v[:2],'s',src,a.get('url'),txt)); return
            if v is None and a.get('city'): 
                r=nq('A|'+txt,dict(q=clean(a['a'])+', '+str(a['city'])+', '+str(a.get('st') or '')+' '+str(a.get('zip') or ''),countrycodes='us'))
                if r and ok(r[0]): out.append((r[0][:2],'s' if r[0][2] not in ROAD-{'highway'} else 't',src,a.get('url'),txt))
            return
        st=clean(re.split(r',\s*(?=[^,]*\d)',a['a'])[-1] if h in('ca','uk') else a['a']); st=re.sub(r'\s*電話.*','',st)
        p=dict(q=', '.join(x for x in (st,(str(a.get('zip') or '')+' '+str(a.get('city') or '')).strip()) if x)); 
        if c2: p['countrycodes']=c2.lower()
        r=nq('A|'+c2+'|'+p['q'],p)
        if r and ok(r[0]): out.append((r[0][:2],'t' if r[0][2] in ('boundary','place') and r[0][3]!='house' else 's',src,a.get('url'),txt)); return
        if r==[] and a.get('zip'):
            p2=dict(q=(str(a['zip'])+' '+str(a.get('city') or '')).strip()); 
            if c2: p2['countrycodes']=c2.lower()
            r=nq('Z|'+c2+'|'+p2['q'],p2)
            if r and ok(r[0]): out.append((r[0][:2],'p',src,a.get('url'),txt))
    for h in ([] if name in BADH else H.get(name,[])):
        v=GC.get(h) if h.startswith('US|') else (N.get(h) or [None])[0]
        if v and ok(v): out.append((v[:2],'s' if h.startswith('US|') or v[3] in ('house','primary','residential','yes') else 'b','hand','',v[3] if h.startswith('US|') else v[6])); break
    for n in [name]+list(als):
        v=pl.get(norm(n))
        if v and v[2] in 'bs' and ok(v): out.append((v[:2],v[2],'space','','')); break
    for k in keys: addr(CUR.get(k[2:]) if k.startswith('C:') else None,'web')
    for k in keys:
        if k[:2]=='U:' and k[2:] in U:
            l=U[k[2:]]['loc'] or {}
            if l.get('address_line1'): addr(dict(a=l['address_line1'],city=l['city_name'],st=l.get('state_code') or l.get('foreign_province'),zip=l['zip'] or l.get('foreign_postal_code'),cc={'USA':'US'}.get(l.get('country_code'),ISO.get((l.get('country_name') or '').title(),'')),how='us' if l.get('country_code')=='USA' else ''),'usasp')
    if q:
        for z in (AD.get(q,[]) if q in AD else [W5.get(q) or next((v[q] for v in W4.values() if q in v),{})]):
            co=z.get('hco') or z.get('co')
            if co and not z.get('end') and ok(pt(co)) and len(co.split('.')[1].split()[0])>=3: out.append((pt(co),'b','wd','https://www.wikidata.org/wiki/'+q,'')); break
    for k in keys: addr(W.get(k),'web')
    for k in keys: addr(GL.get(k) and dict(GL[k],how=''),'gleif')
    if q:
        for z in AD.get(q,[]):
            if (z.get('hst') or z.get('st')) and not z.get('end'): addr(dict(a=(z.get('hst') or z.get('st'))[:110],city=z.get('hq') or loc,zip=z.get('hzip'),cc=cc,how='us' if False else ''),'wd')
    if not any(o[1] in 'bsp' for o in out):
        r=N.get('N|'+name)
        for x in r or []:
            if ok(x) and x[2] not in ROAD and x[3] not in ('artwork','memorial','museum','fire_station') and max([sim(name,y) for y in [x[4]]+x[5]] or [0])>=.6: out.append((x[:2],'b','osm','',x[6])); break
    if not any(o[1] in 'bsp' for o in out) and not town and not ('N|'+name in N):
        n=re.sub(r'\s*\([^)]*\)','',name); p=dict(q=n); 
        if cc: p['countrycodes']=cc.lower()
        r=nq('M|'+cc+'|'+n,p)
        for x in r or []:
            if x[2] in ('office','building','industrial','man_made','craft','shop','landuse') and max([sim(name,y) for y in [x[4]]+x[5]] or [0])>=.99 and len(norm(n))>6 and (cc or len(norm(n))>11): out.append((x[:2],'b','osm','',x[6])); break
    rk={'b':0,'s':1,'p':2,'t':3}; out.sort(key=lambda o:(rk[o[1]] if o[2]!='hand' else -1)); return out
if __name__=='__main__':
    POS={}; c=collections.Counter(); miss=[]
    for r in D['R']:
        t=CO.get(r['n']) 
        if not t and r['role']==4 : t=None if not r.get('loc') else (r['x'],r['y'])
        ks=['G:'+r['n']]; 
        b=cands(r['n'],ks,r['cn'],t or (r['x'],r['y']),r.get('q'),r.get('a',[]),loc=r['loc'])
        POS['R|'+r['n']]=b[0] if b else None; c['R'+(b[0][1] if b else '-')]+=1
    for e in E['new']:
        if e.get('xy'): POS['E|'+e['n']+'|'+str(e['xy'][:2])]=(e['xy'][:2],'b','wd' if 'W' in e['s'] else 'osm',('https://www.wikidata.org/wiki/'+e['q']) if e.get('q') else 'https://www.openstreetmap.org/'+e.get('osm',''),''); c['Gb']+=1; continue
        b=cands(e['n'],e['keys'],e['cn'],None,e.get('q')); POS['E|'+e['n']]=b[0] if b else None; c['E'+(b[0][1] if b else '-')]+=1
    json.dump(POS,open('pos.json','w'),ensure_ascii=False); json.dump(need,open('need.json','w'),ensure_ascii=False)
    print(sorted(c.items())); print('need',len(need),collections.Counter(n[0][0] for n in need))
