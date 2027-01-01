"""Appendix by country of Cruel and Unusual (University of San Francisco, 2012): one row per country, eight columns with the article cited.
The pages are printed sideways, so letters are put back in reading order by their position."""
import re, json, logging, collections, statistics
import pdfplumber, country_converter as coco
logging.getLogger('country_converter').setLevel(50); CC = coco.CountryConverter()
NAMES = ['nm', 'lwop', 'repeat', 'stack', 'age', 'adult', 'juvmax', 'lighter']
HEAD = ['Country', 'Life', 'Recidivism', 'Concurrent', 'Minimum', 'Transfer', 'Juvenile', 'Retroactive']
rows = []
with pdfplumber.open('usf.pdf') as p:
    for k in range(71, 88):
        ch = [c for c in p.pages[k].chars if not c['upright']]
        L = collections.defaultdict(list)
        for c in ch: L[round(c['x0'] + c['width'] * 0, 0)].append((792 - c['bottom'], 792 - c['top'], c['text']))
        # merge baselines one point apart
        ks = sorted(L); lines = []
        for y in ks:
            if lines and y - lines[-1][0] <= 2: lines[-1][1].extend(L[y])
            else: lines.append([y, list(L[y])])
        W = []
        for y, cs in lines:
            cs.sort(); cur = None; out = []
            for a, b, t in cs:
                if cur and a - cur[1] < 1.1 and t.strip(): cur[1] = b; cur[2] += t
                elif t.strip():
                    cur = [a, b, t]; out.append(cur)
                else: cur = None
            W.append((y, out))
        hi = next(n for n, (y, o) in enumerate(W) if any(w[2] == 'Recidivism' for w in o) and any(w[2] == 'Country' for w in o))
        X = []
        for h in HEAD: X.append(min(w[0] for w in W[hi][1] if w[2] == h))
        for y, o in W[hi + 1:]:
            c = [[] for _ in X]
            for a, b, t in o:
                j = max([n for n in range(8) if X[n] <= a + 3] or [0]); c[j].append(t)
            rows.append((k, y, [' '.join(x) for x in c]))
R = []; 
for k, y, c in rows:
    if re.match(r'(?i)(yes|no|unknown|unclear|possibly)\b', c[1]) and c[0]: R.append([c[0], c[1:]])
    elif R and R[-1]:
        if 'sentences' == c[1].strip() or c[2].startswith('sentences for multiple') : continue
        if c[0] and not re.search('Appendix|^\d+$', c[0]): R[-1][0] += ' ' + c[0]
        R[-1][1] = [(a + ' ' + b).strip() for a, b in zip(R[-1][1], c[1:])]
O = {}; bad = []
for nm, c in R:
    nm = re.sub(r'\d+', '', nm.replace('- ', '')).strip(); i = CC.convert(nm, to='ISO3', not_found=None)
    if not isinstance(i, str): bad.append(nm); continue
    O[i] = dict(zip(NAMES[1:], [re.sub(r'(?<=[a-z])- (?=[a-z])', '', x) for x in c]))
if __name__ == '__main__':
    print(len(R), len(O), bad)
    for k in NAMES[1:]: print(k, collections.Counter((re.match(r'[A-Za-z]+|\d+', O[i][k]) or [''])[0].lower() for i in O).most_common(12))
    json.dump(O, open('usf.json', 'w'), ensure_ascii=False)
    for i in ('KEN', 'USA', 'JPN', 'IND', 'FRA'): print(i, O.get(i))
    pass
