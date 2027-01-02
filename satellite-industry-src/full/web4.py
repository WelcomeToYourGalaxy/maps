# third reading of company websites: map embeds, address blocks and footers, with dates no longer mistaken for addresses
import json,re,os,sys,time,urllib.parse,urllib.request,html,collections as C,signal,multiprocessing as mp
import web_addr as WA
import sys; sys.path.insert(0, '..')
from wd import norm
DATE=re.compile(r'(?i)\b(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec|january|february|march|april|june|july|august|september|october|november|december|copyright|updated|policy|privacy|phase|effective|©)\b')
def fetch(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0 Safari/537.36","Accept":"text/html,*/*","Accept-Language":"en-US,en;q=0.9"}),timeout=14) as r:
            return r.read(2500000).decode(r.headers.get_content_charset() or "utf-8","ignore"),r.geturl()
    except Exception: return "",u
def emb(h):
    h=html.unescape(h).replace('\\u0026','&').replace('\\/','/'); o=[]
    for m in re.finditer(r'google\.[a-z.]+/maps/embed\?pb=([^"\'<> ]+)',h):
        s=urllib.parse.unquote(m[1]); a=re.search(r'!2d(-?\d+\.\d+)!3d(-?\d+\.\d+)',s); n=re.search(r'!1s0x[0-9a-f]+:0x[0-9a-f]+!2s([^!]+)',s); 
        if a: o.append(dict(xy=[float(a[1]),float(a[2])],t=(n[1] if n else '').replace('+',' ')[:120],zoomy=float((re.search(r'!1d(\d+\.?\d*)',s) or [0,0])[1]),how='embed'))
    for m in re.finditer(r'(?:google\.[a-z.]+/maps|maps\.google\.[a-z.]+|maps\.app)[^"\'<> ]*',h):
        s=urllib.parse.unquote_plus(m[0]); a=re.search(r'!3d(-?\d+\.\d{3,})!4d(-?\d+\.\d{3,})',s) or re.search(r'@(-?\d+\.\d{3,}),(-?\d+\.\d{3,})',s) or re.search(r'(?:q|ll|query|destination|daddr)=(-?\d+\.\d{3,}),\s*(-?\d+\.\d{3,})',s)
        p=re.search(r'/place/([^/@]+)',s) or re.search(r'[?&](?:q|query|daddr|destination)=([^&]+)',s)
        if a: o.append(dict(xy=[float(a[2]),float(a[1])],t=(p[1] if p else '')[:120],how='link'))
        elif p and len(p[1])>8: o.append(dict(t=p[1][:140],how='linktext'))
    return o
class W(Exception): pass
def one(x):
    def h_(a,b): raise W
    signal.signal(signal.SIGALRM,h_); signal.alarm(75); R=dict(maps=[],ad=[],sn=[])
    k,u,cn=x
    try:
        h,fu=fetch(u)
        if not h: return k,dict(dead=1)
        p=urllib.parse.urlsplit(fu); base=p.scheme+'://'+p.netloc; ls=[]; L=re.findall(r'href=["\']([^"\'#]+)["\']',h)
        for l in L:
            if re.search(r'(?i)contact|impressum|imprint|about|kontakt|location|legal|privacy|terms|career|company|offices|find-us|where|contatti|contacto|nous|who-we',l) and not re.search(r'(?i)\.(pdf|jpg|png|css|js|svg|webp)',l):
                l=urllib.parse.urljoin(fu,l)
                if urllib.parse.urlsplit(l).netloc.replace('www.','')==p.netloc.replace('www.','') and l not in ls and l!=fu: ls.append(l)
        ls.sort(key=lambda l:0 if re.search(r'(?i)contact|kontakt|impressum|imprint|location|contatt|find-us|offices',l) else 1 if re.search('(?i)about|company|nous|who',l) else 2)
        for l in [fu]+(ls[:9] or [base+'/contact',base+'/contact-us',base+'/about',base+'/impressum',base+'/privacy-policy']):
            if l!=fu: h,_=fetch(l)
            if not h: continue
            for m in emb(h): 
                if len(R['maps'])<6: R['maps'].append(dict(m,url=l))
            t=WA.text(h); j=WA.jsonld(h)
            if j and not DATE.search(j['a']): R['ad'].append(dict(j,url=l))
            t2=' | '.join(s for s in t.split(' | ') if not (DATE.search(s) and len(s)<400))
            if len(t2)>90000: t2=t2[:45000]+' | '+t2[-45000:]
            a=WA.find(t2,cn)
            if a and not DATE.search(a['a']): R['ad'].append(dict(a,url=l))
            for m in re.finditer(r'(?i)(address|headquarter|\bHQ\b|visit us|find us|our office|registered office|located (?:in|at)|based in|sede|dirección|adresse|siège|anschrift|〒|地址|주소|所在地)',t):
                s=t[max(0,m.start()-40):m.end()+130]
                if not re.search(r'(?i)e-?mail address|ip address',s) and len(R['sn'])<7 and s not in R['sn']: R['sn'].append(s)
    except W: R['slow']=1
    except Exception as e: R['err']=str(e)[:80]
    finally: signal.alarm(0)
    return k,R
if __name__=='__main__':
    D=json.load(open('../data.json')); hv={v['k'] for v in json.load(open('ovpos.json')).values()}
    from ov1 import dom,SOC
    T=[(str(r['k']),r['u'],{'United States':'US','United Kingdom':'UK'}.get(r.get('cn'),r.get('cn') or '')) for r in D['R'] if r.get('pc') in(None,'t') and r['k'] not in hv and r.get('u') and dom(r['u']) not in SOC]
    out=json.load(open('web4.json')) if os.path.exists('web4.json') else {}; T=[t for t in T if t[0] not in out]; print('todo',len(T)); t0=time.time()
    p=mp.Pool(28)
    for n,(k,v) in enumerate(p.imap_unordered(one,T)):
        out[k]=v
        if n%50==0: json.dump(out,open('web4.json','w'),ensure_ascii=False)
        if time.time()-t0>float(sys.argv[1]): break
    json.dump(out,open('web4.json','w'),ensure_ascii=False); print(len(out),'maps',sum(bool(v.get('maps')) for v in out.values()),'ad',sum(bool(v.get('ad')) for v in out.values()),'dead',sum('dead' in v for v in out.values()),'sn only',sum(bool(v.get('sn')) and not v.get('ad') and not v.get('maps') for v in out.values()))
    sys.stdout.flush(); os._exit(0)
