"""Round 3 of legislature.html (The Vote Comes Last): the story edits asked for on 26 December 2026.
Takes the round-2 data (data/base_round2.json) and returns the new parts, chapters, slides and records.
Every new figure is drawn from a source fetched for this round; the source link sits on the slide."""
import json, re, os, math
H = os.path.dirname(os.path.abspath(__file__))
SER = json.load(open(H + '/data/series_round3.json'))

C = {  # places used for the camera, pins and lines: [lng, lat]
 'Geneva': [6.14, 46.2], 'Brussels': [4.38, 50.84], 'Strasbourg': [7.77, 48.6], 'Luxembourg': [6.13, 49.61], 'New York': [-74.0, 40.75],
 'Washington': [-77.01, 38.89], 'London': [-0.125, 51.5], 'Paris': [2.32, 48.86], 'New Delhi': [77.21, 28.61], 'Brasília': [-47.86, -15.8],
 'Tokyo': [139.75, 35.68], 'Canberra': [149.13, -35.31], 'Cape Town': [18.42, -33.93], 'Nairobi': [36.82, -1.29], 'Jakarta': [106.83, -6.18],
 'Ottawa': [-75.7, 45.42], 'Berlin': [13.38, 52.52], 'Mexico City': [-99.13, 19.43], 'Buenos Aires': [-58.39, -34.61], 'Abuja': [7.49, 9.06],
 'Seoul': [126.98, 37.57], 'Cairo': [31.24, 30.04], 'Rome': [12.48, 41.9], 'Madrid': [-3.7, 40.42], 'Warsaw': [21.01, 52.23], 'Ankara': [32.85, 39.93],
 'Bengaluru': [77.59, 12.97], 'Mumbai': [72.88, 19.08], 'Bhopal': [77.41, 23.26], 'Surat': [72.83, 21.17], 'Guwahati': [91.74, 26.14],
 'Chandigarh': [76.78, 30.73], 'Jaipur': [75.79, 26.91], 'Jaisalmer': [70.91, 26.92], 'Lima': [-77.03, -12.05], 'Kampala': [32.58, 0.31],
 'Manila': [120.98, 14.58], 'Munich': [11.58, 48.14], 'Karlsruhe': [8.4, 49.01], 'Accra': [-0.19, 5.6], 'Dhaka': [90.38, 23.76], 'Quezon City': [121.09, 14.69],
 'Bangkok': [100.5, 13.75], 'Dublin': [-6.26, 53.35], 'Reykjavík': [-21.9, 64.15], 'Taipei': [121.56, 25.04], 'Santiago': [-70.65, -33.45], 'Helsinki': [24.94, 60.17]}
def pin(*names): return [[C[n][0], C[n][1], n] for n in names]
def arc(a, b): return [C[a] if isinstance(a, str) else a, C[b] if isinstance(b, str) else b]
WORLD = dict(p='The whole world', ll=[15, 18], z=1.15)
VDEM = 'https://www.v-dem.net/data/the-v-dem-dataset/'

def one(t, cap=1250):
    """Merge a text's paragraphs: one paragraph, or two when it runs long (split at the break nearest the middle)."""
    ps = [p.strip() for p in t.split('<br><br>') if p.strip()]
    tot = sum(len(p) for p in ps)
    if tot <= cap or len(ps) < 2: return ' '.join(ps)
    best, acc, cut = 1e9, 0, 1
    for i, p in enumerate(ps[:-1]):
        acc += len(p)
        if abs(acc - tot / 2) < best: best, cut = abs(acc - tot / 2), i + 1
    return ' '.join(ps[:cut]) + '<br><br>' + ' '.join(ps[cut:])

def step(cap, t, y='Today', p='The whole world', ll=None, z=1.15, w=0, add=None, arcs=None, pins=None, pl=None, ex=None, src='', data=None, m=None, nosrc=False):
    d = data and SER.get(data) or None
    if m is None:
        if data:
            m = 'Every country the source covers is shaded, in the classes shown in the key; those left clear are not in the source. Hover over a country for its figure.'
        elif add:
            m = 'The countries the slide names are shaded and each labelled point is a place the text names.'
        else:
            m = 'The lines and labelled points are the places the text names.'
        if arcs and not data and not add: m = 'The lines are drawn between the places the text names, to show the direction of authority; they are not a count of anything.'
    return {'y': y, 'p': p, 'll': ll or [15, 18], 'z': z, 'cap': cap, 't': t, 'w': w, 'nosrc': nosrc, 'reg': False, 'm': m, 'plt': None,
            'add': add or {}, 'arcs': arcs or [], 'an': [], 'pins': pins or [], 'pl': pl or [], 'ex': ex or [], 'src': src, 'net': None,
            'data': {'k': data} if data else None, 'rings': 0}

