import re,html,json,csv
R=[]
def add(l,n,u='',cc='',note=''):
    n=re.sub(r'\s+',' ',html.unescape(n)).strip(' |·-'); 
    if len(n)>1: R.append([l,n,u,cc,note])
rd=lambda f:open(f,errors='ignore').read()
strip=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
# EARSC
for r in csv.DictReader(open('earsc.csv')): add('EARSC',r['Company Name'],r['Website URL'],r['Country'])
# SpaceBandits
s=rd('c_11.html'); t=re.sub(r'[\s|]*\|[\s|]*','|',re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','|',s)))); i=t.find('went public or shut down'); p=t[i:].split('|')[1:]
for a,b in zip(p,p[1:]):
    m=re.match(r'^([^·]+) · ([^·]+)(?: · (.*))?$',b)
    if m and '·' not in a: add('Space Bandits',a,'',m[2],m[1]+(' / '+m[3] if m[3] else ''))
# SME4SPACE
s=rd('c_29.html')
for u,n in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>',s,re.S):
    n=strip(n); m=re.match(r'(.*) \(([A-Z]{2})\)$',n)
    if m: add('SME4SPACE',m[1],u,m[2])
# SIAA
s=rd('c_27.html')
for u,n in re.findall(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>',s,re.S):
    if 'spaceindustry.com.au' in u: continue
    a=re.search(r'alt="([^"]+)"',n); add('SIAA',strip(n) or (a[1] if a else u),u,'Australia')
# WGIC
s=rd('c_35.html')
for u,n in re.findall(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>',s,re.S):
    if 'wgicouncil' in u: continue
    a=re.search(r'(?:alt|title)="([^"]+)"',n); add('WGIC',strip(n) or (a[1] if a else u),u)
# APSCC
s=rd('c_17.html')
for u,n in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>',s,re.S): 
    if 'apscc' not in u and u.startswith('http'): add('APSCC',strip(n) or u,u)
# GSOA
s=rd('gsoa2.html')
for u in dict.fromkeys(re.findall(r'https?://[^"|<\s]+',s)):
    if re.search(r'gsoa|w3\.org|google|gstatic|linkedin|twitter|x\.com|youtube|wp-|schema|gravatar|facebook|cookie|adobe|elementor|vimeo|jsdelivr|cloudflare',u): continue
    add('GSOA',u,u)
# UKspace
for a in dict.fromkeys(re.findall(r'alt="([^"]{3,60})"',rd('uks2.html'))): add('UKspace',re.sub(r'(?i)\s*\blogos?\b.*$|\s*\d+x\d+.*$','',a),'','GB')
# LyngSat
for f in ('asia','europe','atlantic','america'):
    for u,n in re.findall(r'<a[^>]+href="([^"]*/packages/[^"]+)"[^>]*>(.*?)</a>',rd(f'ly_{f}.html'),re.S): add('LyngSat',strip(n),u,f)
# teleports
for i in range(1,8):
    s=rd(f'wta{i}.html'); t=re.sub(r'[\s|]*\|[\s|]*','|',re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','|',s))))
    k=t.find('he Global Top'); e=t.find('World Teleport Association (',k+3000); 
    for m in re.finditer(r'\|([^|]{2,60}?)\*? ?\(([^()|]{2,30})\)',t[k:k+6000]): add('WTA',m[1].strip('* '),'',m[2])
# TED
T=json.load(open('ted.json'))
for k,v in T.items():
    if not v.get('winner-name'): continue
    if not any(re.match('3563[1]|32530|32531|32532|32533|32534',c) for c in v['classification-cpv']): continue
    for L in v['winner-name'].values():
        cc=v.get('winner-country',[]); 
        for j,n in enumerate(L): add('TED',n,'',cc[j] if len(cc)==len(L) else '',k+' '+','.join(sorted(set(v['classification-cpv'])))[:60])
        break
# launchers
s=rd('nslaunch.html')
for r in re.findall('<tr.*?</tr>',s,re.S)[1:]:
    td=[strip(x) for x in re.findall(r'<td.*?</td>',r,re.S)]
    if td: add('Launchers',td[0],'','',' | '.join(td[1:6]))
u={}
for r in R: u.setdefault((r[0],r[1].lower()),r)
R=list(u.values()); json.dump(R,open('lists.json','w'),ensure_ascii=False,indent=0)
import collections; print(collections.Counter(r[0] for r in R))
for l in ('APSCC','WGIC','SIAA','GSOA','LyngSat','TED','Launchers','UKspace'): print('\n',l,[r[1] for r in R if r[0]==l][:300])
