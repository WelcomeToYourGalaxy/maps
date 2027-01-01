import json,re,html,csv,glob,os,warnings; warnings.filterwarnings('ignore')
import pandas as pd, country_converter as coco, logging
logging.getLogger('country_converter').setLevel(logging.CRITICAL)
from wt import *
CC=coco.CountryConverter()
FIX={'Kosovo':'XKX','Micronesia':'FSM','Republic-congo':'COG','Democratic-republic-congo':'COD','Turkiye':'TUR','St-kitts-and-nevis':'KNA','Sao-tome-and-principe':'STP'}
cache={}
def iso(n):
    n=n.strip()
    if n in FIX: return FIX[n]
    if n in cache: return cache[n]
    r=CC.convert(n,to='ISO3',not_found=None); r=r if isinstance(r,str) and len(r)==3 and r.isupper() else None; cache[n]=r; return r
W={}
def put(i,k,v): W.setdefault(i,{})[k]=v
miss={}
def M(src,n): miss.setdefault(src,[]).append(n[:30])
def raw(n): return open('wp_%s.txt'%n,encoding='utf-8').read()
# age of criminal responsibility
for r in rows(tables(raw('Age_of_criminal_responsibility'))[0])[1:]:
    c=[x for a,x in r]
    if len(c)<3: continue
    i=iso(re.sub(r'\(.*','',c[0]))
    if not i: M('age',c[0]); continue
    a=re.match(r'\s*(\d+)',c[1]); b=re.match(r'\s*(\d+)',c[2]); none=not a and bool(re.search(r'(?i)none|0|no min',c[1]))
    lo=int(a.group(1)) if a else (int(b.group(1)) if b else None)
    if 'age' not in W.get(i,{}): put(i,'age',dict(lo=lo,full=int(b.group(1)) if b else None,note=c[4] if len(c)>4 else (c[3] if len(c)>3 else ''),raw=c[1]))
# same-sex acts
for c in ('Africa','the_Americas','Asia','Europe','Oceania'):
    for t in tables(raw('LGBTQ_rights_in_'+c)):
        R=rows(t)
        if not any('exual activity' in x for r in R[:2] for a,x in r): continue
        for r in R:
            x=[y for a,y in r]
            if len(x)<2 or 'rights in' in x[0]: continue
            nm=re.sub(r'[;(].*','',x[0]).strip(); i=iso(nm)
            if not i: M('lgbt',nm); continue
            if i not in W or 'gay' not in W[i]: put(i,'gay',x[1][:420])
# abortion
for t in tables(raw('Abortion_law')):
    R=rows(t)
    if not any('On request' in x for a,x in R[0]): continue
    for r in R[1:]:
        x=[y for a,y in r]
        if len(x)<7: continue
        nm=re.search(r'\*\*?p?\w*\|([^|}]+)',x[0]); nm=nm.group(1) if nm else re.sub(r'[\]\[{}]','',x[0]); i=iso(nm)
        if not i: M('abort',nm); continue
        put(i,'abort',x[1:7])
# cannabis
for r in rows(tables(raw('Legality_of_cannabis'))[0])[1:]:
    x=[y for a,y in r]
    if len(x)<3: continue
    i=iso(x[0])
    if not i: M('can',x[0]); continue
    put(i,'can',[x[1][:80],x[2][:80],(x[3] if len(x)>3 else '')[:600]])
# life imprisonment
for r in rows(tables(raw('Template:Life_imprisonment_overview'))[0]):
    x=[y for a,y in r]
    if len(x)<6 or x[0].startswith('Juris'): continue
    i=x[0][1:4] if x[0].startswith('@') else iso(x[0])
    if not i: M('life',x[0]); continue
    put(i,'life',dict(life=x[1],maxdef=x[2],indef=x[3],parole=x[4],mand=x[5][:160],u18=x[7][:160] if len(x)>7 else ''))
# constitutions
d=pd.read_csv('cnc/ccpcnc_v5/ccpcnc/ccpcnc_v5_small.csv',encoding='latin-1',low_memory=False); l=d[d.year==d.year.max()]
keep='systyear judcrts_4 judind supnom_1 supnom_2 supnom_3 supnom_4 supnom_5 supnom_6 supnom_7 supnom_90 supnom_98 supap_1 supap_2 supap_3 supap_4 supap_5 supap_6 supap_7 supap_90 supap_98 supterm suptermn jrem jremcon_1 jremcon_2 jremcon_90 jremcon_98 jremap_1 jremap_2 jremap_3 jremap_4 jremap_5 jremap_6 votelim_2 votelim_90 voteres jc jury excrim prerel habcorp cappun corppun falseimp speedtri pubtri presinoc miranda couns counscos debtors slave torture cruelty'.split()
for _,r in l.iterrows():
    i=iso(str(r.country))
    if not i: M('ccp',str(r.country)); continue
    if pd.isna(r.presinoc) and pd.isna(r.habcorp): continue
    put(i,'ccp',{k:(None if pd.isna(r[k]) else int(r[k]) if isinstance(r[k],(int,float)) else r[k]) for k in keep if k in r})
