import json,re,os,html,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor
ST=set("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR".split())
SN={"Alabama":"AL","Alaska":"AK","Arizona":"AZ","California":"CA","Colorado":"CO","Connecticut":"CT","Florida":"FL","Georgia":"GA","Hawaii":"HI","Illinois":"IL","Indiana":"IN","Maryland":"MD","Massachusetts":"MA","Michigan":"MI","Minnesota":"MN","Missouri":"MO","Nebraska":"NE","Nevada":"NV","New Hampshire":"NH","New Jersey":"NJ","New Mexico":"NM","New York":"NY","North Carolina":"NC","Ohio":"OH","Oklahoma":"OK","Oregon":"OR","Pennsylvania":"PA","Tennessee":"TN","Texas":"TX","Utah":"UT","Vermont":"VT","Virginia":"VA","Washington":"WA","Wisconsin":"WI","Wyoming":"WY","Delaware":"DE","Kansas":"KS","Kentucky":"KY"}
US=re.compile(r"(\d{1,6}[A-Za-z]?\s+[A-Z0-9][^<>|\n]{2,70}?)[,\s]+([A-Z][A-Za-z .'-]{1,30}),?\s+("+"|".join(sorted(ST))+"|"+"|".join(SN)+r")\.?,?\s+(\d{5})(?:-\d{4})?\b")
UK=re.compile(r"\b([A-Z]{1,2}\d[A-Z\d]?)\s?(\d[ABD-HJLNP-UW-Z]{2})\b")
CA=re.compile(r"\b([ABCEGHJ-NPRSTVXY]\d[A-Z])\s?(\d[A-Z]\d)\b")
EU1=re.compile(r"([A-ZÄÖÜÅÆØ\u00c0-\u024f][^\d|,\n]{3,45}?\s\d{1,4}\s?[a-zA-Z]?)[\s,|]+(?:[A-Z]{1,2}[- ])?(\d{4,5}|\d{3}\s?\d{2}|\d{2}-\d{3}|\d{4}\s?[A-Z]{2})[\s,|]+([A-Z\u00c0-\u024f][A-Za-z\u00c0-\u024f .'-]{2,30})")
EU2=re.compile(r"(\d{1,4}(?:\s?(?:bis|ter))?,?\s+(?:rue|avenue|av\.|bd|boulevard|chemin|route|place|all[ée]e|impasse|quai)[^|\n,]{3,60}?)[\s,|]+(\d{5})[\s,|]+([A-Z\u00c0-\u024f][A-Za-z\u00c0-\u024f .'-]{2,30})",re.I)
AU=re.compile(r"(\d{1,5}[A-Za-z/\-\d]*\s+[A-Z][^|\n\d]{3,50}?)[\s,|]+([A-Z][A-Za-z ]{2,25})[\s,|]+(NSW|VIC|QLD|SA|WA|TAS|ACT|NT|New South Wales|Victoria|Queensland|South Australia|Western Australia)[\s,|]+(\d{4})\b")
JP=re.compile(r"〒\s?(\d{3}-?\d{4})\s*([^|\n]{6,60})")
SIX=re.compile(r"([^|\n]{15,110}?)[\s,\-–|]+(\d{3}\s?\d{3})\b")
def fetch(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (compatible; WelcomeToYourGalaxyMaps/1.0)","Accept-Language":"en"}),timeout=14) as r:
            b=r.read(1500000); return b.decode(r.headers.get_content_charset() or "utf-8","ignore"),r.geturl()
    except Exception: return "",u
def text(h):
    h=re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>"," ",h); h=re.sub(r"(?i)<br\s*/?>|</(p|div|li|span|td|address|h\d)>"," | ",h)
    return re.sub(r"(\s*\|\s*)+"," | ",re.sub(r"[ \t\r\n\f\v\xa0]+"," ",html.unescape(re.sub(r"<[^>]+>"," ",h))))
def jsonld(h):
    for m in re.findall(r'(?is)<script[^>]*ld\+json[^>]*>(.*?)</script>',h):
        for a in re.findall(r'\{[^{}]*"streetAddress"[^{}]*\}',m):
            try: d=json.loads(a)
            except Exception: continue
            s=str(d.get('streetAddress') or '').strip()
            if len(s)>4: return dict(a=re.sub(r'\s+',' ',s)[:90],city=str(d.get('addressLocality') or ''),st=str(d.get('addressRegion') or ''),zip=str(d.get('postalCode') or ''),cc=str(d.get('addressCountry') or ''),how='ld')
def find(t,cc):
    t=t[:400000]
    if 'US' in cc or not cc:
        for m in US.finditer(t):
            a=re.sub(r'\s*\|\s*',', ',m.group(1)).strip(' ,')
            if len(a)<75: return dict(a=a,city=m.group(2).strip(' ,|'),st=SN.get(m.group(3),m.group(3)),zip=m.group(4),cc='US',how='us')
    if 'UK' in cc:
        for m in UK.finditer(t): return dict(a=re.sub(r'\s*\|\s*',', ',t[max(0,m.start()-90):m.start()])[-80:],zip=m.group(1)+' '+m.group(2),cc='UK',how='uk')
    if 'Canada' in cc:
        for m in CA.finditer(t): return dict(a=re.sub(r'\s*\|\s*',', ',t[max(0,m.start()-90):m.start()])[-80:],zip=m.group(1)+' '+m.group(2),cc='Canada',how='ca')
    if 'Australia' in cc:
        for m in AU.finditer(t): return dict(a=m.group(1).strip(),city=m.group(2).strip(),st=m.group(3),zip=m.group(4),cc='Australia',how='au')
    if 'Japan' in cc:
        for m in JP.finditer(t): return dict(a=m.group(2).strip(),zip=m.group(1),cc='Japan',how='jp')
    if any(c in cc for c in ('India','Singapore','Russia','China','Romania')):
        for m in SIX.finditer(t):
            if re.search(r'(?i)road|street|nagar|ave|block|floor|layout|str\.|ulitsa|lane|park|#',m.group(1)): return dict(a=m.group(1)[-90:].strip(' ,|'),zip=m.group(2),cc=cc,how='six')
    for rx in (EU2,EU1):
        for m in rx.finditer(t):
            if re.search(r'(?i)tel|phone|fax|copyright|©|20[12]\d',m.group(1)): continue
            return dict(a=m.group(1).strip(' ,|'),zip=m.group(2),city=m.group(3).strip(' ,|'),cc=cc,how='eu')
def one(x):
    k,w,cc=x; w=w if w.startswith('http') else 'http://'+w; h,u=fetch(w)
    if not h: return k,dict(dead=1)
    p=urllib.parse.urlsplit(u); base=p.scheme+'://'+p.netloc; seen=[u]; links=[]
    for l in re.findall(r'href="([^"#]+)"',h):
        if re.search(r'(?i)contact|impressum|imprint|about|kontakt|location|legal|privacy|offices',l):
            l=urllib.parse.urljoin(u,l)
            if l.startswith(base) and l not in links: links.append(l)
    links.sort(key=lambda l:0 if re.search(r'(?i)contact|kontakt|impressum|imprint|location',l) else 1)
    for l in [u]+links[:5]+([base+'/contact'] if not links else []):
        if l!=u: h,_=fetch(l)
        if not h: continue
        r=jsonld(h) or find(text(h),cc)
        if r: r['url']=l; return k,r
    return k,dict(live=1)
if __name__=='__main__':
    todo=json.load(open(sys.argv[1])); of=sys.argv[2]; out=json.load(open(of)) if os.path.exists(of) else {}
    todo=[t for t in todo if t[0] not in out]; print('todo',len(todo),flush=True)
    with ThreadPoolExecutor(20) as ex:
        for i,(k,v) in enumerate(ex.map(one,todo)):
            out[k]=v
            if i%100==0: json.dump(out,open(of,'w'),ensure_ascii=False); print(i,sum('a' in x for x in out.values()),sum('dead' in x for x in out.values()),flush=True)
    json.dump(out,open(of,'w'),ensure_ascii=False); print('done',sum('a' in x for x in out.values()),sum('dead' in x for x in out.values()),len(out))
