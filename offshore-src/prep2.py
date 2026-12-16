import json,csv,glob,collections,pycountry
import sys; sys.path.insert(0,"/home/claude/work")
from prep import iso,nm,CTY,CEN,ISO2NAME
f=lambda x: None if x in(None,'','None') else float(x)
SER={}
S=json.load(open('data/sotj_iso.json'))
T=S['Total tax abuse']; C=S['Corporate tax abuse']; I=S['Individual tax abuse']
SER['loss_h']={k:[round(f(r[2])*100,1),2023] for k,r in T.items() if not k.startswith('_') and f(r[2]) is not None}
SER['loss_usd']={k:[round(f(r[1]),1),2023] for k,r in T.items() if not k.startswith('_') and f(r[1]) is not None}
SER['caused']={k:[round(f(r[6]),1),2023] for k,r in T.items() if not k.startswith('_') and f(r[6])}
SER['caused_share']={k:round(f(r[7])*100,2) for k,r in T.items() if not k.startswith('_') and f(r[7])}
# FSI
fs={}
for l in open('data/fsi2026.txt'):
    r,n,s,g,v,sh=l.strip().split('|'); i=iso(n); assert i,n; fs[i]=[int(s),2026,int(r),float(g),int(v),n]
SER['fsi']=fs
# Atlas
den={}
for r in csv.DictReader(open('data/src/atlas_denom.csv',encoding='utf-8-sig')): den[(r['iso3'],r['year'])]=r
ow={}; att={}
for r in csv.DictReader(open('data/src/atlas_dataset-offshore-financial.csv')):
    if r['year']=='2023' and r['value']:
        if r['indicator']=='total':
            g=den.get((r['iso3'],'2023'),{}).get('gdp_USD_billion')
            if g and float(g)>0 and float(r['value'])>0: ow[r['iso3']]=[round(float(r['value'])/float(g)*100,1),2023,round(float(r['value']),1)]
        if r['indicator']=='total_attracted' and float(r['value'])>0: att[r['iso3']]=round(float(r['value']),1)
SER['offw']=ow; SER['att']=att
ctl={};ps={};sp={}
for r in csv.DictReader(open('data/src/atlas_dataset-global-profit.csv')):
    if r['year']=='2023' and r['counterpart']=='World' and r['value']:
        if r['indicator']=='corp_tax_lost': ctl[r['iso3']]=[round(float(r['value'])*100,1),2023]
        if r['indicator']=='profits_shifted': ps[r['iso3']]=round(float(r['value']),1)
        if r['indicator']=='shifted_profits': sp[r['iso3']]=round(float(r['value']),1)
SER['ctl']=ctl; SER['ps']=ps; SER['sp']=sp
# effective tax
et=collections.defaultdict(dict)
for r in csv.DictReader(open('data/src/atlas_dataset-effective-tax.csv')):
    if r['value']: et[(r['iso3'],r['indicator'])][int(r['year'])]=float(r['value'])
cap={}
for (i,ind),d in et.items():
    if ind=='Capital_tax_rate':
        y=max(d); lab=et.get((i,'Labor_tax_rate'),{}).get(y)
        cap[i]=[round(d[y]*100 if d[y]<=1.5 else d[y],1),y, None if lab is None else round(lab*100 if lab<=1.5 else lab,1)]
SER['cap']=cap
# UNCTAD
fl={}
for r in csv.DictReader(open(glob.glob('data/src/unfleet/*')[0],encoding='utf-8-sig')):
    if r['Year']=='2026' and r['ShipType']=='0' and r['Thousands of dead weight tons']:
        try: c=pycountry.countries.get(numeric=r['Economy'].zfill(3))
        except Exception: c=None
        code=c.alpha_3 if c else None
        if not code:
            code={'158':'TWN','344':'HKG','446':'MAC'}.get(r['Economy'])
        if code is None: fl['_'+r['Economy Label']]=[float(r['Percentage of total world'] or 0),float(r['Thousands of dead weight tons'])]; continue
        fl[code]=[round(float(r['Percentage of total world'] or 0),2),2026,round(float(r['Thousands of dead weight tons']))]
SER['flag']=fl
# ICIJ
A=json.load(open('data/icij_agg.json'))
def cc(d): return {k:[v,2021] for k,v in d.items() if k not in('XXX','','XX') and len(k)==3}
SER['icij_o']=cc(A['oc']); SER['icij_i']=cc(A['ic']); SER['icij_e']=cc(A['ec'])
json.dump(SER,open('data/series_raw.json','w'))
for k,v in SER.items():
    vv={a:b for a,b in v.items() if not a.startswith('_')}
    bad=[a for a in vv if a not in CEN]
    try:
        top=sorted(vv.items(),key=lambda z:-(z[1][0] if isinstance(z[1],list) else z[1]))[:9]
    except Exception as e: top=str(e)
    print(k,len(vv),'notinmap',bad[:14],'|',[(a,b if not isinstance(b,list) else b[0]) for a,b in top])
print({k:v for k,v in SER['flag'].items() if k.startswith('_')})
print('offw world?',[ (k,v) for k,v in SER['offw'].items() if k in('ARG','GRC','RUS','SAU','ARE','VEN','NGA','KEN','ZAF','BRA','IND','CHN','USA','FRA','DEU','GBR')])
print('cap',[(k,v) for k,v in SER['cap'].items() if k in('USA','FRA','CHN','IND','BRA','GBR','DEU','NGA')])
