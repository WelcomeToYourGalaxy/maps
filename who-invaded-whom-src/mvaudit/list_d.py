"""Round seventy-eight: writes mvaudit/D.txt, the unclassified back-and-forth pairs: a change and its return between the same two
states within 40 years, centres within 400 km, areas within a factor of two. One line per change; the two lines of a pair follow
each other. For reading by hand (decisions in mvaudit/decisions.py, D_X, D_O, D_L, D_D by line number)."""
import json,re,glob,math
K=json.loads(re.search(r'WI\.mvkind = (\{.*\});',open('data/mvkind.js').read(),re.S).group(1))
B=json.load(open('borders.json'));N=B['names']
W={}
for f in glob.glob('data/moves*.js'):
    for m in re.finditer(r'^"(-?\d+\|[^"]*)"\s*:\s*"((?:[^"\\]|\\.)*)"',open(f).read(),re.M):W[m.group(1)]=m.group(2)
def key(m):return f"{m[0]}|{N[m[1]]}|{N[m[2]]}"
def dist(a,b):
    p=math.radians;x=(p(b[3])-p(a[3]))*math.cos(p((a[4]+b[4])/2));y=p(b[4])-p(a[4]);return 6371*math.hypot(x,y)
M=sorted(B['moves'],key=lambda m:m[0]);used=set();out=[]
for i,a in enumerate(M):
    if i in used or key(a) in K:continue
    for j in range(i+1,len(M)):
        b=M[j]
        if b[0]-a[0]>40:break
        if j in used or key(b) in K or b[0]==a[0]:continue
        if b[1]==a[2] and b[2]==a[1] and dist(a,b)<400 and 0.5<=b[5]/max(a[5],1)<=2:
            used|={i,j};out+=[a,b];break
open('mvaudit/D.txt','w').write(''.join(f"{i} {key(m)} {m[5]} :: {W.get(key(m),'')}\n" for i,m in enumerate(out)))
print(len(out))
