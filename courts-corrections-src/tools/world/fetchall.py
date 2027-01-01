import subprocess,os,time,sys,concurrent.futures as cf
UA='WelcomeToYourGalaxy-maps/1.0 (https://github.com/WelcomeToYourGalaxy/maps)'
def get(a):
    fn,u=a
    if os.path.exists(fn) and os.path.getsize(fn)>5000: return None
    for k in range(3):
        c=subprocess.run(['curl','-sL','-m','60','-A',UA,'-o',fn,'-w','%{http_code}',u],capture_output=True,text=True).stdout
        if c=='200': break
        time.sleep(4*(k+1))
    time.sleep(.6); return None if c=='200' else (fn,c)
def run(name,jobs,n=2):
    os.makedirs(name,exist_ok=True)
    with cf.ThreadPoolExecutor(n) as ex: bad=[b for b in ex.map(get,jobs) if b]
    print(name,len(jobs),'bad',bad[:20],flush=True)
w=sys.argv[1]
if w=='fh': run('fh',[('fh/%s.html'%l.split('/')[2],'https://freedomhouse.org/country/%s/freedom-world/2025'%l.split('/')[2]) for l in open('fh.txt')])
if w=='ecp': run('ecp',[('ecp/%s.html'%l.strip().split('/')[1],'https://endcorporalpunishment.org/%s/'%l.strip()) for l in open('ecp.txt')])
if w=='gdp': run('gdp',[('gdp/%s.html'%l.strip().split('/')[-1],'https://www.'+l.strip()) for l in open('gdp.txt')])
if w=='con':
    import json
    run('con',[('con/%s.json'%x['id'],'https://www.constituteproject.org/service/html?cons_id=%s&lang=en'%x['id']) for x in json.load(open('cons.json')) if x.get('in_force')],3)
if w in ('fh24','fh23'):
    import json
    have=json.load(open('fh.json')); y='20'+w[2:]
    miss=[k for k in have if len(have[k]['F2'][1].split())<25]
    run(w,[('%s/%s.html'%(w,k),'https://freedomhouse.org/country/%s/freedom-world/%s'%(k,y)) for k in miss],4)
if w=='ebl': run('ebl',[('ebl/%s.html'%l.strip().rstrip('/').split('/')[-1],l.strip()) for l in open('ebl.txt')],3)
