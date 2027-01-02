import re,html,json,time,urllib.request
s=open('downloads/newspace.html',errors='ignore').read(); R=[]
cl=lambda c: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',c))).strip()
for r in re.findall(r'<tr.*?</tr>',s,flags=re.S|re.I)[1:]:
    c=[cl(x) for x in re.findall(r'<td.*?(?=<td|</tr)',r,flags=re.S|re.I)]; h=re.search(r'href="(constellations/[^"]+)"',r)
    if len(c)>4 and h: R.append(dict(n=c[0],lp=c[1],y=c[2],field=c[4],fund=c[5] if len(c)>5 else '',h=h.group(1)))
print(len(R),flush=True)
for i,x in enumerate(R):
    try:
        p=urllib.request.urlopen(urllib.request.Request('https://www.newspace.im/'+x['h'],headers={'User-Agent':'WelcomeToYourGalaxyMaps/1.0'}),timeout=40).read().decode('utf8','ignore')
        b=p[p.rfind('Entity name'):] if 'Entity name' in p else ''
        t=re.sub(r'[\s|]*\|[\s|]*','|',html.unescape(re.sub(r'<[^>]+>','|',b)))
        g=lambda k:(re.search(re.escape(k)+r'\|([^|]+)\|',t) or [0,''])[1]
        x.update(ent=g('Entity name'),one=g('Oneliner'),cc=g('Country'),est=g('Established'))
        ls=[u for u in re.findall(r'href="(https?://[^"]+)"',b[:b.find('Last modified')]) if not re.search(r'newspace\.im|nanosats|twitter|x\.com|linkedin|facebook|instagram|youtube|crunchbase|github|vimeo|wikipedia|google|t\.me|weibo|flickr',u)]
        x['web']=ls[0] if ls else ''
        x['status']=(re.search(r'(?i)constellation status\|([^|]+)',re.sub(r'[\s|]*\|[\s|]*','|',html.unescape(re.sub(r'<[^>]+>','|',p)))) or [0,''])[1]
    except Exception as e: x['err']=str(e)[:60]
    time.sleep(1)
    if i%60==0: json.dump(R,open('nsi.json','w'),ensure_ascii=False); print(i,x.get('ent'),x.get('cc'),x.get('web'),x.get('status'),flush=True)
json.dump(R,open('nsi.json','w'),ensure_ascii=False); print('done',sum(bool(x.get('web')) for x in R))
