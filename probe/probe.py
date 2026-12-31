import sys,json,re,time,gzip,threading,queue,urllib.parse as up,urllib.request as ur,urllib.robotparser as rp,collections,html
UA='legislature-list-reader/1.0 (weekly public map build)'
T0=time.time(); OUT={}; L=threading.Lock()
def raw(u,accept='text/html,*/*'):
    r=ur.urlopen(ur.Request(up.quote(u,safe=":/?=&%#+,;@!$'()*~[]"),headers={'User-Agent':UA,'Accept':accept}),timeout=40); return r.read(3000000)
def dec(b):
    m=re.search(rb'charset=["\']?([\w-]+)',b[:3000])
    for e in ([m[1].decode()] if m else [])+['utf8','cp1252']:
        try: return b.decode(e)
        except (LookupError,UnicodeDecodeError): pass
    return b.decode('utf8','replace')
def lines(s):
    s=re.sub(r'(?is)<(script|style|svg|noscript|nav|header|footer)[^>]*>.*?</\1>','',s); s=re.sub(r'(?i)<(?!/?(b|strong|em|i|span|br|font|a)\b)[^>]+>','\n',re.sub(r'\s+',' ',s)); s=html.unescape(re.sub(r'<[^>]+>',' ',s))
    return [x for x in (re.sub(r'\s+',' ',l).strip() for l in s.split('\n')) if x]
hosts=collections.defaultdict(list)
for w,n,k in json.load(open('probe/pages.json')):
    if 'wikipedia.org' not in w and '/documents/download' not in w: hosts[up.urlsplit(w).netloc].append((w,k))
def work(h):
    R=rp.RobotFileParser(); ok=True
    try: R.parse(dec(raw('https://%s/robots.txt'%h)).splitlines())
    except Exception as e: R=None
    bad=0
    for w,k in hosts[h]:
        if time.time()-T0>1500 or bad>3: break
        if R and not R.can_fetch(UA,w): x={'k':k,'e':'robots'}
        else:
            try: x={'k':k,'t':lines(dec(raw(w)))[:900]}; bad=0
            except Exception as e: x={'k':k,'e':str(e)[:100]}; bad+=1
            time.sleep(1.5)
        with L: OUT[w]=x
X=[threading.Thread(target=work,args=(h,)) for h in hosts]; [t.start() for t in X]
D={}
def one(name,u,acc='application/json',lim=2000000):
    try: D[name]=dec(raw(u,acc))[:lim]; print(name,len(D[name]),flush=True)
    except Exception as e: print(name,str(e)[:120],flush=True)
    time.sleep(1.2)
one('us','https://raw.githubusercontent.com/unitedstates/congress-legislators/main/committee-membership-current.yaml','text/plain')
one('uk1','https://committees-api.parliament.uk/api/Committees/127/Members?MembershipStatus=Current')
one('br','https://dadosabertos.camara.leg.br/api/v2/orgaos/2001/membros?itens=100')
one('il','https://knesset.gov.il/Odata/ParliamentInfo.svc/KNS_PersonToPosition?$format=json&$filter=IsCurrent%20eq%20true%20and%20CommitteeID%20ne%20null&$top=100')
one('ilp','https://knesset.gov.il/Odata/ParliamentInfo.svc/KNS_Position?$format=json')
one('cl','https://opendata.camara.cl/camaradiputados/WServices/WSComision.asmx/retornarComisionesVigentes','application/xml',6000)
one('nl',"https://gegevensmagazijn.tweedekamer.nl/OData/v4/2.0/CommissieZetelVastPersoon?$filter=Functie%20eq%20'Voorzitter'%20and%20TotEnMet%20eq%20null%20and%20Verwijderd%20eq%20false&$expand=Persoon,CommissieZetel($expand=Commissie)&$top=250")
one('is','https://www.althingi.is/altext/xml/nefndir/nefndarmenn/','application/xml')
one('no','https://data.stortinget.no/eksport/dagensrepresentanter?format=json')
for n,u in {'intosai':'https://www.intosai.org/about-us/members','ioi':'https://www.theioi.org/ioi-members','aweb':'https://www.aweb.org/eng/cts/1010/sub.do','ace':'https://aceproject.org/epic-en/CDMap?question=EM012','ganhri':'https://ganhri.org/membership/','wp_sai':'https://en.wikipedia.org/w/index.php?title=Supreme_audit_institution&action=raw','wp_omb':'https://en.wikipedia.org/w/index.php?title=List_of_ombudsmen&action=raw','wp_omb2':'https://en.wikipedia.org/w/index.php?title=Ombudsman&action=raw','wp_emb':'https://en.wikipedia.org/w/index.php?title=List_of_electoral_commissions&action=raw','wp_emb2':'https://en.wikipedia.org/w/index.php?title=Election_commission&action=raw'}.items(): one(n,u,'text/html,*/*')
seen=set()
for w,n,k in json.load(open('probe/pages.json')):
    m=re.match(r'https://(\w+)\.wikipedia\.org/wiki/(.*)$',w)
    if m and w not in seen: seen.add(w); one('wp:'+w,'https://%s.wikipedia.org/w/index.php?title=%s&action=raw'%(m[1],m[2]),'text/plain')
[t.join(max(1,1600-(time.time()-T0))) for t in X]
with L: gzip.open('probe/pages.json.gz','wt').write(json.dumps({'p':OUT,'d':D},ensure_ascii=False))
c=collections.defaultdict(collections.Counter)
for x in OUT.values(): c[x['k']][x.get('e') or 'ok']+=1
for k in c: print(k,dict(c[k]))
print('pages',len(OUT),round(time.time()-T0),'s',flush=True)
import os; os._exit(0)
