# writes round3_pos.json: every position found in the January 2027 address round, by organisation
import json,re
from ov1 import D
from geo2 import M
from ov2 import dist
R=D['R']; out={}
def put(k,x,y,pc,ps,pu='',ad=''): out[k]=dict(n=R[k]['n'],x=round(x,5),y=round(y,5),pc=pc,ps=ps,pu=pu or '',ad=re.sub(r'\s+',' ',ad or '')[:140])
REG={2294:'ovm',**{k:'reg' for k in (2932,2825,3023,995,3658,2305,2784,2544,3509,1397,2975,2792,585,2787,3331,3047,3412,3068,1110,641,4202,3377,3545,3519,2182,491,578,1310,1448,1494,1870,2324,2585,2660,2689,3080,3425,3461,3480,3501,3522,3583,3617,3661,3688,3719,3768,3873,3878,4192,4221,756,1586,1658,3555,2523,2548,2607,2677)}}
SRC={'sbir':'https://www.sbir.gov/awards','ch':'https://find-and-update.company-information.service.gov.uk/company/%s','fr':'https://annuaire-entreprises.data.gouv.fr/entreprise/%s','no':'https://data.brreg.no/enhetsregisteret/oppslag/enheter/%s','cz':'https://ares.gov.cz/ekonomicke-subjekty?ico=%s','sg':'https://data.gov.sg/datasets/d_3f960c10fed6145404ca7b821f263b87/view','fi':'https://tietopalvelu.ytj.fi/yritys/%s','de':'https://offeneregister.de/','tx':'https://data.texas.gov/d/9cir-efmm','co':'https://data.colorado.gov/d/4ykn-tg5h','eo':'https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf'}
RG=json.load(open('regs.json')); W=json.load(open('web4.json'))
def regurl(k):
    L=RG.get(str(k),[]); toks=set(re.findall(r'\d+',M[k]['t']))
    L=sorted(L,key=lambda x:-len(toks&set(re.findall(r'\d+',(x['a'] or '')+' '+str(x.get('z',''))))))
    if not L: return ''
    u=SRC[L[0]['src']]; return u%L[0]['id'] if '%s' in u else u
def weburl(k):
    w=W.get(str(k),{}); L=[x.get('url') for x in w.get('ad',[])+w.get('maps',[])]; return (L and L[0]) or R[k].get('u','')
for v in json.load(open('ovpos.json')).values():
    k=v['k']; put(k,v['x'],v['y'],'s' if v['ad'] and re.search(r'\d',v['ad']) else 'b','ovm',v['w'] if (v['w'] or '').startswith('http') else '',v['ad'])
for k,v in json.load(open('manpos2.json')).items():
    k=int(k); m=M.get(k); r=R[k]
    if m and m['src']=='old':   # same address as before, now an exact point
        if r.get('pc')!='p' and r.get('pc')!='t': continue
        put(k,v['x'],v['y'],'s',r['ps'],r.get('pu'),r['ad']); continue
    if v['how']=='city' and r.get('pc')=='t' and k not in(2383,2784): continue
    pc={'city':'t','gn':'p','ukpc':'p','pin':'b'}.get(v['how'],'s'); reg=k in REG
    put(k,v['x'],v['y'],pc,REG.get(k,'web'),regurl(k) if REG.get(k)=='reg' else weburl(k) if not reg else '',m['t'] if m else v.get('t',''))
# mistakes in the catalogue's own coordinates (a wrong sign, a wrong digit or the two figures swapped), put right from the town it names
for k,x,y in ((240,149.12,-35.31),(528,83.09,54.85),(233,-4.48,54.15),(1598,-4.48,54.15),(563,-75.69,45.42),(894,12.37,55.73),(936,174.77,-36.85),(1417,174.77,-36.85),(1005,-104.95,39.62),(1224,117.28,31.87),(1415,117.28,31.87),(1426,113.26,23.13),(1336,32.53,15.63),(1347,-48.52,-27.60),(1411,0.87,51.15),(1627,153.28,-27.82),(1650,127.39,36.38)):
    if k not in out: put(k,x,y,'t','fix')
# three Italian plants had been matched to the Cannes site
put(89,12.60897,41.93583,'s','ovm','https://www.thalesaleniaspace.com/','Via Saccomuro 24, 00131 Roma'); put(145,7.61288,45.07974,'s','ovm','https://www.thalesaleniaspace.com/','Strada Antica di Collegno, Torino'); put(1682,13.3995,42.3506,'t','fix')
put(1194,138.19,36.63,'t','fix'); put(2116,-75.92153,45.29829,'s','web',weburl(2116),'770 Palladium Dr, Ottawa, ON K2V 1C8'); put(4219,139.72,35.62,'t','fix')
if 104 in out: out[12]=dict(out[104],n=R[12]['n'])
for k,x,y,ad in ((65,-105.09734,39.49619,'12257 S Wadsworth Blvd, Littleton, CO'),(121,23.36464,42.67189,'Tsarigradsko shose 99, Sofia'),(231,-76.48553,38.98135,'121 Blake Rd, Annapolis, MD'),(381,-77.21971,38.91911,'7900 Tysons One Pl, McLean, VA'),(230,46.6265,24.68645,'Diplomatic Quarter, Riyadh'),(284,-77.16382,38.88566,'510 N Washington St, Falls Church, VA'),(400,-105.16631,39.72279,'15000 W 6th Ave, Suite 202, Golden, CO'),(361,139.45746,35.66793,'1-10 Nisshin-cho, Fuchu, Tokyo'),(213,-77.24786,39.17913,'11717 Exploration Ln, Germantown, MD')): put(k,x,y,'s' if k!=230 else 'b','ovm','',ad)
CN={4245:'United States',2659:'Singapore',1289:'China',1629:'Canada',1861:'Switzerland',1452:'Indonesia',953:'Sweden',4219:'Japan'}
import dedupe
rk={'b':0,'s':1,'p':2,'t':3,None:4}
for p in dedupe.PAIRS.split():
    a,b=map(int,p.split('>')); va=out.get(a) or (dict(n='',x=R[a]['x'],y=R[a]['y'],pc=R[a]['pc'],ps=R[a]['ps'],pu=R[a].get('pu',''),ad=R[a].get('ad','')) if 'x' in R[a] else None); pb=(out.get(b) or R[b]).get('pc')
    if va and rk[va['pc']]<rk[pb] and a not in(2545,2896): out[b]=dict(va,n=R[b]['n']); print('point passed on',R[a]['n'],'->',R[b]['n'],va['pc'],va['ad'][:40])
json.dump(dict(pos={str(k):v for k,v in out.items()},cn={str(k):[R[k]['n'],v] for k,v in CN.items()}),open('round3_pos.json','w'),ensure_ascii=False,indent=0)
import collections as C
print(len(out),C.Counter((v['ps'],v['pc']) for v in out.values()))
