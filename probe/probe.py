import sys,json,re,time,gzip,io,urllib.request as ur,urllib.robotparser as rp,urllib.parse as up
UA='legislature-list-reader/1.0 (weekly public map build)'; D={}
def raw(u):
    for i in range(3):
        try: return ur.urlopen(ur.Request(u,headers={'User-Agent':UA,'Accept':'text/html,application/json,*/*'}),timeout=60).read()
        except Exception as e:
            er=e; w=(getattr(e,'headers',None) or {}).get('Retry-After') or ''; time.sleep(min(90,int(w) if w.isdigit() else 8))
            if getattr(e,'code',0) in(403,404): break
    raise er
def ok(u):
    R=rp.RobotFileParser(); s=up.urlsplit(u)
    try: R.parse(raw('https://%s/robots.txt'%s.netloc).decode('utf8','replace').splitlines())
    except Exception: return True
    return R.can_fetch(UA,u)
def one(n,u,pdf=False):
    try:
        if not ok(u): print(n,'robots say no'); return
        b=raw(u)
        if pdf:
            import pypdf; D[n]='\n\f\n'.join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(b)).pages)
        else: D[n]=b.decode('utf8','replace')
        print(n,len(D[n]),flush=True)
    except Exception as e: print(n,str(e)[:150],flush=True)
    time.sleep(2)
one('intosai','https://www.intosai.org/about-us/members/full-members')
one('ioi','https://www.theioi.org/pdf/all-regions/2',True)
one('aweb','https://en.wikipedia.org/w/index.php?title=Association_of_World_Election_Bodies&action=raw')
one('coe','https://www.coe.int/en/web/electoral-management-bodies-conference/useful-links')
one('idea','https://www.idea.int/data-tools/question-view/130365')
one('idea_db','https://www.idea.int/data-tools/data/electoral-management-design')
m=re.findall(r'href="([^"]*(?:country-view|question-countries|data-tools/[^"]*view)[^"]*)"',D.get('idea',''))
print(m[:10])
for i,x in enumerate(m[:2]+m[60:62]): one('idea_c%d'%i,up.urljoin('https://www.idea.int/',x))
gzip.open('probe/offices.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
