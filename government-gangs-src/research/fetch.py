import os,re,time,html,urllib.request,urllib.parse,urllib.error,sys
HERE=os.path.dirname(os.path.abspath(__file__)); CACHE=os.path.join(HERE,'wiki_cache'); os.makedirs(CACHE,exist_ok=True)
fn=lambda t: os.path.join(CACHE,re.sub(r'[^\w\-]+','_',t)+'.txt')
UA="Mozilla/5.0 (X11; Linux x86_64) WTYG-maps-research (https://welcometoyourgalaxy.github.io/maps/)"
def get(t):
    p=fn(t)
    if os.path.exists(p) and (os.path.getsize(p)>200 or open(p).read()=='MISSING PAGE'): return 'cached'
    u="https://en.wikipedia.org/wiki/"+urllib.parse.quote(t.replace(' ','_'))
    for k in range(25):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=40)
            h=r.read().decode('utf-8','replace')
            m=re.search(r'<title>(.*?) - Wikipedia</title>',h); title=html.unescape(m.group(1)) if m else t
            i=h.find('id="mw-content-text"'); h=h[i:] if i>0 else h
            j=h.find('id="References"'); 
            h=re.sub(r'<(script|style|sup)[^>]*>.*?</\1>',' ',h,flags=re.S)
            tx=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h)))
            open(p,'w').write(title+'\n'+tx); time.sleep(11); return len(tx)
        except urllib.error.HTTPError as e:
            if e.code==404: open(p,'w').write('MISSING PAGE'); time.sleep(11); return 'missing'
            time.sleep(int(e.headers.get('retry-after') or 40)+25)
        except Exception as e: time.sleep(15)
    return 'gave up'
for t in sys.argv[1:]:
    print('%-55s %s'%(t,get(t)),flush=True)
