"""'Method and sources': what the map shows, how to read each layer, and where the data come from."""


def about(data):
    rows, cases, pats = data['rows'], data['cases'], data['patterns']
    sc = [r for r in rows.values() if not r.get('ns')]
    ns = sorted(k for k, r in rows.items() if r.get('ns'))
    bys = {}
    for c in cases:
        bys[c['status']] = bys.get(c['status'], 0) + 1
    lab = {'open': 'in the open', 'convicted': 'convicted', 'inquiry': 'found by an inquiry', 'indicted': 'charged', 'designated': 'sanctioned',
           'reported': 'reported', 'investigation': 'under investigation', 'acknowledged': 'acknowledged', 'annulled': 'annulled', 'acquitted': 'acquitted', 'alleged': 'alleged', 'settled': 'settled'}
    status_line = ', '.join('%d %s' % (v, lab.get(k, k)) for k, v in sorted(bys.items(), key=lambda kv: -kv[1]))
    byb = ', '.join('%d %s' % (sum(1 for c in cases if c['bk'] == b[0]), b[1].lower()) for b in data['casebuckets'] if any(c['bk'] == b[0] for c in cases))
    p = []; a = p.append
    a('<h2>What the map shows</h2>')
    a('<p>The map records groups nested inside governments: sets of people bound to one another by family, friendship, party, clan, sect, military service or shared schooling who hold public posts together and use them for the group. It covers the practices usually called nepotism, cronyism, patronage and clientelism, and collective holdings of the state by officer corps and by sectarian or regional blocs. It includes lawful arrangements as well as crimes.</p>')
    a('<p><b>What it is not.</b> It is not a map of corruption cases. Bribery, theft and kickbacks appear only where they were the work of a group nested in government, and many groups on the map have broken no law. It is also not a map of infiltration: where a company, a foreign state or a criminal organisation plants its people in a government from outside, the case belongs on the Infiltration Map.</p>')
    a('<p><b>What counts.</b> A group is recorded when three things can be shown from a source: who its members are and what ties them; which public posts, contracts or funds they hold; and either how they came by them (appointment by a relative, a rule changed to fit, a party committee) or what was done with them for the group\'s benefit. A single bribe paid by an outsider is not on this map. Nor is a politician who merely has a well-known relative.</p>')
    a('<p><b>When.</b> Each group carries the year it took hold of the office. The map is about the present: a group is included if it holds its posts today, or if it has lost them but left fortunes, appointees, debts or practices that still shape the country.</p>')
    a('<h2>Layer 1: the country shading, %d countries</h2>' % len(sc))
    a('<p>The shading comes from the <a href="https://www.v-dem.net/data/the-v-dem-dataset/" target="_blank" rel="noopener">V-Dem Country-Year Dataset, version 16</a>, published by the V-Dem Institute at the University of Gothenburg, using its values for 2025. V-Dem asks several thousand country experts the same questions for every country and combines their answers with a statistical model. All four views are shown here on a scale from 0 to 10 on which 10 is the worst.</p><ul>'
      '<li><b>Overall: rule through personal ties</b> is V-Dem\'s Neopatrimonial Rule Index (v2x_neopat), multiplied by ten. It combines clientelism, the concentration of power in one leader, and the use of office for private gain.</li>'
      '<li><b>Favours traded for political support</b> is the Clientelism Index (v2xnp_client): vote buying, spending aimed at narrow groups of supporters, and parties that hold voters with material rewards.</li>'
      '<li><b>State jobs given by connection, not merit</b> is the question on criteria for appointment decisions in the state administration (v2stcritrecadm), whose 0 to 4 scale is turned round and stretched to 0 to 10.</li>'
      '<li><b>Office used for private gain</b> is the Regime Corruption Index (v2xnp_regcorr).</li></ul>')
    a('<p class="warn">The shading is not built from the groups on the map and the groups do not feed it. The groups are those that have been described in public, which depends on how free a country\'s courts and press are. The shading is an expert judgement made the same way for every country.</p>')
    if ns:
        a('<p>V-Dem does not score %s. They are left unshaded.</p>' % ', '.join(ns))
    a('<h2>Layer 2: the groups, %d in %d countries</h2>' % (len(cases), len({c['c'] for c in cases})))
    a('<p>By where they sit: %s. By how the record stands: %s.</p>' % (byb, status_line))
    a('<p>Every group carries these readings, which the filters use.</p><ul>'
      '<li><b>What holds the group together</b>: family; friends and business partners; a party machine; a clan, hometown or ethnic group; a sect or power-sharing bloc; officers; classmates and an inner circle. Where several apply, the one that explains how members got their posts is used.</li>'
      '<li><b>Where it sits in the state</b>: the main office or resource it holds.</li>'
      '<li><b>Is it in place today</b>: in place now; gone but still felt; historical.</li>'
      '<li><b>How sure we are</b>: on the record (the posts are public record, or a court, inquiry, sanctions authority or admission has established the conduct); probable (charged, under official investigation, or reported from records); suspected; disputed (acquitted, overturned or seriously contested).</li>'
      '<li><b>How much of the state</b>, 1 to 5: a single appointment or favour; one agency, city or state company; several agencies, a region or a sector; a branch of government or the leader\'s office; the state itself.</li>'
      '<li><b>How far it reaches</b>, 1 to 5: one town or agency; one region or sector; the whole country; the country plus wealth or posts abroad; many countries.</li></ul>')
    a('<p><b>The status words.</b> <i>In the open</i>: the appointments are lawful and public, and no court or inquiry has ruled on them. <i>Convicted, acquitted, annulled</i>: a court ruled. <i>Charged</i>: charges have been filed and not yet tested. <i>Inquiry</i>: a court, auditor, ombudsman or official commission made a finding short of a criminal verdict. <i>Sanctioned</i>: a government placed members on a sanctions list, which is an executive act and not a trial. <i>Acknowledged</i>: the government or the people concerned have admitted the practice. <i>Under investigation</i>: an official investigation is open. <i>Reported</i>: documented by named news organisations or researchers.</p>')
    a('<p class="warn">A family tie is not misconduct. Many people named on this map have been accused of nothing; they are named because of the public posts they hold and how they came to hold them. Allegations are worded as allegations, denials are recorded, and where a court cleared someone the record says so.</p>')
    cov, fld, ents, routes = data.get('coverage') or {}, data.get('field') or {}, data.get('entities') or [], data.get('routes') or []
    if cov.get('tested'):
        a('<h2>How complete it is</h2>')
        a('<p>The map sets out to hold every major group of this kind in the world. A group counts as major if it holds national office, a large region or a major city; if its members and their posts are on the public record; and if it is in place today or has gone but is still felt. Whether that aim has been met cannot be read off the map itself, so the map is checked against lists that other people have published and that name cases one by one.</p>')
        a('<p><b>%d lists were gone through item by item. They name %d major cases that meet the test, and the map holds %d of them (%d%%).</b> When the lists were first set against the map it held %d (%d%%); the missing ones were then researched and added. The figure describes these lists. It does not count a major group that none of them names and that has not yet been found, and the search for those continues.</p>' % (cov['n'], cov['tested'], cov['on'], cov['pct'], cov['first'], cov['pct_first']))
        a('<table class="cov"><tr><th>List</th><th>Major cases named</th><th>On the map</th><th>When first checked</th></tr>' + ''.join(
            '<tr><td><a href="%s" target="_blank" rel="noopener">%s</a><div class="sub">%s</div></td><td>%d</td><td>%d</td><td>%d</td></tr>' % (L['url'], L['name'], L['out'], L['tested'], L['on'], L['first']) for L in cov['lists']) + '</table>')
        a('<p>Smaller groups are outside this count and mostly outside the map. A town hall staffed by the mayor\'s cousins, a hospital whose jobs go through a party office, a police station recruited from one village: these are far more numerous than national groups, and no list of them exists.</p>')
    if ents or routes:
        a('<h2>Organisations and lines, %d and %d</h2>' % (len(ents), len(routes)))
        a('<p>A circle is a body that one of the groups works through: a party or the committee inside it that hands out posts; a holding company owned by a party, an officer corps or a ruling family; a state fund or bank the group\'s members run; or a club, studio or cooperative whose members moved into office together. A line joins the town, province or city where a group formed to the capital where it holds office. Every circle and line belongs to a group already on the map and says nothing its record does not; they add no cases.</p>')
    a('<h2>The live wire</h2>')
    a('<p>The wire lists recent headlines collected every six hours from Google News in eleven languages. A headline is kept only if it carries a word for the subject, such as nepotism, cronyism, patronage, clientelism or dynasty, or names a relative being appointed, together with a public office. Entertainment and sport are dropped. Nobody has checked the stories. They are leads for a reader, and none enters a record, a score or a figure on the map.</p>')
    if fld.get('inf'):
        infl = {x['k']: x['label'] for x in data['inf']}; bkl = {b[0]: b[1] for b in data['casebuckets']}
        rng = lambda d, lab: '; '.join('%s %s–%s%%' % (lab[k], ('under 1' if v['lo'] < 1 else int(v['lo'])), int(v['hi']) if v['hi'] >= 1 else 1) for k, v in sorted(d.items(), key=lambda kv: -kv[1]['mid']))
        a('<h2>The percentages on the filters</h2>')
        a('<p>Beside each filter are two figures. The number is how many groups on this map fall under it. The percentage is an estimate of how the whole field divides worldwide, on or off the map: of every public job, contract or benefit that is held through a tie and not on merit or by right, down to a clerk hired for a party card, what share goes by each kind of tie and sits in each part of the state.</p>')
        a('<p class="warn">Nobody has measured this. The percentages are this map\'s own estimate, given with wide ranges, and they are not derived from the groups on the map.</p>')
        a('<p><b>By what holds the group together:</b> %s.<br><b>By where it sits:</b> %s.</p>' % (rng(fld['inf'], infl), rng(fld['bk'], bkl)))
        a('<p><b>The reasoning.</b> Counted by number of posts, the field is dominated by ordinary public employment and local services, where the usual tie is a party or a local patron. V-Dem\'s experts judge that in %d of %d countries state jobs go more by connection than by merit, and those countries include most of the world\'s public employees outside the rich democracies. Surveys point the same way: in Transparency International\'s Global Corruption Barometer for the European Union, taken from more than 40,000 people in late 2020, almost three in ten said they had paid a bribe or used a personal connection to get a public service in the past year, and 29 per cent had used a connection for health care alone. Ties of clan, home region and ethnic group come second because in much of Africa, the Middle East and Central Asia they do the work a party does elsewhere. Family ties are fewer in number and concentrated at the top, which is why families lead when the field is counted by power instead. Friends who win contracts, officers\' companies, inner circles and sectarian shares each involve far fewer posts. By place, town halls, regional governments and the ministries\' own payrolls hold most public jobs; state companies and contracts come next; and the offices of heads of state, though the most powerful, are a tiny share of the total.</p>' % (sum(1 for r in sc if r['jobs'] >= 5), len(sc)))
    a('<h2>Patterns, %d</h2>' % len(pats))
    a('<p>A pattern gathers the groups that work the same way across countries. Opening one colours each country by whether such a group is in place there today or has gone but is still felt, keeps only those groups on the map and lists them by the year they took hold.</p>')
    a('<h2>Potential</h2>')
    a('<p>The entries under Potential are forecasts: handovers that are being prepared, and groups that public facts suggest are likely to form. They are not records, they are not counted in any figure, and they name people only for a public role.</p>')
    a('<h2>Limits</h2><ul>'
      '<li>The map aims at every major group and is checked against published lists, as set out above. Local ones, in town halls, hospitals and police stations, are far more numerous and are mostly absent.</li>'
      '<li>Coverage follows the freedom to report. Closed states are represented mainly by what is public by design, such as who holds which office.</li>'
      '<li>Each record rests on the source named on its card. Sources that are encyclopaedia articles are used as a guide to the primary documents named beside them.</li>'
      '<li>Events move. Each record says where the matter stood when it was written.</li></ul>')
    a('<h2>Sources</h2>')
    a('<p>Coppedge, Michael, et al. 2026. "V-Dem Country-Year Dataset v16". Varieties of Democracy (V-Dem) Project. Sigman, Rachel, and Staffan I. Lindberg. 2017. "Neopatrimonialism and Democracy: An Empirical Investigation of Africa\'s Political Regimes". V-Dem Working Paper 56. Transparency International. 2021. "Global Corruption Barometer: European Union 2021". Each group\'s own sources are listed on its card.</p>')
    return '\n'.join(p)
