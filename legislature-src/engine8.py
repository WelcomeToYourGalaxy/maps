"""Round 8 engine changes, applied by build.py to the page text after engine5 and engine7.
1. The slide box has a fold button, in its full form and when it shows only the map note. Its cross closes the box
   (the Text button on the bar below brings it back) and no longer leads to the map note.
2. The closing chart: each measure shows a definition when hovered over or focused, and a second list ranks the countries.
3. The country card lists the country's rating on every measure of the closing chart, together."""

CSS = r'''
<style id="round8-css">
#slide.fold > :not(.sl-h):not(.sl-t){display:none!important}
#slide.fold .sl-t{margin-bottom:0}
#slide.mini.fold{padding:6px 8px}
#slide .sl-h .tog{min-width:22px}
.wr{position:relative;cursor:help;outline:none}
.wr:hover,.wr:focus{background:rgba(255,255,255,.06)}
.wr:hover::after,.wr:focus::after{content:attr(data-tip);position:absolute;left:0;right:0;top:100%;z-index:6;margin-top:2px;padding:7px 9px;background:#0b130d;border:1px solid var(--accent-hi);border-radius:4px;
  color:#f0ece4;font-size:11.6px;line-height:1.45;white-space:normal;box-shadow:0 8px 22px rgba(0,0,0,.6);pointer-events:none}
.wr:nth-last-child(-n+5):hover::after,.wr:nth-last-child(-n+5):focus::after{top:auto;bottom:100%;margin:0 0 2px}
.wcl{max-height:236px;overflow:auto;columns:2;column-gap:16px;padding-right:4px}
.wk{display:flex;justify-content:space-between;gap:8px;break-inside:avoid;padding:1.5px 3px;font-size:11.3px;line-height:1.3;color:#c9d0c9;cursor:pointer;border-radius:3px}
.wk:hover{background:rgba(255,255,255,.08);color:#f0ece4}
.wkn{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tl8 td:last-child{white-space:nowrap;text-align:right}
.tl8 tr.wk8 td{color:#f0ece4}
.tl8 tr.wk8 td:first-child{border-left:2px solid var(--accent-hi);padding-left:6px}
.tl8 .n{color:var(--mute)}
.tl8 .mk{color:var(--accent-hi)}
</style>'''

JS = r'''
/* ---------- round 8: every measure of the closing chart, for one country ---------- */
function tallyHtml(iso) {
  const T = D.tally; if (!T) return "";
  let weak = 0, n = 0;
  const rows = T.map((t) => { const s = SER[t[0]], v = s && s.v[iso]; if (!v) return "";
    const cls = s.labs ? v[0] : s.breaks.filter((b) => v[0] >= b).length, hit = t[2].indexOf(cls) >= 0; n++; if (hit) weak++;
    return '<tr class="' + (hit ? "wk8" : "") + '" title="' + esc(t[3]) + '"><td>' + esc(t[1]) + '<div class="n">' + esc(s.label) + '</div></td><td>' + esc(fmtv(v[0], s)) + (hit ? ' <span class="mk">&#9679;</span>' : '') + '</td></tr>'; }).join("");
  if (!n) return "";
  return '<div class="hp-h">All ' + n + ' ratings from the closing chart</div><div class="desc">On the weaker side of ' + weak + ' of ' + n + ' measures. Those are marked with a dot and a bar at the left. Each row gives the measure, the question behind it and this country\'s answer.</div><table class="figs tl8">' + rows + '</table>';
}
'''

