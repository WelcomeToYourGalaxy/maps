import re,html
def clean(x):
    x=re.sub(r'(?s)<ref[^>]*/>','',x); x=re.sub(r'(?s)<ref.*?</ref>','',x); x=re.sub(r'(?s)<!--.*?-->','',x)
    x=re.sub(r'\[\[(?:File|Image):[^\]]*?\|(Yes|No|[^|\]]*)\]\]',lambda m:'['+m.group(1)+'] ',x)
    x=re.sub(r'\{\{#invoke:flag\|[^|}]*\|([^}|]*)[^}]*\}\}','',x)
    x=re.sub(r'\{\{(?:flagicon|flag icon|flagdeco)[^}]*\}\}','',x,flags=re.I)
    x=re.sub(r'\{\{(?:flag|flagcountry|flagu|Flag)\|([^}|]*)[^}]*\}\}',r'\1',x)
    x=re.sub(r'\{\{([A-Z]{3})\}\}',r'@\1',x)
    for _ in range(4): x=re.sub(r'\{\{(?:yes|no|partial|maybe|n/a|unofficial2?|depends|dunno|Table cell templates|nowrap|small|smaller|abbr|abbrlink|sort)\|?([^{}]*)\}\}',lambda m:m.group(1).split('|')[-1] or '',x,flags=re.I)
    x=re.sub(r'\{\{(efn|refn|cn|citation|main|hs|sfn|update|better|as of|dubious|clarify)[^{}]*(\{\{[^{}]*\}\}[^{}]*)*\}\}','',x,flags=re.I)
    x=re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]',r'\1',x); x=re.sub(r'\[\[([^\]]*)\]\]',r'\1',x); x=re.sub(r'\[https?:\S+ ([^\]]*)\]',r'\1',x)
    x=re.sub(r"'''?",'',x); x=re.sub(r'<br\s*/?>',' ; ',x); x=re.sub(r'<[^>]+>','',x); return re.sub(r'\s+',' ',html.unescape(x)).strip()
def tables(t):
    out=[];st=[]
    for m in re.finditer(r'(?m)^[:*]*\{\||^\|\}',t):
        if m.group().endswith('{|'): st.append(m.start())
        elif st:
            s=st.pop()
            if not st: out.append(t[s:m.end()])
    return out
def rows(tb):
    tb=re.sub(r'(?s)<ref[^>]*/>','',tb); tb=re.sub(r'(?s)<ref.*?</ref>','',tb); tb=re.sub(r'(?s)<!--.*?-->','',tb)
    R=[]
    for r in re.split(r'(?m)^\|-.*$',tb)[1:]:
        cells=[];cur=None
        for line in r.split('\n'):
            if re.match(r'^[|!](?!\})',line):
                parts=re.split(r'\|\||!!',line[1:])
                for p in parts:
                    q=re.match(r'^\s*((?:[\w-]+\s*=\s*(?:"[^"]*"|[^\s|"]+)\s*)+)\|(?!\|)(.*)$',p,re.S)
                    cells.append([q.group(1) if q else '',q.group(2) if q else p])
            elif cells: cells[-1][1]+='\n'+line
        if cells: R.append([(a,clean(c)) for a,c in cells])
    return R
