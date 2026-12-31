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
import committee_pages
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
    return out
def sco():
    return [{'iso': 'GBR', 'body': 'Scottish Parliament', 'n': c['Name'], 'email': c.get('CommitteeEmailAddress') or '', 'web': 'https://www.parliament.scot/chamber-and-committees/committees',
             'src': 'Scottish Parliament open data', 'srcu': 'https://data.parliament.scot/'} for c in J('https://data.parliament.scot/api/committees') if not c.get('ValidUntilDate')]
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
        out += [{'iso': 'BRA', 'house': 'Chamber of Deputies', 'n': x['nome'], 'kind': kind, 'web': 'https://www.camara.leg.br/comissoes/comissoes-permanentes', 'src': 'Câmara dos Deputados, Dados Abertos', 'srcu': 'https://dadosabertos.camara.leg.br/'} for x in d['dados']]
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
    return [{'iso': 'NLD', 'house': 'House of Representatives', 'n': x['NaamNL'], 'en': x.get('NaamEN') or '', 'kind': x.get('Inhoudsopgave') or '', 'web': 'https://www.tweedekamer.nl/kamerleden_en_commissies/commissies',
             'src': 'Tweede Kamer open data', 'srcu': 'https://opendata.tweedekamer.nl/'} for x in v if x.get('NaamNL')]
def isl():
    r = ET.fromstring(get('https://www.althingi.is/altext/xml/nefndir/', 'application/xml'))
    out = []
    for c in r.findall('nefnd'):
        t = c.find('tímabil')
        if t is not None and t.find('síðastaþing') is None:
            out.append({'iso': 'ISL', 'house': 'Althingi', 'n': (c.findtext('heiti') or '').strip(), 'web': 'https://www.althingi.is/thingnefndir/', 'src': 'Althingi XML', 'srcu': 'https://www.althingi.is/altext/xml/'})
    return out
def usa():
    import yaml
    d = yaml.safe_load(get('https://raw.githubusercontent.com/unitedstates/congress-legislators/main/committees-current.yaml', 'text/plain'))
    H = {'house': 'House of Representatives', 'senate': 'Senate', 'joint': ''}
    out = []
    for c in d:
        base = {'iso': 'USA', 'house': H.get(c.get('type'), ''), 'src': 'unitedstates/congress-legislators, committees-current', 'srcu': 'https://github.com/unitedstates/congress-legislators'}
        out.append(dict(base, n=c['name'], web=c.get('url', ''), kind=(c.get('type') or '').capitalize() + ' committee'))
        for s in c.get('subcommittees') or []:
            out.append(dict(base, n=c['name'] + ': Subcommittee on ' + s['name'], parent=c['name'], web=c.get('url', ''), kind='Subcommittee'))
    return out

# dnk() is not run: Folketinget's data gives a committee no end date, so a current one cannot be told from a past one.
ADAPTERS = {'GBR': gbr, 'GBR-SCT': sco, 'NOR': nor, 'BRA': bra, 'POL': pol, 'ISR': isr, 'CHL': chl, 'NLD': nld, 'ISL': isl, 'USA': usa}
committee_pages.get = get
ADAPTERS.update(committee_pages.ADAPTERS)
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
    json.dump(out, open(path, 'w'), ensure_ascii=False)
if __name__ == '__main__': main()