inf={x['id']:x for x in json.load(open('cons.json')) if x.get('in_force')}
TX=json.load(open('context.json')); CT=json.load(open('contopic.json'))
for k,x in inf.items():
    i=iso(x['country_id'].replace('_',' ')) or iso(x['country'])
    if not i: M('con',x['country']); continue
    put(i,'con',dict(id=k,title=x['title_long'],upd=x['year_to'],t=[a for a in CT if k in CT[a]]))
# V-Dem
v=pd.read_csv('vd.csv')
for _,r in v.iterrows():
    i={'PSG':'PSE','PSE':'PSE','XKX':'XKX','SML':None,'ZZB':None}.get(r.country_text_id,r.country_text_id)
    if r.country_name=='Palestine/Gaza': continue
    if r.country_name=='Palestine/West Bank': i='PSE'
    if i: put(i,'vd',{k[2:-4]:int(r[k]) for k in v.columns if k.endswith('_ord') and not pd.isna(r[k])})
# corporal punishment
for f in glob.glob('ecp/*.html'):
    k=os.path.basename(f)[:-5]; i=iso(k.replace('-',' '))
    t=open(f,encoding='utf-8').read(); t=re.sub(r'(?s)<(script|style).*?</\1>','',t); t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
    if not i: M('ecp',k); continue
    o={}
    z=t[t.find('Current legality'):] if 'Current legality' in t else t
    for a,b in (('sent','Sentence for crime'),('pen','Penal institutions')):
        p=[m.end() for m in re.finditer(b+r'(?= [A-Z])',z)]
        if p:
            x=z[p[0]:p[0]+2600]; x=re.split(r' (?:Penal institutions [A-Z]|Sentence for crime [A-Z]|Universal Periodic Review of|Recommendations by human rights|Prevalence/attitudinal|Alternative care settings|Day care|\[1\] )',x)[0]; o[a]=x.strip()
    put(i,'ecp',o)
# UN prison data
un={}
for x in csv.DictReader(open('un_prison-mortality.csv',encoding='utf-8-sig')):
    i=iso(x['Country']); 
    if not i: M('un',x['Country']); continue
    y=[(k,int(float(x[k]))) for k in map(str,range(2024,2015,-1)) if x.get(k) not in ('',None)]
    if y: un.setdefault(i,{}).setdefault('d:'+x['Category'],y)
for x in csv.DictReader(open('un_prison-held.csv',encoding='utf-8-sig')):
    i=iso(x['Country'])
    if not i or x['Unit of measurement']!='Counts' or x['Age']!='Total' : continue
    if x['Sex']!='Total' and not (x['Category']=='Total' and x['Sex']=='Female'): continue
    y=[(k,int(float(x[k]))) for k in map(str,range(2024,2016,-1)) if x.get(k) not in ('',None)]
    if y: un.setdefault(i,{})[x['Indicator']+'|'+x['Category']+('|F' if x['Sex']=='Female' else '')]=y
for i in un: put(i,'un',un[i])
for x in json.load(open('wbmig.json'))[1]:
    if x['value'] is not None and len(x['countryiso3code'])==3: W.setdefault(x['countryiso3code'],{})['mig']=[x['value'],x['date']]
# immigration detention
for f in glob.glob('gdp/*.html'):
    k=os.path.basename(f)[:-5]; i=iso(k.replace('-',' '))
    t=open(f,encoding='utf-8').read(); t=re.sub(r'(?s)<(script|style).*?</\1>','',t); t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
    if not i: M('gdp',k); continue
    o={}
    m=re.search(r'Maximum Length of Administrative Immigration Detention (.{0,60}?)(?= [A-Z][a-z]+ )',t); o['max']=m.group(1) if m else None
    m=re.search(r'LENGTH OF DETENTION (.{0,420})',t); o['len']=m.group(1) if m else None
    m=re.search(r'Maximum Length of Incarceration Grounds for Incarceration Maximum n. of Days Year (.{0,260}?)(?= Has the| Children| LENGTH)',t); o['crim']=m.group(1) if m else None
    put(i,'gdp',o)
