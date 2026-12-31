#!/usr/bin/env python3
"""Derive this map's page shell from the Infiltration Map's.

    python3 make_template.py   -> writes app_template.html

The two maps share one design: the same globe, basemaps, cards, key and sky. Rather than
keep a second hand-edited copy, this script reads ../secret-society-src/app_template.html
and rewrites the wording and the handful of places where the subject differs. Every
replacement must match, so a change to the parent shell that breaks one fails loudly here.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '..', 'secret-society-src', 'app_template.html')).read()
n_done = 0
def sub(old, new, count=None):
    global src, n_done
    c = src.count(old)
    if not c or (count and c != count):
        sys.exit('make_template: expected %s match(es), found %d, for: %s' % (count or 'some', c, old[:90]))
    src = src.replace(old, new); n_done += 1
def rsub(pat, new, flags=re.S):
    global src, n_done
    out, c = re.subn(pat, lambda m: new, src, flags=flags)
    if c != 1:
        sys.exit('make_template: regex matched %d times: %s' % (c, pat[:90]))
    src = out; n_done += 1

# ---- titles
sub('<title>Infiltration Map</title>', '<title>Government Gangs</title>')
sub('<h1>Infiltration Map</h1>', '<h1>Government Gangs</h1>')
sub('<p class="lede">Who has infiltrated governments, international bodies and companies for external interests.</p>',
    '<p class="lede">The families, friends, parties and clans nested inside the world\'s governments, lawfully or not.</p>')
sub('<span>How outside interests get inside the world\'s institutions</span>', '<span>How governments come to be held by groups of relatives, friends and party men</span>')
sub('<span class="psec">Patterns behind the scenes</span>', '<span class="psec">Patterns behind the scenes</span>')
# ---- no live wire on this map
sub('</style>\n</head>', '.kv .ns{color:var(--mute)}\n'
    '#legBox.min{width:auto;padding:6px 10px}#legBox.min .bh{margin-bottom:0;gap:10px}\n'
    '#wire.min{align-self:flex-end;padding:6px 10px}#wire.min .wh{gap:12px}\n'
    '#intlBtn{left:50%;transform:translateX(-50%);z-index:819;padding:4px 12px 5px;cursor:pointer;text-align:center;white-space:nowrap;font:400 10.5px/1.3 \'Marcellus\',Georgia,serif;letter-spacing:1.4px;text-transform:uppercase;color:var(--accent-hi)}\n'
    '#intlBtn:hover{border-color:var(--accent-hi)}#intlBtn .n{color:var(--mute);letter-spacing:0;margin-left:6px}body.detopen #intlBtn{opacity:.55}\n'
    '@media (max-width:820px){#intlBtn{z-index:959}}\n'
    '.ibtn{display:inline-block;cursor:pointer;font:inherit;font-size:12.5px;background:none;border:1px solid var(--line);color:var(--ink);border-radius:4px;padding:4px 10px;margin:8px 6px 4px 0}.ibtn:hover{border-color:var(--accent-hi)}\n'
    '</style>\n</head>')
# no 'Put simply' line on the cards (owner's request, 31 December 2026)
sub("(c.inside ? ' <b class=\"whyc\">Put simply:</b> ' + esc(c.inside) : '')", "''", count=2)
# a third button: the list of every group by country, which sits at the end of 'About this map'
sub('<div id="storyBtn" class="card" role="button" tabindex="0">About this map</div>',
    '<div id="storyBtn" class="card" role="button" tabindex="0">About this map</div><div id="listBtn" class="card" role="button" tabindex="0" title="Every group on the map by name, country by country">All groups</div>')
sub('function openStory(on) { story.classList.toggle("open", on); }', """function openStory(on) { story.classList.toggle("open", on); if (on) story.scrollTop = 0; }
function openGroupList() { openStory(true); const el = document.getElementById("allgroups"); if (el) el.scrollIntoView(); }
story.addEventListener("click", (e) => { const j = e.target.closest("[data-jump]"); if (j) { e.preventDefault(); const el = document.getElementById(j.dataset.jump); if (el) el.scrollIntoView(); return; }
  const a = e.target.closest("[data-casei]"); if (!a) return; e.preventDefault(); openStory(false); openCase(+a.dataset.casei, true); });
