import sys,json,re,os,time,html,multiprocessing as mp; sys.path.insert(0,'.')
import web4
KW=re.compile(r'(?i)satell|satélit|satelit|satélite|спутник|卫星|衛星|위성|ดาวเทียม|vệ tinh|uydu|דיש|לווין|gnss|\bgps\b|glonass|beidou|北斗|спутн|cubesat|spacecraft|earth observation|remote sensing|sentinel|\bsat\b|copernicus|teledetec|télédétection|δορυφορ|orbit|\bspace\b|space ')
def g(x):
    k,u,cn=x; u=u if '//' in u else 'https://'+u
    h,fu=web4.fetch(u)
    if not h:
        h,fu=web4.fetch(u.replace('https://','https://www.')) 
    if not h: h,fu=web4.fetch(u.replace('https://','http://'))
    if not h: return k,dict(dead=1)
    t=re.sub(r'\s+',' ',html.unescape(re.sub(r'(?s)<(script|style).*?</\1>|<[^>]+>',' ',h)))
    ti=re.search(r'(?is)<title[^>]*>(.*?)</title>',h); de=re.search(r'(?is)<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']',h)
    al=t+' '+(ti[1] if ti else '')+' '+(de[1] if de else '')
    import collections as C
    o=dict(fu=fu,ti=re.sub(r'\s+',' ',html.unescape(ti[1])).strip()[:120] if ti else '',de=html.unescape(de[1])[:220] if de else '',n=len(t),kw=C.Counter(m.lower().strip() for m in KW.findall(al)).most_common(6))
    _,a=web4.one((k,fu,cn)); o['w']=a
    return k,o
if __name__=='__main__':
    CN=json.load(open('round5/isocn.json')) if os.path.exists('round5/isocn.json') else {}
    C_=json.load(open('round5/cand.json')); out=json.load(open('round5/web5.json')) if os.path.exists('round5/web5.json') else {}
    T=[(c['n'],c['u'],{'US':'US','GB':'UK'}.get(c['cc'],CN.get(c['cc'],''))) for c in C_ if c['u'] and c['n'] not in out]; print(len(T)); t0=time.time(); p=mp.Pool(30)
    for i,(k,v) in enumerate(p.imap_unordered(g,T)):
        out[k]=v
        if i%40==0: json.dump(out,open('round5/web5.json','w'),ensure_ascii=False)
        if time.time()-t0>float(sys.argv[1]): break
    json.dump(out,open('round5/web5.json','w'),ensure_ascii=False); print(len(out),'dead',sum('dead' in v for v in out.values())); sys.stdout.flush(); os._exit(0)
