import json,glob,re,collections,urllib.request,urllib.parse,time
# country Q -> ISO3
q='SELECT ?c ?iso WHERE { ?c wdt:P298 ?iso }'
req=urllib.request.Request('https://query.wikidata.org/sparql?'+urllib.parse.urlencode({'query':q,'format':'json'}),headers={'User-Agent':'story-map-build/1.0 (research script)'})
QI={b['c']['value'].rsplit('/',1)[1]:b['iso']['value'] for b in json.load(urllib.request.urlopen(req,timeout=120))['results']['bindings']}
json.dump(QI,open('qiso.json','w'))
RX=re.compile(r"\b(member|deput|senat|representative|mp\b|congress|councillor of state|legislat|parliamentarian|diputad|abgeordnet|mla\b)",re.I)
BAD=re.compile(r"\b(secretary|assistant|minister|speaker|president|chair|leader|clerk|whip|director|governor|mayor|ambassador|judge|commission|provincial|regional|state legislat|municipal|city|county|local|european parliament|pan-african|youth|former)\b",re.I)
out={};tot=0
for f in sorted(glob.glob('/home/user/maps/holders/Q*.json')):
    x=json.load(open(f)); iso=QI.get(x['q'])
    if not iso: continue
    ps=[]
    for p in x.get('p',[]):
        if p['b']!='leg' or len(p['h'])<8: continue
        if not RX.search(p['l']) or BAD.search(p['l']): continue
        ps.append({'l':p['l'],'q':p.get('q'),'h':[[h[0],h[1]] for h in p['h']]})
    if ps: out[iso]=ps; tot+=sum(len(p['h']) for p in ps)
json.dump(out,open('posts.json','w'),ensure_ascii=False)
print(len(out),tot)
for iso,ps in sorted(out.items()): print(iso,[(p['l'],len(p['h'])) for p in ps])
