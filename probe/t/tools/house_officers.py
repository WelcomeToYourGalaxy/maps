#!/usr/bin/env python3
"""Deputy speakers and party group leaders, for the houses whose English Wikipedia article does not name them.

Three kinds of source, all read again every week:
  1. parliaments' own open data (OPEN)          2. parliaments' own pages (PAGES: one small reader each)
  3. the fact box of the same house's article in other languages (data/house_officer_titles.json says which articles)
assemble.py decides what to show: a parliament's own list first, then the English fact box, then another language,
and the last only when that article names the same speaker as the map does.
A source that cannot be read, or comes back empty, keeps its last good reading.
usage: house_officers.py RAW_DIR"""
import datetime, html, json, os, re, sys, urllib.parse as up
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fetch_members as F
import house_boxes as HB
TODAY = datetime.date.today().isoformat()
DEP, LEAD = 'Deputy speaker', 'Group leader'
nth = lambda s: next((w + ' deputy speaker' for n, w in ((r'1|(?i:prem|prim|first|erst|erste|primo)', 'First'), (r'2|(?i:seg|deux|secon|zwei|andre)', 'Second'), (r'3|(?i:terc|trois|third|terz|tred|dritt)', 'Third'), (r'4|(?i:cuar|quat|quar|four|fjer)', 'Fourth'), (r'5|(?i:cinq|quin|fift)', 'Fifth')) if re.match(r'\W*(?:%s)' % n, s)), DEP)
def cap(n):
    """names a site prints in capitals, in ordinary letters"""
    w = re.sub(r'\s+', ' ', n).strip(' .,;:').split(' ')
    low = {'DE', 'DA', 'DO', 'DOS', 'DAS', 'DEL', 'LA', 'DI', 'EP', 'EPSE', 'ÉPSE', 'ÉPOUSE', 'EPOUSE', 'VAN', 'VON', 'DER', 'E', 'Y'}
    return ' '.join((x.lower() if i and x in low else '-'.join(y[:1] + y[1:].lower() if "'" not in y and '’' not in y else y.title() for y in x.split('-'))) if x.isupper() and len(x) > 1 and not x.endswith('.') else x for i, x in enumerate(w))
TITLE = re.compile(r"^\s*(?:\d+\s*[.ºª°)]\s*)?(?:(?:M\.|Mr?s?\.?|Mme\.?|Mlle|Me\.|Dr\.?|Prof\.?|H\.?M\.?|S\.E\.|Hon\.?|Rep\.|Sen(?:ator|ador|adora)?\.?|Deputad[oa]|Diputad[oa] Nacional:)\s+)*")
def first(s):
    """LOMPO Dafidi: the surname in capitals goes last"""
    m = re.match(r"((?:[^\W\d_a-zß-ÿ][^\Wa-zß-ÿ]+[ -])+)([A-ZÀ-Ý][a-zß-ÿ'’-].*)$", s); return cap(m[2] + ' ' + m[1].strip()) if m else cap(s)
who = lambda s: first(TITLE.sub('', re.sub(r'\s*\((Interner Link|[^()]*)\)\s*;?\s*$|(?i:\s+[ée]pouse$)', '', s)))
js = lambda u: json.loads(F.get(u, 90000000))
live = lambda d: not d or str(d)[:10] >= TODAY

