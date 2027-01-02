import json,urllib.request,urllib.parse,time
UA='WelcomeToYourGalaxyMaps/1.0 (https://welcometoyourgalaxy.weebly.com)'
def Q(q):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q),headers={'User-Agent':UA}),timeout=90))['results']['bindings']
        except Exception as e: err=e; time.sleep(8*(i+1))
    print('x',err); return []
T={'Q4830453':'business','Q6881511':'enterprise','Q891723':'public company','Q783794':'company','Q2401749':'telecom','Q15265344':'broadcaster','Q1110794':'dbs?','Q936518':'aerospace mfr','Q18388277':'technology company','Q1058914':'software','Q219577':'holding','Q1616075':'tv station','Q270791':'state-owned','Q134161':'joint venture','Q658255':'subsidiary','Q1331793':'media company','Q1254933':'?'}
W=['satellite','satellites','GNSS','GPS','"remote sensing"','"earth observation"','spacecraft','"ground station"','teleport','VSAT','antenna','geospatial','"space company"','spaceflight','launch','satcom','orbital','nanosatellite','cubesat','"direct broadcast"','"pay television"','geoinformation','navigation']
out={}
for w in W:
    for t in T:
        q=f'''SELECT ?i ?iLabel ?iDescription ?w ?cLabel WHERE {{ SERVICE wikibase:mwapi {{ bd:serviceParam wikibase:api "Generator"; wikibase:endpoint "www.wikidata.org"; mwapi:generator "search"; mwapi:gsrsearch {json.dumps(w+" haswbstatement:P31="+t)}; mwapi:gsrlimit "max". ?i wikibase:apiOutputItem mwapi:title. }} OPTIONAL{{?i wdt:P856 ?w}} OPTIONAL{{?i wdt:P17 ?c}} OPTIONAL{{?i wdt:P576 ?e}} FILTER(!BOUND(?e)) SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en,fr,de,es,it,pt,ru,zh,ja". }} }}'''
        b=Q(q)
        for r in b: out.setdefault(r['i']['value'].split('/')[-1],[r.get('iLabel',{}).get('value'),r.get('iDescription',{}).get('value',''),r.get('w',{}).get('value',''),r.get('cLabel',{}).get('value',''),w])
        time.sleep(.6)
    print(w,len(out),flush=True); json.dump(out,open('wds.json','w'),ensure_ascii=False)
