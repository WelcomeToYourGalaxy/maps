"""Committees read from each parliament's own open data, where it publishes any.
    python3 -I fetch_official.py RAW_DIR      -> RAW_DIR/official_committees.json
One function per parliament. Each returns records of committees the parliament itself lists as current:
  iso   ISO3 of the country
  house words that name the house it belongs to (matched against the house names on the map), '' for joint
  body  for a legislature below the national level, its name (the committee is hung on that legislature)
  n     the name as published        en   an English name, only where the parliament publishes one
  chair the chair, only where the parliament's data names the person as holding the chair now
  web, email, members (a count), kind (the parliament's own word for the type), parent (name of the parent committee)
  src, srcu   the source and its address
A parliament whose data cannot be read on the day keeps the records from the last successful run (see main)."""
import json, os, sys, re, time, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
RAW = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import committee_pages, committee_chairs
UA = {'User-Agent': 'legislature-list-reader/1.0 (weekly public map build)', 'Accept': 'application/json'}
def get(url, accept=None, tries=3):
    h = dict(UA)
    if accept: h['Accept'] = accept
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60).read()
        except Exception as e:
            err = e; time.sleep(min(60, int(e.headers.get('Retry-After') or 20)) if getattr(e, 'code', 0) == 429 else 2 + 3 * k)
    raise err
J = lambda url: json.loads(get(url))

def gbr():
    out, skip = [], 0
    while True:
        d = J('https://committees-api.parliament.uk/api/Committees?CommitteeStatus=Current&Take=100&Skip=%d' % skip)
        for c in d['items']:
            if c.get('endDate'): continue
            out.append({'iso': 'GBR', 'house': {'Commons': 'House of Commons', 'Lords': 'House of Lords'}.get(c.get('house'), ''), 'n': c['name'], 'kind': (c.get('category') or {}).get('name', ''),
                        'parent': (c.get('parentCommittee') or {}).get('name', ''), 'email': ((c.get('contact') or {}).get('email') or ''), 'web': 'https://committees.parliament.uk/committee/%d/' % c['id'],
                        'src': 'UK Parliament Committees API', 'srcu': 'https://committees-api.parliament.uk/'})
        skip += 100
        if skip >= d.get('totalResults', 0) or not d['items']: break
    for r in out:
        try: v = J('https://committees-api.parliament.uk/api/Committees/%s/Members?MembershipStatus=Current&Take=60' % r['web'].split('/')[-2])['items']
        except Exception: continue
        ch = [m['name'] for m in v if any((x.get('role') or {}).get('isChair') and not x.get('endDate') for x in m.get('roles') or [])]
        if len(ch) in (1, 2): r['chair'] = '; '.join(re.sub(r'^((Rt Hon\.?|[Tt]he|Mr|Mrs|Ms|Miss) )+|( (MP|KC|KG|KT|CH|CB|[KGCOM]BE|GCMG|KCMG|CMG|DL|PC))+$', '', n) for n in ch)
        time.sleep(.3)
    return out
def sco():
    now = time.strftime('%Y-%m-%d'); live = lambda x: not x.get('ValidUntilDate') or x['ValidUntilDate'][:10] > now
    C = [c for c in J('https://data.parliament.scot/api/committees') if live(c)]; who = {}
    try:
        P = {m['PersonID']: m['ParliamentaryName'] for m in J('https://data.parliament.scot/api/members')}
        for x in J('https://data.parliament.scot/api/personcommitteeroles'):
            if x['CommitteeRoleID'] == 3 and live(x): who.setdefault(x['CommitteeID'], []).append(P.get(x['PersonID'], ''))
    except Exception as e: print('Scottish conveners not read:', str(e)[:80])
    turn = lambda n: ' '.join(reversed(n.split(', ', 1)))
    return [{'iso': 'GBR', 'body': 'Scottish Parliament', 'n': c['Name'], 'chair': turn(who[c['ID']][0]) if len(who.get(c['ID'], [])) == 1 else '', 'email': c.get('CommitteeEmailAddress') or '', 'web': 'https://www.parliament.scot/chamber-and-committees/committees',
             'src': 'Scottish Parliament open data', 'srcu': 'https://data.parliament.scot/'} for c in C]
def nor():
    return [{'iso': 'NOR', 'house': 'Storting', 'n': c['navn'], 'web': 'https://www.stortinget.no/no/Representanter-og-komiteer/Komiteene/', 'src': 'Stortinget open data', 'srcu': 'https://data.stortinget.no/'}
            for c in J('https://data.stortinget.no/eksport/komiteer?format=json')['komiteer_liste']]
