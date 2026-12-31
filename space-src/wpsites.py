import json,re,html,sys
R=sys.argv[1]+'/'   # folder holding wp_List_of_spaceports.json, the parse API's wikitext of 'List of rocket launch sites'
t=json.load(open(R+'wp_List_of_spaceports.json'))['parse']['wikitext']['*']
def clean(s):
    s=re.sub(r'<ref[^>]*/>','',s); s=re.sub(r'<ref.*?</ref>','',s,flags=re.S); s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    s=re.sub(r'\{\{[Ff]lag[^|}]*\|([^|}]*)[^}]*\}\}',r'\1',s); s=re.sub(r'\{\{[Ii]ll\|([^|}]*)\|[^}]*?lt=([^|}]*)[^}]*\}\}',r'\2',s); s=re.sub(r'\{\{[Ii]ll\|([^|}]*)[^}]*\}\}',r'\1',s)
    s=re.sub(r'\{\{(?:[Cc]onvert|cvt)\|([^|}]*)\|([^|}]*)[^}]*\}\}',r'\1 \2',s); s=re.sub(r'\{\{[^{}]*\}\}','',s); s=re.sub(r'\{\{[^{}]*\}\}','',s)
    s=re.sub(r'\[\[(?:File|Image):[^\]]*\]\]','',s); s=re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]',r'\1',s); s=re.sub(r'\[\[([^\]]*)\]\]',r'\1',s); s=re.sub(r'\[https?://\S+ ([^\]]*)\]',r'\1',s)
    s=re.sub(r"'{2,}",'',s); s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(s).replace('\xa0',' '); return re.sub(r'\s+',' ',s).strip(' ,')
def coord(s):
    m=re.search(r'\{\{[Cc]oord\s*\|([^}]*)\}\}',s)
    if not m: return None
    p=[x.strip() for x in m.group(1).split('|')]; nums=[];out=[]
    for x in p:
        if x in 'NSEW' and x: 
            v=sum(n/60**i for i,n in enumerate(nums)); out.append(-v if x in 'SW' else v); nums=[]
        else:
            try: nums.append(float(x))
            except ValueError: break
    if len(out)<2 and len(nums)>=2: out=nums[:2]
    return [round(out[0],5),round(out[1],5)] if len(out)==2 else None
rows=[]; bul=[]; sec=''
secs=[(m.start(),m.group(2).strip()) for m in re.finditer(r'^(=+)([^=]+)\1\s*$',t,flags=re.M)]
for i,(a,n) in enumerate(secs):
    b=secs[i+1][0] if i+1<len(secs) else len(t); body=t[a:b]
    if n in('See also','References','External links') or 'pecification' in n or n=='Sorting order': continue
    body2=re.sub(r'<ref[^>]*/>','',body); body2=re.sub(r'<ref.*?</ref>','',body2,flags=re.S)
    for tab in re.findall(r'\{\|.*?\n\|\}',body2,flags=re.S):
        for r in re.split(r'\n\|-[^\n]*',tab)[1:]:
            r=re.sub(r'\n\|\}$','',r); cells=re.split(r'\n\||\|\|',r)[1:]
            cc=[]
            for c in cells:
                m=re.match(r'^\s*(?:align|style|width|data-sort|rowspan|colspan|class)[^|\[{]*\|(?!\|)(.*)$',c,flags=re.S); cc.append(m.group(1) if m else c)
            if len(cc)<4: 
                if clean(r): print('SHORT',n,clean(r)[:150])
                continue
            links=re.findall(r'\[\[([^\]|#]*)',cc[1]); bold="'''" in cc[1]
            rows.append(dict(sec=n,country=clean(cc[0]),n=clean(cc[1]),ll=coord(cc[2]) or coord(r),dates=clean(cc[3]),num=clean(cc[4]) if len(cc)>4 else '',mass=clean(cc[5]) if len(cc)>5 else '',alt=clean(cc[6]) if len(cc)>6 else '',note=clean(cc[7]) if len(cc)>7 else '',links=links,bold=bold))
    nt=re.sub(r'\{\|.*?\n\|\}','',body2,flags=re.S)
    for l in re.findall(r'^\*+\s*(.+)$',nt,flags=re.M): bul.append(dict(sec=n,n=clean(l),links=re.findall(r'\[\[([^\]|#]*)',l),ll=coord(l)))
json.dump(dict(rows=rows,bul=bul),open(R+'wp.json','w'),ensure_ascii=False)
print(len(rows),sum(r['ll'] is None for r in rows),len(bul),sum(b['ll'] is None for b in bul))
for r in rows: print(r['country'],'|',r['n'],'|',r['ll'],'|',r['dates'],'|',r['num'],'|',r['alt'],'|',r['note'][:60],'|','B' if r['bold'] else '')
for r in bul: print('*',r['sec'][:14],'|',r['n'][:140],'|',r['ll'],'|',r['links'][:3])
