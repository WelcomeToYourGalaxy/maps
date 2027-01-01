from common import *
import openpyxl
A,B,P=index(lambda r:r['cc']=='AU'); M=collections.defaultdict(list)
w=openpyxl.load_workbook('wgea.xlsx',read_only=True)
def h(n): return [(i,1) for i in A.get(k1(n),())] or [(i,2) for i in B.get(k2(n),()) if len(base(cl(n)).split())>1]
for s,nc,vc in (('2. Employers ',0,5),('3. Corporate groups ',0,2),('4. Corporate group info ',3,6)):
    ws=[x for x in w if x.title.strip()==s.strip()][0]
    for r in ws.iter_rows(values_only=True,min_row=5):
        if r[nc] and r[vc]:
            for i,l in h(str(r[nc])): M[i].append((l,s[:1],r[nc],r[vc]))
need={i for i,r in enumerate(R) if r['cc']=='AU' and not r.get('z')}
json.dump(M,open('au_m.json','w')); print(len(M),len(need&set(M)),len(need),collections.Counter(str(x[3]) for v in M.values() for x in v if x[1]!='4'))
import random; random.seed(1); print([R[i]['n'] for i in random.sample(sorted(need-set(M)),90)]); print([(R[i]['n'],M[i][0]) for i in random.sample(sorted(need&set(M)),25)])
