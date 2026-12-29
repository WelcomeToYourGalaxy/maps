#!/usr/bin/env python3
"""Patch: correct the countries of the unsourced names from Wayne Madsen's book
(source 'fco') in us_interventions.html, after a name-by-name check of every dot.

Usage: python3 patch_2026-12-29_front_company_places.py us_interventions.html front_companies_guide_names.json

The check found that 'the first country named in the entry' was often a place the
body worked in, or a misreading (Vienna, Virginia read as Austria; British Columbia
read as Britain).  FIX maps the row number in front_companies_guide_names.json to
the country where the body is commonly known to have had its head office.  The book's
pages were not to hand for this check; it rests on what is generally known of each body.
"""
import sys, json, re, gzip, base64

FIX_TXT = """
135 USA,147 USA,179 USA,206 PRT,208 SRB,210 COL,214 ITA,216 USA,219 USA,221 USA,224 HTI,237 USA,241 USA,252 USA,253 USA,273 USA,281 USA,293 USA,308 USA,310 USA,348 SYC,358 USA,360 SLV,366 USA,395 USA,402 USA,415 USA,428 USA,432 USA,436 USA,445 USA,449 USA,469 USA,470 USA,496 USA,500 PAN,508 USA,525 USA,535 USA,558 USA,579 FIN,585 USA,586 USA,589 GEO,593 USA,594 USA,618 USA,632 USA,644 USA,646 USA,669 NLD,675 USA,686 USA,689 USA,690 USA,698 USA,710 USA,712 USA,714 USA,718 USA,719 USA,723 USA,732 USA,744 USA,771 FRA,772 BRA,775 ZAF,778 USA,785 USA,787 USA,801 USA,821 USA,826 CHE,850 GHA,853 USA,859 USA,868 KEN,877 USA,880 KOR,883 USA,885 KWT,889 PAN,
896 LVA,927 USA,933 USA,948 USA,953 USA,963 USA,964 USA,971 USA,973 USA,984 USA,1004 DEU,1005 OMN,1009 USA,1014 USA,1015 USA,1023 USA,1071 USA,1085 USA,1086 USA,1122 USA,1132 USA,1134 USA,1156 USA,1188 USA,1192 USA,1207 USA,1208 ESP,1217 USA,1238 FRA,1253 USA,1269 BEL,1274 USA,1276 CRI,1279 USA,1287 USA,1289 ATG,1290 USA,1292 USA,1300 USA,1316 USA,1334 ITA,1342 USA,1343 USA,1352 USA,1355 USA,1366 USA,1367 DEU,1371 USA,1372 USA,1378 GBR,1380 USA,1381 USA,1387 ISR,1391 LBN,1396 NZL,1405 USA,1409 USA,1414 USA,1421 IND,1424 CUB,1456 PAN,1459 USA,1465 USA,1472 USA,1474 USA,1484 USA,1502 USA,1524 DOM,1536 USA,1537 USA,1551 PAN,1569 USA,1570 USA,1577 USA,1597 USA,
220 BMU,334 USA,372 USA,440 USA,455 USA,512 CAN,555 GBR,658 STP,786 USA,806 USA,851 USA,910 CZE,958 USA,965 DEU,977 LBN,1042 USA,1126 USA,1127 USA,1135 PHL,1139 USA,1195 KOR,1244 USA,1296 USA,1306 USA,1328 USA,1400 CAN,1545 USA,203 USA,207 BHR,548 AUS,625 GBR,842 JPN,843 JPN,1209 SWE,1500 VNM,1600 MNG,
84 GBR,131 USA,164 GBR,
8 USA,238 USA,777 PAN,795 GBR,798 CHE,1123 USA,1186 DOM
"""
FIX = {int(a): b for a, b in (x.split() for x in FIX_TXT.replace('\n', '').split(',') if x.strip())}

SRC, BOOKF = sys.argv[1], sys.argv[2]
BOOK = json.load(open(BOOKF))
def _n(x): return re.sub(r'[^a-z0-9]', '', x.lower())
byname = {}
for i, c in FIX.items():
    row = BOOK[i]
    if row[4] == 'check' and row[2] == c: byname[_n(row[0])] = c; continue   # already applied
    assert row[2] != c, (i, row)
    print('%-70s %s -> %s' % (row[0][:70], row[2], c))
    row[2] = c; row[4] = 'check'
    byname[_n(row[0])] = c

