"""Constitution clauses read one by one (round thirty-five).

The automatic build tags a veto or a citizens' initiative only where the
Constitute Project's topic tags mark the clause, and it states an override
vote only where a fraction appears in that tagged clause. This file records
what each clause actually says, read from the full constitution text in the
build cache, for the countries the screen in round thirty-four listed.

Fields (all optional):
  veto  True / False    whether the constitution lets the head of state send a passed bill back
  vart  str             the article that says so
  ovr   str             what the legislature needs to pass it anyway, written to follow "with "
                        (None: the clause sets no vote beyond passing it again)
  vby   'hog'           the veto belongs to the head of government, not the head of state
  vtext str             a sentence that replaces the standard veto sentence, where it would be wrong
  ini   True / False    whether citizens themselves can put a bill to the legislature
  itext str             a sentence that replaces the standard initiative sentence, where citizens'
                        route is not a bill to the legislature (a constitutional change, a direct vote)
  inin  str             how many, written to follow "with "
  iart  str             the article that says so
  note  str             why, for whoever reads this file next; not shown on the page
  src   dict            {'l': label, 'u': url}: the text read, where it is not the Constitute one

A reading overrides the automatic tag. Countries with no sitting legislature
(Sudan, Guinea-Bissau, Haiti, Yemen, Kuwait while its Assembly is suspended)
are read but left with the automatic result: the page does not show a veto
where nobody is passing laws.
"""

SAME = 'the same simple majority as the first time'

