from common import *
import zipfile,io
from multiprocessing import Pool
ST={v:k for k,v in {'AL':'Alabama','AK':'Alaska','AZ':'Arizona','AR':'Arkansas','CA':'California','CO':'Colorado','CT':'Connecticut','DE':'Delaware','DC':'District of Columbia','FL':'Florida','GA':'Georgia','HI':'Hawaii','ID':'Idaho','IL':'Illinois','IN':'Indiana','IA':'Iowa','KS':'Kansas','KY':'Kentucky','LA':'Louisiana','ME':'Maine','MD':'Maryland','MA':'Massachusetts','MI':'Michigan','MN':'Minnesota','MS':'Mississippi','MO':'Missouri','MT':'Montana','NE':'Nebraska','NV':'Nevada','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NY':'New York','NC':'North Carolina','ND':'North Dakota','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island','SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VT':'Vermont','VA':'Virginia','WA':'Washington','WV':'West Virginia','WI':'Wisconsin','WY':'Wyoming','PR':'Puerto Rico'}.items()}
A,B,P=index(lambda r:r['cc']=='US' and r.get('w'))
stt=[ST.get((r.get('w') or {}).get('hq') or r.get('st') or '',r.get('st') or '') for r in R]
def test(n,sts,val,out,src):
    if pre(n) not in P: return
    a=k1(n); hit=[(i,1) for i in A.get(a,())] or [(i,2) for i in B.get(k2(n),())]
    for i,l in hit:
        if stt[i] and stt[i] in sts: out.append((i,l,src,n,val))
def job(f):
    out=[]
    if f.endswith('.csv'):
        with open(f,encoding='latin-1') as h:
            rd=csv.reader(h); H=next(rd); a,b,c,j=[H.index(x) for x in ('BorrowerName','BorrowerState','ProjectState','JobsReported')]
            for x in rd:
                if len(x)>j and x[j]: test(x[a],(x[b],x[c]),int(float(x[j])),out,'PPP')
    else:
        z=zipfile.ZipFile(f); n=[y for y in z.namelist() if y.lower().endswith('.csv')][0]; sf='sf' in f
        rd=csv.reader(io.TextIOWrapper(z.open(n),encoding='latin-1')); H=next(rd)
        cs=('SF_SPONSOR_NAME','SF_SPONS_US_STATE','SF_SPONS_LOC_US_STATE','SF_TOT_ACT_PARTCP_BOY_CNT') if sf else ('SPONSOR_DFE_NAME','SPONS_DFE_MAIL_US_STATE','SPONS_DFE_LOC_US_STATE','TOT_ACTIVE_PARTCP_CNT')
        a,b,c,j=[H.index(x) for x in cs]
        for x in rd:
            if len(x)>j and x[j] and x[j].isdigit() and int(x[j])>0: test(x[a],(x[b],x[c]),int(x[j]),out,'5500')
    return out
if __name__=='__main__':
    fs=['f5500.zip','f5500sf.zip','ppp_big.csv']+[f'ppp_{i}.csv' for i in range(1,13)]
    with Pool(2) as p: o=[y for x in p.imap_unordered(job,fs) for y in x]
    json.dump(o,open('us_m.json','w'))
    need={i for i,r in enumerate(R) if r.get('w') and r['cc']=='US' and not r.get('z')}
    g={y[0] for y in o}; print(len(o),len(g),'need',len(need),'found',len(need&g),'exact',len(need&{y[0] for y in o if y[1]==1}))
