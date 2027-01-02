import json,re,sys; sys.path.insert(0,'round5/lists'); from match import find,R
E=json.load(open('round5/lists/soa.json')); CT='USA United_States Germany France Italy Spain UK United_Kingdom The_Netherlands Netherlands Belgium Sweden Denmark Norway Finland Austria Switzerland Poland Hungary Czech_Republic Slovakia Lithuania Bulgaria Ukraine Russia Israel India Japan China South_Korea Korea Taiwan Singapore Australia New_Zealand Canada Argentina Brazil South_Africa Ireland Portugal Greece Turkey Luxembourg Estonia Latvia Slovenia Uruguay'.replace('_',' ').split(' ') 
CTS=['United States','South Korea','The Netherlands','United Kingdom','Czech Republic','New Zealand','South Africa','USA','Germany','France','Italy','Spain','UK','Netherlands','Belgium','Sweden','Denmark','Norway','Finland','Austria','Switzerland','Poland','Hungary','Slovakia','Lithuania','Bulgaria','Ukraine','Russia','Israel','India','Japan','China','Korea','Taiwan','Singapore','Australia','Canada','Argentina','Brazil','Ireland','Portugal','Greece','Turkey','Luxembourg','Estonia','Latvia','Slovenia']
o={}
for n,ch in E.items():
    n0=re.sub(r'[\*†#]+|\(cont\.?\)','',n).strip()
    for c in CTS:
        if n0.endswith(' '+c) or n0.endswith(', '+c) or n0.endswith('('+c+')'):
            m=re.sub(r'[\s,(]*'+c+r'\)?$','',n0).strip(' ,('); 
            if 1<len(m)<60 and not re.search('/ ',m): o.setdefault(m,(c,ch)); break
x=[(m,*v,find(m)) for m,v in o.items()]
print(len(x),'on',sum(a[3][0] is not None for a in x)); print('OFF',[(a[0],a[1],a[2][:8]) for a in x if a[3][0] is None]); print('LOOSE',[(a[0],R[a[3][0]]['n']) for a in x if a[3][1] in('stem','prefix')])
json.dump([(a[0],a[1],a[2],a[3][0]) for a in x],open('round5/soa_list.json','w'),ensure_ascii=False)
N=[n for n,ch in E.items() if ch in('ground-data-systems-and-mission-operations','deorbit-systems','identification-and-tracking-systems') and find(n)[0] is None]; print('OTHER',N)
