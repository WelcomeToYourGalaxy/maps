"""Seventh pass, January 2027: no more made-up spots. Run from the repository root, after addresses.py with addresses7.json:
   python3 prison-industry-world-src/audit/unplaced.py COMBINED.json
Until now a company with no address was drawn as a ring at an arbitrary point in its country or state. This changes
combined.json in place:
1. contract_places.json, "places": a company whose own address is unknown but whose contracts name one prison is drawn as a
   ring at that prison (lo 'contract', at [prison, contracts that name it, contracts in all, number or title]). "number"
   means the contract number: in the Correctional Service of Canada's numbers, such as 21210-17-2357417, the first five
   characters are the unit that runs the contract, and 210 is Springhill Institution. The units were read off the titles of
   tender notices on CanadaBuys and the legacy contract history; in the notices whose title names one prison, the unit and
   the title agree 141 times out of 150. "title" means the notice's title names the prison. A company is placed only if at least half
   of all its contracts carry the prison's number, or if it has one or two contracts and a title names the place. The place is where the work was
   for, not where the company or person is.
2. "regions": the prison service region the other contracts were run from (rg), used only to group the list.
3. Every other company with no known place loses its coordinates. The page leaves it off the map and lists it by name.
A company left without coordinates is matched in later lists by name and country alone, which is unique among them."""
import sys,json,os,math
P=sys.argv[1]; D=json.load(open(P,encoding='utf-8')); R=D['R']
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'contract_places.json'),encoding='utf-8'))
RING=('country','state','none'); by={(r['n'],r['cc'],r.get('x'),r.get('y')):r for r in R if r['lo'] in RING}
taken={(round(r['x'],3),round(r['y'],3)) for r in R if r['lo'] not in RING}
def spot(x,y):
    for j in range(5000):
        a=j*2.39996; d=.006*math.sqrt(j); p=(round(x+d*math.cos(a)/max(.2,math.cos(math.radians(y))),4),round(y+d*math.sin(a),4))
        k=(round(p[0],3),round(p[1],3))
        if k not in taken: taken.add(k); return p
for e in C['places']:
    r=by[(e['name'],e['cc'],*e['was'])]; r['x'],r['y']=spot(e['x'],e['y']); r['lo']='contract'; r['at']=[e['prison'],*e['contracts'],e['by'],e['town']]
for e in C['regions']: by[(e['name'],e['cc'],*e['was'])]['rg']=e['region']
off=[r for r in R if r['lo'] in RING]
assert len({(r['n'],r['cc']) for r in off})==len(off)
for r in off: r.pop('x',None); r.pop('y',None)
json.dump(D,open(P,'w',encoding='utf-8'),separators=(',',':'),ensure_ascii=False)
print(len(R),'records;',len(C['places']),'at the prison their contracts were for;',len(off),'left off the map')
