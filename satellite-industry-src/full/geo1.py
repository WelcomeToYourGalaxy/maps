import json,re,csv,io,subprocess,urllib.request,os,sys
GC=json.load(open('geocache.json')) if os.path.exists('geocache.json') else {}
def key(a,city,st,z): return 'US|'+'|'.join(re.sub(r'\s+',' ',str(x or '')).strip().upper() for x in (a,city,st,z))
def clean(a):
    a=re.sub(r'(?i)[,\s]+(suite|ste|unit|floor|fl|bldg|building|room|rm|#|mail ?stop|ms|dept|apt)\.?\s*[#\w-]*.*$','',str(a or '')); return a.strip(' ,.')
def census(items):   # [(key,street,city,st,zip)]
    items=[i for i in items if i[0] not in GC and i[1]]
    for s in range(0,len(items),800):
        b=items[s:s+800]; f=io.StringIO(); w=csv.writer(f)
        for n,i in enumerate(b): w.writerow([n,clean(i[1]),i[2] or '',i[3] or '',str(i[4] or '')[:5]])
        open('/tmp/c.csv','w').write(f.getvalue())
        r=subprocess.run(['curl','-s','-m','280','--form','addressFile=@/tmp/c.csv','--form','benchmark=Public_AR_Current','https://geocoding.geo.census.gov/geocoder/locations/addressbatch'],capture_output=True,text=True).stdout
        n=0
        for row in csv.reader(io.StringIO(r)):
            if len(row)>5 and row[2]=='Match': x,y=row[5].split(','); GC[b[int(row[0])][0]]=[float(x),float(y),'s',row[4]]; n+=1
            elif len(row)>2: GC[b[int(row[0])][0]]=None
        print('census',len(b),n,flush=True); json.dump(GC,open('geocache.json','w'))
def ukpc(pcs):
    pcs=[p for p in pcs if 'UK|'+p not in GC]
    for s in range(0,len(pcs),90):
        b=pcs[s:s+90]
        d=json.load(urllib.request.urlopen(urllib.request.Request('https://api.postcodes.io/postcodes',data=json.dumps({'postcodes':b}).encode(),headers={'Content-Type':'application/json','User-Agent':'WTYG'}),timeout=60))
        for r in d['result']: GC['UK|'+r['query']]=[r['result']['longitude'],r['result']['latitude'],'p',r['query']] if r['result'] and r['result']['longitude'] else None
    json.dump(GC,open('geocache.json','w'))
if __name__=='__main__':
    U=json.load(open('usa_addr.json')); it=[]
    for v in U.values():
        l=v['loc'] or {}
        if l.get('country_code')=='USA': it.append((key(l['address_line1'],l['city_name'],l['state_code'],l['zip']),l['address_line1'],l['city_name'],l['state_code'],l['zip']))
    for f in sys.argv[1:]:
        for v in json.load(open(f)).values():
            if 'a' in v and (v.get('how')=='us' or (v.get('how')=='ld' and re.match(r'(?i)us|united states',v.get('cc') or '') )): it.append((key(v['a'],v.get('city'),v.get('st'),v.get('zip')),v['a'],v.get('city'),v.get('st'),v.get('zip')))
    it=list({i[0]:i for i in it}.values()); print(len(it)); census(it)
    ukpc(sorted({v['zip'].upper() for f in sys.argv[1:] for v in json.load(open(f)).values() if v.get('how')=='uk'}))
    print(len(GC),sum(bool(v) for v in GC.values()))