def dnk():
    v = J('https://oda.ft.dk/api/Akt%C3%B8r?$filter=typeid%20eq%203%20and%20slutdato%20eq%20null&$format=json&$top=200&$orderby=periodeid%20desc')['value']
    top = max(x['periodeid'] or 0 for x in v)
    return [{'iso': 'DNK', 'house': 'Folketing', 'n': x['navn'], 'web': 'https://www.ft.dk/da/udvalg', 'src': 'Folketinget open data (ODA)', 'srcu': 'https://oda.ft.dk/'} for x in v if x['periodeid'] == top and x.get('navn')]
def bra():
    out = []
    for cod, kind in ((2, 'Comissão Permanente'),):
        d = J('https://dadosabertos.camara.leg.br/api/v2/orgaos?codTipoOrgao=%d&itens=100' % cod)
        out += [{'iso': 'BRA', 'house': 'Chamber of Deputies', 'n': x['nome'], 'kind': kind, 'web': 'https://www.camara.leg.br/comissoes/comissoes-permanentes', 'src': 'Câmara dos Deputados, Dados Abertos', 'srcu': 'https://dadosabertos.camara.leg.br/', 'id': x['id']} for x in d['dados']]
    for r in out:
        try: ch = {m['nome'] for m in J('https://dadosabertos.camara.leg.br/api/v2/orgaos/%s/membros?itens=100' % r.pop('id'))['dados'] if m['titulo'] == 'Presidente' and not m.get('dataFim')}
        except Exception: continue
        if len(ch) == 1: r['chair'] = ch.pop()
        time.sleep(.5)
    return out
def pol():
    out = []
    for term in range(14, 9, -1):
        try: d = J('https://api.sejm.gov.pl/sejm/term%d/committees' % term)
        except Exception: continue
        if not d: continue
        for c in d:
            ch = [m for m in c.get('members', []) if (m.get('function') or '').lower() in ('przewodniczący', 'przewodnicząca')]
            out.append({'iso': 'POL', 'house': 'Sejm', 'n': c['name'], 'kind': (c.get('type') or '').capitalize(), 'members': len(c.get('members', [])) or None,
                        'chair': (ch[0]['firstName'] + ' ' + ch[0]['lastName']) if len(ch) == 1 else '', 'web': 'https://www.sejm.gov.pl/Sejm%d.nsf/agent.xsp?symbol=KOMISJAST&NrKadencji=%d&KodKom=%s' % (term, term, c['code']),
                        'src': 'Sejm API', 'srcu': 'https://api.sejm.gov.pl/'})
        break
    return out
def isr():
    v = J("https://knesset.gov.il/Odata/ParliamentInfo.svc/KNS_Committee?$format=json&$filter=IsCurrent%20eq%20true&$orderby=KnessetNum%20desc&$top=400")['value']
    top = max(x['KnessetNum'] or 0 for x in v)
    return [{'iso': 'ISR', 'house': 'Knesset', 'n': x['Name'], 'kind': x.get('CommitteeTypeDesc') or '', 'parent': x.get('CommitteeParentName') or '', 'email': x.get('Email') or '', 'web': 'https://main.knesset.gov.il/activity/committees/pages/allcommittees.aspx',
             'src': 'Knesset OData', 'srcu': 'https://main.knesset.gov.il/activity/info/pages/databases.aspx'} for x in v if x['KnessetNum'] == top and not x.get('FinishDate')]
def chl():
    ns = '{http://opendata.camara.cl/camaradiputados/v1}'
    r = ET.fromstring(get('https://opendata.camara.cl/camaradiputados/WServices/WSComision.asmx/retornarComisionesVigentes', 'application/xml'))
    return [{'iso': 'CHL', 'house': 'Chamber of Deputies', 'n': (c.findtext(ns + 'Nombre') or '').strip(), 'kind': (c.findtext(ns + 'Tipo') or '').strip(), 'email': (c.findtext(ns + 'Correo') or '').strip(),
             'web': 'https://www.camara.cl/legislacion/comisiones/comisiones_permanentes.aspx', 'src': 'Cámara de Diputadas y Diputados, datos abiertos', 'srcu': 'https://opendata.camara.cl/'} for c in r.findall(ns + 'Comision')]
