import json,re,html,time,os,urllib.request
R=json.load(open('nsi.json'))
for i,x in enumerate(R):
    f='nsip/%d.html'%i
    if not os.path.exists(f):
        try: open(f,'w').write(urllib.request.urlopen(urllib.request.Request('https://www.newspace.im/'+x['h'],headers={'User-Agent':'WelcomeToYourGalaxyMaps/1.0'}),timeout=40).read().decode('utf8','ignore'))
        except Exception as e: print(x['n'],str(e)[:50],flush=True)
        time.sleep(1)
    if not os.path.exists(f): continue
    p=open(f).read(); tb={}
    for a,b in re.findall(r'<th[^>]*>\s*(?:<b>)?([^<]+?)(?:</b>)?\s*</th>\s*<td[^>]*>(.*?)</td>',p,flags=re.S):
        tb.setdefault(a.strip(),b)
    cl=lambda c: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',c or ''))).strip()
    us=[u for u in re.findall(r'href="(https?://[^"]+)"',' '.join(tb.values())) if not re.search(r'newspace\.im|nanosats|twitter|//x\.com|linkedin|facebook|instagram|youtube|crunchbase|github|vimeo|wikipedia|wikiwand|google|t\.me|weibo|flickr|medium\.com|tiktok|reddit',u)]
    x.update(cc=cl(tb.get('Country')),ent=cl(tb.get('Entity name')) or x.get('ent',''),one=cl(tb.get('Oneliner'))[:300],est=cl(tb.get('Established')),status=cl(tb.get('Constellation status') or tb.get('Status')),web=us[0] if us else '',keys=list(tb)[:20])
json.dump(R,open('nsi.json','w'),ensure_ascii=False); print('done',sum(bool(x.get('cc')) for x in R),sum(bool(x.get('web')) for x in R))
