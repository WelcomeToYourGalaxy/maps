"""Round eighty-six. Screens the border changes that have no hand decision yet on the words of their own notes, for the five
shapes that the hand reading of A to F showed produce false changes. Writes mvaudit/G2.txt. Safe to run again: it only lists.
The decisions themselves are in decisions.py as G_X, G_D, G_S and G_L, keyed by the change, not by line number."""
import json, re, glob, collections
B = json.load(open('borders.json')); N = B['names']
K = dict(re.findall(r'^"([^"]+)"\s*:\s*"(\w)"', re.search(r'\{(.*)\}', open('data/mvkind.js').read(), re.S).group(1), re.M))
W = {}
for f in glob.glob('data/moves*.js'):
    for m in re.finditer(r'^"(-?\d+\|[^"]*)"\s*:\s*"((?:[^"\\]|\\.)*)"', open(f).read(), re.M): W[m.group(1)] = m.group(2)
keys = ['%d|%s|%s' % (m[8] if len(m) > 8 and m[8] != '' else m[0], N[m[1]], N[m[2]]) for m in B['moves']]   # round 87: key year of a retimed change
un = [k for k in keys if k not in K]
pats = {
 'no event': r'record does not|no annexation|did not happen|never held|no such|no transfer|was not taken|left within|went home|rode on|withdrew within|lasted (?:only )?(?:a few|three|two) week',
 'raid':     r'\braid(?:ed|ing|s)?\b|sacked and left|plundered and',
 'overlord': r'paid tribute|sent tribute|accepted (?:the )?(?:overlordship|protection|suzerainty)|became (?:a|its) vassal|as a vassal|kept his throne|protectorate|a British resident|a British adviser',
 'lease':    r'\bleased?\b|ground rent|concession',
 'approx':   r'are approximate|is approximate|labels are its own|label is its own|labels are the data|doubtful|muddled',
}
hit = collections.defaultdict(list)
for k in un:
    t = W.get(k, '')
    for nm, rx in pats.items():
        if re.search(rx, t, re.I): hit[nm].append(k); break
print('still unexamined', len(un))
for nm in pats: print('  %-9s %d' % (nm, len(hit[nm])))
open('mvaudit/G2.txt', 'w').write('\n'.join('%s\t%s :: %s' % (nm, k, W.get(k, '')) for nm in pats for k in hit[nm]))
