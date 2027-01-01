"""Which countries have joined the treaties the map measures them against, and when. From the UN Treaty Collection status pages (PDF, pdftotext -raw)."""
import re, json, sys, logging
import country_converter as coco
logging.getLogger('country_converter').setLevel(50); CC = coco.CountryConverter()
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(); D = r'\d{1,2} (?:%s) \d{4}' % '|'.join(MON)
def parse(f):
    t = open(f, encoding='utf8').read(); e = re.search(r'\n(Declarations and Reservations|Declarations|Notes:|Endnotes|End Note)', t); t = t[:e.start()] if e else t
    t = t[t.index('Participant'):]; t = re.sub(r'Participant.*?Ratification[^\n]*\n', '', t, flags=re.S) if 0 else t
    L = [l for l in t.split('\n') if l.strip() and not re.match(r'(Participant|Accession|Succession|Ratification|Signature|Acceptance|Approval|IV-|XVIII|\d+ *$|.*TREATY COLLECTION|.*CHAPTER|.*CORRUPTION)', l.strip())]
    out = {}; name = ''; cur = None
    for l in L:
        d = re.findall(D, l); n = re.sub(D + r'.*', '', l); n = re.sub(r'\.{2,}.*', '', n); n = re.sub(r'(?<=[a-z\)])[\d,]+$', '', n.strip()).strip(' .')
        if n and not d and '..' not in l: name = (name + ' ' + n).strip(); continue
        if n: cur = (name + ' ' + n).strip(); name = ''; out[cur] = []
        if d and cur: out[cur] += re.findall('(' + D + r')( *[adA]\b)?', l)
    R = {}
    for k, v in out.items():
        i = CC.convert(re.sub(r'[\d,]+$', '', k), to='ISO3', not_found=None)
        if not isinstance(i, str): print('  ?', f, k[:60], v); continue
        if not v: R[i] = 'none'; continue
        acc = [x for x in v if x[1].strip() in ('a', 'd', 'A')]
        R[i] = int((acc or v[1:])[-1][0][-4:]) if (acc or len(v) > 1) else 0   # 0 = signed only
    return R
if __name__ == '__main__':
    O = {k: parse('t_%d.txt' % n) for k, n in (('iccpr', 4), ('cat', 9), ('crc', 11), ('op2', 12), ('uncac', 14))}
    for k, r in O.items(): print(k, 'joined', sum(1 for v in r.values() if isinstance(v, int) and v), 'signed only', [i for i, v in r.items() if v == 0], 'no date', [i for i, v in r.items() if v == 'none'])
    json.dump(O, open('treaties.json', 'w'))
