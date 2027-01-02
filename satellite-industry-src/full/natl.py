import json,urllib.request,urllib.parse,time,re,collections,sys
need=[x for x in json.load(open('need.json')) if x[0][0]=='A']; N=json.load(open('nomi.json'))
def g(u,js=True):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'WelcomeToYourGalaxyMaps/1.0'}),timeout=30).read(); return json.loads(r.decode('utf-8-sig')) if js else r
E=urllib.parse.urlencode
def row(x,y,t,l): return [[float(x),float(y),'place' if t=='house' else 'boundary',t,'',[],str(l)[:160]]]
def FR(q):
    f=g('https://data.geopf.fr/geocodage/search?'+E(dict(q=q[:190],limit=1)))['features']
    if f and f[0]['properties']['score']>.55: p=f[0]['properties']; return row(*f[0]['geometry']['coordinates'],'house' if p['type'] in('housenumber','street','locality') else 'city',p['label'])
    return []
def CA(q):
    f=g('https://geogratis.gc.ca/services/geolocation/en/locate?'+E(dict(q=q)))
    f=[x for x in f if x.get('type','').endswith(('Address','Street','PostalCode'))]
    return row(*f[0]['geometry']['coordinates'],'house',f[0]['title']) if f else []
def JP(q):
    q=re.sub(r'\s.*(ビル|階|号館|F\b).*$','',q); f=g('https://msearch.gsi.go.jp/address-search/AddressSearch?'+E(dict(q=q)))
    return row(*f[0]['geometry']['coordinates'],'house',f[0]['properties']['title']) if f and len(f)<400 and re.search(r'\d|[一-九]丁目|番',f[0]['properties']['title']+q) else []
def ES(q):
    f=g('https://www.cartociudad.es/geocoder/api/geocoder/candidatesJsonp?'+E(dict(q=q,limit=1)),0).decode(); f=json.loads(f[f.find('(')+1:f.rfind(')')]) if f.startswith('callback') else json.loads(f)
    return row(f[0]['lng'],f[0]['lat'],'house' if f[0]['type'] in('portal','callejero') else 'city',f[0]['address']) if f and f[0].get('lng') else []
def NL(q):
    d=g('https://api.pdok.nl/bzk/locatieserver/search/v3_1/free?'+E(dict(q=q,rows=1)))['response']['docs']
    if d: m=re.findall(r'[\d.]+',d[0]['centroide_ll']); return row(m[0],m[1],'house' if d[0]['type'] in('adres','weg','postcode') else 'city',d[0]['weergavenaam'])
    return []
def CH(q):
    f=g('https://api3.geo.admin.ch/rest/services/api/SearchServer?'+E(dict(searchText=q,type='locations',origins='address,zipcode',limit=1,sr=4326)))['results']
    return row(f[0]['attrs']['lon'],f[0]['attrs']['lat'],'house' if f[0]['attrs']['origin']=='address' else 'city',re.sub('<[^>]+>','',f[0]['attrs']['label'])) if f else []
def NO(q):
    f=g('https://ws.geonorge.no/adresser/v1/sok?'+E(dict(sok=re.sub(r',',' ',q),treffPerSide=1,fuzzy='true')))['adresser']
    return row(f[0]['representasjonspunkt']['lon'],f[0]['representasjonspunkt']['lat'],'house',f[0]['adressetekst']+', '+f[0]['poststed']) if f else []
def DK(q):
    f=g('https://api.dataforsyningen.dk/adgangsadresser?'+E(dict(q=re.sub(r',',' ',q),per_side=1,struktur='mini')))
    return row(f[0]['x'],f[0]['y'],'house',f[0]['betegnelse']) if f else []
def PL(q):
    m=re.match(r'(?:ul\.?|ulica)?\s*(.*?)\s+(\d+[^,]*),\s*[\d-]+\s+(.*)',q,re.I)
    if not m: return []
    f=g('https://services.gugik.gov.pl/uug/?'+E(dict(request='GetAddress',address='%s, %s %s'%(m[3],m[1],m[2]),srid=4326))); r=(f.get('results') or {}).get('1') if f else None
    return row(r['x'],r['y'],'house',q) if r else []
SV=dict(FR=FR,CA=CA,JP=JP,ES=ES,NL=NL,CH=CH,NO=NO,DK=DK,PL=PL); c=collections.Counter(); err=collections.Counter()
for k,p in need:
    cc=(p.get('countrycodes') or '').upper()
    if cc in SV and not N.get(k):
        try: r=SV[cc](p['q']); N[k]=r; c[cc,bool(r)]+=1
        except Exception as e:
            err[cc]+=1; 
            if err[cc]<3: print(cc,p['q'][:60],str(e)[:120])
        time.sleep(.15)
json.dump(N,open('nomi.json','w'),ensure_ascii=False); print(sorted(c.items()),dict(err))
print(collections.Counter((p.get('countrycodes')) for k,p in need if k not in N).most_common(40)); print([p['q'] for k,p in need if k not in N and not p.get('countrycodes')][:25])
