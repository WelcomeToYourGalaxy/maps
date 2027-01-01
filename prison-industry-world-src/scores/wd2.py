import json,collections
from wd import q
R=json.load(open('/home/claude/glob/combined.json'))['R']
cs=[c for c,_ in collections.Counter(r['cc'] for r in R if r['cc']).most_common()]
L="'en','de','fr','es','it','nl','pl','sv','da','nb','fi','cs','pt','ro','hu','sk','el','bg','hr','sl','lt','lv','et','mul'"
out=[]
for c in cs:
    rows=q("SELECT ?i ?l ?w (MAX(?e) AS ?m) WHERE { ?k wdt:P297 '%s'. ?i wdt:P17 ?k; wdt:P1128 ?e. {?i rdfs:label ?l} UNION {?i wdt:P1448 ?l} UNION {?i skos:altLabel ?l} FILTER(lang(?l) IN (%s)) OPTIONAL{?i wdt:P856 ?w} } GROUP BY ?i ?l ?w"%(c,L))
    print(c,len(rows) if rows is not None else 'FAIL',flush=True)
    for b in rows or []:
        if 'genid' in b['m']['value']: continue
        out.append([c,b['i']['value'].split('/')[-1],b['l']['value'],b.get('w',{}).get('value',''),float(b['m']['value'])])
json.dump(out,open('wd_staff.json','w'),ensure_ascii=False)
