# -*- coding: utf-8 -*-
"""Turns the downloaded source files into data/series.json and data/layers.json.
Sources (downloaded 22 December 2026; raw files are not kept here):
 - Afrobarometer Policy Paper 112 (December 2026), Table 1: paid a bribe to avoid a problem with police or obtain police assistance, 38 countries, 2024/2025
 - Transparency International Global Corruption Barometer country cards: Asia 2020, Latin America and the Caribbean 2019, European Union 2021, Middle East and North Africa 2019; Europe and Central Asia 2016 (road police, three countries named in the text)
 - FiveThirtyEight / The Marshall Project police-settlements repository (31 cities, 2010-2019)
 - reused from ../death-investigation-src/data: World Justice Project sub-factor 2.3, Wikipedia's list of killings by law enforcement, Fatal Encounters
 - reused from ../drug-trade-src/data/capture.json: Global Organized Crime Index 2025 state-embedded actors score, and the documented cases against enforcement officials
"""
import json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))+"/"; W=os.environ.get("WORK","/home/claude/work/")
ISO=json.load(open(W+"cty_iso.json"))
AL={"South Korea":"Korea, Rep.","Congo-Brazzaville":"Congo, Rep.","Côte d'Ivoire":"Cote d'Ivoire","São Tomé and Príncipe":"Sao Tome and Principe","Palestine":None}
AB={"Angola":39,"Benin":40,"Botswana":9,"Cabo Verde":3,"Cameroon":58,"Chad":65,"Comoros":42,"Congo-Brazzaville":65,"Côte d'Ivoire":41,"Eswatini":15,"Gabon":26,"Gambia":38,"Ghana":39,"Guinea":71,"Guinea-Bissau":34,"Kenya":54,"Lesotho":21,"Liberia":75,"Madagascar":50,"Malawi":49,"Mali":33,"Mauritania":52,"Mauritius":11,"Morocco":39,"Mozambique":31,"Namibia":24,"Nigeria":54,"São Tomé and Príncipe":21,"Senegal":26,"Seychelles":5,"Sierra Leone":63,"South Africa":18,"Tanzania":33,"Togo":50,"Tunisia":28,"Uganda":59,"Zambia":47,"Zimbabwe":37}
assert len(AB)==38 and abs(sum(AB.values())/38-37)<2, (len(AB), sum(AB.values())/38)
g=json.load(open(W+"gcb.json"))
assert len(g["asia"])==17 and len(g["lac"])==18 and len(g["eu"])==26
bribe={}
def put(name,v,y,src):
    n=AL.get(name,name)
    if n is None: return
    assert n in ISO,name; bribe[ISO[n]]=[v,y,src]
for k,v in g["eu"].items(): put(k,v[0],2021,"GCB European Union 2021")
for k,v in g["lac"].items(): put(k,v[0],2019,"GCB Latin America and the Caribbean 2019")
for k,v in g["asia"].items(): put(k,v[0],2020,"GCB Asia 2020")
for k,v in {"Jordan":2,"Sudan":33,"Lebanon":36}.items(): put(k,v,2019,"GCB Middle East and North Africa 2019")
for k,v in {"Tajikistan":64,"Kyrgyzstan":48,"Kazakhstan":47}.items(): put(k,v,2016,"GCB Europe and Central Asia 2016 (road police)")
for k,v in AB.items(): put(k,v,2025,"Afrobarometer 2024/2025")
x2=json.load(open(HERE+"../death-investigation-src/data/extra2.json")); x1=json.load(open(HERE+"../death-investigation-src/data/extra.json"))
cap=json.load(open(HERE+"../drug-trade-src/data/capture.json"))
sea={}
for n,r in cap["rows"].items():
    if n in ISO and r.get("sea") is not None: sea[ISO[n]]=[r["sea"],2025]
json.dump({"bribe":bribe,"wjp23":x2["wjp23"],"pkill":x2["pkill"],"pkill_rows":x2["pkill_rows"],"sea":sea},open(HERE+"data/series.json","w"),ensure_ascii=False,separators=(",",":"))
CITY={"atlanta_ga":[-84.39,33.75,"Atlanta"],"baltimore_md":[-76.61,39.29,"Baltimore"],"baton_rouge_la":[-91.15,30.45,"Baton Rouge"],"boston_ma":[-71.06,42.36,"Boston"],"charleston_sc":[-79.93,32.78,"Charleston"],"chicago_il":[-87.63,41.88,"Chicago"],"cincinnati_oh":[-84.51,39.10,"Cincinnati"],"cleveland_oh":[-81.69,41.50,"Cleveland"],"columbia_sc":[-81.03,34.00,"Columbia"],"detroit_mi":[-83.05,42.33,"Detroit"],"fort_lauderdale_fl":[-80.14,26.12,"Fort Lauderdale"],"indianapolis_in":[-86.16,39.77,"Indianapolis"],"los_angeles_ca":[-118.24,34.05,"Los Angeles"],"memphis_tn":[-90.05,35.15,"Memphis"],"miami_fl":[-80.19,25.76,"Miami"],"milwaukee_wi":[-87.91,43.04,"Milwaukee"],"new_orleans_la":[-90.07,29.95,"New Orleans"],"new_york_ny":[-74.01,40.71,"New York"],"north_charleston_sc":[-79.97,32.85,"North Charleston"],"orlando_fl":[-81.38,28.54,"Orlando"],"paterson_nj":[-74.17,40.92,"Paterson"],"philadelphia_pa":[-75.16,39.95,"Philadelphia"],"richmond_va":[-77.44,37.54,"Richmond"],"roanoke_va":[-79.94,37.27,"Roanoke"],"san_francisco_ca":[-122.42,37.77,"San Francisco"],"springfield_ma":[-72.59,42.10,"Springfield, Massachusetts"],"st_louis_mo":[-90.20,38.63,"St. Louis"],"washington_dc":[-77.04,38.91,"Washington"],"waterbury_ct":[-73.05,41.56,"Waterbury"]}
st=json.load(open(W+"settle.json")); settle=[]
for r in st:
    if r[4]>0: c=CITY[r[0]]; settle.append([c[0],c[1],c[2],r[4],r[3]])
tot=sum(s[3] for s in settle); print("settlements",len(settle),tot)
enf=[]
for c in cap["cases"]:
    if c.get("bk")=="enforce": enf.append([round(c["lng"],3),round(c["lat"],3),c["n"],c["c"],c.get("y"),c.get("status"),c.get("d"),c.get("cite")])
print("enforcement cases",len(enf),"bribe",len(bribe),"sea",len(sea))
json.dump({"settle":settle,"settle_total":tot,"enf":enf,"fe":x1["fe"]},open(HERE+"data/layers.json","w"),ensure_ascii=False,separators=(",",":"))
