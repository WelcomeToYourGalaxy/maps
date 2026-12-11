"""Round 82: make every party's paragraph say what the party is, not only how it touches the map.
Full rewrites replace a paragraph outright (parties whose paragraphs had fallen behind their ties).
Leads replace only the first sentence, keeping every fact in it and everything after it.
Run from /root/cb: python3 agents/work/r82/apply_writeups.py"""
import json, re, glob, os
H = os.path.dirname(os.path.abspath(__file__))
ABBR = r'(?<!\bSoc)(?<!\bCoop)(?<!\bCo)(?<!\bSt)(?<!\bJr)(?<!\bSr)(?<!\bInc)(?<!\bLtd)(?<!\bLtda)(?<!\bCorp)(?<!\bNo)(?<!\bMr)(?<!\bDr)(?<!\bMt)(?<!\bvs)(?<!\bJoh)(?<!\bd\.o\.o)(?<!\bCia)(?<!\bS\.p\.A)'
SPL = re.compile(ABBR + r'(?<=[a-z0-9\)\]%"”’])\.\s+(?=[A-Z"“])')
def first_rest(w):
    p = SPL.split(w, 1)
    return (p[0], p[1]) if len(p) == 2 else (w.rstrip('.'), '')
W = json.load(open('agents/writeups.json', encoding='utf-8'))
net = json.load(open('out/net.json', encoding='utf-8'))
N = net['nodes']
full = json.load(open(os.path.join(H, 'full_rewrites.json'), encoding='utf-8'))
leads = {}
# lowest priority first, so the hand-written leads win
for f in ['leads_auto.txt'] + sorted(x for x in os.listdir(H) if re.match(r'leads_\d+\.txt$', x)):
    for line in open(os.path.join(H, f), encoding='utf-8'):
        line = line.rstrip('\n')
        if '|' not in line: continue
        i, txt = line.split('|', 1)
        leads[int(i)] = txt.strip().rstrip('.')
# accounting networks and other mechanical identities, from the party's own name
BIG4 = [(r'\bKPMG\b', 'KPMG'), (r'\bEY\b|Ernst', 'EY'), (r'Deloitte|\bDRT\b', 'Deloitte'), (r'PwC|Pricewaterhouse', 'PwC')]
OTH = [(r'Grant Thornton', 'Grant Thornton'), (r'\bBDO\b', 'BDO'), (r'Baker Tilly', 'Baker Tilly'), (r'\bRSM\b', 'RSM'), (r'\bPKF\b', 'PKF'), (r'Kreston', 'Kreston'), (r'Crowe|Horwath', 'Crowe'), (r'Mazars', 'Forvis Mazars')]
auto = {}
for i, nd in enumerate(N):
    nm, k = nd['name'], 'n:' + nd['name']
    if k not in W or i in leads or k in full: continue
    first, rest = first_rest(W[k])
    joint = re.search(r' and |\bwith\b|titulaire|Groupement|joint', nm)
    if nd['type'] in ('firm', 'company') and not joint:
        b4 = next((lab for pat, lab in BIG4 if re.search(pat, nm)), None)
        ot = next((lab for pat, lab in OTH if re.search(pat, nm)), None)
        if b4 and nm not in (b4,) and 'network' not in first and 'Big Four' not in first:
            auto[i] = first + '. It belongs to the ' + b4 + ' network, one of the four large accounting networks that audit most of the world\'s largest companies'
        elif ot and nm not in ('BDO', 'Forvis Mazars') and 'network' not in first:
            auto[i] = first + '. It belongs to the ' + ot + ' international accounting network'
    if nd['type'] == 'foundation' and nm.startswith('Fondazione') and nm != 'Fondazione Nazionale delle Comunicazioni':
        city = nd.get('city')
        auto[i] = nm + ' is a banking foundation, one of the charities created in the 1990s out of Italy\'s savings banks and local banks, based in ' + (city + ', ' if city else '') + 'Italy'
    if nm.startswith('Canton of'):
        auto[i] = 'The ' + nm + ' is one of Switzerland\'s 26 cantons, the regional governments, based in ' + (nd.get('city') or 'Switzerland') + '; the cantons and the cantonal banks together hold just over half of the Swiss National Bank\'s shares'
for i, txt in auto.items(): leads.setdefault(i, txt)
changed = 0
for i, nd in enumerate(N):
    k = 'n:' + nd['name']
    if k in full:
        W[k] = full[k]; changed += 1; continue
    if i in leads and k in W:
        first, rest = first_rest(W[k])
        W[k] = leads[i] + '.' + (' ' + rest if rest else '')
        changed += 1
json.dump(W, open('agents/writeups.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('paragraphs changed', changed, 'auto leads', len(auto), 'hand leads', len(leads) - len(auto), 'full', len(full))
