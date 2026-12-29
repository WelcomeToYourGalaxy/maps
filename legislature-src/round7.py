# Round 7 (29 December 2026), exec'd by build.py after round5.py. What Commander asked for:
# the opening chapter is dissolved and its slides go where they belong (the chain of authority into the intro of the
# first chapter, the systems of government and the stages of a bill to the national level, the offices to the
# executive); definitions come as the reader meets the terms; a list of wording changes; a closing slide with one
# chart that compiles the world maps of every slide. build.py then puts each "In everyday terms" in its own paragraph.
FL = {f['id']: f for f in D['flows']}
import re as _re
def rep(s, a, b, key='t'):
    """Replace a once; the text may still hold paragraph breaks where a has spaces."""
    pat = _re.escape(a).replace('\\ ', '(?: |<br><br>)'); hits = _re.findall(pat, s[key])
    assert len(hits) == 1, (s.get('cap') or s.get('id'), len(hits), a[:60]); s[key] = _re.sub(pat, lambda m: b, s[key], count=1)
def cut_so(t):
    """Text of a slide without its closing everyday-terms sentence, and that sentence."""
    a, _, b = t.partition(' <b>In everyday terms:</b> '); return a, b
old_begin = FL['begin']; chain, offices, systems, stages = old_begin['steps']

# ---------- the first chapter is now the top level, and its intro carries the chain of authority ----------
ab = FL['above']
ab['sum'] = ("The familiar picture of a legislature begins inside the chamber. A representative introduces a bill, other members debate it, and the assembly decides whether it should become law. "
    "But this is often the last stage of a much larger process, and this map is the big picture of that process. A law can pass through several layers of political authority before it reaches a public vote. "
    "International agreements may establish obligations that governments are expected to carry out. Ministers and officials then prepare the domestic legislation, party leaders decide whether their party will support it, "
    "committees and the chamber's officers determine how it will be examined, and only then do individual representatives vote. Each layer narrows the choices available to the one below it, so the distinction to keep in view throughout is between "
    "<b>having a formal power and being in a position to exercise it.</b> By the time you hear that your parliament is voting on something, most of what the law will say has usually been settled by people you did not elect to settle it. "
    "The map takes those layers one at a time, from the top down, and it begins <b>at the top level, above any single country.</b> A national legislature does not operate in isolation. "
    "Governments belong to international organizations, negotiate treaties and agree to rules that may later require domestic legislation. The people negotiating an agreement are usually members of the <b>executive</b>, meaning the president or prime minister and the ministers, "
    "while the representatives responsible for approving it may have had little involvement in its preparation. The question is not whether international cooperation is legitimate. It is how much influence a legislature retains over obligations negotiated in its name.")
ab['kick'] = 'A law passes through several layers of authority before the public vote. The first is above the country, where governments bind one another and the legislature inherits the result.'
eu = ab['steps'][1]
rep(eu, "The European Union illustrates how authority can be distributed among several institutions while much of the practical bargaining takes place outside public view. An ordinary EU law",
    "The details of a law can be settled by a small group in private, before most elected representatives or the public have any chance to examine them. The European Union shows how this works. An ordinary EU law")
rep(eu, "The significance is not that negotiation itself is improper. Institutions with different responsibilities need to negotiate. The significance is that the details of a law can be settled by a relatively small group before most elected representatives and members of the public have an opportunity to examine the compromise.",
    "Negotiation itself is not improper, since institutions with different responsibilities need to negotiate. The difficulty is that the compromise is fixed before most elected representatives and members of the public have an opportunity to examine it.")

# ---------- the national level opens with the systems of government and the stages of a bill ----------
rep(stages, " Each later chapter of this map takes one or more of these stages and shows who controls it.", " The chapters that follow take these stages one or more at a time and show who controls each.")
nation = flow('nation', 1, 'How a Country Makes Its Laws', 'Every country joins a government to a legislature in its own way, and nearly all of them send a bill through the same stages.',
    "<b>Where we are: the second level, the single country.</b> Having come down from the agreements between governments, we arrive at the nation. Its <b>legislature</b> is the body that passes its laws; it is called a parliament, a congress, a national assembly or a diet, "
    "and it meets in one or two <b>chambers</b>, or houses. Its <b>members</b>, who are also called representatives, deputies, legislators, members of parliament (MPs), senators or congressmen and congresswomen, are mostly elected from a <b>district</b> or constituency, "
    "or from a list of names put forward by a <b>party</b>, an organisation that puts up candidates under one name and programme. The party or parties with more than half the seats are the <b>majority</b>, and the rest are the <b>opposition</b>. "
    "Beside the legislature stands the government, which carries the laws out. Two things come first at this level, because everything after them depends on both: the way a country joins its government to its legislature, and the stages a bill passes through on its way to becoming law.",
    'Countries join government and legislature as parliamentary, presidential or mixed systems, and a bill passes through about ten stages, of which the public vote is one.',
    [systems, stages], src=old_begin.get('src'))
