#!/usr/bin/env python3
# g.py URL kw [kw...]  -> fetch (cached), print sentences containing ALL/any keyword. Low-noise reader.
import sys,re,html,subprocess,hashlib,os
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','.cache'); os.makedirs(C,exist_ok=True)
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
def fetch(u):
    h=hashlib.md5(u.encode()).hexdigest()
    fn=f'{C}/{h}'
    if not os.path.exists(fn+'.txt'):
        r=subprocess.run(['curl','-sL','-m','60','-A',UA,'-H','Accept-Language: en','-o',fn+'.bin','-w','%{http_code} %{content_type}',u],capture_output=True,text=True)
        meta=r.stdout
        b=open(fn+'.bin','rb').read() if os.path.exists(fn+'.bin') else b''
        if b[:5]==b'%PDF-':
            subprocess.run(['pdftotext','-layout',fn+'.bin',fn+'.txt'])
            t=open(fn+'.txt',encoding='utf-8',errors='replace').read() if os.path.exists(fn+'.txt') else ''
        else:
            t=b.decode('utf-8',errors='replace')
            t=re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->',' ',t,flags=re.S)
            t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t)
        t=re.sub(r'[ \t\r\f\v\u00a0]+',' ',t)
        open(fn+'.txt','w',encoding='utf-8').write(meta+'\n'+t)
    return open(fn+'.txt',encoding='utf-8').read()
if __name__=='__main__':
    u=sys.argv[1]; kws=sys.argv[2:]
    t=fetch(u); meta,_,body=t.partition('\n')
    print('META',meta,len(body))
    flat=re.sub(r'\s+',' ',body)
    n=0
    for kw in kws:
        mode=None
        for m in re.finditer(re.escape(kw),flat,flags=re.I):
            s=max(0,m.start()-170); e=min(len(flat),m.end()+230)
            print(f'[{kw}] …{flat[s:e]}…'); n+=1
            if n>=int(os.environ.get('N','6')): break
        if n>=int(os.environ.get('N','6')): break
    if not kws: print(flat[:1500])