# Freedom House
fh=json.load(open('fh.json')); q=['Is there an independent judiciary?','Does due process prevail in civil and criminal matters?','Is there protection from the illegitimate use of physical force and freedom from war and insurgencies?','Do laws, policies, and practices guarantee equal treatment of various segments of the population?','Personal Autonomy']
NOT={'abkhazia','crimea','indian-kashmir','northern-cyprus','pakistani-kashmir','south-ossetia','transnistria','tibet','somaliland','eastern-donbas','nagorno-karabakh','russian-occupied-territories-ukraine','gaza-strip','west-bank'}
FT={}
for k,r in fh.items():
    ed=2025
    if os.path.exists(f'fh24/{k}.html'):
        t=open(f'fh24/{k}.html',encoding='utf-8').read(); t=re.sub(r'(?s)<(script|style).*?</\1>','',t); t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
        p=[t.find(a) for a in q[:4]]; p.append(t.find(q[4],p[3])); ed=2024; s={}
        for n in range(4): s['F%d'%(n+1)]=re.sub(r'\s*(F\d|G) [\d.]+-4\.00 pts.*$| G\s*$','',re.sub(r'^\s*-?\d\.00 -?\d 4\.00 4 ','',t[p[n]+len(q[n]):p[n+1]])).strip()
    else: s={a:r[a][1] for a in r}
    FT[k]=dict(ed=ed,iso=None if k in NOT else iso(k.replace('-',' ')),score=[r[a][0] for a in ('F1','F2','F3','F4')],**s)
    if k not in NOT:
        i=FT[k]['iso']
        if i: put(i,'fh',FT[k]['score'])
        else: M('fh',k)
json.dump(FT,open('fhtext.json','w'),ensure_ascii=False,indent=0)
json.dump(W,open('world.json','w'),ensure_ascii=False)
ks={}
for i in W:
    for k in W[i]: ks[k]=ks.get(k,0)+1
print(ks); print(miss)
# ---- second pass
W={k:v for k,v in W.items()}
for f in glob.glob('ebl/*.html'):
    k=os.path.basename(f)[:-5]; i=iso(k.replace('-',' ').replace('morocco and western sahara','morocco'))
    t=open(f,encoding='utf-8').read(); t=re.sub(r'(?s)<(script|style|nav).*?</\1>','',t); t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
    m=re.search(r'Severity (.{3,40}?) Population',t); u=re.search(r'Last Updated \d+ \w+ (\d{4})',t); l=[x.strip() for x in open('ebl.txt') if x.strip().rstrip('/').endswith('/'+k)][0]
    if i: W[i]['bl']=[m.group(1),u.group(1) if u else None,l]
    else: print('ebl',k)
NUM={'twenty-four':24,'twenty four':24,'24':24,'thirty-six':36,'36':36,'forty-eight':48,'forty eight':48,'48':48,'seventy-two':72,'seventy two':72,'72':72,'ninety-six':96,'96':96,'twelve':12,'12':12}
for i in W:
    g=W[i].get('gdp')
    if g:
        m=re.match(r'Maximum Length of Administrative Immigration Detention (Yes|\d+) (\d{4})',g.get('len') or ''); g['mx']=[m.group(1),m.group(2)] if m else None
        c=re.findall(r'(Unauthori[sz]ed [a-z-]+|[A-Z][a-z ]+?) (\d{1,5} )?(\d{4})(?= |$)',g.get('crim') or ''); g['cr']=[[a,int(b) if b.strip() else 0,y] for a,b,y in c if a.startswith('Unauth')]
        g.pop('len',None); g.pop('crim',None)
    c=W[i].get('con')
    if c:
        t=TX[c['id']]; h=[]
        for m in re.finditer(r'(?i)\b(twenty[- ]four|24|thirty[- ]six|36|forty[- ]eight|48|seventy[- ]two|72|ninety[- ]six|96|twelve|12)\b[^.\n]{0,14}hours?',t):
            a=t[max(0,m.start()-350):m.end()+250]
            if re.search(r'(?i)arrest|detain|detention|custody|depriv\w+ of (his|their|her|personal)? ?(liberty|freedom)',a) and re.search(r'(?i)judge|court|judicial|magistrate|released|procurator|prosecutor',a) and not re.search(r'(?i)parliament|assembly (shall|must)|state of (emergency|siege)',a): h.append([NUM[m.group(1).lower()],re.sub(r'\s+',' ',t[max(0,m.start()-260):m.end()+120])])
        c['h']=h[:3]
        l=[x for x in re.split(r'\n|(?<=[.;])\s',t) if re.search(r'(?i)(forced|compulsory|hard) labou?r|labou?r (required|ordinarily|exacted)|work or service required|forced work|obligatory work',x) and re.search(r'(?i)sentence|convict|prisoner|in detention|lawful(ly)? (detain|detention)|conviction|criminal|penal',x) and not re.search(r'(?i)communist|deport',x)]
        c['lab']=l[0][:300] if l else None
json.dump(W,open('world.json','w'),ensure_ascii=False)
print('Yes:',sorted(i for i in W if (W[i].get('gdp') or {}).get('mx') and W[i]['gdp']['mx'][0]=='Yes'))
print('hours',sum(1 for i in W if (W[i].get('con') or {}).get('h')),'lab',sum(1 for i in W if (W[i].get('con') or {}).get('lab')))
for i in sorted(W):
    h=(W[i].get('con') or {}).get('h')
    if h: print(i,[x[0] for x in h],'|',h[0][1][120:400])
