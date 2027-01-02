import sys,re,json; sys.path.insert(0,'round5/lists')
from match import find,R,dom,norm
import html
C=[]; 
def have(names,u=''):
    k,h=find(names[0],u)
    if k is not None and h in('site','name'): return k
    for n in names[1:]:
        k,h=find(n)
        if k is not None and h=='name': return k
ON=[]
def add(n,cc,town,roles,u,what,src,al=()):
    al=[a for a in al if a]
    k=have([n,*al],u) if n!='Amazon Web Services' else None
    if k is not None: ON.append((n,R[k]['n'],R[k]['k'],src,roles,what,u)); return
    C.append(dict(n=n,cc=cc,town=town,roles=roles,u=u,what=what,src=src,al=al))
for f in('soa_add','dirs','bandits','tv','recall','recall2','extra'):
    for l in open(f'round5/{f}.txt'):
        p=l.rstrip('\n').split('|')
        if len(p)<7 or p[6]=='' : continue
        if not p[4] and p[6] not in 'NV' and p[0] not in('JSC KazSat','Labuan Teleport','HCL Comnet Systems & Services'): continue
        add(p[0].replace('Hemisphere Surrey','Surrey'),p[1],p[2],p[3],p[4],p[5],p[6],p[7].split(';') if len(p)>7 else [])
for l in open('round5/launch.txt'):
    p=l.rstrip('\n').split('|')
    if p[4]: add(p[0],p[1],p[2],'L',p[4],'nl:'+p[5],'D',p[6].split(';'))
for l in open('round5/ted.txt'):
    p=l.rstrip('\n').split('|')
    if p[5]: add(p[0],p[1],p[2],p[3]+'u',p[4],'ted:'+p[5],'T',[p[5]]+p[6].split(';'))
ISO={'France':'FR','Germany':'DE','Greece':'GR','UK':'GB','Spain':'ES','Italy':'IT','Belgium':'BE','Poland':'PL','Austria':'AT','Lithuania':'LT','Ireland':'IE','Czech Republic':'CZ','Netherlands':'NL','Luxembourg':'LU','Slovakia':'SK','Portugal':'PT','Croatia':'HR','Estonia':'EE','Malta':'MT','Sweden':'SE','Bulgaria':'BG','Romania':'RO','Switzerland':'CH','Finland':'FI','Denmark':'DK','Norway':'NO','Cyprus':'CY','Slovenia':'SI','Hungary':'HU','Ukraine':'UA','Latvia':'LV','Canada':'CA'}
L=json.load(open('round5/lists/lists.json')); X=set()
for l,n,u,cc,nt in L:
    if l=='EARSC': add(n,ISO.get(cc,cc),'','r',u,'Satellite image analysis','D')
s=open('round5/lists/rcvr.tab',errors='ignore').read()
IG={'Shanghai HuaCe Navigation Technology Ltd.','ITT, Allen Osborne Associates','NGS','Leica'}
for u,n in re.findall(r'(?m)^(https?://\S+)\s{2,}\(([^)\n]+)\)?',s[s.find('http://www.3coretel'):]):
    n=re.sub(r'^Ashtech.*','Ashtech',n); n={'MicroPulse, PCTEL':'PCTEL','ComNav, Richmond, BC, Canada':'ComNav Marine','Spectra Geospatial / Spectra Precision':'Spectra Geospatial','Sky Skyfora Ltd':'Skyfora','TOI - TIANYU Optical & Electronic Instrument':'Tianyu Optical & Electronic Instrument','TI Asahi':'TI Asahi (Pentax)','Javad':'JAVAD GNSS'}.get(n,n)
    if n in IG: continue
    add(n,'','','t',u,'Satellite-navigation receivers or antennas','D')
add('Leica Geosystems','CH','Heerbrugg','t','leica-geosystems.com','Satellite-navigation receivers','D')
s=open('round5/lists/c_29.html',errors='ignore').read()
AS=re.compile(r'(?i)association|cluster|alliance|valley|group of|ssig|space cluster|castra|hellenic asi|aipas|aerospace valley|cluster|national space centre|irish space industry|space it up|innovaation|baader|foundation space')
for u,t in re.findall(r'href="([^"]+)" target="_blank" data-id="\d+" data-order-default="([^"]+)"',s):
    m=re.match(r'(.*) \(([A-Z]{2})\)$',html.unescape(t))
    if m and not AS.search(m[1]): add(m[1],m[2],'','p',u,'Satellite or spacecraft parts and services','D')
WG={'Bentley','fugro','Hexagon','IIC Technologies','tom tom','WOOLPERT','Riegl','Topcon','Bad Elf','Deep Spatial','esri india','Geo Tech Vision','PhotoSat','Sparkgeo','vexcel','CompassCom','Vastpoint','ispatialtec','makepath'}
for l,n,u,cc,nt in L:
    n=n.strip(' :')
    if l=='WGIC' and n in WG: add({'fugro':'Fugro','tom tom':'TomTom','WOOLPERT':'Woolpert','Riegl':'RIEGL','esri india':'Esri India','vexcel':'Vexcel Imaging','Bentley':'Bentley Systems'}.get(n,n),'','','t' if n in('Riegl','Topcon','Bad Elf') else 'r',u,'Mapping and satellite images' if n not in('Riegl','Topcon','Bad Elf') else 'Satellite-navigation receivers','D')
# unique by domain/name
U={}; 
for c in C:
    k=dom(c['u']) if c['u'] else norm(c['n'])
    if k in U and k not in('a1.hr',): U[k]['al']+= [c['n']]; continue
    U[k]=c
C=list(U.values())
SN=[(c['n'],[r['n'] for r in R if re.search(r'\b'+re.escape(max(re.findall(r'[A-Za-z][\w&-]+',norm(c['n'])) or ['zzz'],key=len))+r'\b',norm(r['n']+' '+' '.join(r.get('a',[]))))][:4]) for c in C]
json.dump(C,open('round5/cand.json','w'),ensure_ascii=False,indent=0); json.dump(ON,open('round5/on.json','w'),ensure_ascii=False)
if __name__=='__main__':
    print(len(C),len(ON))
