import re,html,json,os,sys
import os
RAW=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','raw')
idx=json.load(open(RAW+'/wpb_index.json'))
def clean(seg):
    seg=re.sub(r'<script.*?</script>','',seg,flags=re.S)
    seg=re.sub(r'<style.*?</style>','',seg,flags=re.S)
    txt=re.sub(r'<[^>]+>','|',seg); txt=html.unescape(re.sub(r'\s+',' ',txt)); txt=re.sub(r'(\|\s*)+','|',txt)
    return [x.strip() for x in txt.split('|')]
def num(s):
    s=s.replace('c.','').replace('%','').replace(',','').strip()
    try: return float(s)
    except: return None
LABELS={'Prison population total (including pre-trial detainees / remand prisoners)':'total',
'Prison population rate (per 100,000 of national population)':'rate',
'Pre-trial detainees / remand prisoners (percentage of prison population)':'pre',
'Female prisoners (percentage of prison population)':'fem',
'Juveniles / minors / young prisoners incl. definition (percentage of prison population)':'juv',
'Foreign prisoners (percentage of prison population)':'for',
'Number of establishments / institutions':'est',
'Official capacity of prison system':'cap',
'Occupancy level (based on official capacity)':'occ'}
INFO={'Ministry responsible':'min','Prison administration':'adm','Contact address':'addr','Website':'web','Head of prison administration':'head','Telephone':'tel'}
out={}
for iso2,slug,name in idx:
    fn=f'{RAW}/wpbc/{slug}.html'
    if not os.path.exists(fn): continue
    t=open(fn,encoding='utf-8',errors='replace').read()
    i=t.find('Ministry responsible')
    if i<0: i=t.find('Prison population data')
    if i<0: print('NOSTRUCT',slug,len(t)); continue
    P=clean(t[max(0,i-200):])
    d={'iso2':iso2,'slug':slug,'name':name}
    allkeys=list(LABELS)+list(INFO)+['Prison population data','Prison population trend','Country']
    j=0
    while j<len(P):
        p=P[j]
        if p=='Prison population trend': break
        if p in INFO:
            vals=[]
            k=j+1
            while k<len(P) and P[k] not in allkeys and P[k]!='Prison population trend': 
                if P[k]: vals.append(P[k])
                k+=1
            d[INFO[p]]=vals; j=k; continue
        if p in LABELS:
            vals=[]
            k=j+1
            while k<len(P) and P[k] not in allkeys and P[k]!='Prison population trend':
                if P[k]: vals.append(P[k])
                k+=1
            circa=False
            if vals and vals[0] in('Circa','Estimate'): circa=True; vals=vals[1:]
            v=num(vals[0]) if vals else None
            if vals and vals[0].startswith('c.'): circa=True
            d[LABELS[p]]={'v':v,'c':circa,'raw':vals[0] if vals else None,'note':' '.join(vals[1:]).strip()}
            j=k; continue
        j+=1
    # trend
    try:
        k=P.index('Prison population trend')
        tr=[]
        q=k+1
        while q<len(P) and P[q] in('Year','Prison population total','Prison population rate',''): q+=1
        while q+2<len(P) and re.fullmatch(r'(19|20)\d\d',P[q]):
            tr.append([int(P[q]),num(P[q+1]),num(P[q+2])]); q+=3
        d['trend']=tr
    except ValueError: d['trend']=[]
    # pretrial trend: years then numbers, percentages, rates
    def block(title):
        try:
            k=[n for n,x in enumerate(P) if x.startswith(title)][-1]
        except IndexError: return []
        seq=[]; q=k+1
        while q<len(P) and not re.fullmatch(r'(19|20)\d\d',P[q]): 
            q+=1
            if q-k>40: return []
        yrs=[]
        while q<len(P) and re.fullmatch(r'(19|20)\d\d',P[q]): yrs.append(int(P[q])); q+=1
        vals=[]
        while q<len(P) and len(vals)<3*len(yrs) and re.fullmatch(r'(c\. ?)?[\d,\.]+%?',P[q]): vals.append(P[q]); q+=1
        n=len(yrs)
        res=[[y,num(vals[i]) if i<len(vals) else None,num(vals[n+i]) if n+i<len(vals) else None,num(vals[2*n+i]) if 2*n+i<len(vals) else None] for i,y in enumerate(yrs)]
        # final row (latest)
        if q+3<len(P) and re.fullmatch(r'(19|20)\d\d',P[q]):
            res.append([int(P[q]),num(P[q+1]),num(P[q+2]),num(P[q+3])])
        return res
    d['pretrend']=block('pre-trial/remand')
    out[slug]=d
json.dump(out,open(RAW+'/../wpb.json','w'),ensure_ascii=False,indent=0)
print(len(out))
for k in ():
    if k in out: 
        x=out[k]; print(k,{a:(x[a] if a in('min','adm','addr','head','web') else (x[a]['raw'],x[a]['note'][:70]) if isinstance(x.get(a),dict) else None) for a in ('min','adm','addr','head','total','rate','pre','occ','cap','for')}); print(x['trend'][:3],x['trend'][-2:],x['pretrend'])
