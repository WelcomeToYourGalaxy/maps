import pyreadr, pandas as pd
df=list(pyreadr.read_r('/home/user/dl/vdem/vdem.RData').values())[0]
want=['v2psoppaut_ord','v2lgdomchm_ord','v2lgsrvlo','v2elpubfin_ord','v2exdfpphg_ord','v2exdfpphs_ord','v2dlconslt_ord','v2clrspct_ord','v2psnatpar_ord','v2exbribe_ord','v2psprlnks_ord','v2dlreason_ord','v2exthftps_ord','v2lgintblo','v2lgqugen','v2lgbicam','v2dlcountr_ord','v2exhoshog']
print([c for c in want if c not in df.columns])
have=[c for c in want if c in df.columns]
d=df[df.year==2025][['country_name','country_text_id','year']+have]
# latest lower chamber election since 2010: largest party seat share
e=df[(df.year>=2010)&df.v2ellostsl.notna()].sort_values('year').groupby('country_text_id').tail(1)[['country_text_id','year','v2ellostsl','v2ellostlg','v2elloseat']].rename(columns={'year':'el_year'})
d=d.merge(e,on='country_text_id',how='left')
d.to_csv('/home/user/maps/legislature-src/data/vdem_2025_round5.csv',index=False)
for c in have: print(c, d[c].value_counts().sort_index().to_dict())
print(d.v2ellostsl.describe(), d[d.v2ellostsl>=75][['country_name','el_year','v2ellostsl']].to_string())
