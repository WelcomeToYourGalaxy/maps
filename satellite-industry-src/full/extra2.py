# addresses confirmed one by one on 1 January 2027 for firms whose own sites gave none to the script
import json,zipfile
o=json.load(open('extra_pos.json'))
Z=zipfile.ZipFile('downloads/gn_allCountries.zip'); pc={}
for l in Z.open('allCountries.txt'):
    f=l.decode().split('\t')
    if (f[0],f[1]) in (('KR','17709'),('IL','4913020'),('IL','49130'),('IL','7670315'),('IL','7608803')): pc[f[0],f[1]]=(float(f[10]),float(f[9]),f[2])
t={}
for l in zipfile.ZipFile('downloads/gn_cities500.zip').open('cities500.txt'):
    f=l.decode().split('\t')
    if f[8] in('IL','KR') and f[2] in ('Petah Tiqva','Rehovot','Pyeongtaek','Pyeongtaek-si'): t[f[2]]=(float(f[5]),float(f[4]))
print(pc,t)
o['E|Canopius']=[[-0.083493,51.514149],'p','web','https://canopius.com/?p=42','Floor 29, 22 Bishopsgate, London EC2N 4BQ']
o['E|E-Space']=[[1.442131,43.602222],'s','web','https://cnes.fr/sites/default/files/2024-06/E-SPACE_2022-04-14.pdf','13 rue Sainte Ursule, 31000 Toulouse']
o['E|Furuno']=[[135.354446,34.740753],'s','web','https://furuno.co.jp/en/corporate/about/outline.html','9-52 Ashihara-cho, Nishinomiya, Hyogo 662-8580']
def town(n,names,zk,u,ad):
    if zk in pc: o['E|'+n]=[list(pc[zk][:2]),'p','web',u,ad]
    else:
        v=next((t[x] for x in names if x in t),None)
        if v: o['E|'+n]=[list(v),'t','web',u,ad,1]
PT=('Petah Tiqva',)
town('Gilat Satellite Networks',PT,('IL','4913020'),'https://www.sec.gov/Archives/edgar/data/897322/000117891320000895/zk2024178.htm','Gilat House, 21 Yegia Kapayim Street, Kiryat Arye, Petah Tikva 4913020')
town('SatixFy',('Rehovot',),('IL','7670315'),'https://www.sec.gov/Archives/edgar/data/1915403/000117891325001217/exhibit_99-1.htm','12 Hamada St., Rehovot 670315')
town('GetSAT',('Rehovot',),('IL','7608803'),'https://www.cbinsights.com/company/get-sat','Eli Horovitz 27, Rehovot 7608803')
town('Intellian Technologies',('Pyeongtaek','Pyeongtaek-si'),('KR','17709'),'https://stockanalysis.com/quote/kosdaq/189300/company','18-7 Jinwisandan-ro, Pyeongtaek-si 17709')
json.dump(o,open('extra_pos.json','w'),ensure_ascii=False); print({k:v[:2] for k,v in o.items()})
