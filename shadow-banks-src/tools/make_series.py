import json,csv,collections,openpyxl
D='/home/claude/work/sb/data/'
re_=json.load(open('/home/claude/work/re_data.json'))
ISO={v['iso'] for v in re_['cty'].values()}|set(re_['cen'].keys())
out={}
# ---- FSB
wb=openpyxl.load_workbook(D+'2026-Underlying-data-for-dashboard.xlsx',read_only=True,data_only=True)
ws=wb['1.2 Financial institutions']; it=ws.iter_rows(values_only=True); next(it)
N2I={'Australia':'AUS','Belgium':'BEL','Canada':'CAN','Spain':'ESP','Japan':'JPN','Mexico':'MEX','Italy':'ITA','Cayman Islands':'CYM','Brazil':'BRA','Indonesia':'IDN','South Africa':'ZAF','Chile':'CHL','Hong Kong':'HKG','Türkiye':'TUR','United States':'USA','China':'CHN','India':'IND','Saudi Arabia':'SAU','Germany':'DEU','France':'FRA','Luxembourg':'LUX','United Kingdom':'GBR','Ireland':'IRL','Netherlands':'NLD','South Korea':'KOR','Argentina':'ARG','Switzerland':'CHE','Singapore':'SGP'}
fs=collections.defaultdict(dict)
for y,j,sec,mea,val,_ in it:
    if j in N2I and val is not None: fs[(sec,mea)].setdefault(N2I[j],{})[y]=val
def latest(d): 
    y=max(d); return [round(d[y],1),y]
out['fsb_share']={i:latest(v) for i,v in fs[('NBFI sector','Percent of Total Financial Assets')].items()}
out['fsb_gdp']={i:[round(latest(v)[0]),latest(v)[1]] for i,v in fs[('NBFI sector','Percent of GDP')].items()}
out['fsb_ofi_gdp']={i:[round(latest(v)[0]),latest(v)[1]] for i,v in fs[('OFIs','Percent of GDP')].items()}
out['fsb_bank_share']={i:latest(v) for i,v in fs[('Banks','Percent of Total Financial Assets')].items()}
out['fsb_usd']={i:[round(latest(v)[0],2),latest(v)[1]] for i,v in fs[('NBFI sector','Value (USD trn)')].items()}
# share in 2008 for change
out['fsb_share08']={i:[round(v[2008],1),2008] for i,v in fs[('NBFI sector','Percent of Total Financial Assets')].items() if 2008 in v}
# ---- WB
raw=json.load(open(D+'wb_raw.json'))
def ser(ind):
    d=collections.defaultdict(dict)
    for a,t,v in raw[ind]:
        if a in ISO: d[a][int(t[:4])]=v
    return d
tot=ser('WB_WDI_FS_AST_PRVT_GD_ZS'); bk=ser('WB_WDI_FD_AST_PRVT_GD_ZS')
nb={}
for a in tot:
    ys=[y for y in tot[a] if y in bk.get(a,{}) and y>=2015]
    if ys:
        y=max(ys); nb[a]=[round(tot[a][y]-bk[a][y],1),y,round(tot[a][y],1),round(bk[a][y],1)]
out['wb_nbcredit']=nb
for k,ind in [('wb_mf','FD_SCONBF03'),('wb_pf','FD_SCONBF02'),('wb_ins','FD_SCONBF01')]:
    d=ser(ind); out[k]={a:[round(v[max(v)],1),max(v)] for a,v in d.items() if max(v)>=2010}
fx=json.load(open(D+'wb_findex.json'))
def ser2(ind):
    d=collections.defaultdict(dict)
    for a,t,v in fx[ind]:
        if a in ISO: d[a][int(t[:4])]=v
    return d
anyb=ser2('WB_FINDEX_BORROW_ANY_T_D'); frm=ser2('WB_FINDEX_FIN22A_22A1_22G_D'); frm2=ser2('WB_FINDEX_FIN22A')
inf={}
for a in anyb:
    ys=[y for y in anyb[a] if y in frm.get(a,{})]
    if ys:
        y=max(ys); inf[a]=[round(anyb[a][y]-frm[a][y],1),y,round(anyb[a][y],1),round(frm[a][y],1)]
out['fx_informal']=inf
# ---- BIS
def bis(fn):
    d=collections.defaultdict(dict)
    for r in csv.DictReader(open(D+fn)):
        if r['OBS_VALUE'] not in ('','NaN'): d[r['BORROWERS_CTY']][r['TIME_PERIOD']]=float(r['OBS_VALUE'])
    return d
A=bis('bis_tc_all.csv'); B=bis('bis_tc_bank.csv')
cc={r.split(',')[9]:r.split(',')[2] for r in open('/dev/null')} 
import urllib.request
i2=dict()
for r in csv.DictReader(urllib.request.urlopen('https://raw.githubusercontent.com/datasets/country-codes/master/data/country-codes.csv').read().decode().splitlines()):
    i2[r['ISO3166-1-Alpha-2']]=r['ISO3166-1-Alpha-3']
bs={}
for c in A:
    qs=[q for q in A[c] if q in B.get(c,{})]
    if qs and c in i2 and i2[c] in ISO:
        q=max(qs); bs[i2[c]]=[round(100*(1-B[c][q]/A[c][q]),1),int(q[:4]),A[c][q],B[c][q],q]
out['bis_nbshare']=bs
json.dump(out,open(D+'series.json','w'))
for k,v in out.items():
    s=sorted(v.items(),key=lambda x:-x[1][0])
    print(k,len(v),'top',s[:8],'bottom',s[-4:])
print({k:out[k].get('USA') for k in out}); print({k:out[k].get('CHN') for k in out}); print({k:out[k].get('KEN') for k in out})
