import subprocess,json,re,urllib.request as U,urllib.parse as P,time
subprocess.run(['python3','legislative-bodies-src/tools/first_level.py','probe'])
for t in ['Regional councils of Mauritania','2024 Cambodian provincial elections','2013 Turkish local government reorganisation','2023 North Korean local elections','Assemblies of the cantons of the Federation of Bosnia and Herzegovina','Wellbeing services counties of Finland','2024 Togolese parliamentary election','Departments of the Republic of the Congo','Regions of Djibouti','States of Venezuela','Regions of Tajikistan','Politics of Tajikistan','Federal member states of Somalia','Administrative divisions of the Maldives']:
    try:
        d=json.loads(U.urlopen(U.Request('https://en.wikipedia.org/w/api.php?action=parse&prop=wikitext&redirects=1&format=json&formatversion=2&page='+P.quote(t),headers={'User-Agent':'legislature-list-reader/1.0'}),timeout=60).read())
        x=d.get('parse',{}).get('wikitext') or ''; x=re.sub(r'<ref.*?(</ref>|/>)','',x,flags=re.S)
        h=[re.sub(r'\s+',' ',x[max(0,m.start()-150):m.end()+200]) for m in re.finditer(r'([Pp]rovincial|[Rr]egional|[Cc]antonal|[Cc]ounty|[Dd]epartmental|[Ss]tate|toll) ([Aa]ssembl|[Cc]ouncil|[Ll]egislat|[Pp]arliament|[Pp]eople|[Mm]ajlis)',x)]
        print('##',t,len(x),len(h)); [print('   -',a) for a in h[:4]]
    except Exception as e: print(t,'ERR',e)
    time.sleep(3)