h = open(SRC, encoding='utf-8').read()
i = h.index('window.NWD = ') + 13
D, e = json.JSONDecoder().raw_decode(h[i:])
head, tail = h[:i], h[i + e:]
m = re.search(r'(<script id="xsz"[^>]*>)(.*?)(</script>)', tail, re.S)
X = json.loads(gzip.decompress(base64.b64decode(m.group(2))))
SO = next(k for k, s in enumerate(D['xsm']) if s['id'] == 'fco')
CHK = ("Checked by hand: the dot is in the country where the organisation is commonly known to have had its head office. "
       "The machine's first reading of the book's entry gave a different country, one the entry names for another reason, or none")
changed = 0
for r in X:
    if r[0] != SO: continue
    c = byname.get(_n(r[4]))
    if not c or r[1] == [c]: continue
    assert c in D['cty'], c
    for old in r[1]: D['xsc'][old][SO] -= 1
    D['xsc'].setdefault(c, [0] * len(D['xsm']))[SO] += 1
    r[1] = [c]; changed += 1
    for f in r[6]:
        if f[0] == 'Placed on the map in': f[1] = D['cty'][c]['n']
        if f[0] == 'How the place was found': f[1] = CHK
o = [r for r in X if r[0] == SO]
how = {}
for r in o:
    v = next(f[1] for f in r[6] if f[0] == 'How the place was found'); how[v] = how.get(v, 0) + 1
nb = next(v for k, v in how.items() if 'based, registered' in k); nf = next(v for k, v in how.items() if 'first country' in k)
nk = next(v for k, v in how.items() if 'names no country' in k); ne = how.get("Read by eye from the book's entry", 0)
nc = how[CHK]; nn = how.get('Not found', 0)
assert sum(D['xsc'][c][SO] for c in D['xsc']) == len(o) - nn
print('records changed', changed, '| based', nb, 'first', nf, 'known', nk, 'eye', ne, 'checked', nc, 'no dot', nn)

s = D['xsm'][SO]
old4 = s['d'][3]
s['d'][3] = ("Each dot is placed in one country. For most it was read by machine from the opening words of the book's entry. Every dot was then checked by hand against what is generally known of the body, "
             "and %d were moved, mostly to the country of the head office where the machine had taken a country the body only worked in. Each record says how its place was found. "
             "About 85 little-known companies could not be checked this way and stay where the machine put them. %d names have no dot because no country could be found. "
             "The names were read from photographs of the printed pages, about two in five by eye and the rest by machine.") % (nc, nn)

def sub(t, a, b):
    if t.count(a) != 1: raise SystemExit('replace failed (%d): %s' % (t.count(a), a[:70]))
    return t.replace(a, b)
a0 = head.index('Their dots were placed in three ways') if 'Their dots were placed in three ways' in head else -1
blk = head if a0 >= 0 else tail
a0 = blk.index('Their dots were placed in three ways'); a1 = blk.index('These records carry no grade', a0)
new = ("Their dots were first placed by machine and then checked by hand, and each record says how its place was found. "
       "For %d the machine read where the entry says the body was based, registered or founded. For %d it took the first country named in the entry. "
       "For %d the readable part of the entry names no country, and the dot was put where the organisation is commonly known to have its head office. %d were read by eye. "
       "Every dot was then checked against what is generally known of the body. %d were moved: most had been put in a country the body worked in and not its home, as with the American Red Cross in Cuba and Finnair in Russia, "
       "and a few came from misreadings, such as Vienna, Virginia taken for Austria. About 85 little-known companies could not be checked this way and stay where the machine put them. "
       "%d names have no dot because no country could be found. ") % (nb, nf, nk, ne, nc, nn)
blk2 = blk[:a0] + new + blk[a1:]
if blk is head: head = blk2
else: tail = blk2
m = re.search(r'(<script id="xsz"[^>]*>)(.*?)(</script>)', tail, re.S)
tail = tail[:m.start(2)] + base64.b64encode(gzip.compress(json.dumps(X, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9)).decode() + tail[m.end(2):]
open(SRC, 'w', encoding='utf-8').write(head + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + tail)
json.dump(BOOK, open(BOOKF, 'w'), ensure_ascii=False, indent=0)
