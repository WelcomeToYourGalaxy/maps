"""Find each house's committee pages, starting from the address the house itself gives, and keep the links on them."""
import concurrent.futures as cf, html, json, os, re, sys, time, urllib.parse as up, urllib.request, urllib.robotparser as rp
HERE=os.path.dirname(os.path.abspath(__file__)); UA='legislature-list-reader/1.0'
W=re.compile(r"committee|commission|comit[eé]|comisi[oó]n|comiss[aã]o|comiss[oõ]es|commissie|ausschu|ausschü|utskott|udvalg|valiokun|bizotts|komisj|komise|komisij|komisja|výbor|odbor|одбор|комите|комисси|комісі|комиси|επιτροπ|لجان|لجنة|اللجان|ועד|komisyon|komit|komite|komisi|panitia|委員|위원|กรรมาธิการ|комитет|хороо|կոմիտե|կոմիս|კომიტეტ|समिति|কমিটি|կանձնա|guddi|kamati|pwyllgor|comitat|nefnd|komisjon",re.I)
NO=re.compile(r'\.(pdf|docx?|jpg|png|zip|mp4|xlsx?)(\?|$)|facebook|twitter|youtube|instagram|mailto:|javascript:|/news/|election-?commission',re.I)
def get(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA,'Accept':'text/html,*/*'}),timeout=25); b=r.read(4000000); cs=r.headers.get_content_charset() or (re.search(rb'charset=["\']?([\w-]+)',b[:3000]) or [0,b'utf8'])[1]
    return r.geturl(), b.decode(cs if isinstance(cs,str) else cs.decode(),'replace')
def links(base,b):
    b=re.sub(r'(?is)<(script|style|svg)[^>]*>.*?</\1>','',b); out=[]
    for m in re.finditer(r'(?is)<a\b[^>]*?href\s*=\s*["\']?([^"\'\s>]+)[^>]*>(.*?)</a>',b):
        t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',m[2]))).strip()
        try: out.append([t[:160],up.urljoin(base,html.unescape(m[1])).split('#')[0]])
        except ValueError: pass
    return out,b
def house(h):
    iso,n,web=h; r={'iso':iso,'n':n,'web':web,'pages':[]}; t0=time.time()
    try:
        host=up.urlsplit(web); bot=rp.RobotFileParser()
        try: bot.parse(get('%s://%s/robots.txt'%(host.scheme,host.netloc))[1].splitlines())
        except Exception: bot=None
        todo=[(0,web)]; seen=set()
        while todo and len(r['pages'])<9 and time.time()-t0<240:
            todo.sort(key=lambda x:x[0]); d,u=todo.pop(0)
            if u in seen: continue
            seen.add(u)
            if bot and not bot.can_fetch(UA,u): r['pages'].append({'u':u,'err':'robots'}); continue
            time.sleep(1)
            try: base,b=get(u)
            except Exception as e: r['pages'].append({'u':u,'err':str(e)[:150]}); continue
            L,clean=links(base,b); c=[l for l in L if (W.search(l[0]) or W.search(up.unquote(l[1])))]
            text=[x.strip() for x in html.unescape(re.sub(r'<[^>]+>','\n',clean)).split('\n')]; tx=list(dict.fromkeys(x[:200] for x in text if 6<len(x)<220 and W.search(x)))
            r['pages'].append({'u':base,'d':d,'n':len(L),'c':list(map(list,dict.fromkeys(map(tuple,c))))[:260],'tx':tx[:260]})
            if d<2:
                for t,v in c:
                    if up.urlsplit(v).netloc.split('.')[-2:]==up.urlsplit(base).netloc.split('.')[-2:] and not NO.search(v) and v not in seen: todo.append((d+1+(0 if len(t)<34 else .5),v))
                if d==0 and not c:
                    for t,v in L:
                        if re.search(r'^(en|english|eng)$|english',t,re.I): todo.append((.5,v))
    except Exception as e: r['err']=str(e)[:200]
    return r
os.makedirs(HERE+'/out',exist_ok=True)
H=json.load(open(HERE+'/houses.json')); out={}
with cf.ThreadPoolExecutor(24) as ex:
    for r in ex.map(house,H):
        k=r['iso']+'_'+re.sub(r'\W+','_',r['n'])[:30]; json.dump(r,open(HERE+'/out/%s.json'%k,'w'),ensure_ascii=False,indent=0)
        print(k,r.get('err',''),[(p.get('err','')[:40] or len(p['c'])) for p in r['pages']],flush=True)
