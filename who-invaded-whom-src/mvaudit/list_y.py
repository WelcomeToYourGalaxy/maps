"""Round seventy-nine: writes mvaudit/Y.txt, the border changes whose note says the border data's year is early or late, with the
years the note names, for reading by hand. The right year for each goes in mvaudit/years.py (Y = {line number: year})."""
import json,re,glob
B=json.load(open('borders.json'));N=B['names']
order=[f"{m[0]}|{N[m[1]]}|{N[m[2]]}" for m in sorted(B['moves'],key=lambda m:m[0])]
W={}
for f in glob.glob('data/moves*.js'):
    for m in re.finditer(r'^"(-?\d+\|[^"]*)"\s*:\s*"((?:[^"\\]|\\.)*)"',open(f).read(),re.M):W[m.group(1)]=m.group(2)
rx=r"(data|record)('s)? (dates?|date of|shows it|draws (it|the change)|marks it)|date[^.]{0,25}(early|late)|years? (early|late|too)"
ks=[k for k in order if k in W and re.search(rx,W[k])]
open('mvaudit/Y.txt','w').write(''.join(f"{i} {k} :: {W[k]}\n" for i,k in enumerate(ks)))
print(len(ks))