$("#listBtn").addEventListener("click", openGroupList);
$("#listBtn").addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openGroupList(); } });""")
sub("</style>\n</head>", ".btnrow{flex-wrap:wrap;justify-content:flex-end}.btnrow .card{padding:7px 9px;font-size:12.5px;white-space:nowrap}#story .glist h4{font:600 13px/1.3 inherit;letter-spacing:.4px;text-transform:uppercase;color:var(--accent-hi);margin:20px 0 6px}#story .glist ul{margin:0 0 4px;padding-left:18px}#story .glist li{font-size:14.5px;line-height:1.6;color:#e4e0e8;margin:0 0 3px}#story .glist a{color:#f0ece4;text-decoration:none;border-bottom:1px dotted var(--mute)}#story .glist a:hover{border-bottom-color:var(--accent-hi)}#story .glist .mute{color:var(--mute);font-size:13px}\n</style>\n</head>")
# international level: a second button under the global summary
sub('<div id="legBox" class="card">', '<div id="intlBtn" class="card" role="button" tabindex="0" title="Groups inside international bodies, drawn at each body\'s seat">International level</div>\n<div id="legBox" class="card">')
sub('$("#storyBtn").addEventListener("click", () => openStory(true));', r"""const INTLG = CASES.filter((c) => c.bk === "intl");
function intlBox() {
  const g = D.intlnote || {}; const on = BUCKETS.every((b) => (S.f.bk[b[0]] !== false) === (b[0] === "intl"));
  let h = '<div class="hp-k">International level</div><h3>' + esc(g.title || "The international level") + '</h3><div class="hp-sub">' + INTLG.length + ' groups inside bodies that sit above any one country</div>' + (g.d || "");
  h += '<div><button class="ibtn" id="intlOnly" type="button">' + (on ? "Show every level again" : "Show only these on the map") + '</button></div>';
  h += '<div class="hp-h">Where each one is drawn — ' + INTLG.length + '</div><div class="chips">' + INTLG.map((c) => '<span data-casei="' + c.i + '" title="' + esc(c.n) + '">' + esc((((g.bodies || []).find((x) => c.n.indexOf(x[0]) === 0) || [])[1] || c.c) + (c.city ? " · " + c.city : "")) + '</span>').join("") + '</div>';
  h += '<div class="hp-h">The groups</div>' + INTLG.slice().sort((a, b) => b.y - a.y).map(recCase).join("");
  show(h, ["g", 1]);
  $("#intlOnly").addEventListener("click", () => { BUCKETS.forEach((b) => { S.f.bk[b[0]] = on ? true : b[0] === "intl"; }); refilter(); if (!on) map.flyTo({ center: [-25, 47], zoom: Math.min(map.getZoom(), 2.4), padding: pad(), duration: 900 }); intlBox(); });
}
(function () { const b = $("#intlBtn"); if (!b) return; if (!INTLG.length) { b.remove(); return; }
  b.insertAdjacentHTML("beforeend", '<span class="n">' + INTLG.length + '</span>');
  const place = () => { const gs = $("#gsum"); if (!gs) { b.style.top = "12px"; return; } const r = gs.getBoundingClientRect();
    if (r.top > innerHeight / 2) { b.style.top = "auto"; b.style.bottom = (innerHeight - r.top + 6) + "px"; } else { b.style.bottom = "auto"; b.style.top = (r.bottom + 6) + "px"; } };
  place(); addEventListener("resize", place); setTimeout(place, 600);
  b.addEventListener("click", intlBox); b.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); intlBox(); } }); })();
