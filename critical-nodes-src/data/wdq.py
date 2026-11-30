import json, urllib.request, urllib.parse, time, sys
def sparql(q, tries=4):
    for t in range(tries):
        try:
            r=urllib.request.Request("https://query.wikidata.org/sparql?format=json&query="+urllib.parse.quote(q),headers={"User-Agent":"WTYG-map-build/1.0 (research; single build)"})
            return json.load(urllib.request.urlopen(r,timeout=120))["results"]["bindings"]
        except Exception as e:
            print("retry",e,file=sys.stderr); time.sleep(8*(t+1))
    return None
