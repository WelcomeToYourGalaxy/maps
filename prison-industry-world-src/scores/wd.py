import urllib.request,urllib.parse,json,time
def q(s):
    for k in range(6):
        try:
            r=urllib.request.Request("https://query.wikidata.org/sparql",data=urllib.parse.urlencode({"query":s,"format":"json"}).encode(),headers={"User-Agent":"CaptiveMarketMap/1.0 (https://welcometoyourgalaxy.github.io/maps)","Accept":"application/sparql-results+json"})
            return json.load(urllib.request.urlopen(r,timeout=90))["results"]["bindings"]
        except Exception as e: print("retry",str(e)[:120],flush=True); time.sleep(15*(k+1))
    return None
