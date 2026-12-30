"""Reduce the IPU Parline download to what the map shows.
    python3 -I prep_parline.py RAW_DIR      -> data/parline.json
Uses current(), en(), urls() and unslug() from ../build_parline.py so both maps read Parline the same way."""
import json, os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from build_parline import current, en, urls, unslug
RAW = sys.argv[1]
STRUCT = {'lower_chamber': 'Lower house', 'upper_chamber': 'Upper house', 'unicameral': 'Only house'}
THEME = {'human_rights': 'Human rights', 'gender_equality': 'Gender equality', 'youth': 'Youth', 'womens_caucus': "Women's caucus", 'youth_caucus': 'Youth caucus',
         'defence': 'Defence', 'finance': 'Finance', 'foreign_affairs': 'Foreign affairs'}
def term(v): return v.get('term') if isinstance(v, dict) else v
def person(lst, iso):
    out = []
    for s in (lst or []):
        if not isinstance(s, dict) or s.get('vacant'): continue
        slug = s.get('info') or ''
        n = unslug(slug, iso)
        if n.lower() in ('male', 'female', 'other', ''): n = ''
        t = en(s.get('official_title'))
        if t or n: out.append({'t': t, 'n': n, 'acting': bool(s.get('is_acting'))})
    return out
def contact(c, iso):
    c = c or {}
    a = (c.get('address') or [{}])[0] if c.get('address') else {}
    return {'addr': ', '.join(x.strip() for x in en(a.get('formatted')).split('\n') if x.strip()) if a else '', 'city': (a.get('locality') or '').strip(),
            'email': [e for e in (c.get('e_mail') or []) if e][:2], 'phone': [p.get('formatted') for p in (c.get('phone_number') or []) if p.get('formatted')][:1],
            'web': urls(c.get('web_site'))[:1]}
out = {}
ch = json.load(open(RAW + '/parline_chambers.json'))['data']
for x in ch:
    a = x['attributes']; iso = x['id'][:2]
    if current(a.get('is_abolished_chamber')): continue
    ct = contact(current(a.get('chamber_contact')), iso)
    rec = {'code': x['id'], 'n': en(current(a.get('chamber_name'))), 'local': en(current(a.get('chamber_name_local'))) if isinstance(current(a.get('chamber_name_local')), dict) else '',
           'kind': STRUCT.get(term(current(a.get('struct_parl_status'))), ''), 'seats': current(a.get('statutory_members_number')), 'sitting': current(a.get('current_members_number')),
           'speakers': person(current(a.get('chamber_speakers')), iso), 'sg': person(current(a.get('general_secretary')), iso),
           'committees': current(a.get('num_cham_perm_committees')), 'groups': current(a.get('groups_number')), 'staff': current(a.get('permanent_staff_number')),
           'web': urls(current(a.get('parliamentary_website_url')))[:1], 'members_url': urls(current(a.get('members_list_url')))[:1], 'rules_url': urls(current(a.get('procedure_rule_url')))[:1],
           'suspended': bool(current(a.get('is_suspended_chamber'))), 'transitional': bool(current(a.get('is_transitional'))), 'code_of_conduct': current(a.get('is_code_of_conduct')),
           'addr': ct['addr'], 'city': ct['city'], 'email': ct['email'], 'phone': ct['phone'], 'bodies': []}
    if rec['local'] == rec['n']: rec['local'] = ''
    for k in ('seats', 'sitting', 'committees', 'groups', 'staff'):
        try: rec[k] = int(float(rec[k])) if rec[k] not in (None, '') else None
        except Exception: rec[k] = None
    out.setdefault(iso, {'chambers': [], 'joint': []})['chambers'].append(rec)
sb = json.load(open(RAW + '/parline_specialized_bodies.json'))['data']
for x in sb:
    a = x['attributes']; iso = x['id'][:2]
    d = current(a.get('sb_dates')) or {}
    if d.get('to'): continue
    ct = contact(current(a.get('specialized_body_contact')), iso)
    nm = current(a.get('number_of_members')) or []
    tot = sum(int(m['total']) for m in nm if isinstance(m, dict) and str(m.get('total') or '').isdigit()) or None
    rec = {'code': x['id'], 'n': en(current(a.get('specialized_body_name'))), 'themes': [THEME.get(term(t), term(t)) for t in (current(a.get('themes')) or [])],
           'chair': [p['n'] for p in person(current(a.get('chair')), iso) if p['n']], 'members': tot, 'nature': term(current(a.get('nature'))) or '',
           'web': ct['web'], 'email': ct['email'][:1]}
    if not rec['n']: continue
    rel = current(a.get('specialized_bodies_related_chambers')) or []
    c = out.setdefault(iso, {'chambers': [], 'joint': []})
    hit = [k for k in c['chambers'] if k['code'] in rel]
    if len(hit) == 1: hit[0]['bodies'].append(rec)
    else: c['joint'].append(rec)
pa = json.load(open(RAW + '/parline_parliaments.json'))['data']
for x in pa:
    a = x['attributes']; iso = x['id'][:2]
    if iso not in out: continue
    out[iso]['parl'] = en(current(a.get('parliament_name'))); out[iso]['staff'] = current(a.get('num_permanent_staff'))
    try: out[iso]['staff'] = int(float(out[iso]['staff'])) if out[iso]['staff'] not in (None, '') else None
    except Exception: out[iso]['staff'] = None
    out[iso]['bicameral'] = current(a.get('is_bicameral')); out[iso]['suspended'] = bool(current(a.get('is_suspended_parliament')))
    out[iso]['lobby'] = current(a.get('accredited_lobbyists')); out[iso]['budget_unit'] = current(a.get('is_budgetary_analysis_unit'))
json.dump(out, open(os.path.join(HERE, 'data', 'parline.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
nc = sum(len(v['chambers']) for v in out.values()); nb = sum(len(c['bodies']) for v in out.values() for c in v['chambers']) + sum(len(v['joint']) for v in out.values())
print(len(out), 'countries', nc, 'chambers', nb, 'specialised bodies', sum(len(c['speakers']) for v in out.values() for c in v['chambers']), 'presiding officers', sum(len(c['sg']) for v in out.values() for c in v['chambers']), 'secretaries general')
