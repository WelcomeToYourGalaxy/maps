import json,re
import geo1, natl
out={}
US=[('Garmin','1200 E 151st St','Olathe','KS','66062','https://ph.garmin.com/contactus/'),('Logos Space','550 Allerton St','Redwood City','CA','94063','https://craft.co/logos-space')]
geo1.census([(geo1.key(a,c,s,z),a,c,s,z) for n,a,c,s,z,u in US])
C=geo1.__dict__.get('CACHE') or geo1.__dict__.get('G') or json.load(open('geocache.json'))
for n,a,c,s,z,u in US:
    v=C.get(geo1.key(a,c,s,z)); print(n,v)
    if v: out['E|'+n]=[v[:2],'s','web',u,f'{a}, {c}, {s} {z}']
print('UK',geo1.ukpc(['EC2N 4BQ']), {k:v for k,v in json.load(open('geocache.json')).items() if 'EC2N 4BQ' in k or 'EC2N4BQ' in k})
print('FR',natl.FR('13 rue Sainte-Ursule 31000 Toulouse')); print('JP',natl.JP('兵庫県西宮市芦原町9-52'))
json.dump(out,open('extra_pos.json','w'))
