import re,html,json,pycountry
t=open('eutr.bin',encoding='utf8').read(); out=[]
g=lambda s,k:(lambda m: html.unescape(m.group(1)).strip() if m else '')(re.search(rf'<{k}[^>]*>\s*([^<]*)',s))
for s in t.split('<interestRepresentative>')[1:]:
    cat=g(s,'registrationCategory'); cl=re.search(r'<closedYear.*?</closedYear>',s,re.S); lo=hi=None
    if cl:
        c=re.sub(r'<intermediaries>.*?</intermediaries>','',cl.group(0),flags=re.S); c=re.sub(r'<clients>.*?</clients>','',c,flags=re.S)
        m=re.search(r'<costs.*?</costs>',c,re.S)
        if m:
            a=re.search(r'<min>([\d.]+)',m.group(0));b=re.search(r'<max>([\d.]+)',m.group(0));e=re.search(r'<(?:absoluteCost|absoluteAmount|cost)>([\d.]+)',m.group(0))
            lo=float(a.group(1)) if a else float(e.group(1)) if e else None; hi=float(b.group(1)) if b else lo
    ho=re.search(r'<headOffice>.*?</headOffice>',s,re.S);eo=re.search(r'<EUOffice>.*?</EUOffice>',s,re.S)
    out.append([g(s,'originalName'),g(s,'acronym'),cat,g(ho.group(0),'country') if ho else '',g(eo.group(0),'country') if eo else '',g(s,'webSiteURL'),lo,hi,g(s,'identificationCode')])
json.dump(out,open('eutr.json','w'),ensure_ascii=False)
import collections; print(len(out),collections.Counter(x[2] for x in out),sum(x[6] is not None for x in out if 'ompan' in x[2]))