nation['players'] = old_begin.get('players', [])
en = FL['enter']
rep(en, "<b>Where we are: the second level, the national legislature itself, beginning at its door.</b> Having descended from international authority, we arrive at the national level, and first at the legislature, since it is the branch that writes the law. But before a representative can vote,",
    "<b>Where we are: inside the country, at the door of its legislature.</b> The legislature comes first among the national institutions, since it is the branch that writes the law. But before a representative can vote,", 'sum')

# ---------- the offices of the executive are introduced where the executive is ----------
ex = FL['exec']
o_t, o_so = cut_so(offices['t'])
i0 = o_t.index('The <b>executive</b>, also called'); o_t = o_t[i0:]
offices['cap'] = 'Who Holds Which Office in the Executive'
offices['t'] = (o_t.replace("and two different people in 117.", "and two different people in 117. Where one person holds both, the office that signs a law is also the office that proposed most of it.")
    + " <b>In everyday terms:</b> " + o_so.replace(", and keeping those two apart is the first step to seeing who decided what.", "."))
assert 'keeping those two apart' not in offices['t'] and 'so here they are once' not in offices['t']
ex['steps'] = [offices] + ex['steps']

# ---------- wording ----------
rep(FL['second']['steps'][1], "still lost in a room of people nobody voted for.", "still lost in a room of people that, again, nobody voted for.")
w2 = FL['whip']['steps'][2]
rep(w2, "The internal hierarchy of a legislature distributes more than titles. It distributes access to committees, authority over legislation,", "The internal hierarchy of a legislature may remove access to benefits it distributes, including access to committees, authority over legislation,")
rep(w2, "legally entitled to vote while losing opportunities to influence anything else.", "legally entitled to vote while losing these opportunities to influence anything else.")
rep(w2, " A formal right to dissent is important. But it does not answer a separate question: what does the institution reward people for doing with that right?", "")
rep(FL['whip']['steps'][3], "Advancement inside the chamber can also have a price in money. In the United States House of Representatives,", "In some legislatures a member who wants a powerful post is expected to raise money for the party first. In the United States House of Representatives,")
ag = FL['agenda']
rep(ag, "decide which questions everyone else gets to vote on.", "decide which questions everyone else gets to vote on in the first place.", 'sum')
g0, g1 = ag['steps'][0], ag['steps'][1]
rep(g0, "that is decided by the speaker, the majority's leaders or the government,", "that is decided by the speaker, who is the member chairing the sittings, by the majority's leaders or by the government,")
rep(g0, "It may be denied a vote because leadership does not want members to take a public position.",
    "It may be denied a vote because leadership does not want members to take a public position. The same leaders can fix the form in which a bill is voted on: in the United States House of Representatives, in the Congress that ended in January 2025, a record 115 bills reached the floor under rules prohibiting amendments, so that a representative could only accept the whole package or reject it.")
rep(g0, "The same power exists at the stage before scheduling, in who may put a bill forward at all. V-Dem's experts judged for 2025 that the head of state or government could propose laws on every subject and had some subjects reserved to them alone in",
    "Keeping a bill off the timetable is one way to stop the chamber deciding a question. Controlling who may put a bill forward in the first place is another, and it works even earlier. V-Dem's experts judged for 2025 that the head of state or government could propose laws on every subject, and alone could propose them on certain reserved subjects, in")
_i = g1['t'].index('The same concentration occurs when the full legislature is'); so1 = cut_so(g1['t'][_i:])[1]; assert so1
g1['t'] = g1['t'][:_i].rstrip().removesuffix('<br><br>').rstrip() + " <b>In everyday terms:</b> " + so1
closed = [i for i in g1['ex'] if 'closed rules' in D['ex'][i]['n']]; assert len(closed) == 1
g1['ex'] = [i for i in g1['ex'] if i not in closed]; g0['ex'] = g0['ex'] + closed
if not any(p[2] == 'Washington' for p in g0['pins']): g0['pins'] = g0['pins'] + [p for p in g1['pins'] if p[2] == 'Washington']
x3, x4 = ex['steps'][4], ex['steps'][5]
rep(x3, "Some constitutional procedures allow the government to tie a legislative decision to its own survival. Under Article 49.3",
    "In some countries the government can announce that a bill will become law unless the chamber votes to remove the government itself. Under Article 49.3")
