# -*- coding: utf-8 -*-
import json,csv,glob,re,collections,pycountry
D=json.load(open('re_data.json'))
CTY=D['cty']; CEN=D['cen']
ISO2NAME={v['iso']:n for n,v in CTY.items()}
ALIAS={'Turkey':'TUR','Türkiye':'TUR','Turkiye':'TUR','South Korea':'KOR','Korea':'KOR','Korea, Republic of':'KOR','Republic of Korea':'KOR','Russia':'RUS','Russian Federation':'RUS','Czechia':'CZE','Czech Republic':'CZE','Macao':'MAC','Macau':'MAC','Hong Kong':'HKG','Taiwan':'TWN','Curacao':'CUW','Curaçao':'CUW','St. Kitts and Nevis':'KNA','Saint Kitts and Nevis':'KNA','St. Lucia':'LCA','Saint Lucia':'LCA','St. Vincent & Grenadines':'VCT','St. Vincent and the Grenadines':'VCT','Saint Vincent and the Grenadines':'VCT','US Virgin Islands':'VIR','United States Virgin Islands':'VIR','British Virgin Islands':'VGB','Brunei':'BRN','Brunei Darussalam':'BRN','Kosovo':'XKX','Gambia':'GMB','The Gambia':'GMB','Bahamas':'BHS','The Bahamas':'BHS','Vietnam':'VNM','Viet Nam':'VNM','Bolivia':'BOL','Venezuela':'VEN','Tanzania':'TZA','Iran':'IRN','Syria':'SYR','Laos':'LAO','Moldova':'MDA','North Korea':'PRK','Ivory Coast':'CIV',"Côte d'Ivoire":'CIV',"Cote d'Ivoire":'CIV','DR Congo':'COD','Democratic Republic of the Congo':'COD','Congo, Democratic Republic of the':'COD','Republic of the Congo':'COG','Congo':'COG','Cape Verde':'CPV','Cabo Verde':'CPV','Eswatini':'SWZ','Swaziland':'SWZ','Micronesia':'FSM','Palestine':'PSE','State of Palestine':'PSE','Vatican':'VAT','Holy See':'VAT','East Timor':'TLS','Timor-Leste':'TLS','Burma':'MMR','Myanmar':'MMR','Sint Maarten':'SXM','Sint Maarten (Dutch part)':'SXM','Faroe Islands':'FRO','Falkland Islands':'FLK','Netherlands Antilles':None,'São Tomé and Príncipe':'STP','Sao Tome and Principe':'STP','United States of America':'USA','UK':'GBR','USA':'USA','UAE':'ARE','The Netherlands':'NLD','Slovak Republic':'SVK','Kyrgyz Republic':'KGZ','Lao PDR':'LAO','Egypt, Arab Rep.':'EGY','Yemen':'YEM','Bonaire, Sint Eustatius and Saba':'BES','Saint Martin (French part)':'MAF','Wallis and Futuna':'WLF','Reunion':'REU','Réunion':'REU','Turks and Caicos':'TCA','Isle of Man':'IMN','Guernsey':'GGY','Jersey':'JEY','Micronesia (Federated States of)':'FSM','China, Hong Kong SAR':'HKG','China, Macao SAR':'MAC','China, Taiwan Province of':'TWN','Türkiye':'TUR','Netherlands (Kingdom of the)':'NLD','Bolivia (Plurinational State of)':'BOL','Venezuela (Bolivarian Rep. of)':'VEN','Iran (Islamic Republic of)':'IRN','Korea, Dem. People\'s Rep. of':'PRK','United Republic of Tanzania':'TZA','Dem. Rep. of the Congo':'COD','Lao People\'s Dem. Rep.':'LAO','Republic of Moldova':'MDA','Syrian Arab Republic':'SYR','State of Palestine':'PSE','Curaçao':'CUW','Côte d\'Ivoire':'CIV'}
def iso(n):
    n=n.strip().replace('’',"'")
    n=re.sub(r'[\*§‡¶†]+$','',n).strip()
    if n in ALIAS: return ALIAS[n]
    if n in CTY: return CTY[n]['iso']
    try: return pycountry.countries.lookup(n).alpha_3
    except LookupError: pass
    try:
        r=pycountry.countries.search_fuzzy(n)
        return r[0].alpha_3 if r else None
    except LookupError: return None
def nm(i):
    if i in ISO2NAME: return ISO2NAME[i]
    X={'JEY':'Jersey','GGY':'Guernsey','IMN':'Isle of Man','CYM':'Cayman Islands','VGB':'British Virgin Islands','BMU':'Bermuda','GIB':'Gibraltar','MAC':'Macao','CUW':'Curaçao','ABW':'Aruba','AIA':'Anguilla','MSR':'Montserrat','TCA':'Turks and Caicos Islands','PRI':'Puerto Rico','GUM':'Guam','ASM':'American Samoa','VIR':'US Virgin Islands','COK':'Cook Islands','NIU':'Niue','SXM':'Sint Maarten','XKX':'Kosovo'}
    if i in X: return X[i]
    c=pycountry.countries.get(alpha_3=i); return c.name if c else i
if __name__=='__main__':
    out={}
    # ---- SOTJ 2026
    S=json.load(open('data/sotj26.json'))
    def tab(name):
        t={}; miss=[]
        for r in S[name]:
            n=str(r[0])
            if n.startswith(('*','§','‡','¶','†')) or ',' in n and ('multinationals' in n or 'scaled' in n): continue
            if n in('World','Africa','Asia','Europe','Latin America and the Caribbean','Northern America','Oceania','Caribbean','North America','South America') : t['_'+n]=r; continue
            i=iso(n)
            if not i: miss.append(n); continue
            t[i]=r
        return t,miss
    for name in ['Corporate tax abuse','Individual tax abuse','Total tax abuse']:
        t,miss=tab(name); out[name]=t; print(name,len(t),'miss',miss[:30])
    f=lambda x: None if x in(None,'','None') else float(x)
    T=out['Total tax abuse']
    print('World',[ (k,T[k][:8]) for k in T if k.startswith('_')][:8])
    top=sorted([(i,f(r[1])) for i,r in T.items() if not i.startswith('_') and f(r[1])],key=lambda z:-z[1])[:15]; print('top loss',[(nm(i),round(v)) for i,v in top])
    top=sorted([(i,f(r[6]),f(r[7])) for i,r in T.items() if not i.startswith('_') and f(r[6])],key=lambda z:-z[1])[:25]; print('top caused',[(nm(i),round(v),round(s*100,1)) for i,v,s in top])
    hs=sorted([(i,f(r[2])) for i,r in T.items() if not i.startswith('_') and f(r[2])],key=lambda z:-z[1])[:20]; print('health share',[(nm(i),round(v*100)) for i,v in hs])
    json.dump(out,open('data/sotj_iso.json','w'),default=str)
