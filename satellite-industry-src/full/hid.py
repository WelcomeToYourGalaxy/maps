import json,re,collections
src=open('g2.py').read(); src=src[:src.index('# debris')]; exec(src)
C=collections.Counter; BO=collections.defaultdict(C); OB=collections.defaultdict(C); BOm=collections.defaultdict(C); OBm=collections.defaultdict(C); UNC=C(); UNCB=C(); prv=C()
for j,(ow,mf) in PAY.items():
    r=OBJ[j]; p=PS.get(j); mil='D' in (p['Class'] if p else '')
    for o in set(ow):
        for b in set(mf):
            if o!=b: OB[o][b]+=1; BO[b][o]+=1; OBm[o][b]+=mil; BOm[b][o]+=mil
    for c in re.split(r'[/,]',r['Owner'] or ''):
        if c.strip().endswith('?') and ucode(c.strip().rstrip('?')): UNC[ucode(c.strip().rstrip('?'))]+=1
    for c in re.split(r'[/,]',r['Manufacturer'] or ''):
        if c.strip().endswith('?') and ucode(c.strip().rstrip('?')): UNCB[ucode(c.strip().rstrip('?'))]+=1
tm=0; tb=0
for j,(ow,mf) in PAY.items():
    p=PS.get(j)
    if 'D' in (p['Class'] if p else ''):
        tm+=1; tb+=any(ORG[b]['Class']=='B' or (ORG.get(b) and [x for x in org if x['Code']==b][0]['Class']=='B') for b in mf)
json.dump(dict(sup={o:[[b,n,OBm[o][b]] for b,n in c.most_common(12)] for o,c in OB.items()},cust={b:[[o,n,BOm[b][o]] for o,n in c.most_common(12)] for b,c in BO.items()},unc=dict(UNC),uncb=dict(UNCB),milbiz=[tb,tm]),open('hid.json','w'))
print('mil built by business',tb,tm,'uncertain owner',sum(UNC.values()),UNC.most_common(8),'builder',sum(UNCB.values()),UNCB.most_common(8)); print('SPXS cust',BO['SPXS'].most_common(6)); print('NRO',OB['NRO'].most_common(8))