R = {
    # ---------------------------------------------------------------- vetoes with no tag
    'IRL': dict(veto=False, note='Art 26 lets the President refer a bill to the Supreme Court, and Art 27 lets the Seanad and Dail members ask the President to put it to the people; neither is a veto.'),
    'HUN': dict(veto=True, vart='Article 6(5)', ovr=SAME, note='Returned once; the National Assembly "decide[s] on its adoption again". Art 6(4) is a separate referral to the Constitutional Court.'),
    'POL': dict(veto=True, vart='Article 122(5)', ovr='a three-fifths vote of the Sejm, with at least half of all deputies present'),
    'PRT': dict(veto=True, vart='Article 136', ovr='a majority of all members (two thirds of those present for organic laws, foreign relations and some other subjects)'),
    'MEX': dict(veto=True, vart='Article 72(c)', ovr='a two-thirds vote in each chamber'),
    'KEN': dict(veto=True, vart='Article 115', ovr='a two-thirds vote of the members of the National Assembly, and of the county delegations in the Senate for bills the Senate must also approve'),
    'BRA': dict(veto=True, vart='Article 66', ovr='a majority of all deputies and of all senators, voting in a joint session'),
    'CYP': dict(veto=False, note='Already in NOVETO: Art 50 gives the President and Vice-President a veto only over foreign affairs, defence and security laws, and Art 51 a return for reconsideration that the House can simply repeat.'),
    'KOR': dict(veto=True, vart='Article 53', ovr='a two-thirds vote of the members present, with more than half of all members attending'),
    'BGD': dict(veto=True, vart='Article 80', ovr=SAME, note='Not for money bills. After a second passage the President must assent within seven days.'),
    'PHL': dict(veto=True, vart='Article VI, Section 27', ovr='a two-thirds vote of all members of each chamber'),
    'TGO': dict(veto=True, vby='hog', vart='Article 32', ovr=None,
                vtext='In Togo that is the President of the Council, who can first ask Parliament to read the bill again (a veto); Parliament cannot refuse, and passing the bill again overturns it.', note='2024 constitution: the President of the Council promulgates laws and may ask for a new reading, which cannot be refused. No special majority is set.'),
    'GNQ': dict(veto=True, vart='Article 72', ovr=None, note='The President may ask for a second or third reading; no special majority is set.'),
    'GMB': dict(veto=True, vart='Section 100', ovr='a two-thirds vote of all members of the National Assembly'),
    'GNB': dict(note='Round thirty-eight read the 2026 constitution (Law 05/2026, approved by referendum 30 August 2026): Art 81(1)(c) veto within 30 days, '
                     'Art 81(2) not signing counts as a veto, Art 81(3) overcome by two thirds of deputies in office; Art 108 bills come from deputies and the '
                     'Government only. No National Assembly has been elected under it, so the veto is left unset (the 1996 text had Art 69, also two thirds).',
                src={'l': 'Constitution of Guinea-Bissau (Law 05/2026), Boletim Oficial no. 8, 24 February 2026, via FAOLEX', 'u': 'https://faolex.fao.org/docs/pdf/gbs247821.pdf'}),
    'CMR': dict(veto=True, vart='Article 19', ovr='a majority of all members of the National Assembly'),
    'LBR': dict(veto=True, vart='Article 35', ovr='a two-thirds vote of the members in each chamber'),
    'MUS': dict(veto=True, vart='Section 46(2)', ovr=SAME, note='The President acts here in his own deliberate judgment, not on advice; once passed again the President must assent.'),
    'UGA': dict(veto=True, vart='Article 91', ovr='a two-thirds vote of all members of Parliament', note='A first return can be met by passing the bill again; if the President refuses a second time, two thirds of all members make it law without assent.'),
    'STP': dict(veto=True, vart='Article 83', ovr=None, note='Text says "the qualified majority of the deputies" without defining it in that article.'),
    'SLE': dict(veto=True, vart='Section 106', ovr='a two-thirds vote of all members of Parliament'),
    'SDN': dict(note='No legislature sits; left unset.'),
    'SGP': dict(veto=False, note='Arts 22E, 22H, 144 and 148A let the President withhold assent only to bills touching the reserves or the President\'s own discretionary powers. There is no general veto.'),
    'BHR': dict(veto=True, vart='Article 35', ovr='a two-thirds vote of the members of both chambers'),
    'TLS': dict(veto=True, vart='Article 88', ovr='a majority of all members (two thirds of those present for some laws)'),
    'FSM': dict(veto=True, vart='Article IX, Section 22', ovr='a three-quarters vote of the state delegations, each casting one vote'),
    'MNG': dict(veto=True, vart='Article 33', ovr='a two-thirds vote of the members present and voting'),
    'BOL': dict(veto=True, vart='Article 163', ovr='a majority of the members present', note='If the Assembly finds the observations unfounded, its own President promulgates the law.'),
    'MDV': dict(veto=True, vart='Section 91', ovr='a majority of all members'),
    'PAK': dict(veto=True, vart='Article 75', ovr='a majority of the members of both houses present and voting, sitting together', note='Not for money bills.'),

    # ---------------------------------------------------------------- tagged vetoes, override now read
    'FIN': dict(vart='Section 77', ovr=SAME, note='If Parliament readopts the Act without material changes it enters into force without confirmation.'),
    'LTU': dict(vart='Article 72', ovr='a majority of all members (three fifths for a constitutional law)'),
    'ITA': dict(vart='Article 74', ovr=SAME),
    'TUR': dict(vart='Article 89', ovr='a majority of all members'),
    'URY': dict(vart='Article 138', ovr='a three-fifths vote of the members present in each chamber, sitting together'),
    'EST': dict(vart='Article 107', ovr=SAME, note='If passed again unamended, the President must proclaim it or ask the Supreme Court to declare it unconstitutional.'),
    'LVA': dict(vart='Article 71', ovr=SAME, note='Art 72 is a separate power: suspend proclamation for two months, after which a tenth of voters can force a referendum.'),
    'UKR': dict(vart='Article 94', ovr='a two-thirds vote of all members'),
    'MKD': dict(vart='Article 75', ovr='a majority of all members (two thirds for laws that needed two thirds the first time)'),
    'AZE': dict(vart='Article 110', ovr='a larger majority than the first time: 95 of the 125 members for a law first passed by 83, or 83 for one first passed by 63'),
    'MNE': dict(vart='Article 94', ovr=SAME),
    'SRB': dict(vart='Article 113', ovr='a majority of all members'),
    'PER': dict(vart='Article 108', ovr='a majority of all members of Congress'),
    'IND': dict(vart='Article 111', ovr=SAME, note='Not for money bills.'),
    'TON': dict(vart='Clause 68', vtext='The King can withhold his sanction from a law the Legislative Assembly has passed, and the Assembly may not discuss that law again until its next session.'),
    'VEN': dict(vart='Article 214', ovr='a majority of the deputies present'),
    'ECU': dict(vart='Article 138', ovr='a two-thirds vote of all members, and for an objection to the whole bill only after a year has passed'),
    'HTI': dict(note='Objections are rejected by the majority set in Art 117. No parliament sits; left unset.'),
    'YEM': dict(note='Return answered by a majority of the House. Mandate expired; left unset.'),
    'NIC': dict(vart='Article 143', ovr='a majority of all members'),
    'KWT': dict(vart='Article 66', ovr='a two-thirds vote of all members, or a majority of all members in a later session', note='The National Assembly has been suspended since May 2024; the page shows no veto while it is.'),
    'LAO': dict(vart='Article 61', ovr=SAME, note='One-party state; the page does not show a veto for this class.'),
    'TJK': dict(vart='Article 62', ovr='a two-thirds vote of all members of both chambers'),
    'THA': dict(vart='Section 146', ovr='a two-thirds vote of all members of both houses'),
    'AFG': dict(note='Art 94 of the 2004 constitution, which no longer applies; left unset.'),
    'COM': dict(vart='Article 64', ovr='a majority of all members'),
    'COG': dict(vart='Article 85', ovr='a two-thirds vote of all members of both chambers, sitting together'),
    'CIV': dict(vart='Article 74', ovr='a majority of all members of Parliament, sitting together'),
    'MDG': dict(note='New deliberation, no special majority. Military rule since October 2025; left unset.'),
    'MRT': dict(vart='Article 70', ovr='a majority of all members of the National Assembly'),
    'MAR': dict(vart='Article 95', ovr=None, note='The King may ask for a new reading, which cannot be refused; no special majority is set.'),
    'NER': dict(note='Absolute majority of members. Military rule; left unset.'),
    'RWA': dict(vart='Article 106', ovr='a two-thirds vote (three quarters for organic laws)'),
    'SEN': dict(vart='Article 73', ovr='a three-fifths vote of all members'),
    'SYC': dict(vart='Article 88', ovr='a two-thirds vote of all members, no sooner than three months later'),
    'SWZ': dict(note='The King refers provisions to a joint sitting. Absolute monarchy class; left unset.'),

    # ---------------------------------------------------------------- initiative wording with no tag
    'AUT': dict(ini=True, iart='Article 41', inin='the signatures of 100,000 voters, or of one sixth of the voters in each of three states'),
    'ROU': dict(vart='Article 77', ovr=SAME, note='Only once per law.', ini=True, iart='Article 74',
                inin='the signatures of 100,000 voters, from at least a quarter of the counties with 5,000 in each'),
    'ALB': dict(ini=True, iart='Article 81', inin='the signatures of 20,000 voters'),
    'GEO': dict(ini=True, iart='Article 45', inin='the signatures of 25,000 voters'),
    'ARM': dict(ini=True, iart='Article 109', inin='the signatures of 50,000 voters',
                note='If the National Assembly rejects it, 300,000 more signatures put it to a referendum (Art 204).'),
    'GHA': dict(veto=True, vart='Article 106', ovr='a two-thirds vote of all members of Parliament', ini=False, note='Bills are introduced by members of Parliament; no citizens\' initiative.'),
    'CHN': dict(ini=False, note='No citizens\' initiative.'),
    'RUS': dict(ini=False, note='Art 104 gives legislative initiative to the President, the Federation Council, deputies, the Government, regional legislatures and the top courts only.'),
    'BGR': dict(vart='Article 101', ovr='a majority of all members', ini=False, note='Art 87: bills come from members and the Council of Ministers only. Art 132a is about the judicial inspectorate.'),
    'KAZ': dict(ini=False, note='2026 text: bills come from the President, members and the Government (round thirty-four).'),
    'MLT': dict(ini=False, note='The abrogative referendum is in the Referenda Act, not the constitution.'),
    'TKM': dict(veto=True, vart='Article 71', ovr='a two-thirds vote of all deputies', ini=False, note='Art 83: legislative initiative belongs to the President, deputies, the Cabinet and the Supreme Court. Art 126 is a local referendum.'),
    'CPV': dict(veto=True, vart='Article 149', ovr='a majority of all deputies in office', ini=False,
                note='Art 109: 30,000 citizens can ask the President to call a referendum, which also needs the National Assembly and the Council of the Republic to agree. That is not a proposal to the legislature.'),
    'MWI': dict(ini=False), 'PRK': dict(ini=False), 'MYS': dict(ini=False),
    'KGZ': dict(veto=True, vart='Article 87', ovr='a two-thirds vote of all deputies', ini=True, iart='Article 85', inin='the signatures of 10,000 voters'),
    # ---------------------------------------------------------------- presidential systems the round thirty-four screen missed
    'FRA': dict(veto=True, vart='Article 10', ovr=None, note='The President may ask Parliament to reopen debate on an Act, which cannot be refused; no special majority is set.'),
    'IDN': dict(veto=False, note='Art 20(5): a jointly approved bill the President does not sign becomes law after 30 days.'),
    'SUR': dict(note='Art 80 requires the President to approve bills but sets no procedure for refusing; left unset.'),
    'LKA': dict(veto=False, note='The President has no veto over Acts of Parliament. Art 154H lets a provincial governor return a provincial statute.'),
    'TZA': dict(veto=True, vart='Article 97', ovr='a two-thirds vote of all members (without it the bill must wait six months before going back to the President)'),
    'TUN': dict(veto=True, vart='Article 103', ovr='a two-thirds vote'),
    'ZMB': dict(veto=True, vart='Article 66', ovr='a two-thirds vote of all members of Parliament'),
    'ZWE': dict(veto=True, vart='Section 131', ovr='a two-thirds vote of all members of the National Assembly'),
    'SSD': dict(veto=True, vart='Article 85', ovr='a two-thirds vote of all members of both houses'),
    'BDI': dict(veto=True, vart='Article 202', ovr='a three-fifths vote of the deputies and of the senators'),
    'DJI': dict(veto=True, vart='Article 34', ovr=None, note='A second reading; no special majority is set.'),
    'NAM': dict(veto=True, vart='Article 56', ovr='a two-thirds vote of all members of the National Assembly (with less, the President can refuse again and the bill lapses)'),
    'NGA': dict(veto=True, vart='Section 58', ovr='a two-thirds vote in each house'),
    'TWN': dict(veto=True, vart='Additional Articles, Article 3',
                vtext='In Taiwan the Executive Yuan, with the President\'s approval, can ask the Legislative Yuan to reconsider a bill (a veto); if more than half of all members uphold it, the Premier must accept it.'),
    'TCD': dict(veto=True, vart='Article 87', ovr=None, ini=False,
                src={'l': 'Constitution of Chad (2023, as revised 3 October 2025), French text, via the Digithèque MJP', 'u': 'https://mjp.univ-perp.fr/constit/td2023.htm'},
                note='Not in the Constitute cache. Art 87: the President may ask Parliament for a new deliberation, which cannot be refused; no special majority is set. Art 142: bills come from the Government and members of Parliament only.'),
    'CAF': dict(veto=True, vart='Article 74', ovr='a two-thirds vote of all members of the National Assembly', ini=False,
                src={'l': 'Constitution of the Central African Republic (30 August 2023), French text, via the Digithèque MJP', 'u': 'https://mjp.univ-perp.fr/constit/cf2023.htm'},
                note='Not in the Constitute cache. Art 74: the new deliberation cannot be refused and must happen in the same session. Art 118: bills come from the Government and deputies only.'),
    # round thirty-eight
    'MMR': dict(veto=True, vart='Sections 105 and 106', ovr=SAME,
                note='S105: the President signs within 14 days or sends the bill back with comments. S106: the Assembly of the Union may amend it or '
                     'approve it as it was by resolution, and the President must then sign within seven days or it becomes law anyway.'),
    'GIN': dict(veto=True, vart='Article 127', ovr='a two-thirds vote of all the members of the chamber asked to reconsider it (the National Assembly or the Senate)', ini=False,
                src={'l': 'Constitution of Guinea (26 September 2025), French text, via the Digithèque MJP', 'u': 'https://mjp.univ-perp.fr/constit/gn2025.htm'},
                note='Not in the Constitute cache. Art 127: the new deliberation cannot be refused; two thirds of members are needed. Art 117: bills come from '
                     'deputies, senators and the Government. Art 20 lets voters petition to put a subject on a chamber\u2019s agenda, which is not a bill.'),
    'GAB': dict(veto=True, vart='Article 52', ovr='a two-thirds vote of the members of Parliament (if it is passed unchanged, the President then sends it to the Constitutional Court before signing)', ini=False,
                src={'l': 'Constitution of Gabon (19 December 2024), French text, via the Digithèque MJP', 'u': 'https://mjp.univ-perp.fr/constit/ga2024.htm'},
                note='Not in the Constitute cache. Art 52: the new deliberation cannot be refused; two thirds of members are needed. Art 100: bills come from the President and Parliament only.'),
}

