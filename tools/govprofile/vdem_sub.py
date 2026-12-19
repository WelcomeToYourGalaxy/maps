"""Whether regional and local government offices are elected, per country (round thirty-six).

Source: the V-Dem dataset (Varieties of Democracy, CC BY-SA 4.0), latest year, from the
vdeminstitute/vdemdata repository on GitHub. Four variables, all coded as facts by V-Dem's own
staff (type A), not by expert survey:

  v2elreggov  is there a regional government                      0 no, 1 yes
  v2elsrgel   at the regional level, are offices elected           0 none, 2 assembly only, 5 assembly and executive
  v2ellocgov  is there a local government                         0 no, 1 yes
  v2ellocelc  at the local level, are offices elected              0 none, 2 assembly only, 5 assembly and executive

V-Dem counts an executive as elected when voters choose it or when an elected assembly does; any
other route, appointment by a higher level included, counts as not elected. "Regional" is the level
below the national one with the most responsibilities. Codes 1, 3 and 4 exist in the codebook and
are not used in the latest year.

HAND below records where the latest coding is out of date, with the evidence. Countries under
military rule are not shown on the page at all (compose.py): councils there have repeatedly been
dissolved and replaced by appointees faster than any dataset records.

Usage:
  git clone --depth 1 --filter=blob:none --sparse https://github.com/vdeminstitute/vdemdata DIR
  git -C DIR sparse-checkout set data
  pip install pyreadr
  python3 -I tools/govprofile/vdem_sub.py DIR/data/vdem.RData
Writes tools/govprofile/subnational.json, which is committed so the build does not need the 34 MB file.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODEMAP = {'XKX': 'XKS'}          # V-Dem's code for Kosovo; PSE is the West Bank, PSG (Gaza) is dropped
DROP = {'PSG', 'HKG', 'SML', 'ZZB'}

HAND = {
    'NER': dict(reg=0, loc=0, src='Ordinance of 4 April 2024 dissolving all municipal, town and regional councils; '
                'administrators appointed by decree the same day (AFP, Xinhua, BBC reports of 4-5 April 2024).'),
    'LKA': dict(reg=0, src='No provincial council election since the councils\' terms ran out (2017-2019); the provinces '
                'are run by governors the President appoints. Still delayed in 2026 (Election Commission, 26 May 2026; '
                'Centre for Policy Alternatives statement, 25 May 2026).'),
}

def main(rdata):
    import pyreadr
    d = list(pyreadr.read_r(rdata).values())[0]
    y = int(d.year.max())
    last = d[d.year == y]
    out = {}
    def code(x):
        return None if x != x else int(x)   # NaN -> None
    for _, r in last.iterrows():
        k = r['country_text_id']
        if k in DROP: continue
        k = CODEMAP.get(k, k)
        rec = {'rg': code(r['v2elreggov']), 'reg': code(r['v2elsrgel']),
               'lg': code(r['v2ellocgov']), 'loc': code(r['v2ellocelc'])}
        h = HAND.get(k)
        if h:
            rec.update({x: h[x] for x in ('reg', 'loc') if x in h}); rec['hand'] = h['src']
        out[k] = rec
    doc = {'about': 'Whether regional and local offices are elected. V-Dem (Varieties of Democracy) dataset, CC BY-SA 4.0, '
                    'variables v2elreggov, v2elsrgel, v2ellocgov, v2ellocelc, year ' + str(y) +
                    ', with hand corrections marked "hand". Built by tools/govprofile/vdem_sub.py.',
           'year': y, 'src': {'l': 'V-Dem dataset, year ' + str(y) + ' (regional and local elections)',
                              'u': 'https://www.v-dem.net/data/the-v-dem-dataset/'},
           'c': out}
    json.dump(doc, open(os.path.join(HERE, 'subnational.json'), 'w'), indent=0, ensure_ascii=False)
    print(len(out), 'countries, year', y)

if __name__ == '__main__':
    main(sys.argv[1])