def count(k, pred): return sum(1 for v in SER[k]['v'].values() if pred(v[0]))
def n_of(k): return len(SER[k]['v'])

def records(base_n):
    """New documented records for this round. Returns (list, id -> index)."""
    R = []
    def rec(id, n, c, ll, y, status, d, inside, cite, url, org='', who=''):
        R.append({'id': id, 'n': n, 'c': c, 'lat': ll[1], 'lng': ll[0], 'y': y, 'status': status, 'd': d, 'inside': inside, 'cite': cite, 'url': url, 'org': org, 'who': who})
    rec('ipu_chrp', 'A record 1,027 cases of members of parliament whose rights were violated, in 58 countries', 'Switzerland', [6.16, 46.22], 2025, 'official',
        "The Inter-Parliamentary Union's Committee on the Human Rights of Parliamentarians examined a record 1,027 individual cases in 2025, in 58 countries. 83 per cent involved opposition members. The Union said suspension or loss of the seat and violations of freedom of expression were the main risks for opposition members.",
        'Most members of parliament whose rights are violated belong to the opposition.', 'Inter-Parliamentary Union, press release, December 2025',
        'https://www.ipu.org/news/press-releases/2025-12/over-1000-mps-suffered-human-rights-abuses-in-2025-according-ipu-figures', 'ipu', 'Inter-Parliamentary Union')
    rec('oecd_trust_cty', 'Trust in the national parliament runs from 19 per cent in Chile to 57 per cent in Luxembourg', 'Ireland', [-6.26, 53.34], 2024, 'official',
        "Ireland's Central Statistics Office tabulated the OECD Trust Survey 2023 figure for each of the 30 countries. High or moderately high trust in the national parliament was lowest in Chile (18.6 per cent), Czechia (19.7) and South Korea (20.6), and highest in Luxembourg (57.2), Switzerland (56.2), Norway and Finland (53.7 each). Only those four countries passed 50 per cent.",
        'In 26 of 30 surveyed countries, most people do not trust their parliament.', 'Central Statistics Office (Ireland), Trust Survey 2023: International Comparisons',
        'https://www.cso.ie/en/releasesandpublications/ep/p-trsic/trustsurveyinternationalcomparisons2023/results', 'oecd', 'OECD')
    rec('smith_dyn', 'Members from political families: over a quarter in Japan, under 2 per cent in Germany', 'United States', [-71.12, 42.37], 2018, 'study',
        "Daniel M. Smith's comparison of democracies finds that in most, members who followed a relative into the legislature hold between 5 and 10 per cent of seats. Japan, Ireland and Iceland stand out among wealthy democracies, alongside Taiwan, the Philippines and Thailand, which he calls the most dynastic country for which data are available. More than a quarter of Japan's House of Representatives has come from such families since 1996. Greece, Belgium and India sit between 10 and 15 per cent, and Germany under 2 per cent.",
        'Inherited seats are found in every democracy measured, and in some they are a quarter of the chamber.', 'Daniel M. Smith, Dynasties and Democracy (Stanford University Press, 2018), chapter 1',
        'https://www.sup.org/books/politics/dynasties-and-democracy/excerpt/chapter-1', '', 'Daniel M. Smith')
    rec('in_resort_hist', 'India: forty years of legislators moved to hotels before confidence votes', 'India', [77.59, 12.97], 2022, 'reported',
        "The Deccan Herald traces resort politics to Haryana in 1982, when Devi Lal took 48 legislators to a hotel in New Delhi and one escaped down a water pipe. Later episodes include Karnataka in 1983 and July 2019, Andhra Pradesh in 1984 and 1995, Gujarat in 1995, Tamil Nadu in 2017, Madhya Pradesh in March 2020, Rajasthan in July 2020 and Maharashtra in June 2022. The paper defines it as the measure parties take to make sure they keep the support of their own members, by gathering them where rivals cannot reach them.",
        'Parties guard their own members because they expect the other side to try to buy them.', 'Deccan Herald, The history of resort politics in India, June 2022',
        'https://www.deccanherald.com/india/the-history-of-resort-politics-in-india-1120326.html', '', 'Deccan Herald')
    rec('fr_fillon', 'France: a former prime minister is sentenced for paying his wife from parliamentary funds for a job she did not do', 'France', [2.32, 48.855], 2025, 'ruling',
        "On 17 June 2025 the Paris court of appeal gave François Fillon a four-year suspended prison sentence, a fine of 375,000 euros and a five-year ban on standing for office. His wife Penelope had been paid from public funds as his parliamentary assistant. She received a two-year suspended sentence and the same fine. An earlier appeal ruling in 2022 had imposed a year in prison, which France's highest court sent back for a new sentence.",
        'Hiring a relative as an assistant was legal. Paying one who did no work was not.', 'The Local France, 17 June 2025',
        'https://www.thelocal.fr/20250617/french-ex-pm-fillon-given-suspended-prison-sentence-over-wifes-fake-job', 'an_fr', 'Paris court of appeal')
    rec('de_masks', "Germany: the top criminal court rules that members' commissions on mask sales were not bribery", 'Germany', [8.4, 49.01], 2022, 'ruling',
        "Investigators alleged that Georg Nüßlein, a member of the Bundestag, received about 660,000 euros and Alfred Sauter, a member of the Bavarian state parliament, about 1.2 million euros for arranging sales of masks to public authorities in 2020. On 5 July 2022 the Federal Court of Justice held that this was not bribery of a member of parliament. The offence covers only what a member does in exercising the mandate, such as work in the chamber, committees and party groups. It does not cover outside activity, even when the member uses the standing and contacts of the office. The court said changing that was a matter for the legislature.",
        'Being paid for using the contacts of the office was outside the law on bribing members.', 'Legal Tribune Online, 12 July 2022; Bundesgerichtshof, order of 5 July 2022, StB 7-9/22',
        'https://www.lto.de/recht/nachrichten/n/bgh-stb7922-keine-strafbarkeit-bestechlichkeit-georg-nuesslein-alfred-sauter-maskenaffaere-corona-pandemie', '', 'Bundesgerichtshof')
    rec('us_stock', 'United States: 78 members of one Congress broke the law on reporting their share trades', 'United States', [-77.0, 38.895], 2023, 'reported',
        "The STOCK Act of 2012 requires members of Congress to report share trades within 45 days. Business Insider's count found that 78 members of the 117th Congress, which sat from 2021 to 2023, had failed to report trades on time as the law requires.",
        'The law on trading by members is broken often and openly.', 'Business Insider, January 2023',
        'https://news.yahoo.com/74-members-congress-violated-law-204007314.html', 'uscongress', 'Business Insider')
    rec('eu_door', 'European Union: more than half of former commissioners and a third of former members of parliament took jobs with lobby organisations', 'Belgium', [4.375, 50.845], 2017, 'study',
        "Transparency International EU examined the careers of 485 former members of the European Parliament and 27 former commissioners who had left the institutions after the previous term. It reported on 31 January 2017 that more than half of the former commissioners and about a third of the former members who had left politics were working for organisations on the Union's lobby register.",
        'For many, the seat is followed by a job with those who lobby it.', 'Transparency International EU, Access All Areas, 31 January 2017',
        'https://transparency.eu/access-all-areas/', 'ep', 'Transparency International EU')
    rec('id_omnibus', 'Indonesia: one law amends 79 others and the constitutional court finds the way it was made unconstitutional', 'Indonesia', [106.8, -6.21], 2021, 'ruling',
        "The Job Creation Law, passed by the House of Representatives on 5 October 2020, amended 79 existing acts in a single text of about 1,000 pages. On 25 November 2021 the Constitutional Court declared it conditionally unconstitutional and gave the government and the House two years to repair it. On 30 December 2022 the president replaced it by emergency regulation, which the House passed into law on 21 March 2023.",
        'A court found fault with how the law was made, and the government re-issued it by decree.', 'Wikipedia, 2020 Omnibus Law on Job Creation, with the court summaries it cites',
        'https://en.wikipedia.org/wiki/2020_Omnibus_Law_on_Job_Creation', '', 'Constitutional Court of Indonesia')
    rec('ca_c38', 'Canada: one budget bill changes roughly 70 acts', 'Canada', [-75.7, 45.425], 2012, 'adopted',
        "Bill C-38, the budget implementation act that received royal assent on 29 June 2012, amended or repealed roughly 70 acts. Besides the budget it reduced the number of environmental assessments required, repealed the act on reporting under the Kyoto Protocol and the Fair Wages Act, abolished the office of inspector general of the intelligence service and raised the retirement age for some federal pensions.",
        'Changes that could have been 70 separate debates were one vote.', 'Centre for Constitutional Studies, University of Alberta, August 2012',
        'https://www.constitutionalstudies.ca/2012/08/the-omnibus-budget-implementation-bill-balancing-democratic-accountability-with-legislative-efficiency/', '', 'Centre for Constitutional Studies')
    rec('us_gerry', 'United States: district maps give one party about 16 extra House seats', 'United States', [-73.99, 40.72], 2024, 'study',
        "The Brennan Center for Justice estimated that the district maps used in 2024 gave Republicans an advantage of around 16 seats in the House of Representatives compared with fair maps. Republicans had drawn 191 districts, 44 per cent of the total, and Democrats 75. The rest were drawn by commissions, courts or divided governments.",
        'In 266 of 435 districts, one party drew the lines its own candidates run in.', 'Brennan Center for Justice, How Gerrymandering Tilts the 2024 Race for the House',
        'https://www.brennancenter.org/our-work/research-reports/how-gerrymandering-tilts-2024-race-house', 'brennan', 'Brennan Center for Justice')
    rec('cdf_spread', "Members' own development funds: India 1993, Ghana 1996, Kenya 2003", 'India', [77.2, 28.62], 2003, 'adopted',
        "Constituency development funds give each member a share of public money to spend on projects in the member's own constituency. India created its Members of Parliament Local Area Development Scheme in 1993. Ghana gave members a share of a district fund in 1996. Kenya created its Constituency Development Fund in 2003, after which such funds spread to other African countries and beyond.",
        'A fund the member controls turns public spending into a personal favour.', 'Wikipedia, Constituency Development Fund, with the studies it cites',
        'https://en.wikipedia.org/wiki/Constituency_Development_Fund', '', '')
    return R, {r['id']: base_n + i for i, r in enumerate(R)}