# Belarus is both a tagged veto and an initiative; keep its two readings in one entry.
R['BLR'] = dict(vart='Article 100', ovr='a two-thirds vote of all members of each chamber',
                ini=True, iart='Article 99', inin='the signatures of 50,000 voters')
for k in ('BGD', 'GNB', 'CIV', 'SWZ', 'YEM'):
    R.setdefault(k, {}).setdefault('ini', False)

# ---------------------------------------------------------------- round thirty-six: the 32 initiatives the automatic test passed, read one by one
# The test only looked for citizens' words in a clause tagged "initiative". Each was read for whether
# citizens put a bill to the national legislature, or only ask for a referendum, or act only locally.
V = 'the signatures of '
INI36 = {
    'FIN': dict(iart='Section 53', inin=V + '50,000 voters'),
    'LTU': dict(iart='Article 68', inin=V + '50,000 voters, and the Seimas must consider it'),
    'ITA': dict(iart='Article 71', inin=V + '50,000 voters'),
    'URY': dict(iart='Article 79', inin=V + 'a quarter of all registered voters'),
    'LVA': dict(iart='Article 78', inin=V + 'a tenth of the electorate; if the Saeima does not adopt it unchanged, it goes to a vote of the people'),
    'SVN': dict(iart='Article 88', inin=V + '5,000 voters'),
    'MKD': dict(iart='Article 71', inin=V + '10,000 voters'),
    'AZE': dict(iart='Article 96', inin=V + '40,000 voters'),
    'MNE': dict(iart='Article 93', inin=V + '6,000 voters, through a member of Parliament they authorise'),
    'UZB': dict(iart='Article 98', inin=V + '100,000 voters'),
    'LIE': dict(iart='Article 64', inin=V + '1,000 voters, or resolutions of three communes'),
    'SRB': dict(iart='Article 107', inin=V + '30,000 voters'),
    'ARG': dict(iart='Article 39', inin='the signatures the law requires, which may not exceed 3% of the national voter register and must come from across the provinces; Congress must deal with it within twelve months'),
    'PER': dict(iart='Article 107', inin='the number of signatures set by law'),
    'VEN': dict(iart='Article 204', inin=V + '0.1% of registered voters'),
    'PRY': dict(iart='Article 123', inin='the number of signatures set by law'),
    'ECU': dict(iart='Article 103', inin='the backing of 0.25% of registered voters; the Assembly must deal with it within 180 days, or it takes effect'),
    'COL': dict(iart='Article 155', inin=V + '5% of the electoral roll'),
    'HND': dict(iart='Article 213', inin=V + '3,000 citizens'),
    'DOM': dict(iart='Article 97', inin=V + '2% of registered voters'),
    'CRI': dict(iart='Article 123', inin=V + '5% of registered voters, except on tax, budget, loan or administrative matters'),
    'NIC': dict(iart='Article 140', inin=V + '5,000 citizens, except for organic, tax or international laws and amnesties'),
    'MAR': dict(iart='Article 14', inin='the number of signatures set by organic law'),
    'XKS': dict(iart='Article 79', inin=V + '10,000 citizens'),
    # a route of a different kind: one sentence of its own
    'CHE': dict(iart='Article 139', itext='100,000 voters can propose a change to the federal constitution, which then goes to a vote of the people and the cantons; there is no citizens\' initiative for an ordinary federal law (Article 139).'),
    'KEN': dict(iart='Article 257', itext='One million registered voters can also propose an amendment to the constitution, which then goes to the county assemblies and to Parliament (Article 257).'),
    'PLW': dict(iart='Article XIII, Section 3', itext='Citizens can make or repeal a national law themselves, except spending laws: a petition signed by 10% of registered voters puts it to the voters at the next general election, and the President cannot veto the result (Article XIII, Section 3).'),
    'PHL': dict(iart='Article VI, Section 32', itext='Citizens can propose and pass a national law themselves: a petition signed by 10% of registered voters, with at least 3% in every legislative district, puts it to a vote of the people (Article VI, Section 32).'),
}
NOT36 = {
    'UKR': 'Art 72 lets three million voters call a referendum; Art 93 gives the right to propose laws to the President, deputies, the Cabinet and the National Bank only.',
    'UGA': 'Art 255 lets citizens demand a referendum, which is not a proposal to Parliament.',
    'PAN': 'The clause covers municipal councils only; no national citizens\' initiative.',
    'TWN': 'Art 17 names initiative as a right, and the clause tagged is about county matters. Nationally, citizens propose referendums under the Referendum Act, not bills to the Legislative Yuan.',
}
for k, v in INI36.items():
    R.setdefault(k, {}).update(dict(v, ini=True))
