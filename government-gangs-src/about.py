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
    a('<h2>Patterns, %d</h2>' % len(pats))
    a('<p>A pattern gathers the groups that work the same way across countries. Opening one colours each country by whether such a group is in place there today or has gone but is still felt, keeps only those groups on the map and lists them by the year they took hold.</p>')
    a('<h2>Potential</h2>')
    a('<p>The entries under Potential are forecasts: handovers that are being prepared, and groups that public facts suggest are likely to form. They are not records, they are not counted in any figure, and they name people only for a public role.</p>')
    a('<h2>Limits</h2><ul>'
      '<li>The map holds the larger and better documented groups. Local ones, in town halls, hospitals and police stations, are far more numerous and are mostly absent.</li>'
      '<li>Coverage follows the freedom to report. Closed states are represented mainly by what is public by design, such as who holds which office.</li>'
      '<li>Each record rests on the source named on its card. Sources that are encyclopaedia articles are used as a guide to the primary documents named beside them.</li>'
      '<li>Events move. Each record says where the matter stood when it was written.</li></ul>')
    a('<h2>Sources</h2>')
    a('<p>Coppedge, Michael, et al. 2026. "V-Dem Country-Year Dataset v16". Varieties of Democracy (V-Dem) Project. Sigman, Rachel, and Staffan I. Lindberg. 2017. "Neopatrimonialism and Democracy: An Empirical Investigation of Africa\'s Political Regimes". V-Dem Working Paper 56. Each group\'s own sources are listed on its card.</p>')
    return '\n'.join(p)