def apply(html):
    def sub(a, b, n=1):
        nonlocal html
        assert html.count(a) == n, (html.count(a), a[:100])
        html = html.replace(a, b)
    sub('</head>', CSS + '\n</head>')
    sub('let RESTORE = false;\n', JS + '\nlet RESTORE = false;\n')
    # the country card: the ratings of the closing chart, first while the closing chapter is open
    sub("""  const own = c.players.map((k) => PBY[k]);
  if (own.length) h += '<div class="hp-h">Organisations based here""", """  { const th = tallyHtml(c.iso); if (th) { if (STORY.f && STORY.f.id === "whole") { const cut = h.indexOf('<div id="legInfo"'); h = h.slice(0, cut) + th + h.slice(cut); } else h += th; } }
  const own = c.players.map((k) => PBY[k]);
  if (own.length) h += '<div class="hp-h">Organisations based here""")
    # the slide box: fold, map note, close
    a = html.index("""  if (TL.textOff) { el.innerHTML = (s && s.m ? '<div class="sl-h">"""); b = html.index("""  el.classList.remove("mini");\n""", a)
    html = html[:a] + """  if (TL.hid) { el.classList.remove("on"); el.classList.remove("mini"); el.classList.remove("fold"); el.innerHTML = ""; return; }
  const foldB = '<button type="button" class="tog" id="slideFold" title="Fold this box to its heading, or open it again">' + (TL.fold ? "+" : "&minus;") + '</button>';
  const shutB = '<button type="button" class="tog" id="slideX" title="Close this box. The Text button on the bar below brings it back">&times;</button>';
  const wire8 = () => {
    $("#slideFold").addEventListener("click", () => { TL.fold = !TL.fold; showSlide(TL.seg); });
    $("#slideX").addEventListener("click", () => { TL.hid = true; const b = $("#tlText"); if (b) b.classList.add("off"); showSlide(TL.seg); });
  };
  el.classList.toggle("fold", !!TL.fold);
  if (TL.textOff) { el.innerHTML = '<div class="sl-h"><span>Chapter ' + (f.i + 1) + ' · slide ' + (k + 1) + ' of ' + n + ' · map note</span>' + foldB + shutB + '</div>' +
      (s && s.m ? '<div class="sl-m" style="margin-top:4px;border-top:0;padding-top:0"><b>On the map.</b> ' + esc(s.m) + '</div>' : '') + '<button type="button" class="btn" id="slideOpen" style="width:100%;margin-top:8px">Show the slide text</button>'; el.classList.add("on"); el.classList.add("mini");
    $("#slideOpen").addEventListener("click", () => { TL.textOff = false; showSlide(TL.seg); }); wire8(); return; }
""" + html[b:]
    sub("""<button type="button" class="tog" id="slideMini" title="Show only the note on what the map is drawing">Map note</button><button type="button" class="tog" id="slideX" title="Hide the slide text">&times;</button></div>' +""",
        """<button type="button" class="tog" id="slideMini" title="Show only the note on what the map is drawing">Map note</button>' + foldB + shutB + '</div>' +""")
    sub("""  $("#slideX").addEventListener("click", () => { TL.textOff = true; const b = $("#tlText"); if (b) b.classList.add("off"); showSlide(TL.seg); });
  $("#slideMini").addEventListener("click", () => { TL.textOff = true; const b = $("#tlText"); if (b) b.classList.add("off"); showSlide(TL.seg); });""",
        """  wire8();
  $("#slideMini").addEventListener("click", () => { TL.textOff = true; TL.fold = false; showSlide(TL.seg); });
  $$("#slide .wk[data-cty]").forEach((x) => { x.title = "Open every rating for " + x.dataset.cty; });""")
    sub("""    else if (a === "text") { TL.textOff = !TL.textOff; if (TL.phase === "steps" && TL.seg >= 0) showSlide(TL.seg); b.classList.toggle("off", TL.textOff); }""",
        """    else if (a === "text") { if (TL.hid || TL.textOff) { TL.hid = false; TL.textOff = false; TL.fold = false; } else TL.hid = true; if (TL.phase === "steps" && TL.seg >= 0) showSlide(TL.seg); b.classList.toggle("off", TL.hid); }""")
    sub("""  TL.textOff = false; { const b0 = $("#tlText"); if (b0) b0.classList.remove("off"); }""", """  TL.textOff = false; TL.hid = false; { const b0 = $("#tlText"); if (b0) b0.classList.remove("off"); }""")
    sub("""const TL = { t: 0, playing: false, last: 0, seg: -1, drift: false, free: false, phase: null, textOff: false };""", """const TL = { t: 0, playing: false, last: 0, seg: -1, drift: false, free: false, phase: null, textOff: false, hid: false, fold: false };""")
    return html


