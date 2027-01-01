import zipfile,re,json,html
def g(t,k):
    m=re.search(rf'<{k}>\s*(.*?)\s*</{k}>',t,re.S); return html.unescape(m.group(1)).strip() if m else ''
F={}
for f in ['lda_4th.zip','l_2026_1stQuarter.zip','l_2026_2ndQuarter.zip','l_2026_3rdQuarter.zip']:
    z=zipfile.ZipFile(f); n=0
    for nm in z.namelist():
        t=z.read(nm).decode('utf-8','ignore')
        if 'LOBBYINGDISCLOSURE2' not in t[:400]: continue
        ty=g(t,'reportType'); y=g(t,'reportYear')
        qt=re.match(r'Q\d',ty)
        if not qt: continue
        num=lambda s: float(re.sub(r'[^\d.]','',s) or 0)
        # one record per client relationship and quarter; a later file (amendment) replaces an earlier one
        k=(g(t,'houseID') or g(t,'senateID'),y,qt.group(0)); did=int(re.sub(r'\D','',nm) or 0)
        if k in F and F[k][0]>did: continue
        F[k]=(did,g(t,'organizationName'),g(t,'clientName'),num(g(t,'income')),num(g(t,'expenses')),y+qt.group(0)); n+=1
    print(f,len(z.namelist()),n,flush=True)
json.dump(list(F.values()),open('lda.json','w'));print(len(F))
import collections;print(collections.Counter(x[5] for x in F.values()).most_common(8))
