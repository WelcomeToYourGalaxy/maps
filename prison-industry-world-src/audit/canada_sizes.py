"""Second pass on Canadian sizes, January 2027. Run from the repository root:
   python3 prison-industry-world-src/audit/canada_sizes.py prison_industry_world.html prison-industry-world-src/combined.json
Reads the published page, applies canada_sizes.json and writes combined.json for build_c.py.
add:   charity returns (Canada Revenue Agency, T3010, read through open.canada.ca), matched by name and postal area and checked by eye
clear: figures that belong to another organisation of the same name, or count one province only for a firm based elsewhere"""
import sys,json,os
H=open(sys.argv[1],encoding='utf-8').read(); i=H.index('var DATA = ')+11
D,_=json.JSONDecoder().raw_decode(H,i)
L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'canada_sizes.json'),encoding='utf-8'))
by={}
for r in D['R']:
    if r['cc']=='CA': by.setdefault(r['n'],[]).append(r)
def one(n):
    l=by.get(n,[]); assert len(l)==1,(n,len(l)); return l[0]
band=lambda v,c:1+sum(v>=x for x in c)
for n in L['clear']: one(n).pop('z',None)
for n,a in L['add'].items():
    r=one(n); assert not r.get('z') or r['z'][3]=='CR',(n,r.get('z'))
    rev=a['revenue_cad']*.72/1e6; rb=band(rev,(10,100,1000,10000)); sb=band(a['full_time'],(50,250,5000,50000)) if a['full_time'] else 0
    k=[x for x in(rb,sb) if x]
    r['z']=[int(3*sum(k)/len(k)+.5),rb,sb,'CR',f"{a['full_time']:,} full-time" if sb else '',round(rev,2),a['year'],'']
# the whole Salvation Army in Canada files under this name; the old figure of 10 to 19 staff was one office
one('GOVERNING COUNCIL OF SALVATION ARMY IN CANADA')['z']=list(one('SALVATION ARMY')['z'])
one('FEDERAL EXPRESS CANADA LTD')['z']=[9,0,0,'LG','FedEx']     # was one Vancouver depot
json.dump(D,open(sys.argv[2],'w',encoding='utf-8'),separators=(',',':'),ensure_ascii=False)
U=[r for r in D['R'] if not r.get('z')]; print(len(D['R']),'records; unscored',{c:sum(r['cc']==c for r in U) for c in('CA','AU','US')})
