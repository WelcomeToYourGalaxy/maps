import json,urllib.request,urllib.parse,time
def get(url):
    for i in range(6):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
        except Exception as e: print('retry',str(e)[:80],flush=True); time.sleep(20*(i+1))
    return {}
out=json.load(open('ldasat.json'))
for q in ['satellite','satellites','Starlink','Kuiper','"low earth orbit"']:
    url='https://lda.gov/api/v1/filings/?'+urllib.parse.urlencode({'filing_year':2025,'filing_specific_lobbying_issues':q,'page_size':25,'ordering':'dt_posted'})
    while url:
        d=get(url); time.sleep(4.2)
        for f in d.get('results',[]): out[f['filing_uuid']]={k:f[k] for k in ('filing_type','filing_period','income','expenses','dt_posted','filing_document_url')}|dict(reg=f['registrant']['name'],client=f['client']['name'],cdesc=f['client'].get('general_description'),acts=[[a['general_issue_code'],a['general_issue_code_display'],a['description']] for a in f['lobbying_activities']])
        url=d.get('next')
    print(q,len(out),flush=True); json.dump(out,open('ldasat.json','w'))
print('done')
