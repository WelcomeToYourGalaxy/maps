"""'About this map': a plain introduction for a reader who is new to the subject."""


def story(data):
    cases = data['cases']
    n = len(cases); cty = len({c['c'] for c in cases})
    now = sum(1 for c in cases if c['rel'] == 'now'); leg = sum(1 for c in cases if c['rel'] == 'legacy')
    lab = {x['k']: x['label'].lower() for x in data['inf']}
    by = {}
    for c in cases:
        by[c['inf']] = by.get(c['inf'], 0) + 1
    kinds = ', '.join('%s (%d)' % (lab[k], by[k]) for k in sorted(by, key=lambda k: -by[k]))
    p = []; a = p.append
    a('<h2>About this map</h2>')
    a('<p class="big">Street gangs hold territory. The groups on this map hold pieces of government: a ministry, an army, a state oil company, a city hall, sometimes the whole state. Their members are tied to each other by family, friendship, party, clan, regiment or school, and they use the posts they hold for one another.</p>')
    a('<p>There are four old words for how this is done. <b>Nepotism</b> is giving posts to relatives. <b>Cronyism</b> is giving contracts and favours to friends. <b>Patronage</b> is paying supporters with public jobs. <b>Clientelism</b> is trading jobs, benefits and budget money for votes. A fifth form has no single word: an officer corps, a sect or a home region that holds its share of the state as a body.</p>')
    a('<p>Some of this is crime and has ended in court. Much of it is legal: a president is usually free to appoint a daughter, and a party that wins an election is usually free to replace the board of the state railway. The map shows both, because the outcome is alike. Public jobs and public money go to a circle, and the people in that circle are hard to audit, contradict or remove.</p>')
    a('<p>Each diamond is one such group, placed at the seat of the office it holds. There are %d, in %d countries. By what holds them together: %s.</p>' % (n, cty, kinds))
    a('<h3>In place, or gone but still felt</h3>')
    a('<p>%d of the groups are in place today. Another %d have lost office but are kept on the map because what they built remains: a fortune, a set of appointees, a debt, a habit. The map opens on these two kinds.</p>' % (now, leg))
    a('<h3>How to use it</h3>')
    a('<p>Click a diamond to read who the group is, what posts it holds, what it has done with them and where the matter stands, with the source.</p>')
    a('<p>Click a country to see its scores and every group recorded there. Every country with a group also carries a short account of how its groups fit together and what that means for people who live there.</p>')
    a('<p>Circles mark the bodies some groups work through: a party, a holding company owned by a party, an army or a ruling family, a fund, or the club the members came from. Thin lines run from the town or province where a group formed to the capital where it holds office. The live wire, at the bottom right, lists recent headlines on the subject from around the world.</p>')
    a('<p><b>This is not a map of corruption cases.</b> A bribe or a theft appears only where it was the work of a group nested in government, and many of the groups here have broken no law. It is also not a map of single events: one appointment or one contract is here only as part of the lasting group behind it. And it is not about outsiders getting in, which is the subject of the Infiltration Map.</p>')
    a('<p>The button marked International level, at the top, lists the groups that sit inside bodies above any one country, such as the World Bank and the federations that govern world sport. The button marked All groups opens <a href="#" data-jump="allgroups">a list of every group by name, country by country</a>, at the end of this page.</p>')
    a('<p>The box at the bottom left lists patterns, such as handing an office to a son, or officers who own the economy. Opening one colours the countries where it occurs and keeps only its groups on the map. Below the patterns is a list headed Potential: handovers and new groups that public facts point to but that have not happened yet. Those are forecasts and are marked as such.</p>')
    a('<p>The filters in the key narrow the map by the kind of tie, by where the group sits in the state, by whether it is in place today, by how firmly it is established and by how much of the state it holds.</p>')
    a('<h3>The colours of the countries</h3>')
    a('<p>The shading does not come from the diamonds. It comes from V-Dem, a research project that scores every country each year from surveys of country experts. Dark means worse. The key offers four views of it, and Method and sources explains each one.</p>')
    a('<h3>Cautions</h3>')
    a('<p>Being related to a politician is not an offence, and many people named here have been accused of nothing. A group is on the map because its members hold public posts together and the record shows how they came by them or what was done with them. Where a claim is an allegation the text says so, and where a court later cleared someone the text says that too.</p>')
    a('<p>Countries with free newspapers and independent courts expose more of these groups, so they can look worse here than countries where no one is allowed to ask. A country with no diamond may simply be one where nobody has been able to look.</p>')
    a('<h2 id="allgroups" style="margin-top:44px">Every group on the map, by country</h2>')
    a('<p>%d groups in %d countries, named as they are on their cards. Click a name to open its card on the map. A group inside an international body is listed under the country where that body, or the group, has its seat.</p>' % (n, cty))
    byc = {}
    for i, c in enumerate(cases):
        byc.setdefault(c['c'], []).append((i, c))
    esc = lambda t: str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    a('<div class="glist">')
    for k in sorted(byc):
        a('<h4>%s · %d</h4><ul>' % (esc(k), len(byc[k])))
        for i, c in sorted(byc[k], key=lambda ic: (ic[1].get('tier', 1), ic[1]['y'])):
            bits = [x for x in (c.get('city'), 'since %s' % c['y'], 'in place' if c['rel'] == 'now' else 'gone but still felt', 'international body' if c['bk'] == 'intl' else '') if x]
            a('<li><a href="#" data-casei="%d">%s</a> <span class="mute">· %s</span></li>' % (i, esc(c.get('who') or c['n']), esc(' · '.join(bits))))
        a('</ul>')
    a('</div>')
    return '\n'.join(p)
