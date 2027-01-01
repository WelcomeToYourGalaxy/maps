"""Second batch of worldwide data, added to data/world.json.
   npm  inspection of prisons: Association for the Prevention of Torture, OPCAT database
   ace  who may not vote: ACE Electoral Knowledge Network, comparative data, question VR003
   db   court costs and days: World Bank, Doing Business 2020 (discontinued 2021)
   ccp  examwit, evidence: Comparative Constitutions Project v5
Run from the folder that holds the downloads:  python3 extra.py <path to world.json>"""
import re, html, json, sys, csv, logging
import pandas as pd
import country_converter as coco
logging.getLogger('country_converter').setLevel(50); CC = coco.CountryConverter()
W = json.load(open(sys.argv[1]))
def iso(n):
    r = CC.convert(n, to='ISO3', not_found=None); return r if isinstance(r, str) and len(r) == 3 else None
# --- APT
t = open('apt.html', encoding='utf-8').read(); t = re.sub(r'(?s)<(script|style|nav).*?</\1>', '', t)
t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' | ', t))); t = re.sub(r'(\| )+', '| ', t)
n = 0; miss = []
for b in t.split('| Read more')[:-1]:
    m = re.search(r'\| ([^|]+?) \| ([A-Za-z]{2}) \| ([^|]+?) (?=\||$)', b)
    if not m: miss.append(b[-60:]); continue
    i = CC.convert(m.group(2).upper(), src='ISO2', to='ISO3', not_found=None); j = iso(m.group(1).strip())
    if j and j != i: i = j
    if not i or i not in W: miss.append(m.group(1)); continue
    r = re.search(r'OPCAT ratification \| ([^|]+?) \|', b + '|'); d = re.search(r'NPM designated \| ([^|]+?) \|', b + '|')
    W[i]['npm'] = [r.group(1).strip() if r else None, d.group(1).strip() if d else None]; n += 1
print('apt', n, miss)
# --- ACE
t = open('ace_VR003.html').read(); t = re.sub(r'(?s)<(script|style).*?</\1>', '', t); n = 0
for r in re.findall(r'(?s)<tr[^>]*>(.*?)</tr>', t):
    c = [html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x))).strip() for x in re.findall(r'(?s)<t[dh][^>]*>(.*?)</t[dh]>', r)]
    if len(c) < 4 or not re.match(r'\d{4}/', c[3]): continue
    i = iso(c[0])
    if not i or i not in W or c[0] == 'Zanzibar': continue
    k = [x for x, y in (('inc', 'Incarceration'), ('prev', 'Previous'), ('det', 'Detention'), ('ment', 'Mental')) if y in c[1]]
    if 'Not applicable' in c[1]: k = ['none']
    if not c[1].strip(): continue
    W[i]['ace'] = [k, c[3][:4], c[2][:400]]; n += 1
print('ace', n)
# --- Doing Business
K = {'ENF.CONT.COEN.COST.ZS': 'cost', 'ENF.CONT.COEN.ATFE.PR': 'att', 'ENF.CONT.COEN.CTFE.PR': 'court', 'ENF.CONT.DURS.DY': 'days'}; R = {}
rows = csv.reader(open('db/DBData.csv', encoding='utf-8-sig')); H = next(rows); y = H.index('2019')   # column 2019 holds the 2020 edition
print('db header', H[-4:])
for r in rows:
    if r[3] in K and r[1] in W:
        v = [x for x in r[4:] if x]; 
        if r[y]: R.setdefault(r[1], {})[K[r[3]]] = round(float(r[y]), 1)
for i, d in R.items(): W[i]['db'] = d
print('db', len(R))
# --- CCP
d = pd.read_csv('cnc/ccpcnc_v5/ccpcnc/ccpcnc_v5_small.csv', encoding='latin-1', low_memory=False); print([c for c in d.columns if c.startswith(('examwit', 'evidence'))])
l = d[d.year == d.year.max()]; n = 0
for _, r in l.iterrows():
    i = iso(str(r.country))
    if i in W and W[i].get('ccp'):
        for k in ('examwit', 'evidence'):
            if k in l.columns and not pd.isna(r[k]): W[i]['ccp'][k] = int(r[k]); n += 1
print('ccp', n)
json.dump(W, open(sys.argv[1], 'w'), ensure_ascii=False, separators=(',', ':'))
