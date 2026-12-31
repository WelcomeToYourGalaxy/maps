import json,re,subprocess,time,urllib.parse,os,sys
import pycountry
from countryinfo import CountryInfo
w=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','wpb.json')))
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','geo_wpb.json')
geo=json.load(open(OUT)) if os.path.exists(OUT) else {}
UA='WelcomeToYourGalaxy-maps/1.0 (civic education map; github.com/WelcomeToYourGalaxy/maps)'
def nom(q,cc=None):
    u='https://nominatim.openstreetmap.org/search?format=json&limit=1&addressdetails=0&q='+urllib.parse.quote(q)
    if cc: u+='&countrycodes='+cc
    r=subprocess.run(['curl','-s','-m','25','-A',UA,u],capture_output=True,text=True).stdout
    time.sleep(1.1)
    try:
        j=json.loads(r)
        return j[0] if j else None
    except Exception: return None
def cleanaddr(a):
    a=re.sub(r'\b(P\.? ?O\.? ?Box|Postboks|Private Bag|PMB|B\.?P\.?|Apartado( Postal)?|Casilla|Postfach|PB|C\.?P\.?)\s*[A-Z]?\d+[^,]*,?','',a,flags=re.I)
    a=re.sub(r'\b[A-Z]{1,3}-(?=[A-Z0-9])','',a)
    return re.sub(r'\s+',' ',a).strip(' ,.')
SPECIAL={'kosovokosova':'xk','democratic-republic-congo':'cd','virgin-islands-usa':'vi','virgin-islands-united-kingdom':'vg'}
for slug,d in w.items():
    if slug in geo: continue
    cc=SPECIAL.get(slug,d['iso2'][:2])
    if d['iso2']=='dg': cc='cd'
    if d['iso2']=='ko': cc='xk'
    res=None;prec=None;used=None
    addr=d.get('addr')
    if addr:
        a=cleanaddr(', '.join(addr[:-1]) if len(addr)>1 else addr[0])
        if a and len(a)>6 and re.search(r'\d',a) or (a and ',' in a):
            r=nom(a,cc)
            if r: res=r;prec='address' if int(r.get('place_rank',0))>=26 else 'city-level';used=a
            if not res:
                parts=[p.strip() for p in a.split(',') if p.strip()]
                for p in reversed(parts[-2:]):
                    p2=re.sub(r'\b\d[\d\- ]*\b','',p).strip()
                    p2=re.sub(r'^[A-Z]{1,2}\b','',p2).strip() if len(p2)>3 else p2
                    if len(p2)<3: continue
                    r=nom(p2,cc)
                    if r and r.get('class') in('place','boundary'): res=r;prec='city-level';used=p2;break
    if not res:
        try:
            c=pycountry.countries.get(alpha_2=cc.upper())
            ci=CountryInfo(c.name if c else d['name'])
            ll=ci.capital_latlng(); cap=ci.capital()
            res={'lat':ll[0],'lon':ll[1],'display_name':cap};prec='capital';used=cap
        except Exception as e:
            r=nom(re.sub(r'\(.*?\)|:.*','',d['name']).strip())
            if r: res=r;prec='country';used=d['name']
    geo[slug]={'lat':float(res['lat']),'lon':float(res['lon']),'prec':prec,'q':used,'dn':res.get('display_name','')[:120]} if res else None
    json.dump(geo,open(OUT,'w'),ensure_ascii=False)
print('GEODONE',len(geo))
