"""Round eighty: writes mvaudit/E.txt, the changes marked d (doubtful) in data/mvkind.js, with their notes, for a second reading.
Some are x when read closely (no such change happened); some are ordinary after all. Decisions go in mvaudit/decisions.py as
E_X, E_S, E_O, E_L and E_OK (back to ordinary), by line number in E.txt. Written once: do not regenerate without re-keying."""
import json,re,glob
K=json.loads(re.search(r'WI\.mvkind = (\{.*\});',open('data/mvkind.js').read(),re.S).group(1))
B=json.load(open('borders.json'));N=B['names']
W={}
for f in glob.glob('data/moves*.js'):
    for m in re.finditer(r'^"(-?\d+\|[^"]*)"\s*:\s*"((?:[^"\\]|\\.)*)"',open(f).read(),re.M):W[m.group(1)]=m.group(2)
ks=[f"{m[0]}|{N[m[1]]}|{N[m[2]]}" for m in sorted(B['moves'],key=lambda m:m[0])]
ks=[k for k in ks if K.get(k)=='d']
open('mvaudit/E.txt','w').write(''.join(f"{i} {k} :: {W.get(k,'')}\n" for i,k in enumerate(ks)))
print(len(ks))
