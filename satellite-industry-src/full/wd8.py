import json,re,time
src=open('wd7.py').read(); exec(src[:src.index('T=[r for')])
T=[r for r in D['R'] if not POS.get('R|'+r['n']) and 'Unknown' not in r['n']]; V={}
for r in T:
    for n in [r['n']]+r.get('a',[]):
        c=re.sub(r'\s+',' ',clean(n)); vs={c,c.replace(' and ',' & ')}
        m=re.match(r'(.*) University$',c); 
        if m: vs|={'University of '+m[1]}
        m=re.match(r'University (?:of )?(.*)$',c)
        if m: vs|={'University of '+m[1],m[1]+' University'}
        for v in vs:
            if len(v)>3: V.setdefault(v,set()).add(r['n'])
L=sorted(V); res={}; by={r['n']:r for r in D['R']}; ror=json.load(open('ror.json')); print(len(L))
def take(k,o,n):
    r=by[n]; t=CO.get(n) or (r['x'],r['y']); c=o.get('hco') or o.get('co')
    if c: 
        p=pt(c)
        if len(p)==2 and dist(t,p)<45 and len(c.split('.')[1].split()[0])>=3: res.setdefault(n,dict(q=k,p=p,l=o['l'])); return
    if o.get('st') and n not in res: res.setdefault('ST|'+n,dict(q=k,st=o['st'],l=o['l'],zip=o.get('zip'),hq=o.get('hq')))
SEL='''?i rdfs:label ?l FILTER(LANG(?l)="en") OPTIONAL{?i wdt:P625 ?co} OPTIONAL{?i p:P159 ?s. ?s ps:P159 ?h. OPTIONAL{?h rdfs:label ?hq FILTER(LANG(?hq)="en")} OPTIONAL{?s pq:P625 ?hco} OPTIONAL{?s pq:P6375 ?st} OPTIONAL{?s pq:P281 ?zip}} OPTIONAL{?i wdt:P6375 ?st0}'''
def val(x):
    o={a:x[a]['value'] for a in x}; o['st']=o.get('st') or o.get('st0'); return o
for i in range(0,len(L),70):
    v=' '.join('"%s"@en'%n.replace('"','') for n in L[i:i+70])
    for x in sparql('SELECT * WHERE { VALUES ?n { %s } { ?i rdfs:label ?n } UNION { ?i skos:altLabel ?n } %s }'%(v,SEL)):
        o=val(x)
        for n in V.get(x['n']['value'],()): take(o['i'].rsplit('/',1)[1],o,n)
    time.sleep(.6)
q2=[(n,v['w']) for n,v in ror.items() if v['w']]
for i in range(0,len(q2),100):
    m={}
    for n,w in q2[i:i+100]: m.setdefault(w,[]).append(n)
    for x in sparql('SELECT * WHERE { VALUES ?i { %s } %s }'%(' '.join('wd:'+w for w in m),SEL)):
        o=val(x); k=o['i'].rsplit('/',1)[1]
        for n in m[k]: take(k,o,n)
json.dump(res,open('wd8.json','w'),ensure_ascii=False); print('points',sum(not k.startswith('ST|') for k in res),'streets',sum(k.startswith('ST|') for k in res)); print([(k[:30],v['l'][:34]) for k,v in list(res.items())[:60]])