for k, n in NOT36.items():
    e = R.setdefault(k, {}); e['ini'] = False
    e['note'] = (e['note'] + ' ' if e.get('note') else '') + n

# ---------------------------------------------------------------- round thirty-six: the screen over parliamentary and other classes
# Countries with no veto recorded, read from the full constitution text rather than the tagged clauses.
VETO36 = {
    'GRC': dict(vart='Article 42', ovr='a majority of all members'),
    'SVK': dict(vart='Article 87', ovr='a majority of all members', note='Art 84(3) sets the majority; Art 102(1)(o) gives the return.'),
    'RUS': dict(vart='Article 107', ovr='a two-thirds vote of all members of both the State Duma and the Council of the Federation'),
    'GEO': dict(vart='Article 46', ovr='a majority of all members (two thirds for some organic laws)', note='Parliament first votes on the President\'s remarks; the original text needs a majority of all members.'),
    'MDA': dict(vart='Article 93', ovr=SAME, note='Returned once; if Parliament keeps its decision the President must promulgate.'),
    'NPL': dict(vart='Article 113', ovr=SAME, note='Not for finance bills; once both houses pass it again the President must certify it within 15 days.'),
    'XKS': dict(vart='Article 80', ovr='a majority of all deputies', note='Returned once per law.'),
    'JOR': dict(vart='Article 93', ovr='a two-thirds vote of all members of each chamber (without it, not until the next ordinary session)'),
    'GUY': dict(vart='Article 170', ovr='a two-thirds vote of all elected members within six months, after which the President must sign it within ninety days'),
    'MWI': dict(vart='Section 73', ovr='a majority of the National Assembly, no sooner than 21 days and no later than three months after it was returned', note='The Constitute 2017 text says "a majority"; earlier texts said two thirds.'),
    'BWA': dict(vart='Section 87', vtext='The President can withhold assent from a bill (a veto); if the National Assembly resolves within six months to present it again, the President must sign it within 21 days or dissolve Parliament (Section 87).'),
    'LIE': dict(vart='Article 65', vtext='Every law needs the Prince Regnant\'s sanction (Article 9). A law he has not sanctioned within six months counts as refused, and no vote can overturn that (Article 65).'),
    'MCO': dict(vart='Article 66', vtext='Every law needs the Prince\'s sanction to take effect (Article 66), and the constitution sets no vote that overturns a refusal.'),
    'ZAF': dict(vart='Section 79', vtext='The President can send a bill back to the National Assembly only over doubts that it is constitutional; if those doubts are not met, the President must sign it or refer it to the Constitutional Court (Section 79).'),
}
NOVETO36 = {
    'ARM': 'Art 129: the President signs within 21 days or applies to the Constitutional Court. Art 139 returns apply to appointments, not laws.',
    'AUT': 'The Federal President certifies that a law was passed constitutionally (Art 47); no return for reconsideration.',
    'HRV': 'Art 89: the President must promulgate within eight days and may ask the Constitutional Court to review the law; no return.',
    'DEU': 'Art 82: the Federal President certifies and signs; the refusal power is limited to constitutional defects and is not a veto.',
    'BRB': 'The President acts on Cabinet advice and the constitution sets no procedure after assent is withheld.',
}
for k, v in VETO36.items():
    e = R.setdefault(k, {})
    n = v.pop('note', None)
    e.update(dict(v, veto=True))
    if n: e['note'] = (e['note'] + ' ' if e.get('note') else '') + n
for k, n in NOVETO36.items():
    e = R.setdefault(k, {}); e['veto'] = False
    e['note'] = (e['note'] + ' ' if e.get('note') else '') + n
