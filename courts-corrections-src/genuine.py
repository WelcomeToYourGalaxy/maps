# -*- coding: utf-8 -*-
"""What counts as a criticism. Commander's rule of January 2027: a country gets an entry only for something that is wrong there,
never because a worldwide table has a row for it. build.py asks weak() about every text written from data. Entries researched by hand are never dropped.
A law or a constitution that is merely silent, a middling survey score or an ordinary number is not evidence of harm."""
import re
ALWAYS = set('stacking oldlaw plea costs adult_court inspect who_picks race forfeit life_nopar comp witnesses'.split())
MILD = {'Bribes in the courts', 'Pressure on the courts from the government', 'Crimes that go unsolved', 'Not everyone is treated alike', 'People taken away and never explained',
        'A minimum sentence that the law sets in advance', 'Prosecuted for having drugs'}
# countries where the United States Commission on International Religious Freedom found that the state used its law on insulting religion between 2014 and 2018
BLUSED = set('PAK IRN RUS IND EGY IDN YEM BGD SAU KWT MYS LKA KAZ MMR MDV NPL THA PHL SGP KGZ BHR ARE DZA JOR AFG LBN IRQ LBY OMN TUR ITA POL ESP AUT DEU NGA SDN TUN MWI MRT ZWE'.split())
BLNUM = {'PAK': 184, 'IRN': 96, 'RUS': 58, 'IND': 51, 'EGY': 44, 'IDN': 39, 'YEM': 24, 'BGD': 19, 'SAU': 16, 'KWT': 15}
BLSRC = ["United States Commission on International Religious Freedom, Violating Rights: Enforcing the World's Blasphemy Laws (2020)", 'https://www.uscirf.gov/publication/violating-rights-enforcing-worlds-blasphemy-laws']
# unpaid fines: countries where a report says that it happens, not only that the law allows it
FINEUSED = set('DEU COD NGA KEN CHE KOR AUS GHA CHL CMR CIV MDG COG BEN'.split())
CONUSED = set('ERI SGP UKR RUS ARM AZE BLR KOR TUR TKM TJK CUB EGY ISR MMR'.split())
num = lambda p: float(re.search(r'([\d.]+) per cent', p)[1]) if re.search(r'([\d.]+) per cent', p) else None
def rank(p):
    m = re.search(r'(\d+)(?:st|nd|rd|th) of 143', p); return int(m[1]) if m else None
def weak(mid, i, head, p, held):
    """head: the heading, p: the first paragraph, held: how many prisoners the country has"""
    if mid in ALWAYS or head in MILD: return not (mid == 'who_picks' and head in ('Judges picked by the people in power', 'The council that protected judges was dissolved'))
    if mid == 'women': return (num(p) or 0) < 9 or (held or 0) < 300
    if mid == 'promises': return head != 'No constitution in use'
    if mid == 'hold': return not re.search(r'lets the police keep you for up to', p) or '48 hours' in head
    if mid in ('unequal', 'rehab', 'investig'): return (rank(p) or 0) < 115
    if mid == 'special_courts': return 'sets up military' in p[:120]
    if mid == 'prison_labour': return 'bans forced labour, and then makes' in p
    if mid == 'hiv': return i not in ('UZB', 'RUS', 'BLR', 'USA')
    if mid == 'disenfranch': return 'ACE Electoral' in p or 'constitution itself allows' in p
    if mid == 'pretrial': return (num(p) or 0) < 35 or (held or 0) < 100
    if mid == 'overcrowd': return (num(p) or 0) < 110
    if mid == 'deaths': return 'below the middle' in p or 'close to the middle' in p
    if mid == 'death': return 'kept it for exceptional ones' in p or ('at least ten years' in p and 'sentenced' not in p)
    if mid == 'drugs': return False
    if mid == 'status_crimes': return p.startswith('Most people in')
    if mid == 'lawyer': return p.startswith('On paper')
    if mid == 'badlaw': return 'parliament mostly makes laws in the proper way' in p
    if mid == 'jud_immunity': return 'about half of the time' in p
    if mid == 'union': return 'fourth worst' in p and p.rstrip().endswith('for 2026.')
    if mid == 'conscript': return i not in CONUSED
    if mid == 'fines_jail': return i not in FINEUSED
    if mid == 'mand_min': return True
    if mid == 'psych': return i != 'JPN'
    if mid == 'children': return not re.search(r'arrest a child of (six|seven|eight|nine|ten|eleven)\b|no lowest age|no age', p)
    if mid == 'abort': return 'after a rape' in p and 'does not allow it' not in p and i != 'POL'
    if mid == 'blasph': return i not in BLUSED
    if mid == 'conv_rate': return (num(p) or float((re.search(r'([\d.]+) in every hundred', p) or [0, 0])[1])) < 98 or 'In 2016' in p
    if mid == 'absentia': return 'described its law to the Council of Europe' in p
    if mid == 'aftersent': return 'a very small part' in p or bool(re.search(r'\b[1-4] in every thousand', p))
    if mid == 'solitary':
        d = [int(x) for x in re.findall(r'up to (\d+)', p)]; return head == 'Alone in a punishment cell' and p.startswith('If you break') and bool(d) and max(d) <= 15
    if mid == 'migrants': return not re.search(r'hold you for up to (a year|eighteen months|sixteen months|three years|two years)', p)
    if mid == 'sexwork': return bool(re.search(r'penalty is a (small )?fine|mostly leave people alone|often look away', p))
    return False
