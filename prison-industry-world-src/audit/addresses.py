"""Fourth pass, January 2027: places for companies that had no address. Run from the repository root:
   python3 prison-industry-world-src/audit/addresses.py prison_industry_world.html prison-industry-world-src/combined.json [list.json]
The list is addresses.json (first round) unless another is named; addresses2.json is the second round and
addresses3.json the third, addresses4.json the fourth. Each can be applied only once, and in that order.
Reads the published page, applies addresses.json and writes combined.json for build_c.py.
Each entry names a ring (name, country and where the ring was) and gives its place, how exact it is, and the source:
USAS USAspending.gov recipient profile, OSHA 300A summary, LEI register, PSPC federal contract history, FC postal area in the
federal disclosures, REQ Quebec enterprise register, CRA charity register, CH Companies House, TN town in the record or name,
HQ head office looked up by hand. Second round: HT head-office town entered by hand from general knowledge, FMCSA truck operator
census, PPP pandemic payroll loans, NPI medical provider registry, TX NY CO CT OR state business registers, LA CHI VAN EDM TOR city
business licences. Third round: WEB a web page found by searching for the company, WD Wikidata, INF the Spanish company directory
infonif; each with the page in url. Fourth round: OWN the company's own website, read page by page. Fifth round
(addresses5.json): OV the Overture Maps places directory, release 2026-12-16.0, with the id of the listing in overture_id, and more WEB pages. Sixth round
(addresses6.json): CB CanadaBuys award notices, GR federal grants and contributions, LM employers approved to hire foreign workers,
IM Canadian Importers Database, FCR Corporations Canada, RBQ Quebec builders' licences, PAY vendor and payment lists of U.S. states and
cities, FRS the EPA facility register, ARC a copy of the company's own website in Common Crawl (crawls from 2014 to 2023). Seventh round (addresses7.json):
the same sources, with the region in the contract number used to choose between firms of one name; then run unplaced.py. From then on a company
with no known place has no coordinates, so leave out was. An entry with replaces gives a source to a place that had been entered from general knowledge (HT), and
one with ring puts such a place back among the rings because no source confirmed it. Canadian records named after individual people were left out on purpose."""
import sys,json,os,math
H=open(sys.argv[1],encoding='utf-8').read(); i=H.index('var DATA = ')+11
D,_=json.JSONDecoder().raw_decode(H,i); R=D['R']
L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),sys.argv[3] if len(sys.argv)>3 else 'addresses.json'),encoding='utf-8'))
RING=('country','state','none'); by={}; taken=set()
for r in R:
    by.setdefault((r['n'],r['cc'],r.get('x'),r.get('y')),[]).append(r)
    if r['lo'] not in RING: taken.add((round(r['x'],3),round(r['y'],3)))
def spot(x,y):
    """the place itself, or the next free step on the small spiral the map uses for companies at one point"""
    for j in range(5000):
        a=j*2.39996; d=.006*math.sqrt(j); p=(round(x+d*math.cos(a)/max(.2,math.cos(math.radians(y))),4),round(y+d*math.sin(a),4))
        k=(round(p[0],3),round(p[1],3))
        if k not in taken: taken.add(k); return p
done=back=0
for x in L:
    l=by.get((x['name'],x['cc'],*(x.get('was') or (None,None))),[]); assert len(l)==1,(x['name'],len(l)); r=l[0]
    if x.get('replaces') or x.get('ring'):
        assert 'HT' in (r.get('ls'),((r.get('w') or {}).get('ad') or ['']*5)[4]),x['name']
        taken.discard((round(r['x'],3),round(r['y'],3))); r.pop('ls',None); r.pop('ci',None); (r.get('w') or {}).pop('ad',None)
    else: assert r['lo'] in RING,x['name']
    if x.get('ring'):
        r['x'],r['y']=x['ring']; r['lo']=x['level']; back+=1
        if x.get('state'): r['st']=x['state']
        else: r.pop('st',None)
        continue
    r['x'],r['y']=spot(x['x'],x['y']); r['lo']=x['level']; r['cc']=x.get('cc_new',r['cc'])
    if x.get('state'): r['st']=x['state']
    if r.get('w') and x.get('address'):
        a=x['address']; url=x.get('url') or (f"https://www.usaspending.gov/recipient/{x['ref']}/latest" if x['from']=='USAS' else f"https://search.gleif.org/#/record/{x['ref']}" if x['from']=='LEI' and x.get('ref') else '')
        r['w']['ad']=[*a,x['from'],url,x['level']]
    else: r['ci']=x['place']; r['ls']=x['from']; r.update({'lu':x['url']} if x.get('url') else {})
    done+=1
json.dump(D,open(sys.argv[2],'w',encoding='utf-8'),separators=(',',':'),ensure_ascii=False)
c={}
for r in R:
    if r['lo'] in RING: c[r['cc'] or '-']=c.get(r['cc'] or '-',0)+1
print(len(R),'records;',done,'placed;',back,'back to rings; still rings',sum(c.values()),sorted(c.items(),key=lambda z:-z[1])[:6])