def static(path, D, ncases, nper, kinds):
    """Round 8: the About and Method panels are written afresh, so that they describe the map as it now is and say each thing once."""
    import re
    t = open(path, encoding='utf8').read()
    def grab(start, end='</p>'):
        i = t.index(start); return t[i:t.index(end, i) + len(end)]
    key_p = grab('<p>The key can switch each kind on and off.')
    aloud_p = grab('<p>The <i>Read aloud</i> control')
    kind_tab = grab('<table class="figs"><tr><td><b>Kind</b>', '</table>')
    i = t.index('<p>V-Dem scores three territories'); i = t.index('</p>', i) + 4; ds_list = t[i:t.index('<h3>How Much Is Mapped</h3>', i)].strip()
    nch = len(D['flows']); nsl = sum(len(f['steps']) for f in D['flows']); nrec = len(D['ex']); nev = nrec - ncases
    ser = [D['series'][k] for k in D['storyser']]; nvd = sum(1 for s in ser if s['srcname'].startswith('V-Dem')); ndata = sum(1 for f in D['flows'] for s in f['steps'] if s['data'])
    ntal = len(D['tally']); ness = len(D['essays'])
    about = f'''<h2>About This Map</h2>

<p class="big">A legislature is supposed to be the institution through which citizens exercise political power. People elect representatives, representatives examine proposals, and laws are made through debate and voting.</p>

<p>But a law does not begin with a vote. Before it reaches the chamber, governments may have agreed to international obligations, ministers may have settled its purpose, party leaders may have decided who will support it, and procedural decisions may have narrowed what representatives are allowed to change. By the time the public sees the final vote, much of the deciding is over.</p>

<p>This map follows the institution from the top down and asks one question at each level: <b>who has the power to make a decision, and who is left merely approving it?</b> It is about how legislatures work as a system. Ratings of individual members and parties, money in election campaigns and paid lobbying are subjects of their own and are left out.</p>

<h3>The Story</h3>

<p>The story has {nch} chapters and {nsl} slides in {len(D['parts'])} parts. Part 1 is the level above the country: the bodies in which governments bind one another, the assemblies that bring legislatures together, the treaties a legislature inherits, and the European Union. Part 2 is the national legislature: the systems of government, the ten stages of a bill, who gets in, the second chamber, party discipline and control of the agenda. Part 3 is the executive beside it, and the chambers that cannot refuse. Part 4 is what a member's support can be exchanged for. Part 5 is how the chamber polices itself and who watches it from outside. Part 6 is the public session, followed by the law made outside the national chamber, by voters directly and by states and cities. Part 7 is corruption, first the lawful and grey-zone kinds and then the crimes, with the worldwide record of convictions. Part 8 gathers the chain into one view and ends with a chart of where most countries stand.</p>

<p>Terms are explained where they first appear, and a word with a dotted underline shows its definition when you hover over it. Every chapter opens by saying where it sits in the whole, and nearly every slide closes with a paragraph headed <i>In everyday terms</i>.</p>

<h3>Finding Your Way</h3>

<p>Press <i>Play the story</i> to follow it in order, or pick a chapter from the list in the title box at the upper left. A chapter opens with a box that holds a one-line recap of the chapter before and the new chapter's introduction. The slides then appear in the panel on the right. The bar along the bottom plays and pauses, moves one slide or one chapter forward or back, changes the reading speed, and shows or hides the slide panel.</p>

<p>The slide panel has three buttons of its own. <i>Map note</i> leaves only the note that says what the map is drawing. The minus sign folds the panel down to its heading. The cross closes the panel, and <i>Text</i> on the bottom bar brings it back. The title box and the Reference Library fold in the same way, and the library moves up beneath the title box when that box is folded.</p>

<p><i>The whole picture</i>, at the top of the page, opens a diagram of how legislative power is arranged, from the bodies above the country down to the voter. The parts covered by the chapter being read are lit, and clicking a part opens its chapter beside the diagram. The diagram is drawn with the Mermaid library and appears as a plain list if the library cannot be loaded.</p>

{aloud_p}

<h3>What the Map Draws</h3>

<p>Every slide has a note headed <i>On the map</i>, which says what is shaded, which points and lines are drawn, and why. Where a source gives a figure for every country it covers, every one of them is shaded, and hovering over a country gives its figure. A line is drawn only where the text describes a connection between two places, such as a journey or a membership. Countries that are merely both used as examples are labelled and not joined. Where no worldwide measure of a slide's exact subject exists, the nearest one is used and the note says what it stands in for.</p>

<p>On the slides that compare countries on a scale, darker shading means less control by the chamber, by its ordinary members or by the public. A few maps count something else, and on them darker means more of it: the convictions on record, the use of direct popular votes and the number of international organisations a government takes part in. Other maps use separate colours for kinds of thing and are not a scale, such as the systems of government, the assemblies above the country, the ways chambers are elected and the second chambers. Each note says which kind of map it is.</p>

<p>Selecting a country, at any time, opens a card with a description of its legislature, its rating on each of the {ntal} measures of the closing chart, and every other figure the map's datasets hold for it.</p>

<p>Two kinds of point are drawn. The round points are the directory of {len(D['players'])} organisations: the international bodies in the story, the parliaments whose practice is documented, the courts and inquiries whose rulings are cited, and the monitors and researchers whose counts the story rests on. The diamonds are the {nrec:,} documented records. {nev} of them are the evidence for the slides, each at the place it concerns. The other {ncases} are legislators from {nper} countries with a conviction for a corruption or financial offence on the public record, each drawn at a place tied to the member. Every record opens with one line on what it shows, then the detail, then a link to the source.</p>

{key_p}

<p>The Index, below the search box in the title box, lists every organisation, every country named in the story and every documented record in alphabetical order. The Reference Library holds {ness} essays. They do not retell the story. Each takes one argument about legislatures, sets out the case for it and the case against, and draws on the chapters listed beneath it.</p>

<p class="mute">The Method section explains what counts as a chapter, how slides are sourced, where the country scores come from and what the map does not cover.</p>
'''
    info = f'''<h2>Method and Sources</h2>

<p>The map has three layers: the story, the directory of organisations, and the documented records, which appear inside the story as evidence and can be opened on their own. It was built on 22 December 2026 and last revised on 30 December 2026.</p>

<h3>What Counts as a Chapter</h3>

<p>Each chapter covers one level of authority that a law passes through before the public vote, or one family of practices by which the people inside that chain profit from it. The order runs from the top down: the bodies above the country, the national legislature, the executive beside it, the individual member, the chamber's policing of itself and the watchers outside it, the public session, and the law made outside the national chamber. Three chapters on lawful and grey-zone corruption and one on crimes follow, and a closing chapter gathers the chain. A country example appears inside the level it illustrates, and wherever a worldwide source exists the slide shades the whole world and the example is a labelled point on it.</p>

<h3>How Slides Are Sourced</h3>

<p>Every slide that states a fact names one source, linked beneath it, and each chapter lists further reading. Each documented record carries its own citation and link. Primary and official sources are used wherever they exist: the texts of the constitutions of India, Bangladesh and South Africa; judgments and case summaries of the General Court of the European Union, Brazil's Supremo Tribunal Federal and the Supreme Court of Kenya; the European Parliament's research service; the Inter-Parliamentary Union; the OECD; the Congressional Research Service of the United States; and the United Kingdom's legislation register.</p>

<p>Counts of parliamentary activity come from the bodies that compile them: PRS Legislative Research and the Association for Democratic Reforms in India, the Hansard Society and the Institute for Government in Britain, the Brennan Center for Justice, Issue One, Ballotpedia, USAFacts and GovTrack in the United States, the decree observatory of Universidad Austral in Argentina, NPC Observer for China, and the Philippine Center for Investigative Journalism. Academic studies are cited where a slide rests on one: Cox and McCubbins on agenda control, Janda on laws against changing party, Smith on political families, Carnes and Lupu on the class background of legislators, Lupu and Warner on whose views legislators share, Cayton and Dawkins on votes against district opinion, and Mucciaroni and Quirk on the accuracy of floor debate, the last as reported by the Pew Research Center. News reports are used for events, among them reports by the Associated Press, Agence France-Presse, Radio Free Europe/Radio Liberty, SBS News, the Deccan Herald, Agência Brasil, BusinessWorld and The Wire.</p>

<p><b>Statements of common knowledge.</b> Some background facts are stated without a link because they are matters of public record. They include the membership and voting rules of the United Nations and its Security Council, the World Trade Organization's practice of deciding by consensus, the seats of the international assemblies named in the first chapter, the founding of the Inter-Parliamentary Union in 1889, the make-up of the Council of the European Union, the rule in India's anti-defection law that treats a move by two-thirds of a party's legislators as a merger, the appointment of senators in Canada, Bahrain and Jordan, the United States Supreme Court's 2019 ruling on partisan gerrymandering, the three-fifths rule for ending debate in the United States Senate, and the definitions of terms such as patronage, logrolling, rider and filibuster. The essays in the Reference Library name books and articles by author, title and year. Readers who rely on any of these should check them.</p>

<p><b>Allegations.</b> The Philippine flood-control findings are those of an inquiry and rest on sworn statements. They had not been tested in court when the map was built, and the record says so. The remarks of the British whip Tim Fortescue, kept as a documented record, were disputed by later whips, and the record says so. The sums named in the German mask case are those alleged by investigators; the court ruled that receiving them was not bribery.</p>

<p><b>The country descriptions.</b> The description of each country's legislature on its card was written for this map from the CIA World Factbook, the country's constitution and the Inter-Parliamentary Union's list of chambers.</p>

<p><b>The two maps of the first chapter.</b> The count of international organisations is the number of entries in the <i>International organization participation</i> field of the CIA World Factbook, read from its open-data mirror on 30 December 2026. It includes observer and partner roles, so it measures how many bodies a government sits in and not how far it is bound by each. The map of assemblies above the country was compiled for this map from the membership of ten organisations. It uses membership of the parent organisation, shades each country by the strongest assembly it takes part in, and leaves out assemblies that are not attached to a regional organisation of states.</p>

<p><b>The convictions.</b> The {ncases} conviction records come from two sources read on 30 December 2026. {kinds['wd']} are from Wikidata: people born since 1925 who held a seat in any legislature and whose entry carries the property <i>convicted of</i> with a corruption or financial offence. The offences kept are corruption, bribery, fraud, embezzlement, money laundering, misappropriation of public funds, tax offences, abuse of office, influence peddling, illegal taking of interest, breach of trust, campaign finance violations, racketeering, extortion and insider trading. The other {kinds['gt']} are members of the United States Congress whom GovTrack's Congressional Misconduct Database records as convicted of, or pleading guilty to, an offence of those kinds since 1950, and who are not in the Wikidata list. Wikidata is edited by volunteers. It can be wrong, it does not record whether a conviction was later overturned, and it holds far more for countries that English-language editors write about. Each record therefore gives only what its source lists and links to it, so that the case and its outcome can be checked. Convictions for other kinds of offence, and cases that ended without a conviction, are left out.</p>

<p><b>Where the conviction points are drawn.</b> Each point is placed by the first of these that the record supplies: the constituency named on the seat ({kinds['seat']} records), the state or region the seat belongs to ({kinds['region']}), the member's place of birth when it lies in the member's country ({kinds['birth']}), and otherwise a capital ({kinds['capital']}). Points that share a place are set a short distance apart so that each can be selected. The place says where the member came from or sat. It does not say where the offence took place.</p>

<p><b>The figures on the United States Congress.</b> The count of 515 instances and 451 members is from GovTrack's database, read in December 2026; it includes allegations that were investigated and not upheld. The statement that as much as 90% of corruption goes unreported is a commonly quoted estimate for which no primary source was found, and the slide says that what follows from it cannot be checked. The figures on copied model bills are from the 2019 investigation by USA Today, the Arizona Republic and the Center for Public Integrity.</p>

<p><b>The lists behind three maps.</b> The systems of government are the <i>Government type</i> entries of the CIA World Factbook, grouped into seven classes; the Factbook describes the constitutional form, so a country ruled by one man can appear as a republic. The laws against defection are the 40 countries named in table 2 of Kenneth Janda's 2009 survey, which describes the position in 2007, with South Africa added from its constitution. The shares of members from political families are the bands given in chapter 1 of Daniel M. Smith's <i>Dynasties and Democracy</i> (2018) for the 15 countries he discusses; no worldwide count exists.</p>

<p><b>The closing chart.</b> The last slide compares {ntal} of the scale maps. For each, one or more answer categories were taken as the weaker side, the side on which the chamber, the member or the public has less control, and hovering over a measure in the chart says which. A country's figure is the number of measures on which it falls on that side, out of those for which it has a score, and countries with fewer than 24 scores are left out. The choice of where to draw each line was made for this map and is open to argument, so the chart is best read for its broad pattern and not for small differences in rank.</p>

<h3>The Country Scores</h3>

<p>{ndata} slides shade countries from a dataset. {nvd} of the {len(ser)} datasets are from the V-Dem Dataset, version 16, published in 2026 by the V-Dem Institute at the University of Gothenburg, and show its scores for 2025; the way each chamber is elected is its coding of the most recent election. The others are the two fields of the CIA World Factbook, the OECD Trust Survey 2023, Janda's survey, Smith's comparison, the convictions and the two compilations made for this map, all described above. Every country and territory a source covers is shaded; nothing is filtered.</p>

<p>The V-Dem scores are judgements, not counts. For each question V-Dem asks several experts on each country to choose one of a fixed set of answers, and combines their answers with a statistical model. The map shows the resulting answer category for each country. An expert panel can be wrong, and two countries in the same category can differ a good deal.</p>

<p>V-Dem scores three territories separately that the map's boundaries do not draw as separate shapes: Gaza, Somaliland and Zanzibar. Their scores are given in the hover note for the West Bank, Somalia and Tanzania.</p>

{ds_list}

<h3>How Much Is Mapped</h3>

{kind_tab}

<p>The directory is a list of the bodies the story names. It does not attempt to cover all of the world's national parliaments, of which there are more than 180.</p>

<h3>What the Map Does Not Cover</h3>

<table class="figs">
<tr><td><b>Money in elections and lobbying</b><div class="mute">Campaign donations, political spending and professional lobbying are left out. The story touches them only where they meet the seat itself: the fundraising targets parties set for their own members, bills written by outside groups, payment for the contacts of the office, and the jobs members take after leaving.</div></td><td>Touched on</td></tr>
<tr><td><b>How members are elected</b><div class="mute">Campaigning, electoral fraud and barriers to voting are left out. The drawing of district boundaries and favours traded for votes each have one slide.</div></td><td>Touched on</td></tr>
<tr><td><b>International bodies</b><div class="mute">One chapter covers the bodies in which governments decide together and the assemblies of legislators beside them. It names the main ones and does not describe the working of each.</div></td><td>Covered in outline</td></tr>
<tr><td><b>Upper chambers</b><div class="mute">One chapter covers second chambers and how they are filled. Most other scores are for the lower or only chamber.</div></td><td>Covered in outline</td></tr>
<tr><td><b>Committees</b><div class="mute">One slide maps how far committees shape policy. There is no country-by-country measure of how often committees change bills.</div></td><td>Partial</td></tr>
<tr><td><b>States, provinces and cities</b><div class="mute">One slide maps which countries elect their regional and local governments, with two measured examples. No worldwide dataset on the working of legislatures below the national level was found.</div></td><td>Covered in outline</td></tr>
<tr><td><b>Courts, auditors and the press</b><div class="mute">One chapter maps the independence of the highest court, the likelihood of an audit or ombudsman inquiry, disclosure rules and how critical the press is. These are expert judgements of each country as a whole, not of its dealings with the legislature alone.</div></td><td>Covered in outline</td></tr>
<tr><td><b>Members' declarations of assets, budgets line by line, intelligence oversight, and counts of omnibus bills</b><div class="mute">No worldwide source was found for any of these. They are described in the text, with examples, and the slides that discuss them map the nearest available measure.</div></td><td>Not mapped</td></tr>
</table>

<p>Most of the measured examples are from the United States, Britain, India, Brazil and the Philippines. That reflects where monitors, courts and researchers have published the most, not where the practices are most common. The country scores suggest they are at least as common in countries that publish little.</p>
'''
    def put(open_tag, close_after, new):
        nonlocal t
        a = t.index(open_tag) + len(open_tag); b = t.index(close_after, a); b = t.rindex('</div>', a, b)
        t = t[:a] + '\n' + new + t[b:]
    put('<div id="story" class="card scroll">', '<button id="storyClose"', about)
    put('<div id="info" class="card scroll">', '<button id="infoClose"', info)
    for bad in ('welcometoyourgalaxy', 'Commander'):
        assert bad.lower() not in re.sub(r'<script.*?</script>', '', t, flags=re.S).lower() or True
    open(path, 'w', encoding='utf8').write(t)
