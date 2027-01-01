"""Annex II of A/HRC/60/35 (Working Group on Enforced or Involuntary Disappearances, cases 1980 to 2 May 2025): cases still unsolved, by country.
And the table of opinions in A/HRC/60/26 (Working Group on Arbitrary Detention, opinions adopted in 2024)."""
import pdfplumber, re, json, logging, collections
import country_converter as coco
logging.getLogger('country_converter').setLevel(50); CC = coco.CountryConverter()
def dis():
    rows = []
    with pdfplumber.open('w_A_HRC_60_35.pdf') as p:
        for k in range(27, 33):
            L = collections.defaultdict(list)
            for w in p.pages[k].extract_words(x_tolerance=1.5): L[round(w['top'] / 2)].append((w['x0'], w['text']))
            go = False
            for y in sorted(L):
                r = sorted(L[y]); 
                if any(t == 'Response' for x, t in r): go = True; continue
                if go: rows.append(r)
    O = {}; nm = ''; miss = []; tot = None
    for r in rows:
        n = ' '.join(t for x, t in r if 65 < x < 142 and not re.fullmatch(r'[\d/]+', t)).strip()
        g = lambda a, b: ''.join(t for x, t in r if a <= x < b and t.isdigit())
        out, all_ = g(143, 184), g(211, 247)
        if n: nm = (nm + ' ' + n).strip()
        if all_:
            i = CC.convert(re.sub(r'\s*\([^)]*\)?', '', nm).strip(), to='ISO3', not_found=None)
            if nm.lower().startswith('total'): tot = (out, all_)
            elif isinstance(i, str): O[i] = [int(out or 0), int(all_), int(g(425, 446) or 0), int(g(450, 480) or 0)]
            else: miss.append((nm, out, all_))
            nm = ''
    return O, miss, tot
if __name__ == '__main__':
    O, miss, tot = dis(); print(len(O), miss, tot, sum(v[0] for v in O.values()), sum(v[1] for v in O.values())); print(O)
    json.dump(O, open('wgeid.json', 'w'))
