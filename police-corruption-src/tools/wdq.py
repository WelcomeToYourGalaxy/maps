import json, sys, time, urllib.request, urllib.parse
UA={'User-Agent':'story-map-build/1.0 (educational map research script)','Accept':'application/sparql-results+json'}
def sparql(q, tries=3):
    for k in range(tries):
        try:
            r=urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':q}).encode(),headers=UA),timeout=90)
            return json.load(r)['results']['bindings']
        except Exception as e:
            print('ERR',str(e)[:120],file=sys.stderr); time.sleep(6*(k+1))
    return None
def cat(title, limit=500):
    q='''SELECT ?item ?title ?ns WHERE { SERVICE wikibase:mwapi { bd:serviceParam wikibase:endpoint "en.wikipedia.org"; wikibase:api "Generator"; mwapi:generator "categorymembers"; mwapi:gcmtitle "Category:%s"; mwapi:gcmlimit "max"; wikibase:limit %d .
      ?item wikibase:apiOutputItem mwapi:item . ?title wikibase:apiOutput mwapi:title . ?ns wikibase:apiOutput "@ns" . } }''' % (title.replace('"','\\"'), limit)
    return sparql(q)
if __name__=='__main__':
    r=cat(sys.argv[1]); print(len(r) if r is not None else None)
    for b in (r or [])[:70]: print(b.get('ns',{}).get('value'), b['title']['value'], b.get('item',{}).get('value','').rsplit('/',1)[-1])
