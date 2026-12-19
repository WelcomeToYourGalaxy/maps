import json,urllib.request,sys
def q(query,fields=["publication-number"],limit=1,page=1):
    body=json.dumps({"query":query,"fields":fields,"limit":limit,"page":page}).encode()
    r=urllib.request.Request("https://api.ted.europa.eu/v3/notices/search",data=body,headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=90))
if __name__=="__main__":
    d=q('buyer-name ~ "Justizvollzugsanstalt" AND form-type = result',["publication-number","organisation-city-buyer","buyer-country","organisation-name-buyer","place-of-performance-city-lot","dispatch-date","tender-value","result-value-notice"],2)
    print(d.get('totalNoticeCount'), json.dumps([{k:v for k,v in n.items() if k!='links'} for n in d.get('notices',[])],ensure_ascii=False)[:1500], d.get('message'))
    for t in sys.argv[1:]:
        try: print(t, q(f'buyer-name ~ "{t}" AND form-type = result').get('totalNoticeCount'))
        except Exception as e: print(t,'ERR',e)
