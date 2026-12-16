import json,urllib.request,time,sys,collections
def get(u):
    for k in range(4):
        try:
            req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json'})
            return json.loads(urllib.request.urlopen(req,timeout=90).read())
        except Exception as e:
            time.sleep(3)
    raise SystemExit('fail '+u)
IND=[('WB_WDI','WB_WDI_FS_AST_PRVT_GD_ZS'),('WB_WDI','WB_WDI_FD_AST_PRVT_GD_ZS'),('WB_FINDATA','FD_SCONBF03'),('WB_FINDATA','FD_SCONBF02'),('WB_FINDATA','FD_SCONBF01'),('WB_FINDEX','WB_FINDEX_BORROW_ANY_T_D'),('WB_FINDEX','WB_FINDEX_FIN22A'),('WB_FINDEX','WB_FINDEX_FIN22A_22A1_22G_D')]
out={}
for db,ind in IND:
    rows=[];skip=0
    while True:
        r=get(f'https://data360api.worldbank.org/data360/data?DATABASE_ID={db}&INDICATOR={ind}&skip={skip}')
        v=r.get('value',[]); rows+=v
        if len(v)<1000: break
        skip+=1000
    dims=collections.Counter()
    keep=[]
    for x in rows:
        ok=all((x.get(k) in (None,'_T','_Z','') ) for k in ('SEX','AGE','URBANISATION','COMP_BREAKDOWN_1','COMP_BREAKDOWN_2','COMP_BREAKDOWN_3'))
        dims[tuple((k,x.get(k)) for k in ('SEX','AGE','URBANISATION','COMP_BREAKDOWN_1','UNIT_MEASURE'))]+=1
        if ok and x.get('OBS_VALUE') not in (None,''): keep.append((x['REF_AREA'],x['TIME_PERIOD'],float(x['OBS_VALUE'])))
    out[ind]=keep
    print(ind,len(rows),len(keep),dims.most_common(4),file=sys.stderr)
json.dump(out,open('data/wb_raw.json','w'))