$("#storyBtn").addEventListener("click", () => openStory(true));""")
sub('for (const u of ["infiltration_wire.json", "https://welcometoyourgalaxy.github.io/maps/infiltration_wire.json"]) {', 'for (const u of ["government_gangs_wire.json", "https://welcometoyourgalaxy.github.io/maps/government_gangs_wire.json"]) {')
sub("Headlines from Google News in eleven languages, collected every six hours and kept only when they name a tracked organisation, a public office and an act tying the two. They are leads, not findings: nothing here enters the scores or cases.",
    "Headlines from Google News in eleven languages, collected every six hours and kept only when they carry a word for the subject, such as nepotism, cronyism, patronage or dynasty, together with a public office. They are leads, not findings: nothing here enters the scores or the records.")
# ---- vocabulary
sub('const INF_I = { crime: 0, state: 1, lodge: 2, money: 3, corp: 4, movement: 5, faith: 6, elite: 7 };',
    'const INF_I = { family: 0, crony: 1, party: 2, clan: 3, sect: 4, security: 5, circle: 7 };')
sub('designated: "Designated", indicted: "Indicted"', 'designated: "Sanctioned", open: "In the open", indicted: "Charged"')
sub('designated: P.p[2], indicted: P.p[3]', 'designated: P.p[2], open: P.p[4], indicted: P.p[3]')
# ---- tooltips that used the old target list
sub('esc(c.who || infLabel(c.inf)) + " → " + esc(lab(TGT, c.tgt).toLowerCase()) + "<br>"', 'esc(c.who || infLabel(c.inf)) + "<br>" + esc(lab(BUCKETS, c.bk)) + "<br>"')
# ---- shading: V-Dem, with unscored countries left clear
sub('"All three views come from the Global Organized Crime Index, which scores every country the same way, so the colours can be compared. The cases on this map are the diamonds: they are what has surfaced, not a measure of how much there is."',
    '"All four views come from the Varieties of Democracy (V-Dem) dataset, in which country experts answer the same questions for every country, so the colours can be compared. The groups on this map are the diamonds: they are the ones that have been written about, not a measure of how many there are."')
sub('else if (S.lens !== "none") { const b = bandOf(lensVal(RF[k])); if (S.bandOn[b]) col = P.r[b]; }',
    'else if (S.lens !== "none" && !RF[k].ns) { const b = bandOf(lensVal(RF[k])); if (S.bandOn[b]) col = P.r[b]; }')
sub('Object.keys(RF).forEach((k) => counts[bandOf(lensVal(RF[k]))]++);', 'Object.keys(RF).forEach((k) => { if (!RF[k].ns) counts[bandOf(lensVal(RF[k]))]++; });')
sub('lensLabel() + " " + lensVal(r).toFixed(2) + (r.est ? " · estimate" : ""))', '(r.ns ? "not scored by V-Dem" : lensLabel() + " " + lensVal(r).toFixed(1) + " of 10"))')
# ---- the key
sub('esc(CASES.length + " cases · " + ORGS.length + " organisations and networks · " + PATS.length + " patterns · " + nk + " countries") + covLine();',
    'esc(CASES.length + " groups · " + new Set(CASES.map((c) => c.c)).size + " countries · " + ORGS.length + " organisations · " + PATS.length + " patterns") + covLine();')
rsub(r'function covLine\(\) \{.*?\n\}\n', '''function covLine() {
  if (!COV.tested) return "";
  let t = "The map sets out to hold every major group of this kind in the world: any that holds national office, a large region or a major city, is on the public record, and is in place today or still felt. That cannot be proved from the map itself, so it is checked against lists other people have published. " + COV.n + " such lists name cases one by one. Between them they name " + COV.tested + " that meet the test, and the map holds " + COV.on + " (" + COV.pct + "%). When the lists were first set against the map it held " + COV.first + " (" + COV.pct_first + "%); the rest were then added. The figure describes those lists. A major group that no list names and that has not yet been found is not counted in it. Smaller local groups, in town halls, hospitals and police stations, are not counted either, and there are far more of them than any map could hold. Method and sources names every list and what each leaves out.";
  return '<br><span class="cov">Holds ' + COV.on + ' of the ' + COV.tested + ' major cases named on ' + COV.n + ' published lists (' + COV.pct + '%)</span>' + QM(t);
}
''')
sub('placeholder="A country, organisation, person or place"', 'placeholder="A country, family, party, person or place"')
sub("'<div class=\"flab\">Who is infiltrating' + fieldTip(", "'<div class=\"flab\">What holds the group together' + fieldTip(")
sub("'<div class=\"flab\">Who is being infiltrated' + fieldTip(", "'<div class=\"flab\">Where it sits in the state' + fieldTip(")
sub("Number: cases on this map. Percentage: estimated share of all infiltration worldwide today, whether or not it is on this map.",
    "Number: groups on this map. Percentage: estimated share of all such posts and favours worldwide today, whether or not they are on this map.")
rsub(r'function fieldTip\(g, items\) \{.*?\n', 'function fieldTip(g, items) { const r = fieldOrder(g, items); return r.length ? QM("No one has counted this, so these percentages are an estimate, not a measurement. They count each public job, contract or benefit that is held through a tie once, down to a clerk hired for his party card, and do not use this map\'s groups. Counted by power, the order changes: " + (g === "inf" ? "families and inner circles come first, because they hold the top offices." : "heads of state and their offices come first.") + " Likely ranges: " + r.map(([k, l]) => l + " " + (FIELD[g][k].hi <= 1 ? "under 1" : fieldR(FIELD[g][k].lo) + "–" + fieldR(FIELD[g][k].hi)) + "%").join("; ") + ". Method and sources gives the reasoning.") : \'\'; }\n')
sub('sel("fRel", "Does it still matter today?"', 'sel("fRel", "Is it in place today?"')
sub('[["now,legacy,past", "Any time"], ["now", "Happening now"], ["now,legacy", "Now, or over but still felt"], ["legacy", "Over but still felt"], ["past", "Historical"]]',
    '[["now,legacy,past", "Any time"], ["now", "In place now"], ["now,legacy", "In place, or gone but still felt"], ["legacy", "Gone but still felt"], ["past", "Historical"]]')
sub('["established", "Proven"], ["established,probable", "Proven or probable"], ["established,probable,possible", "Proven, probable or suspected"]',
    '["established", "On the record"], ["established,probable", "On the record or probable"], ["established,probable,possible", "On the record, probable or suspected"]')
sub('white-space:nowrap">How severe</span>', 'white-space:nowrap">How much of the state</span>')
sub("(i ? esc(l) + ' or worse' : 'Any')", "(i ? esc(l) + ' or more' : 'Any')")
sub('>Who is infiltrating</option><option value="bk"', '>What holds the group together</option><option value="bk"')
sub('>The office reached</option>', '>Where it sits in the state</option>')
sub("' cases on the map now.</div>'", "' groups on the map now.</div>'")
sub("'s: ' + n + ' cases</title>", "'s: ' + n + ' groups</title>")
# ---- patterns box
sub("'<div class=\"patcov\">Covers ' + Math.round(100 * inAny.size / CASES.length) + '% of the cases on this map</div>' +\n       '<div class=\"sub\" style=\"margin:0 0 6px\">These patterns aim to cover the major currents of infiltration worldwide.</div>';",
    "'<div class=\"patcov\">Covers ' + Math.round(100 * inAny.size / CASES.length) + '% of the groups on this map</div>';")
sub("st[p.id].countries + ' countries · ' + nOf[p.id] + ' cases · '", "st[p.id].countries + ' countries · ' + nOf[p.id] + ' groups · '")
sub('["cases", "Most cases", "Number of documented cases."]', '["cases", "Most groups", "Number of groups on the map."]')
sub('["sev", "Severity", "Average severity of its cases, from an attempt to steering the state."]', '["sev", "Hold on the state", "How much of the state its groups hold on average, from one appointment to the state itself."]')
sub('["proven", "Proven", "Share of its cases that are proven."]', '["proven", "On the record", "Share of its groups that are on the public or court record."]')
sub('["now", "Happening now", "Share of the pattern\'s cases that are still going on."]', '["now", "In place now", "Share of the pattern\'s groups that are in place today."]')
sub("'<div class=\"flab\" style=\"margin-top:12px\">Potential</div>'", "'<div class=\"flab\" style=\"margin-top:12px\">Potential</div>'")
sub("'<div class=\"hp-k\">Possible pattern · ' + (y.way && HYPWAYS[y.way] ? esc(HYPWAYS[y.way]) + ' · ' : '') + 'nothing proved yet</div>", "'<div class=\"hp-k\">Potential · ' + (y.way && HYPWAYS[y.way] ? esc(HYPWAYS[y.way]) + ' · ' : '') + 'a forecast, not a finding</div>")
sub("'<div class=\"note\">This is not a case and not evidence. It describes something that is probably happening but has not been proved. People are named only for a public role or a case the map already carries, and none of this is counted in any figure on the map.</div>'",
    "'<div class=\"note\">This is a forecast, not a record. It describes a group that is likely to form or to pass power on, judged from public facts. People are named only for a public role or for something the map already records, and none of this is counted in any figure on the map.</div>'")
sub("'<div class=\"sub\">' + y.held + (y.held === 1 ? ' case' : ' cases') + ' already on the map in '", "'<div class=\"sub\">' + y.held + (y.held === 1 ? ' group' : ' groups') + ' already on the map in '")
# ---- legend
sub("Cases' + QM(\"Each diamond is one documented case of an outside party getting its people, money or control inside a government, an international body or a company. Bigger diamonds are more severe cases. Faded ones are suspected or disputed, not proven.\")",
    "Groups' + QM(\"Each diamond is one group nested inside a government: relatives, friends, party men, clansmen or officers who hold public posts together and use them for one another. It sits at the seat of the office it holds. Bigger diamonds hold more of the state. Faded ones are suspected or disputed.\")")
sub("Organisations and networks' + QM(\"Each circle is an organisation or network that reaches inside institutions, placed at its headquarters.\")",
    "Organisations' + QM(\"Each circle is a body a group works through: a party, a holding company owned by a party, an army or a ruling family, a fund its members run, or the club they came from. It sits at its headquarters, and opens to the group it belongs to.\")")
sub("Documented channels between places'", "Where a group came from' + QM(\"A line from the home town, province or city where a group formed to the capital where it holds office.\")")
sub('" · headquarters" + (o.active ? "" : " · no longer active")', '(o.active ? "" : " · no longer active")')
sub("'<table class=\"kv\"><tr><th>Documented presence</th><td>' + o.nr + ' countries</td></tr>' + (o.ne ? '<tr><th>Likely, undocumented</th><td>' + o.ne + ' more</td></tr>' : '') + '<tr><th>Documented cases</th><td>' + cs.length + (cc.length ? ' in ' + cc.length + ' countries' : '') + '</td></tr></table>' +",
    "'<table class=\"kv\"><tr><th>Groups on this map</th><td>' + cs.length + '</td></tr></table>' +")
sub("'<div class=\"hp-k\">Documented channel</div><h3>'", "'<div class=\"hp-k\">Where a group came from</div><h3>'")
sub("<div class=\"sub\">The line joins the places named in the record. It shows that people, money or orders moved between them, not the route they took.</div>'",
    "<div class=\"sub\">The line joins the place a group came from to the seat of the office it holds.</div>' + (CASES[r.ci] ? '<div class=\"hp-h\">The group</div><div class=\"chips\"><span data-casei=\"' + r.ci + '\">' + esc(CASES[r.ci].n) + '</span></div>' : '')")
sub('$("#detBody").querySelectorAll("[data-pat]").forEach(', '$("#detBody").querySelectorAll("[data-casei]").forEach((d) => d.addEventListener("click", (e) => { e.stopPropagation(); openCase(+d.dataset.casei); }));\n  $("#detBody").querySelectorAll("[data-pat]").forEach(', 1)
sub("'<div class=\"sub\">Click ▸ to open a breakdown of the cases (by who is infiltrating, or by who is being infiltrated, as set in the key) or of the organisations by type.</div>'",
    "'<div class=\"sub\">Click ▸ to open a breakdown of the groups, by what holds them together or by where they sit in the state, as set in the key.</div>'")
sub('out.push([\'c\', k, k, "country · " + (RF[k].n || "no") + " cases"]);', 'out.push([\'c\', k, k, "country · " + (RF[k].n || "no") + " groups"]);')
# ---- country card
rsub(r"  const b = bandOf\(r\.meta\), bts = BTS\[k\];\n  let h = .*?\n  if \(r\.cproxy\)",
"""  const bts = BTS[k], b = r.ns ? 4 : bandOf(r.neo);
  let h = '<div class="hp-k">Country</div><h3>' + esc(k) + '</h3>';
  if (r.ns) h += '<div class="hp-sub">Not scored by V-Dem</div><table class="kv"><tr><th>Groups on this map</th><td>' + (CASES.filter((c) => c.c === k).length || 'none yet') + '</td></tr></table>';
  else h += '<div class="hp-sub">' + BANDS[b][0] + ' · rule through personal ties ' + r.neo.toFixed(1) + ' of 10</div>' + bar(r.neo, P.r[b]) +
    '<table class="kv"><tr><th class="mute">&nbsp; favours traded for political support</th><td>' + r.client.toFixed(1) + '</td></tr><tr><th class="mute">&nbsp; state jobs given by connection, not merit</th><td>' + r.jobs.toFixed(1) + '</td></tr><tr><th class="mute">&nbsp; office used for private gain</th><td>' + r.corr.toFixed(1) + '</td></tr>' +
    '<tr><th>Groups on this map</th><td>' + (CASES.filter((c) => c.c === k).length || 'none yet') + '</td></tr></table>' +
    '<div class="sub">The scores are from the V-Dem dataset for 2025, in which country experts answer the same questions for every country; 10 is the worst. The groups below are counted, not scored. They are the ones that courts, inquiries, sanctions lists or the press have described, which depends on how freely a country can be reported on.</div>';
  if (r.cproxy)""")
sub("'<div class=\"hp-h\">Who is infiltrating here</div>", "'<div class=\"hp-h\">What holds the groups here together</div>")
sub("'<div class=\"hp-h\">Cases — ' + cs.length + '</div><div class=\"sub\" style=\"margin-top:-2px\">Click a case to open it. Faded markers are suspected or disputed.</div>'", "'<div class=\"hp-h\">Groups — ' + cs.length + '</div><div class=\"sub\" style=\"margin-top:-2px\">Click one to open it. Faded markers are suspected or disputed.</div>'")
sub("h += '<div class=\"hp-src\">Conditions: Global Organized Crime Index 2025 (GI-TOC). The composite and reach scores are this map\\'s own; see About and sources.</div>';",
    "h += '<div class=\"hp-src\">Scores: V-Dem Institute, Country-Year Dataset v16, values for 2025. See Method and sources.</div>';")
# ---- group card
sub("'<div class=\"hp-k\">' + esc(infLabel(c.inf)) + ' → ' + esc(BUCKETS[bi][1]) + '</div>", "'<div class=\"hp-k\">' + esc(infLabel(c.inf)) + ' · ' + esc(BUCKETS[bi][1]) + '</div>")
sub("c.status) + '</span> · ' + c.y + ' · <a href=\"#\" data-cty=", "c.status) + '</span> · since ' + c.y + ' · <a href=\"#\" data-cty=")
sub("<tr><th>Who infiltrated</th>", "<tr><th>The group</th>")
sub("<tr><th>Who was infiltrated</th>", "<tr><th>Posts it holds</th>")
sub("<tr><th>Does it still matter?</th>", "<tr><th>Is it in place today?</th>")
sub("<tr><th>How severe</th>", "<tr><th>How much of the state</th>")
sub("<b>What happened next:</b>", "<b>Where it stands:</b>")
sub("(c.who || infLabel(c.inf)) + ' → ' + esc(c.rank)", "(c.who || infLabel(c.inf)) + ' · ' + esc(c.rank)")
sub("'<div class=\"hp-h\">Documented cases per decade — ' + p.ncases + '</div>'", "'<div class=\"hp-h\">Groups by the decade they took hold — ' + p.ncases + '</div>'")
sub("' countries · ' + p.ncases + ' cases</div>'", "' countries · ' + p.ncases + ' groups</div>'")
sub("<span class=\"n\">' + c.y + ' · ' + esc(lab(LIK, c.lik)) + '</span></div>'", "<span class=\"n\">since ' + c.y + (c.tier === 2 ? ' · second tier' : '') + ' · ' + esc(lab(LIK, c.lik)) + '</span></div>'")
sub('esc(c.c) + " · " + c.y + " · " + esc(lab(LIK, c.lik))', 'esc(c.c) + " · since " + c.y + " · " + esc(lab(LIK, c.lik))')
sub('const S = { lens: "meta",', 'const S = { lens: "neo",')
# ---- role help for this map's patterns
sub('const ROLE_HELP = {', 'const ROLE_HELP = {\n  "In place today": "At least one group of this kind holds office here now.",\n  "Gone, but still felt": "The group has lost office here, but its fortunes, appointees or habits remain.",\n  "Historical": "A group of this kind once held office here.",')
open(os.path.join(HERE, 'app_template.html'), 'w').write(src)
print('make_template: %d replacements, %d bytes' % (n_done, len(src)))