KEEP = re.compile(r'corrupt|fraud|brib|embezzl|launder|misappropriat|\btax|abuse of (power|office|authority)|illegal advantage|influence peddling|campaign finance|breach of trust|misuse of corporate|racketeer|insider trading|expenses|malfeasance|extortion|illegal interest|conflict of interest|kickback|vote buying|escroquerie|favou?ritism|graft|misconduct in public office', re.I)
def cases(base_n, ISO):
    """Legislators with a conviction for a corruption or financial offence on the public record (round 8: read 30 December 2026).
    data/convictions_r8.json is made by tools/fetch_convictions.py and tools/place_convictions.py: Wikidata entries, plus members of the
    United States Congress from GovTrack's misconduct database, each at a place tied to the person."""
    raw = json.load(open(H + '/data/convictions_r8.json', encoding='utf8'))
    out = []; per = {}
    WHERE = {'seat': 'The point is drawn at {pl}, the constituency named on the seat.', 'region': 'The point is drawn in {pl}, the state or region the seat belongs to.',
             'birth': 'The point is drawn at {pl}, where the member was born, because the record names no constituency.',
             'capital': 'The point is drawn at the capital, because the record gives no nearer place.', 'statecap': 'The point is drawn at {pl}, the capital of the state the member represented.'}
    for d in raw:
        iso = d['iso']
        if iso not in ISO: continue
        per[iso] = per.get(iso, 0) + 1
        desc = (' (' + d['desc'] + ')') if d['desc'] else ''; seat = (', as ' + d['seatof']) if d['seatof'] and d['src'] == 'wd' else ''
        if d['src'] == 'gt':
            body = (d['n'] + ' sat in the United States Congress as ' + d['seatof'] + '. GovTrack\'s Congressional Misconduct Database records a conviction or guilty plea in ' + str(d['yr']) + '. Its entry reads: ' + d['text']
                    + ('' if d['text'].endswith('.') else '.') + ' ')
            cite = "GovTrack, Congressional Misconduct Database, read 30 December 2026"
        else:
            body = (d['n'] + desc + ' has held a seat in a legislature' + seat + '. Wikidata, read on 30 December 2026, lists a conviction for: ' + ', '.join(d['cr'])
                    + '. The entry does not give the date, and a conviction can be overturned on appeal, so the linked ' + ('article' if d['art'] else 'Wikidata entry') + ' is the place to check the case and how it ended. ')
            cite = 'Wikidata (property: convicted of), read 30 December 2026' + ('; English Wikipedia article' if d['art'] else '')
        out.append({'id': d['id'], 'n': d['n'] + ': ' + ', '.join(d['cr'][:3]), 'c': ISO[iso], 'lat': d['lat'], 'lng': d['lng'], 'y': d.get('yr', 2026), 'status': 'listed',
            'd': body + WHERE[d['kind']].format(pl=d['pl']),
            'inside': 'One of the legislators whose public record lists a conviction for a corruption or financial offence.', 'cite': cite, 'url': d['url'], 'org': '', 'who': ''})
    return out, per