def nld():
    v = J("https://gegevensmagazijn.tweedekamer.nl/OData/v4/2.0/Commissie?$filter=Verwijderd%20eq%20false%20and%20DatumInactief%20eq%20null%20and%20DatumActief%20ne%20null&$top=250")['value']
    who = {}
    try:
        for z in J("https://gegevensmagazijn.tweedekamer.nl/OData/v4/2.0/CommissieZetelVastPersoon?$filter=Functie%20eq%20'Voorzitter'%20and%20TotEnMet%20eq%20null%20and%20Verwijderd%20eq%20false&$expand=Persoon,CommissieZetel($expand=Commissie)&$top=250")['value']:
            p = z.get('Persoon') or {}; k = ((z.get('CommissieZetel') or {}).get('Commissie') or {}).get('Id')
            if k and p.get('Achternaam'): who.setdefault(k, set()).add(' '.join(w for w in (p.get('Roepnaam'), p.get('Tussenvoegsel'), p['Achternaam']) if w))
    except Exception as e: print('Dutch chairs not read:', str(e)[:80])
    return [{'iso': 'NLD', 'house': 'House of Representatives', 'chair': ''.join(who[x['Id']]) if len(who.get(x['Id'], ())) == 1 else '', 'n': x['NaamNL'], 'en': x.get('NaamEN') or '', 'kind': x.get('Inhoudsopgave') or '', 'web': 'https://www.tweedekamer.nl/kamerleden_en_commissies/commissies',
             'src': 'Tweede Kamer open data', 'srcu': 'https://opendata.tweedekamer.nl/'} for x in v if x.get('NaamNL')]
def isl():
    r = ET.fromstring(get('https://www.althingi.is/altext/xml/nefndir/', 'application/xml'))
    out = []; who = {}; day = time.strftime('%Y-%m-%d')
    try:
        for t in range(160, 154, -1):        # the newest assembly that has sat
            m = ET.fromstring(get('https://www.althingi.is/altext/xml/nefndir/nefndarmenn/?lthing=%d' % t, 'application/xml'))
            for c in m.findall('nefnd'):
                for p in c.findall('nefndarmaður'):
                    if (p.findtext('staða') or '').strip() == 'formaður' and (p.findtext('nefndasetulauk') or '9') >= day: who[(c.findtext('heiti') or '').strip()] = (p.findtext('nafn') or '').strip()
            if who: break
    except Exception as e: print('Icelandic chairs not read:', str(e)[:80])
    for c in r.findall('nefnd'):
        t = c.find('tímabil')
        if t is not None and t.find('síðastaþing') is None:
            out.append({'iso': 'ISL', 'house': 'Althingi', 'n': (c.findtext('heiti') or '').strip(), 'chair': who.get((c.findtext('heiti') or '').strip(), ''), 'web': 'https://www.althingi.is/thingnefndir/', 'src': 'Althingi XML', 'srcu': 'https://www.althingi.is/altext/xml/'})
    return out
def usa():
    import yaml
    d = yaml.safe_load(get('https://raw.githubusercontent.com/unitedstates/congress-legislators/main/committees-current.yaml', 'text/plain'))
    H = {'house': 'House of Representatives', 'senate': 'Senate', 'joint': ''}
    try: M = yaml.safe_load(get('https://raw.githubusercontent.com/unitedstates/congress-legislators/main/committee-membership-current.yaml', 'text/plain'))
    except Exception: M = {}
    lead = lambda k: next((m['name'] for m in M.get(k) or [] if m.get('title') in ('Chairman', 'Chairwoman', 'Chair')), '')
    out = []
    for c in d:
        base = {'iso': 'USA', 'house': H.get(c.get('type'), ''), 'src': 'unitedstates/congress-legislators, committees-current', 'srcu': 'https://github.com/unitedstates/congress-legislators'}
        out.append(dict(base, n=c['name'], chair=lead(c.get('thomas_id')), web=c.get('url', ''), kind=(c.get('type') or '').capitalize() + ' committee'))
        for s in c.get('subcommittees') or []:
            out.append(dict(base, n=c['name'] + ': Subcommittee on ' + s['name'], chair=lead(str(c.get('thomas_id')) + str(s.get('thomas_id'))), parent=c['name'], web=c.get('url', ''), kind='Subcommittee'))
    return out

def ltu():
    r = ET.fromstring(get('https://apps.lrs.lt/sip/p2b.ad_seimo_komitetai', 'application/xml')); out = []
    for c in r.iter('SeimoKomitetas'):
        ch = [m for m in c.iter('SeimoKomitetoNarys') if re.match(r'Komiteto pirminink(as|ė)$', m.get('pareigos') or '')]
        out.append({'iso': 'LTU', 'house': '', 'n': c.get('padalinio_pavadinimas'), 'chair': ch[0].get('vardas') + ' ' + ch[0].get('pavardė') if len(ch) == 1 else '', 'members': len(list(c.iter('SeimoKomitetoNarys'))) or None,
                    'web': 'https://www.lrs.lt/sip/portal.show?p_r=35733&p_k=1', 'src': 'Seimas open data', 'srcu': 'https://www.lrs.lt/sip/portal.show?p_r=35391&p_k=1'})
    return out if len(out) > 8 else []

