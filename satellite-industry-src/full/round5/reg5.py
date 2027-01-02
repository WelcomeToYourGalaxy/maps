import sys,json,re,csv,collections as C; sys.path.insert(0,'round5/lists')
from match import find,R
cand=json.load(open('round5/cand.json')); from ov1 import nz
CN={nz(x):c['n'] for c in cand for x in [c['n'],*c['al']]}
def hit(n):
    k,h=find(n); 
    if h in('name','site'): return R[k]['n']
    return CN.get(nz(n))
SATW=re.compile(r'(?i)sat(?![uieahy](?!l))|satel|space|orbit|antenn|earth ?station|teleport|vsat|\bgps\b|gnss|constell|iridium|starlink|uplink|downlink|remote sensing|geospatial|\bsky|broadcast|astro|aero|dish|telemetr')
SW2=re.compile(r'(?i)satel|satcom|\bsat\b|[a-z]{2,}sat\b|\bsat[a-z]?[A-Z-]|space(?!r)|orbit|antenn|earth ?station|teleport|vsat|\bgps\b|gnss|constellation|iridium|uplink|downlink|remote sensing|geospatial|telemetr|\bsatmo|satphone|satl|\bsate')
BAD=re.compile(r'(?i)workspace|office space|spacesaver|aerospace medicine|\bspaces\b')
us=json.load(open('reg/us_n517410.json')); O=dict(us=[],uk=[],fr=[],mx=[])
for r in us:
    if r['amount']>0 and SW2.search(r['name']) and not BAD.search(r['name']):
        h=hit(r['name']); O['us'].append((r['name'],r['recipient_id'],round(r['amount']),h))
h0,*rows=json.load(open('reg/uk613.json')); ac=h0.index('Accounts.AccountCategory'); s1=h0.index('SICCode.SicText_1')
for l in rows:
    if l[11]=='Active' and l[s1].startswith('61300') and not l[s1+1].strip() and re.search('FULL|GROUP|SMALL|MEDIUM|AUDIT EXEMPTION SUB',l[ac]) and 'TOTAL EXEMPTION' not in l[ac]: O['uk'].append((l[0],l[1].strip(),l[4:10],l[ac],hit(l[0])))
for r in json.load(open('reg/fr613.json')):
    if r.get('nature_juridique')!='1000' and r.get('tranche_effectif_salarie') not in('NN','00',None): O['fr'].append((r['nom_complet'],r['siren'],r['siege'].get('adresse'),r['siege'].get('longitude'),r['siege'].get('latitude'),hit(r['nom_complet'])))
m={}
for r in json.load(open('reg/mx5174.json')):
    n=r['RAZ_SOCIAL'].strip()
    if n and (n not in m or r['PER_OCU']>m[n]['PER_OCU']): m[n]=r
for n,r in m.items(): O['mx'].append((n,r['NOM_ESTAB'],r['PER_OCU'],r['MUNICIPIO'],hit(re.sub(r'(?i)\bS\.?A\.?P?I? DE C\.?V\.?|S DE RL( DE CV| MI)?','',n))))
json.dump(O,open('round5/regs.json','w'),ensure_ascii=False)
for k,v in O.items(): print('\n##',k,len(v),'on map',sum(bool(x[-1]) for x in v)); print([(x[0],x[2] if k=='us' else x[3] if k=='uk' else x[2] if k=='mx' else '') for x in v if not x[-1]])
B=json.load(open('round5/lists/matched.json')); print('\n## TED'); print([(a[0][1][:60],a[0][3],a[0][4][-44:]) for a in B['TED'] if a[1] is None and not hit(a[0][1])])