rep(x4, "<b>In everyday terms:</b> members who can be sent home to face the voters at any moment are slow to cross the person who can send them.",
    "<b>In everyday terms:</b> A member's seat lasts only as long as the chamber does. Where a president or monarch can end the chamber's term whenever they choose, every member knows that defying that person may cost them the seat and force them to fight a new election, so most of them think twice before doing it.")

# ---------- parts and order: the outline part is gone ----------
D['parts'] = D['parts'][1:]
D['parts'][1]['d'] = 'The national level and the branch that writes the law: how a country joins its government to its legislature, the stages of a bill, who gets in, the second chamber, how party leaders keep members in line, and who controls the agenda, the committees and the timetable.'
D['flows'] = [nation if f['id'] == 'enter' else f for f in D['flows'] if f['id'] != 'begin']
D['flows'].insert(D['flows'].index(nation) + 1, en)
for f in D['flows']:
    if f is not nation: f['part'] = int(f['part']) - 1
FL = {f['id']: f for f in D['flows']}

# ---------- the closing slide: every scale map of the story in one chart ----------
# (series, what being on the weaker side means, the classes that count as the weaker side)
TALLY = [
 ('cohes', 'Members normally vote as their party decides', (2, 3)),
 ('reason', 'Those in power give the public one simple reason, or none', (0, 1, 2)),
 ('oppo', 'The opposition can seldom investigate against the majority', (0, 1)),
 ('merit', 'Half or more of state posts go by connections', (0, 1, 2)),
 ('wealth', 'The wealthy hold a very strong position or more', (0, 1, 2)),
 ('comm', 'Committees have little influence on policy', (0, 1, 2)),
 ('women', 'Women hold under 30 per cent of the seats', (0, 1, 2)),
 ('consult', 'Those in power consult only loyalists or their own party', (0, 1, 2)),
 ('theft', 'Public employees take public funds half the time or more', (0, 1, 2)),
 ('select', 'National party leaders choose the candidates', (0, 1)),
 ('regional', 'No elected regional government', (0, 1)),
 ('pubfin', 'Little or no public money for campaigns', (0, 1)),
 ('divided', 'One party controls both government and legislature', (2,)),
 ('bigparty', 'One party alone holds a majority of the seats', (0, 1)),
 ('links', 'Parties tie voters to them largely by personal rewards', (0, 1)),
 ('invest', 'The legislature is unlikely to investigate the government', (0, 1)),
 ('payroll', 'Members can be ministers at the same time', (1,)),
 ('propose', 'Some subjects are reserved to the head of state or government', (0,)),
 ('partic', 'Half or more of spending goes to particular groups', (0, 1, 2)),
 ('bribe', 'Ministers grant favours for bribes more often than not', (0, 1)),
 ('warlaw', 'War can be declared without the chamber', (0,)),
 ('staff', 'Members have no policy adviser of their own', (0,)),
 ('corrupt', 'Members often abuse their position for gain', (0, 1)),
 ('court', 'The highest court usually rules as the government wishes', (0, 1)),
 ('dissolve', 'The head of state can dissolve the chamber at will', (2, 3)),
 ('audit', 'Auditors and prosecutors are unlikely to investigate the executive', (0, 1)),
 ('client', 'Favours for votes are widespread (index of 0.5 or more)', (2, 3)),
 ('legcon', 'The legislature is weak at checking the government (index under 0.5)', (0, 1)),
 ('donate', 'Campaign donations are undisclosed or the rules unenforced', (0, 1)),
 ('admin', 'Officials apply the law weakly or arbitrarily', (0, 1)),
 ('intro', 'The chamber may not introduce bills on some subjects', (0,)),
 ('exist', 'No chamber, or one not wholly directly elected', (0, 1, 2)),
 ('media', 'Few or no major outlets criticise the government', (0, 1)),
 ('oppaut', 'Opposition parties are banned or not all independent', (0, 1, 2)),
 ('treaty', 'Treaties can be ratified without the legislature', (0,)),
 ('bypass', 'Laws are sometimes passed without the chamber', (0, 1)),
]
def _cls(ser, v): return v if ser.get('labs') else sum(1 for b in ser['breaks'] if v >= b)
ROWS = []; per = {}
for k, lab, weak in TALLY:
    ser = D['series'][k]; n = w = 0
    for iso, v in ser['v'].items():
        hit = _cls(ser, v[0]) in weak; n += 1; w += hit; a = per.setdefault(iso, [0, 0]); a[0] += hit; a[1] += 1
    ROWS.append((w / n, w, n, lab, k))
