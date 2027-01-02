import json,urllib.request,time,collections as C,os
CPV=['35631','32530','32531','32532','32533','32534','35630','35640','35642','64226','60520','73436','38112','71354','34711','35632','35633','35634']
out=json.load(open('ted.json')) if os.path.exists('ted.json') else {}
def q(c,page):
    b=dict(query=f'classification-cpv={c}* AND notice-type IN (can-standard can-social can-desg can-tran can-modif)',fields=['publication-number','winner-name','winner-country','winner-city','winner-post-code','winner-internet-address','classification-cpv','publication-date'],limit=250,page=page,scope='ALL')
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://api.ted.europa.eu/v3/notices/search',data=json.dumps(b).encode(),headers={'Content-Type':'application/json'}),timeout=60))
        except urllib.error.HTTPError as e: err=e.read()[:200]; time.sleep(2)
        except Exception as e: err=e; time.sleep(2)
    print('x',c,page,err); return {}
for c in ['35631','32530','32531','32532','32533','35632','35633','35634','60520','35630']:
    for p in range(1,8):
        d=q(c,p); N=d.get('notices',[])
        for n in N: out[n['publication-number']]={k:v for k,v in n.items() if k!='links'}
        if len(N)<250: break
    print(c,p,len(N),d.get('totalNoticeCount'),len(out))
json.dump(out,open('ted.json','w'),ensure_ascii=False)
x=[v for v in out.values() if v.get('winner-name')]; print(len(x),x[:3])
