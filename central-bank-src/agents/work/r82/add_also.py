"""Round 82: a country can hold more than one role in a pattern. Record the extra roles in
`also`, each one resting on what the pattern's own entry already says, so the map can stripe
the country in every color it belongs to instead of showing only the first."""
import json, re
P = json.load(open('agents/patterns.json'))
RI = json.load(open('agents/role_info.json'))
by = {p['id']: p for p in P['patterns']}
def add(pid, iso, role):
    p = by[pid]; roles = {c['role'] for c in p['countries']}
    assert role in roles, (pid, role)
    c = next(c for c in p['countries'] if c['iso3'] == iso)
    if role != c['role'] and role not in c.setdefault('also', []): c['also'].append(role)
# HSBC Holdings plc, in London, is the parent of the 6.1% New York Fed holder (the GBR note says so)
add('anglo-american-axis', 'GBR', 'foreign parent of a holder')
# every Fed-line country whose note records a PBoC line as well
for c in by['swap-line-blocs']['countries']:
    if c['role'] != 'PBoC swap partner' and 'PBoC line' in (c.get('note') or ''): add('swap-line-blocs', c['iso3'], 'PBoC swap partner')
RI['swap-line-blocs']['PBoC swap partner'] = "Can borrow renminbi from the People's Bank of China under a swap agreement. Countries that also hold a Fed line are striped in both colors."
# Laeven-Valencia: a second crisis in another wave is written into the note
for c in by['banking-crisis-waves']['countries']:
    for w in re.findall(r'Also a crisis starting \d{4} \(([^)]+ wave)\)', c.get('note') or ''): add('banking-crisis-waves', c['iso3'], w)
# Banque du Liban's 2018 accounts were signed by EY and Deloitte, two of the four
add('big-four-auditors', 'LBN', 'Big Four auditor')
# Poland: Garriga codes reforms in 1989 and again 1997, the second a post-socialist law
add('independence-law-wave', 'POL', 'post-socialist new law')
json.dump(P, open('agents/patterns.json', 'w'), ensure_ascii=False, indent=1)
json.dump(RI, open('agents/role_info.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(c.get('also', [])) for p in P['patterns'] for c in p['countries'])
print('extra roles', n)
