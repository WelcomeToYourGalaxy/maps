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
  inin  str             how many, written to follow "with "
  iart  str             the article that says so
  note  str             why, for whoever reads this file next; not shown on the page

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
    'GNB': dict(note='Art 69: veto overcome by two thirds of members in office. The Assembly is dissolved under military rule, so left unset.'),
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
    'AUT': dict(ini=True, iart='Article 41', inin='the signatures of 100,000 voters (or of one sixth of the voters in each of three states)'),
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
    'TCD': dict(note='No current constitution in the Constitute cache (2023 text); read from another source.'),
    'CAF': dict(note='No current constitution in the Constitute cache (2023 text); read from another source.'),
    'GAB': dict(note='No current constitution in the Constitute cache (2024 text); read from another source.'),
}

# Belarus is both a tagged veto and an initiative; keep its two readings in one entry.
R['BLR'] = dict(vart='Article 100', ovr='a two-thirds vote of all members of each chamber',
                ini=True, iart='Article 99', inin='the signatures of 50,000 voters')
for k in ('BGD', 'GNB', 'CIV', 'SWZ', 'YEM'):
    R.setdefault(k, {}).setdefault('ini', False)
