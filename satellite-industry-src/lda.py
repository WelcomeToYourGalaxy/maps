import json, urllib.request, urllib.parse, time, re
from companies import CO
def get(url):
    for i in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
        except Exception as e:
            print('retry',str(e)[:80],flush=True); time.sleep(20*(i+1))
    return {}
out={}
for key,disp,rg,ru,names in CO:
    tot_in=0; tot_ex=0; n=0; clients=set(); FL={}
    for nm in names:
        url='https://lda.gov/api/v1/filings/?'+urllib.parse.urlencode({'filing_year':2025,'client_name':nm,'page_size':25})
        while url:
            d=get(url); time.sleep(4.5)
            for f in d.get('results',[]):
                cn=f['client']['name'].upper()
                if nm.split()[0] not in cn: continue
                if key=='amazon' and 'KUIPER' not in cn and not cn.startswith('AMAZON.COM'): continue
                if key=='boeing' and not re.match(r'(THE )?BOEING',cn): continue
                if key=='ses' and not re.match(r'SES |INTELSAT',cn): continue
                if key=='thales' and not cn.startswith('THALES'): continue
                if key=='leonardo' and not cn.startswith('LEONARDO'): continue
                if key=='apex' and 'APEX TECHNOLOGY' not in cn: continue
                if key=='umbra' and 'UMBRA' not in cn: continue
                if key=='aerospace' and not re.match(r'(THE )?AEROSPACE CORP',cn): continue
                if f['filing_type'][:1] not in 'QMTY1234' or f['filing_type'].startswith('R'): continue
                clients.add(f['client']['name'])
                k2=(f['registrant']['name'],f['client']['name'],f['filing_period'])
                if k2 not in FL or f['dt_posted']>FL[k2]['dt_posted']: FL[k2]=f
            url=d.get('next')
    for (rg_,cl_,pe_),f in FL.items():
        n+=1
        if rg_.upper()[:12]==cl_.upper()[:12]: tot_ex+=float(f['expenses'] or 0)
        else: tot_in+=float(f['income'] or 0)
    out[key]=dict(inhouse=tot_ex,outside=tot_in,total=(tot_ex if tot_ex>0 else tot_in),n=n,clients=sorted(clients)[:8])
    print(key,out[key]['total'],n,flush=True)
    json.dump(out,open('lda.json','w'))
