import subprocess,re,html,time,os,sys,concurrent.futures as cf
U='WelcomeToYourGalaxy-maps/1.0 (https://github.com/WelcomeToYourGalaxy/maps)'
def get(n):
    f='us/%d.html'%n
    if not os.path.exists(f):
        subprocess.run(['curl','-sL','-m','60','-A',U,'-o',f,'https://www.ecoi.net/en/document/%d.html'%n]); time.sleep(.6)
    s=open(f,encoding='utf-8',errors='ignore').read() if os.path.exists(f) else ''
    m=re.search(r'<title>(.*?)</title>',s,re.S); t=html.unescape(m.group(1)).strip() if m else '-'
    if 'Human Rights Practices' not in t: os.path.exists(f) and open(f,'w').write('<title>x</title>')
    return n,t
a,b=int(sys.argv[1]),int(sys.argv[2])
with cf.ThreadPoolExecutor(4) as ex:
    for n,t in ex.map(get,range(a,b)):
        if 'Human Rights Practices' in t: print(n,t[t.find('Practices')+10:][:40])
