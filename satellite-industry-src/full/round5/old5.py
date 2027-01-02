import json,math,collections as C
D=json.load(open('../data.json'))['R']; L=C.defaultdict(list)
for i in range(16):
    for r in json.load(open(f'round5/al/{i}.json')): L[r[0]].append(r)
PICK={251:'27 E Cota',301:'678 Discovery',303:'',316:'Piedrabuena',419:'Camerino',488:'89',539:'',540:'',559:'',563:'160 Elgin',619:'Leite de',620:'',626:'',638:'425 Brooks',643:'Merdeka Barat 21',1958:'Merdeka Barat 21',645:'Aragón',648:'',656:'Κηφισίας 99',678:'',699:'芝公園',702:'Bourgeois',705:'DRDO Bhawan',707:'40',768:'',788:'',806:'31 Exeter',2021:'31 Exeter',848:'中瀬',852:'211 Montana',863:'72',865:'Robert-Hooke',869:'1758',874:'360 Elizabeth',894:'',902:'969',905:'',936:'Khyber',944:'31 rue des',971:'4434',1058:'',1061:'747 Nebraska',1100:'',1129:'2-1-3',1970:'2-1-3',1142:'',1143:'',1162:'Betzdorf',1169:'',1176:'1 Đường Mạc',1178:'3251 Hanover',1179:'',1872:'',1194:'4-17-1',1203:'Polaris House',1205:'Nossob',1217:'Авиамоторная',1224:'金寨路96',1231:'',1236:'Capital Financial',1881:'Capital Financial',1239:'Rte de Saclay',1279:'SEL Rose',1285:'',1336:'',1347:'~Universidade',1393:'',1402:'200-1',1406:'',1411:'',1434:'',1462:'Altino',1478:'Парковая',1510:'',1518:'~クラーク',1569:'',1579:'17-1',1595:'Service Road',1627:'',1650:'161',1653:'',1721:'2600 Clifton',1788:'',1819:'Щепкина',1842:'4301 Pacific',1845:'',1849:'5135 Pearson',1852:'Thamrin',1853:'',1855:'Michel-Ange',1875:'Plot#E-5',1898:'Университетская наб',1955:'~สถานี',1990:'~Milli Savunma',2011:'30 Rockefeller Plz',2028:'',2040:'Japati',2996:'1 Apple Park'}
out={}
for k,s in PICK.items():
    r=D[k]; c=[]
    for x in L[k]:
        d=math.hypot((x[7]-r['x'])*math.cos(math.radians(r['y'])),x[8]-r['y'])*111
        if d>60: continue
        if s and not (s[1:] in x[1] if s[0]=='~' else s in (x[3] or '')): continue
        c.append((-(x[9] or 0) if s else -(x[1].lower()==x[11])*2-(x[9] or 0),d,x))
    if not c: print('none',k,r['n']); continue
    x=sorted(c,key=lambda z:z[:2])[0][2]
    out[k]=dict(n=r['n'],x=round(x[7],5),y=round(x[8],5),pc='s' if x[3] and any(ch.isdigit() for ch in x[3]) else 'b',pu=x[2] if x[2] and x[2].startswith('http') else '',ad=', '.join(y for y in (x[3],x[5],x[4]) if y)[:140])
json.dump(out,open('round5/old5.json','w'),ensure_ascii=False,indent=0); print(len(out)); print([(v['n'][:25],v['ad'][:40]) for v in out.values()][::7])