ROWS.sort(key=lambda r: -r[0])
NM = len(ROWS); MAJ = [r for r in ROWS if r[0] > .5]
tv = {iso: [round(100 * a / b), 2025] for iso, (a, b) in per.items() if b >= 24}
D['series']['tally'] = {'label': 'Share of %d measures on which the country falls on the weaker side, per cent' % NM, 'unit': '', 'breaks': [25, 50, 75], 'src': VDEM,
    'srcname': 'Compiled for this map from the series shown on its slides (V-Dem Dataset version 16, expert scores for 2025)', 'v': tv, 'tip': {}, 'none': 'Fewer than 24 of the measures available', 'invert': False}
half = sum(1 for v in tv.values() if v[0] >= 50); q3 = sum(1 for v in tv.values() if v[0] >= 75); q1 = sum(1 for v in tv.values() if v[0] < 25)
print('TALLY', NM, 'majority on', len(MAJ), 'countries', len(tv), 'half+', half, '75+', q3, 'under25', q1)
for r in ROWS: print('  %3d%% %3d of %3d  %s' % (round(100 * r[0]), r[1], r[2], r[3]))
CHART = ('<div class="wc"><div class="wch">Share of countries on the weaker side of each measure</div>'
    + ''.join('<div class="wr%s"><span class="wl">%s</span><span class="wb"><i style="width:%d%%"></i></span><span class="wn">%d of %d</span></div>' % (' maj' if r[0] > .5 else '', r[3], round(100 * r[0]), r[1], r[2]) for r in ROWS)
    + '<div class="wcn">Each bar is one world map from the slides. Bright bars mark the measures on which more than half of the countries are on the weaker side. The line marks half.</div></div>')
R7 = {r[4]: (r[1], r[2]) for r in ROWS}
_t = (f"Almost every slide of this story shaded the world by one question about how much control a legislature, its ordinary members or the public in fact have. The chart below places {NM} of those maps side by side. "
    f"Each bar shows the share of countries on the weaker side of one measure, the side on which the chamber, the member or the public has less control. On {len(MAJ)} of the {NM} measures more than half of the countries are on that side, and nearly all of those are measures of practice. "
    f"In {R7['cohes'][0]} of {R7['cohes'][1]} countries and territories members normally vote as their party decides. In {R7['reason'][0]} those in power give the public one simple reason for a decision, or none. In {R7['oppo'][0]} of {R7['oppo'][1]} the opposition can seldom investigate against the majority's wishes, and in {R7['merit'][0]} half or more of the posts in the state go by connections. "
    f"The measures on which most countries do well are the written guarantees. The chamber's approval is always needed to pass a law in all but {R7['bypass'][0]}, a treaty needs the legislature's consent in all but {R7['treaty'][0]}, and a wholly elected chamber exists in all but {R7['exist'][0]}."
    f"<br><br>That is where the majority of the planet has been: the institution is present and its formal powers are mostly intact, while the conditions for using them are mostly missing. The consequence is the gap this map has traced at every level. "
    f"A chamber that must approve every law, but whose members vote as instructed, are given a single reason and cannot investigate against the majority, approves what was decided somewhere else. Taking all {NM} measures together, {half} of the {len(tv)} countries and territories with enough scores are on the weaker side of half or more of them, and only {q1} are on the weaker side of fewer than a quarter. "
    "<b>In everyday terms:</b> For most people on earth the parliament is real and so is their vote for it. But the choices that shape a law, who may stand, what is scheduled, what members are told and who can ask questions afterwards, are made where that vote does not reach.")
tally = step('Where Most of the World Stands', _t, y='2025', w=0, pl=[], src=VDEM,
    m=f"Each country is shaded by the share of the {NM} measures in the chart on which it falls on the weaker side; darker means more of them. Countries with fewer than 24 of the measures are left clear. The measures are the scale maps shown on the earlier slides, and the chart says what counts as the weaker side of each.")
