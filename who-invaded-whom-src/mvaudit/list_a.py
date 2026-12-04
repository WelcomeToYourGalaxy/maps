"""Round seventy-seven: writes mvaudit/A.txt, the unclassified changes into a state new in the border data whose outline covers
40 to 70 per cent of its predecessor's (iou 0.4 to 0.7), with each note, for reading by hand."""
import json,re,glob
A=json.load(open('mvaudit/audit.json'))
K=json.loads(re.search(r'WI\.mvkind = (\{.*\});',open('data/mvkind.js').read(),re.S).group(1))
B=json.load(open('borders.json'));N=B['names']
ar={f"{m[0]}|{N[m[1]]}|{N[m[2]]}":m[5] for m in B['moves']}
W={}
for f in glob.glob('data/moves*.js'):
    for m in re.finditer(r'^"(-?\d+\|[^"]*)"\s*:\s*"((?:[^"\\]|\\.)*)"',open(f).read(),re.M):W[m.group(1)]=m.group(2)
ks=[k for k,v in A.items() if 0.4<=v['iou']<0.7 and k not in K]
ks.sort(key=lambda k:int(k.split('|')[0]))
open('mvaudit/A.txt','w').write(''.join(f"{i} {k} {A[k]['iou']} {ar[k]} :: {W.get(k,'')}\n" for i,k in enumerate(ks)))
print(len(ks))