# ---------------- open data ----------------
def brazil_house():
    y = datetime.date.today().year + (datetime.date.today().month > 1) - 1; out = []; n = 57 + max(0, (y - 2023) // 4)
    for leg in (n, n - 1):
        u = 'https://dadosabertos.camara.leg.br/api/v2/legislaturas/%d/' % leg
        try: m = js(u + 'mesa')['dados']
        except Exception: m = []
        m = [x for x in m if live(x.get('dataFim'))]
        if not m: continue
        out = [[nth(x['titulo']), x['nome'], x['siglaPartido']] for x in m if 'Vice' in x['titulo']]
        out += [[('%s leader' % {'Governo': 'Government', 'Oposição': 'Opposition', 'Maioria': 'Majority', 'Minoria': 'Minority'}.get(x['bancada']['nome'], x['bancada']['nome'])) if x['bancada']['tipo'] != 'Partido Político' else LEAD, x['parlamentar']['nome'], x['parlamentar']['siglaPartido']] for x in js(u + 'lideres?itens=100')['dados'] if live(x.get('dataFim')) and re.match(r'L[íi]der', x['titulo'])]
        break
    return out
def brazil_senate():
    t = F.get('https://legis.senado.leg.br/dadosabertos/composicao/mesaSF.json').decode('utf8'); out = []
    for c in json.loads(t)['MesaSenado']['Colegiados']['Colegiado']:
        for x in c['Cargos']['Cargo']:
            post = ' '.join(x['Cargo']) if isinstance(x['Cargo'], list) else x['Cargo']
            if 'VICE' in post: out.append([nth(post), re.sub(r'^Senadora? ', '', x['NomeParlamentar']), x.get('Bancada', '').strip('()').split('-')[0]])
    kinds = {'Liderança de Partido': LEAD, 'Liderança do Governo': 'Government leader', 'Liderança da Oposição': 'Opposition leader', 'Liderança da Maioria': 'Majority leader', 'Liderança da Minoria': 'Minority leader'}
    for x in js('https://legis.senado.leg.br/dadosabertos/composicao/lideranca.json'):
        k = next((v for a, v in kinds.items() if x['descricaoTipoUnidadeLideranca'].startswith(a) and x['descricaoTipoUnidadeLideranca'].endswith('no Senado Federal')), None)
        if k and x['casa'] == 'SF' and x['siglaTipoLideranca'] == 'L': out.append([k, x['nomeParlamentar'], x.get('siglaPartido') or x.get('siglaPartidoFiliacao') or ''])
    return out
def netherlands():
    u = 'https://gegevensmagazijn.tweedekamer.nl/OData/v4/2.0/FractieZetelPersoon?' + up.quote("$filter=Verwijderd eq false and TotEnMet eq null and Functie eq 'Fractievoorzitter'&$expand=Persoon,FractieZetel($expand=Fractie)", safe="$=&,()'")
    return [[LEAD, ' '.join(x for x in (r['Persoon']['Roepnaam'] or r['Persoon']['Initialen'], r['Persoon']['Tussenvoegsel'], r['Persoon']['Achternaam']) if x), r['FractieZetel']['Fractie']['Afkorting']] for r in js(u)['value'] if r.get('Persoon') and not r['FractieZetel']['Fractie'].get('DatumInactief')]
def lithuania():
    t = F.get('https://apps.lrs.lt/sip/p2b.ad_seimo_frakcijos').decode('utf8'); out = []
    for f in re.finditer(r'(?s)<SeimoFrakcija [^>]*?padalinio_pavadinimas="([^"]*)"(.*?)</SeimoFrakcija>', t):
        for m in re.finditer(r'vardas="([^"]*)" pavardė="([^"]*)" pareigos="Frakcijos seniūn(?:as|ė)"', f[2]): out.append([LEAD, m[1] + ' ' + m[2], re.sub(r'&\w+;', '', f[1])])
    return out
def estonia():
    return [[LEAD, p['fullName'], f['name']] for p in js('https://api.riigikogu.ee/api/plenary-members') if p.get('active') for f in p.get('factions') or [] if f.get('active') and (f.get('membership') or {}).get('role', {}).get('code') == 'ESIMEES' and live(f['membership'].get('endDate'))]
def france_senate():
    out = []
    for r in js('https://data.senat.fr/data/senateurs/ODSEN_GENERAL.json')['results']:
        if r['Etat'] != 'ACTIF': continue
        n = r['Prenom_usuel'] + ' ' + r['Nom_usuel']
        if re.match(r'(?i)vice-pr', r.get('Fonction_au_Bureau_du_Senat') or ''): out.append([DEP, n, r['Groupe_politique']])
        if re.match(r'(?i)pr[ée]sidente?\b', r.get('Type_d_app_au_grp_politique') or ''): out.append([LEAD, n, r['Groupe_politique']])
    return out
OPEN = [('BRA|Chamber of Deputies', 'the Chamber of Deputies’ open data', 'https://dadosabertos.camara.leg.br/', brazil_house), ('BRA|Federal Senate', 'the Senate’s open data', 'https://legis.senado.leg.br/dadosabertos/', brazil_senate),
        ('NLD|House of Representatives', 'the House of Representatives’ open data', 'https://opendata.tweedekamer.nl/', netherlands), ('LTU|Parliament', 'the Seimas’ open data', 'https://www.lrs.lt/sip/portal.show?p_r=35391', lithuania),
        ('EST|The Estonian Parliament', 'the Riigikogu’s open data', 'https://api.riigikogu.ee/', estonia), ('FRA|Senate', 'the Senate’s open data', 'https://data.senat.fr/', france_senate)]

# ---------------- pages: each reader gets the page's text, one line per element ----------------
def text_lines(h):
    h = re.sub(r'(?is)<(script|style|noscript|svg).*?</\1>', '', h); h = re.sub(r'(?i)<img[^>]*?\balt="([^"]{6,90})"[^>]*>', r'\n[img] \1\n', h)
    h = re.sub(r'(?i)</?(b|strong|em|i|span|font|u|sup|small)\b[^>]*>', ' ', h)
    return [x for x in (re.sub(r'\s+', ' ', html.unescape(y)).strip() for y in re.split(r'<[^>]+>|\n', h)) if x]
lines = lambda u: text_lines(F.get(u).decode('utf8', 'replace'))
def near(L, post, off, party=None, start=None, stop=None, label=None):
    """the name stands a fixed number of lines from the post"""
    a = next((i for i, x in enumerate(L) if start and re.search(start, x)), 0); b = next((i for i, x in enumerate(L) if stop and i > a and re.search(stop, x)), len(L)); out = []
    for i in range(a, b):
        if re.fullmatch(post, L[i]) and 0 <= i + off < len(L): out.append([label or nth(L[i]), who(L[i + off]), L[i + party] if party is not None and 0 <= i + party < len(L) else ''])
    return out
def bundestag():
    out = []
    for s in sorted(set(re.findall(r'href="(?:https://www\.bundestag\.de)?/parlament/fraktionen/([\w-]+)"', F.get('https://www.bundestag.de/parlament/fraktionen').decode('utf8', 'replace')))):
        p = next((v for k, v in {'cdu': 'CDU/CSU', 'afd': 'AfD', 'spd': 'SPD', 'gr': 'Alliance 90/The Greens', 'linke': 'The Left'}.items() if k in s), s)
        try: L = lines('https://www.bundestag.de/parlament/fraktionen/' + s)
        except Exception as e: print('  Bundestag', s, str(e)[:60]); continue
        on = False
        for x in L:
            if x.endswith(':') or re.search(r'(?i)vorsitzende|geschäftsführer|vorstand|beisitzer|justi[tz]iar', x): on = bool(re.match(r'(?i)(fraktions)?vorsitzende[rn]?\s*:?$', x)); seen = 0
            elif on and not x.startswith(('(', '[')) and seen < 2: seen += 1; out.append([LEAD, who(x), p])      # never more than two lead a group
    return out
def dutch_senate():
    L = lines('https://www.eerstekamer.nl/fractievoorzitters'); out = []
    for i, x in enumerate(L):
        if x.startswith('Anciënniteit') and i > 1: out.append([LEAD, re.sub(r'^(?:(?:[a-z]+\.|Bgen|\(b\.d\.\)|ing|ir|MSc|LLM)\s*)+(?=[A-Z])', '', re.sub(r'( (MSc|MDR|MBA|MPA|MA|LL\.?M\.?|BSc|Bc\.?))+$', '', L[i - 2])), L[i - 1].replace('Fractie-', '')])
    return out
CYR = dict(zip('абвгдеёзийклмнопрстуфхцыэъь', 'a b v g d e yo z i y k l m n o p r s t u f kh ts y e'.split() + ['', ''])); CYR.update({'ж': 'zh', 'ч': 'ch', 'ш': 'sh', 'щ': 'shch', 'ю': 'yu', 'я': 'ya'})
def latin(s):
    s = re.sub(r'(ий|ый)\b', 'y', s); return ''.join((CYR[c.lower()].capitalize() if c.isupper() else CYR[c]) if c.lower() in CYR else c for c in s)
DUMA = {'ЕДИНАЯ РОССИЯ': 'United Russia', 'КПРФ': 'Communist Party', 'ЛДПР': 'LDPR', 'НОВЫЕ ЛЮДИ': 'New People', 'СПРАВЕДЛИВАЯ РОССИЯ': 'A Just Russia'}
def duma():
    L = lines('http://duma.gov.ru/duma/factions/'); out = []
    for i, x in enumerate(L):
        if x == 'Руководитель' and i > 3:
            n = L[i + 1].split(); p = L[i - 4]; out.append([LEAD, latin(' '.join([n[1], n[0]])), DUMA.get(p, latin(p).title())])
    return out
def ivory_house():
    L = lines('https://www.assnat.ci/?-vice-presidence-'); a = max((i for i, x in enumerate(L) if x == 'Vice-présidence'), default=0); out = [[DEP, who(x), ''] for x in L[a:a + 20] if re.match(r'\d+\. M', x)]
    t = ' '.join(lines('https://www.assnat.ci/?liste-des-groupes-parlementaires'))
    return out + [[LEAD, who(m[2]), re.sub(r'^(du |des |de la )', '', m[1]).strip()] for m in re.finditer(r'(?i)groupe parlementaire ([^,]{3,120}?),? présidé par ((?:M\.|Mme|Me\.) .*?)(?= \d+\. | Neuf| \w+ \(\d+\) | Coopération|$)', t)]
def paraguay():
    L = lines('https://diputados.gov.py/institucional/mesa-directiva')
    return [[nth(x.split()[-1]), who(L[i + 1]), re.search(r'\(([^()]*)\)?\s*$', L[i + 1])[1] if '(' in L[i + 1] else ''] for i, x in enumerate(L[:-1]) if re.match(r'VICEPRESIDENTE (PRIMERO|SEGUNDO)', x)]
def cape_verde():
    L = lines('https://www.parlamento.cv/mesa'); out = [[DEP, who(L[i - 2]), ''] for i, x in enumerate(L) if x == 'Vice-Presidente' and L[i - 1] == 'Cargo']
    L = lines('https://www.parlamento.cv/grupos_parlamentares'); p = ''
    for i, x in enumerate(L[:-1]):
        m = re.match(r'Composição da Direcção do Grupo Parlamentar d[oa] (.*?)(?: - .*)?$', x)
        if m: p = m[1]
        elif p and x == 'Presidente': out.append([LEAD, who(L[i + 1]), p])
    return out
def ivory_senate():
    L = lines('https://senat.ci/les-senateurs-bureau'); a = next(i for i, x in enumerate(L) if x == 'Les Vice-présidents'); out = []
    for x in L[a + 1:]:
        if re.search(r'(?i)questeur|secr[ée]taire|président', x): break
        if not x.startswith('['): out.append([DEP, who(x), ''])
    return out + [[LEAD, who(L[i - 1]), x.split('Parlementaire', 1)[-1].strip()] for i, x in enumerate(L) if re.match(r'(?i)présidente? du groupe parlementaire \S', x)]
def ireland(post): return lambda: [[DEP, L[i - 1][6:], ''] for L in [lines('https://www.oireachtas.ie/en/members/office-holders/')] for i, x in enumerate(L) if x == post and L[i - 1].startswith('[img] ')]
def colombia_house():
    out = []
    for w, n in (('primera', 'Primer'), ('segunda', 'Segund')):
        L = lines('https://www.camara.gov.co/integrantes-%s-vicepresidencia/' % w)
        for i, x in enumerate(L):
            if re.match(n + r'[oa]? Vicepresident[ea] (de )?(la )?C[áa]mara', x): out.append([nth(n), who(L[i + 2] if L[i + 1].startswith('[') else L[i + 1]), L[i + 5] if L[i + 3].startswith("Per") and not L[i + 5].startswith("[") else L[i + 6] if L[i + 3].startswith("Per") else '']); break
    return out
def colombia_senate():
    out = []
    for w in ('primera', 'segunda'):
        L = lines('https://www.senado.gov.co/index.php/el-senado/mesa-directiva/%s-vicepresidencia' % w)
        out += [[nth(w), who(L[i - 1]), ''] for i, x in enumerate(L) if i and re.fullmatch(r'(Primer|Segund)[oa]? Vicepresident[ea]', x)][:1]
    return out
def timor():
    L = lines('https://www.parlamento.tl/deputados/vice-presidentes'); a = next(i for i, x in enumerate(L) if x == 'I Legislatura')
    return [[DEP, L[i + 1], L[i + 2]] for i in range(a + 1, len(L) - 2) if L[i].startswith('[img] ') and L[i][6:] == L[i + 1] and 'Logo' not in L[i]]
PAGES = [('DEU|German Bundestag', 'bundestag.de', 'https://www.bundestag.de/parlament/fraktionen', bundestag), ('NLD|Senate', 'eerstekamer.nl', 'https://www.eerstekamer.nl/fractievoorzitters', dutch_senate), ('RUS|State Duma', 'duma.gov.ru', 'http://duma.gov.ru/duma/factions/', duma),
         ('CIV|National Assembly', 'assnat.ci', 'https://www.assnat.ci/?liste-des-groupes-parlementaires', ivory_house), ('CIV|Senate', 'senat.ci', 'https://senat.ci/les-senateurs-bureau', ivory_senate), ('PRY|Chamber of Deputies', 'diputados.gov.py', 'https://diputados.gov.py/institucional/mesa-directiva', paraguay),
         ('CPV|National Assembly', 'parlamento.cv', 'https://www.parlamento.cv/mesa', cape_verde), ('IRL|House of Representatives', 'oireachtas.ie', 'https://www.oireachtas.ie/en/members/office-holders/', ireland('Leas-Cheann Comhairle')), ('IRL|Senate', 'oireachtas.ie', 'https://www.oireachtas.ie/en/members/office-holders/', ireland('Leas-Chathaoirleach')),
         ('COL|House of Representatives', 'camara.gov.co', 'https://www.camara.gov.co/mesa-directiva', colombia_house), ('COL|Senate', 'senado.gov.co', 'https://www.senado.gov.co/index.php/el-senado/mesa-directiva', colombia_senate), ('TLS|National Parliament', 'parlamento.tl', 'https://www.parlamento.tl/deputados/vice-presidentes', timor),
         ('AGO|National Assembly', 'parlamento.ao', 'https://parlamento.ao/', lambda: near(lines('https://parlamento.ao/'), r'\dº? ?ª? ?Vice-Presidente', 1, -1)),
         ('BFA|People\'s Legislative Assembly', 'assembleenationale.bf', 'https://www.assembleenationale.bf/bure/depute', lambda: near(lines('https://www.assembleenationale.bf/bure/depute'), r'\de?r?e? Vice-président', -1)),
         ('CMR|Senate', 'senat.cm', 'https://senat.cm/?page_id=2289', lambda: near(lines('https://senat.cm/?page_id=2289'), r'(1[èe]re? )?Vice-Président du Sénat', -1))]

# ---------------- fact boxes in other languages ----------------
PAIRS = [(r'(\w+?)(\d+)_(?:type|typ|tipo|tipus|tip|nimetus|názov|functie|είδος|vrsta)', r'\1\2'), (r'tipo[_ ]lider(\d+)', r'líder\1|lider\1'), (r'(vezető\d+)[ _]titulus', r'\1'), (r'druh předsedy(\d+)', r'předseda\1'), (r'jenis ketua(\d+)', r'ketua\1|nama ketua\1'), (r'denominazione_(vicecapo|capo)(\d*)', r'\1\2')]
VICE = re.compile(r'(?i)vice|wakil|timbalan|deputy|pro temp|podpred|potpred|místopřed|wicemarsz|alelnök|aseesim|başkanvekil|başkan yard|provisio|provisó|stellvertr|ondervoor|varapuh|zëvend|phó|phò|pirmininko pav|priekšsēdētāja biedr|varafor')
NOT = re.compile(r'(?i)primer min|première? min|prime min|secret|segret|minist|commis|govern|gouvern|líder|lider\b|leader|lãnh|grupp|group|whip|républi|repúbli|repubbl|república')
def box(s):
    for m in re.finditer(r'\{\{', s[:6000]):
        d, i = 0, m.start()
        while i < len(s):
            if s[i:i + 2] == '{{': d += 1; i += 2; continue
            if s[i:i + 2] == '}}':
                d -= 1; i += 2
                if not d: break
                continue
            i += 1
        b = re.sub(r'(?is)<!--.*?-->|<ref[^>]*/>|<ref.*?</ref>', '', s[m.start():i])
        if b.count('=') < 8: continue
        f = {}
        for p in HB.depth_split(b[2:-2], '|')[1:]:
            if '=' in p: k, v = p.split('=', 1); f[k.strip().lower()] = v.strip()
        if any(re.fullmatch(t, k) for k in f for t, _ in PAIRS): return f
    return {}
def leaders(s):
    f, out = box(s), []
    for k, t in f.items():
        for rx, nk in PAIRS:
            m = re.fullmatch(rx, k)
            if not m or not t: continue
            v = next((f[m.expand(c)] for c in nk.split('|') if f.get(m.expand(c))), None)
            if v: out.append((int(re.sub(r'\D', '', k) or 0), HB.plain(HB.text(t)), v))
            break
    return sorted(out)
def names(v):
    out = []
    for x in re.split(r'\n|\s*;\s*|⟧\s*(?:,|and|&|y|e|et)\s*(?=⟦)|(?<=\))\s+(?=⟦|[A-ZÀ-Ý])', HB.text(v)):
        x = re.sub(r'^\s*(\d+\s*(px|º|ª|°|\.|\))\s*)+', '', HB.plain(x)); x = re.sub(r'^\d?(er|re|ère|e|nd|ème)\s', '', x); party = ''
        if '(' in x: party = re.search(r'\(([^()]*)', x)[1]; x = x[:x.index('(')]
        elif ',' in x: x, party = x.split(',', 1)
        x = x.strip(' ,.–-*'); party = '' if re.match(r'(?i)(dal|depuis|desde|since|from|ad interim)', party) or re.search(r'\d{4}', party) else party.strip()
        if 5 < len(x) < 50 and re.search(r'\w\s+\w', x) and not HB.NONAME.search(x) and not re.search(r'(?i)https?|px\b|vacan|vakant|\bmin(ister|istro)\b', x): out.append((x, party))
    return out
def other(D):
    want = json.load(open(os.path.join(os.path.dirname(HERE), 'data', 'house_officer_titles.json'), encoding='utf8')); by = {}
    for h, ts in want.items():
        for t in ts: l, n = t.split('|', 1); by.setdefault(l, {}).setdefault(n, []).append(h)
    for l, T in sorted(by.items()):
        ks = sorted(T)
        for i in range(0, len(ks), 25):
            try: d = json.loads(F.get('https://%s.wikipedia.org/w/api.php?' % l + up.urlencode({'action': 'query', 'prop': 'revisions', 'rvprop': 'content|timestamp', 'rvslots': 'main', 'titles': '|'.join(ks[i:i + 25]), 'redirects': 1, 'format': 'json', 'formatversion': 2})))['query']
            except Exception as e: print('not read:', l, ks[i], str(e)[:80], flush=True); continue
            back = {}
            for r in d.get('normalized', []) + d.get('redirects', []): back[r['to']] = back.get(r['from'], r['from'])
            for pg in d.get('pages', []):
                r = (pg.get('revisions') or [{}])[0]; L = leaders(((r.get('slots') or {}).get('main') or {}).get('content') or ''); t = back.get(pg['title'], pg['title'])
                o = []
                for _, post, v in L:
                    if VICE.search(post) and not NOT.search(post):
                        lab = 'President pro tempore' if re.search(r'(?i)pro temp|provis|provvis', post) else 'Vice chair, standing committee' if re.search(r'(?i)comit|standing|常', post) else nth(post)
                        for n, p in names(v): o.append([lab, n, p])
                if t in T: D[l + '|' + t] = {'read': TODAY, 'edited': r.get('timestamp', '')[:10], 'heads': [HB.plain(HB.text(v)) for _, _, v in L[:3]], 'o': o}
    print('articles in other languages:', sum(len(x) for x in by.values()), 'with deputies:', sum(bool(x['o']) for x in D.values()), flush=True)

def main(raw):
    p = raw + '/house_officers.json'; D = json.load(open(p)) if os.path.exists(p) else {}
    S, W = D.setdefault('sites', {}), D.setdefault('wiki', {})
    for h, label, url, fn in OPEN + PAGES:
        try: o = [[a, re.sub(r'\s+', ' ', n).strip(), re.sub(r'\s+', ' ', p).strip()[:70]] for a, n, p in fn()]
        except Exception as e: o = []; print('not read:', h, type(e).__name__, str(e)[:90], flush=True)
        seen = set(); o = [r for r in o if 4 < len(r[1]) < 60 and re.search(r'\w\.?\s+\w', r[1]) and not re.search(r'\d|https?:', r[1]) and not (tuple(r[:2]) in seen or seen.add(tuple(r[:2])))]
        if o: S[h] = {'read': TODAY, 's': label, 'u': url, 'o': o}
        print('%-40s %d' % (h, len(o)), '; '.join('%s: %s (%s)' % tuple(r) for r in o[:3]), flush=True)
    other(W)
    json.dump(D, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__': main(sys.argv[1])