world(tally, 'tally', tally['m']); tally['chart'] = CHART
wh = FL['whole']; wh['steps'] = [tally]
if not any(x['u'] == VDEM for x in wh['src']): wh['src'] = wh['src'] + [{'t': 'V-Dem Institute, the V-Dem Dataset', 'u': VDEM}]
rep(wh, "<b>Where we are: the end. This is every level again, in one view.</b>", "<b>Where we are: the end. This is every level again, in one view, followed by one chart that gathers the world maps of all the slides.</b>", 'sum')
rep(systems, ", with a list of the people who sit in it.", ".")

# the diagram: the constitution box now opens the national-level chapter
for n in D['bev']['nodes']: n['f'] = ['nation' if x == 'begin' else x for x in n['f']]
D['bev']['titles'] = {f['id']: f['title'] for f in D['flows']}
assert all(x in FL for n in D['bev']['nodes'] for x in n['f'])
for f in D['flows']:
    for s in f['steps']:
        assert 'not a collection of incidents' not in s['t'] + f['sum'] and 'so here they are once' not in s['t']

CSS7 = '''<style id="round7-css">
.wc{margin:12px 0 4px;padding:9px 10px 8px;border:1px solid var(--line);border-radius:5px;background:rgba(255,255,255,.03)}
.wch{font-size:10.4px;letter-spacing:1px;text-transform:uppercase;color:var(--accent-hi);margin:0 0 6px}
.wr{display:grid;grid-template-columns:minmax(0,1fr) 92px 64px;gap:8px;align-items:center;padding:1.5px 0;font-size:11.3px;line-height:1.25;color:#c9d0c9}
.wr.maj{color:#f0ece4}
.wb{position:relative;height:9px;background:rgba(255,255,255,.07);border-radius:2px;overflow:hidden}
.wb:after{content:"";position:absolute;left:50%;top:0;bottom:0;width:1px;background:rgba(255,255,255,.55)}
.wb i{display:block;height:100%;background:#5f7a62}
.wr.maj .wb i{background:var(--accent-hi)}
.wn{font-size:10.4px;color:var(--mute);text-align:right;white-space:nowrap}
.wcn{font-size:10.6px;color:var(--mute);line-height:1.4;margin-top:6px}
</style>'''
def engine7(html):
    a = """<div class="sl-b">' + s.t + '</div>' +"""; assert html.count(a) == 1
    html = html.replace(a, """<div class="sl-b">' + s.t + '</div>' + (s.chart || '') +""")
    assert html.count('</head>') == 1
    return html.replace('</head>', CSS7 + '\n</head>')
def static7(path):
    import re
    t = open(path, encoding='utf8').read()
    def para(start, new):
        nonlocal t
        m = re.search(r'<p[^>]*>' + re.escape(start) + r'.*?</p>', t, re.S); assert m, start
        t = t[:m.start()] + new + t[m.end():]
    nch = len(D['flows']); nsl = sum(len(f['steps']) for f in D['flows'])
    m = re.search(r'<p[^>]*>The story has .*?</p>', t, re.S); assert m
    old = m.group(0); i = old.index('Part 2 covers the obligations'); j = old.index('Part 3 is the legislature itself, the branch that writes the law:')
    new = (f"<p>The story has {nch} chapters and {nsl} slides in {len(D['parts'])} parts, and it runs from the top down. Part 1 covers the obligations governments agree above the country, and its introduction sets out the whole chain of authority. "
           "Part 2 is the national level and the legislature itself, the branch that writes the law: how a country joins its government to its legislature, the ten stages a bill passes through, " + old[j + len('Part 3 is the legislature itself, the branch that writes the law:'):].lstrip())
    for n in range(4, 10): new = new.replace(f'Part {n} ', f'Part {n - 1} ')
    assert 'Part 9' not in new and 'outline' not in new, new[:400]
    new = new.replace('</p>', ' The last slide gathers the world maps of all the slides into one chart of where most countries stand.</p>', 1) if new.count('</p>') == 1 else new
    t = t[:m.start()] + new + t[m.end():]
    para('A box at the upper left headed ', "<p>The button <i>The whole picture</i> at the top of the page opens a diagram of how legislative power is arranged across the world, from the bodies above the country down to the voter. It shows the architecture, not the list of chapters. The parts covered by the chapter being read are lit up, and clicking a box opens the chapter about that part. The diagram opens as its own panel and closes with its button, the cross or the Escape key, so it does not depend on the title box. It is drawn with the Mermaid library and falls back to a plain list if the library cannot be loaded.</p>")
    t = t.replace('revised on 23, 26 and 28 December 2026.', 'revised on 23, 26, 28 and 29 December 2026.')
    open(path, 'w', encoding='utf8').write(t)