# dnk() is not run: Folketinget's data gives a committee no end date, so a current one cannot be told from a past one.
ADAPTERS = {'GBR': gbr, 'GBR-SCT': sco, 'NOR': nor, 'BRA': bra, 'POL': pol, 'ISR': isr, 'CHL': chl, 'NLD': nld, 'ISL': isl, 'USA': usa, 'LTU': ltu}
committee_pages.get = get
ADAPTERS.update(committee_pages.ADAPTERS)
# Lists found once, in the press, a decree or a page that cannot be read by the weekly job (data/committees_hand.json):
# [{iso, house, src, url, on (date of the source), until (month to look again), rows: [[name, chair?]],
# same: {Parline's name for a committee: its name in rows}, where the two would not be recognised as one}]
HAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'committees_hand.json')
def hand(out, today):
    """Adds the lists kept by hand for the houses no adapter reads. A chair is not shown once the list is due again."""
    low = lambda s: (s or '').lower()
    live = {(r['iso'], low(r.get('house'))) for d in out.values() for r in d['rows'] if not r.get('body')}
    add, due = {}, []
    for x in json.load(open(HAND)):
        h = low(x['house'])
        if any(i == x['iso'] and (h in l and l if h else not l) or i == x['iso'] and l and l in h for i, l in live): continue
        late = x['until'] <= today[:7]
        if late: due.append('%s %s' % (x['iso'], x['house']))
        day = time.strptime(x['on'], '%Y-%m-%d')
        src = '%s, %s' % (x['src'], ('read ' if x['src'].startswith('The parliament') or x['on'] >= '2026-12-31' else '') + '%d %s' % (day.tm_mday, time.strftime('%B %Y', day)))
        d = add.setdefault('hand-%s-%s' % (x['iso'], x['house']), {'read': x['on'], 'rows': []})
        same = {v: k for k, v in x.get('same', {}).items()}
        d['rows'] += [{'iso': x['iso'], 'house': x['house'], 'n': r[0], 'chair': r[1] if len(r) > 1 and not late else '', 'web': '', 'src': src, 'srcu': x['url'], 'read': x['on'], **({'parline': same[r[0]]} if r[0] in same else {})} for r in x['rows']]
    out.update(add)
    print('committee lists kept by hand:', len(add), 'with', sum(len(d['rows']) for d in add.values()), 'committees; to look up again:', ', '.join(due) or 'none', flush=True)
def main():
    path = RAW + '/official_committees.json'
    old = json.load(open(path)) if os.path.exists(path) else {}
    out, today = {}, time.strftime('%Y-%m-%d', time.gmtime())
    for key, fn in ADAPTERS.items():
        try:
            rows = [r for r in fn() if r.get('n')]
            if not rows: raise ValueError('no rows')
            out[key] = {'read': today, 'rows': rows}; print(key, len(rows), flush=True)
        except Exception as e:
            if key in old: out[key] = old[key]; print(key, 'not read today (%s); keeping the %d from %s' % (str(e)[:80], len(old[key]['rows']), old[key]['read']), flush=True)
            else: print(key, 'not read (%s)' % str(e)[:120], flush=True)
    try: committee_chairs.fill(out)
    except Exception as e: print('chairs not read:', str(e)[:200], flush=True)
    try: hand(out, today)
    except Exception as e:
        print('lists kept by hand not read:', str(e)[:200], flush=True)
        out.update({k: v for k, v in old.items() if k.startswith('hand-')})
    # a chair that could not be read today stays for a while: the page is asked again next week
    for key, d in out.items():
        was = {(r.get('house'), r['n']): r for r in (old.get(key) or {}).get('rows', [])}
        for r in d['rows']:
            o = was.get((r.get('house'), r['n'])) or {}
            if r.get('chair'): r['seen'] = today
            elif not key.startswith('hand-') and o.get('chair') and o.get('seen', '') > time.strftime('%Y-%m-%d', time.gmtime(time.time() - 35 * 86400)): r['chair'] = o['chair']; r['seen'] = o['seen']
    print('committees', sum(len(d['rows']) for d in out.values()), 'with a chair', sum(bool(r.get('chair')) for d in out.values() for r in d['rows']), flush=True)
    json.dump(out, open(path, 'w'), ensure_ascii=False)
if __name__ == '__main__': main()
