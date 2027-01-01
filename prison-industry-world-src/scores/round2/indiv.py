from common import *
fn={l.strip().lower() for f in('names/male.txt','names/female.txt') for l in open(f)}
fn|=set('guylaine gaetan gilles lyle doug isabelle louise michel nicole yvon jean pierre andre francois marc luc yves rene serge normand real denis claude jacques helene sylvie chantal nathalie johanne lise manon france ginette diane josee stephane benoit mathieu martin eric alain daniel guy richard robert raymond roger roland marcel lucien rejean jocelyn jocelyne monique murielle danielle martine francine carole line lynn wendy marjorie brent brad greg rob jim bob joe tom ken don ron dan dave mike steve tim jeff chris matt nick tony larry terry jerry barry garry gerry randy rusty ernie eddie harvey norman stan vern wayne dwayne darrell daryl glen glenn keith kevin kirk kyle lance lloyd lorne murray neil nigel reg rick russ sheldon trevor wilfred camille gerard gisele jaylene'.split())
amb=set('grant mark bill frank rich art dale chase rose dawn summer april may june iris ivy lily sandy rocky scotty page robin jay ray max ruby pearl star sterling cliff glen heath forest brook victoria charlotte florence regina carol joy hope faith grace angel christian'.split())
ck_co=re.compile(r'\b(INC|LTD|LIMITED|LTEE|CORP|CORPORATION|CO|COMPANY|LLP|LP|ULC|ENR|SENC|SEC|SOCIETY|ASSOCIATION|CENTRE|CENTER|GROUP|GROUPE|SERVICES?|CONSULTING|CONSULTANTS?|AND|ET|DE|OF|THE|LES|LA|LE|DU|DES|FOR|SYSTEMS?|SOLUTIONS|PROFESSIONAL|CANADA|MART|TIMBER|TIMBR|AUTOBODY|MAISON|SEEDS|EMTECH|TRADUCTIONS|ARCHITECTE|EBENISTE|MOTORS|COLLEGE|UNIVERSITY|CHURCH|HOUSE|HOTEL|INN)\b|[&\d/]')
cnt=collections.Counter()
for r in R:
    if r['cc']=='CA' and ck_co.search(r['n'].upper()):
        for t in set(re.findall(r'[a-z]+',r['n'].lower())): cnt[t]+=1
out={}
for i,r in enumerate(R):
    if r['cc']!='CA' or r.get('w') or r.get('nC') is None: continue
    N=re.sub(r"[.,]",' ',r['n'].upper())
    dr=bool(re.search(r'\b(DR|DRE|MD|PHD|PSYD)\b',N))
    M=re.sub(r'\b(DR|DRE|MD|PHD|PSYD|MR|MRS|MS|MISS|REV|JR|SR|RN|FRCPC|FRCP|CCFP|DDS|DMD|ELDER|FATHER|IMAM|RABBI)\b',' ',N)
    pc=bool(re.search(r'\bPROF(ESSIONAL)?\s+(MEDICAL\s+|DENTAL\s+|MEDICINE\s+)?CORP(ORATION)?\b|\bMEDICINE PROF|\bPROF CORP',N))
    if pc: out[i]='pc'; continue
    if ck_co.search(M): 
        if dr and re.search(r'\b(INC|LTD|CORP|CORPORATION|LTEE|LIMITED)\b',N) and len(M.split())<=5 and not re.search(r'ASSOC|CLINIC|GROUP|PARTNER|CENTRE|CENTER|\bAND\b|&|SERVICES',N): out[i]='pc'
        continue
    t=[x.lower() for x in re.findall(r"[A-ZÀ-Ý][A-ZÀ-Ý'’-]*",M)]
    full=[x for x in t if len(x)>1]
    if not 2<=len(full)<=3 or len(t)>4: continue
    f=[x for x in full if x in fn or (x.split('-')[0] in fn and '-' in x)]
    if not f: 
        if dr: out[i]='dr'
        continue
    o=[x for x in full if x not in f]
    strong=[x for x in f if x not in amb]
    if any(cnt[x]>=6 for x in o) and not dr: continue
    if not strong and not dr: continue
    out[i]='dr' if dr else 'p'
if __name__=='__main__':
    json.dump(out,open('indiv.json','w')); print(len(out),collections.Counter(out.values())); import random; random.seed(4)
    print([R[i]['n'] for i in random.sample([i for i in out if out[i]=='p'],5)]); print([R[i]['n'] for i in random.sample([i for i in out if out[i]!='p'],50)])
