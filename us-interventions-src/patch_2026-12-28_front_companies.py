#!/usr/bin/env python3
"""Patch: add the source 'Front companies and funding channels named in CIABASE and in
Wayne Madsen's guide' to us_interventions.html.

Usage: python3 fc.py us_interventions.html fc_list.json fc_place.json

fc_list.json is a list of [CIABASE search key or keys split by |, name, the guide's label].
A body is kept only if CIABASE itself, in a note that names it, uses one of the
words in KW (proprietary, front, conduit, CIA-funded and the like) within 220
characters of the name.  Everything shown about each body comes from CIABASE,
which is already on the map; from the guide the record takes only the name and
the label.
"""
import sys, json, re, gzip, base64, collections

SRC, LIST = sys.argv[1], sys.argv[2]
h = open(SRC, encoding='utf-8').read()
i = h.index('window.NWD = ') + 13
D, e = json.JSONDecoder().raw_decode(h[i:])
tail = h[i + e:]
head = h[:i]

def blob(html, sid):
    m = re.search(r'(<script id="%s"[^>]*>)(.*?)(</script>)' % sid, html, re.S)
    return m, json.loads(gzip.decompress(base64.b64decode(m.group(2))))

mcb, CB = blob(tail, 'cbz')
N = CB['r']; S = CB['s']
mxs, X = blob(tail, 'xsz')

def norm(s): return ' ' + re.sub(r'\s+', ' ', re.sub(r'[^A-Z0-9&/ ]', ' ', s.upper())) + ' '
T = [norm(n[2]) for n in N]
KW = re.compile(r'PROPRIETAR|\bFRONT|CONDUIT|CIA FUND|FUNDED BY (?:THE )?CIA|CIA FINANC|SUBSID|CIA OWNED|OWNED BY (?:THE )?CIA|COVER FOR|CIA COVER|PASS THROUGH|CUT ?OUT|CIA MONEY|CIA SUPPORTED|CIA BACKED|CIA CONTROLLED|CIA SPONSORED|SET UP BY (?:THE )?CIA|DUMMY|CIA EST |COVERT CIA FUNDS|CIA GAVE|CIA INCORPORATED|CIA S RADIO|FINANCED BY (?:THE )?CIA|CIA COOPERATORS')

WIN = 220
PLACE = json.load(open(sys.argv[3]))
SI = len(D['xsm'])
recs, dropped = [], []
for key, name, lab in json.load(open(LIST)):
    keys = [' ' + x + ' ' for x in key.split('|')]
    idx = [j for j, t in enumerate(T) if any(x in t for x in keys)]
    strong = []; dist = {}
    for j in idx:
        t = T[j]; k = next(x for x in keys if x in t); p = t.find(k); best = None
        while p >= 0:
            for mm in KW.finditer(t[max(0, p - WIN):p + len(k) + WIN]):
                d = abs(max(0, p - WIN) + mm.start() - p)
                best = d if best is None else min(best, d)
            p = t.find(k, p + 1)
        if best is not None: strong.append(j); dist[j] = best
    if not strong:
        dropped.append(name); continue
    ys = [y for j in strong for y in (N[j][6] or []) if 1940 <= y <= 2000]
    y0, y1 = (min(ys), max(ys)) if ys else (0, 0)
    top = PLACE[name]
    assert all(c in D['cty'] for c in top), (name, top)
    ex = sorted(strong, key=lambda j: (len(N[j][2]) > 900, dist[j] // 25, len(N[j][2])))[:3]
    text = "\n\n".join(N[j][2].strip() + ' (' + S[N[j][3]].strip() + ')' for j in ex)
    labw = 'CIA ' + lab
    plain = ('CIABASE names %s in %d %s%s. In %d of them a word such as proprietary, front, conduit or CIA-funded stands close to its name. '
             'Wayne Madsen\'s guide lists it as "%s". The notes below are the evidence; the label is the guide\'s.') % (
        name, len(idx), 'note' if len(idx) == 1 else 'notes',
        (' covering %d to %d' % (y0, y1)) if y0 and y1 != y0 else ((' dated %d' % y0) if y0 else ''),
        len(strong), labw)
    fields = [["Name", name], ["Label in Madsen's guide", labw], ["CIABASE notes that name it", len(idx)],
              ["Notes with proprietary, front, conduit or CIA-funded near the name", len(strong)],
              ["Placed on the map in", ", ".join(D['cty'][c]['n'] for c in top)]]
    recs.append([SI, top, y0, y1, name, (('%d to %d' % (y0, y1)) if y0 and y1 != y0 else (str(y0) if y0 else '')), fields, text, '', 'rep', 0, plain])

recs.sort(key=lambda r: r[4].lower())
n = len(recs)
print('kept', n, 'dropped', dropped)
X.extend(recs)
ys = [y for r in recs for y in (r[2], r[3]) if y]
D['xsm'].append({
    "id": "fc", "opt": 0, "lb": "Front company or funding channel, named by two sources", "ol": "",
    "nm": "Front companies and funding channels (CIABASE and Madsen's guide)",
    "one": "Front company or funding channel",
    "col": "#5d7f8c",
    "cite": "Ralph McGehee, CIABASE (notes to 2000), for everything said about each body. Wayne Madsen, The Almost Classified Guide to CIA Front Companies, Proprietaries & Contractors (copyright 2017 to 2019), for the name and the label only.",
    "u": "",
    "d": [
        "A proprietary is a company the CIA owned in secret. A front is a body set up or kept going so that the CIA's part in something stays hidden. A conduit is a foundation that passed CIA money on to someone else. Air America, the airline that flew for the CIA in Laos, is the best-known example of the first kind.",
        "Wayne Madsen's guide is an A to Z list of more than a thousand companies and organisations that he labels a CIA front, proprietary, partner or contractor. The book gives no source for its entries, and many of them are real companies, charities, churches and newspapers for which this map found no support. It is used here as a list of leads and not as evidence.",
        "A body is shown only if Ralph McGehee's CIABASE, the map's main source, names it too, and a note that names it uses a word such as proprietary, front, conduit or CIA-funded close to the name. %d passed. Everything in each box comes from the CIABASE notes; the guide supplies the name and its label. The copy of the guide that was read stops at the letter U, so bodies from U to Z are missing." % n,
        "These records are marked reported. A CIABASE note repeats what a book or newspaper said, and the notes were not rechecked for this list. Some of these bodies are documented beyond doubt in the reports of Congress; others rest on one author. Where the notes disagree with the guide's label, the notes are the better source."],
    "n": n, "y": [min(ys), max(ys)], "sh": "front companies",
    "lg": "Company, foundation or organisation that CIABASE calls a CIA proprietary, front or conduit and that Wayne Madsen's guide also lists",
    "cd": "Bodies that both CIABASE and Wayne Madsen's guide name. Each box shows what the CIABASE notes say."})
for c, a in D['xsc'].items(): a.append(0)
for r in recs:
    for c in r[1]:
        D['xsc'].setdefault(c, [0] * SI + [0])[SI] += 1
old = D['stc']['rep'][2]
D['stc']['rep'][2] = old + n
D['meta']['built'] = '2026-12-28'

def fmt(v): return format(v, ',')
def sub(s, a, b, cnt=None):
    c = s.count(a)
    if c == 0 or (cnt is not None and c != cnt): raise SystemExit('replace failed (%d): %s' % (c, a[:70]))
    return s.replace(a, b)

# re-pack the later records
tail = tail[:mxs.start(2)] + base64.b64encode(gzip.compress(json.dumps(X, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9)).decode() + tail[mxs.end(2):]

# the record box
tail = sub(tail, """if (!isWd && r[7]) h += '<div class="hp-h">As the Report Words It</div>""",
 """const isFc = m.id === "fc";
    if (isFc && r[7]) h += '<div class="hp-h">What the CIABASE Notes Say</div><div class="hp-desc">' + r[7].split("\\n\\n").map((p) => '<p>' + esc(p) + '</p>').join("") + '</div><div class="desc">Up to three of Ralph McGehee\\'s notes that name this body, as he typed them, each with the source he took it from. All of his notes are on this map under the countries they name.</div>';
    if (!isWd && !isFc && r[7]) h += '<div class="hp-h">As the Report Words It</div>""", 1)
tail = sub(tail, """(isWd ? 'The Wikidata Record and the Check' : 'The Record as Published')""",
 """(isWd ? 'The Wikidata Record and the Check' : m.id === "fc" ? 'The Two Sources Side by Side' : 'The Record as Published')""", 1)
tail = sub(tail, """Put into a sentence by rule from the published figures below. Nothing is added.</div>';""",
 """Put into a sentence by rule from the ' + (m.id === "fc" ? 'counts' : 'published figures') + ' below. Nothing is added.</div>';""", 1)
tail = sub(tail, """<div class="desc"><a href="' + m.u + '" target="_blank" rel="noopener">The source online</a>'""",
 """<div class="desc">' + (m.u ? '<a href="' + m.u + '" target="_blank" rel="noopener">The source online</a>' : 'CIABASE is on this map in full. The guide is a printed book.') + ''""", 1)
tail = sub(tail, """' <a href="' + m.u + '" target="_blank" rel="noopener">The source online</a></div><div class="hp-h">Every Record</div>""",
 """(m.u ? ' <a href="' + m.u + '" target="_blank" rel="noopener">The source online</a>' : '') + '</div><div class="hp-h">Every Record</div>""", 1)
tail = sub(tail, "Dov Levin, PEIG; Wikidata leads checked for this map.", "Dov Levin, PEIG; Wikidata leads checked for this map; front companies named by CIABASE and by the guide of Wayne Madsen.", 1)

def both(a, b, cnt=None):
    global head, tail
    c = head.count(a) + tail.count(a)
    if c == 0 or (cnt is not None and c != cnt): raise SystemExit('replace failed (%d): %s' % (c, a[:70]))
    head = head.replace(a, b); tail = tail.replace(a, b)

tot_old = 10760
both("are %s later records from six outside sources:" % fmt(tot_old), "are %s later records from seven outside sources:" % fmt(tot_old + n), 1)
both("The third is %s later records from three outside sources: " % fmt(tot_old), "The third is %s later records from seven outside sources, among them " % fmt(tot_old + n), 1)
both("27,019 notes and %s later records" % fmt(old), "27,019 notes and %s later records" % fmt(old + n))
both("30,291 reported", "%s reported" % fmt(30291 + n))
both("and a sixth is a short set of people checked one by one.", "a sixth is a short set of people checked one by one, and a seventh lists front companies that two sources both name.", 1)
both("in Dov Levin's dataset, and 7 officeholders and public figures abroad whom a checked source shows an American service paid, armed or used.", "in Dov Levin's dataset, 7 officeholders and public figures abroad whom a checked source shows an American service paid, armed or used, and %d companies and foundations that CIABASE calls a CIA proprietary, front or funding channel." % n, 1)
both("Built 28 November 2026.", "Built 28 December 2026.", 1)

about = ("<p><b>Front companies and funding channels</b> (%d records). The CIA has owned companies in secret, set up bodies to hide its part in things, and passed money through foundations. "
 "Wayne Madsen's <i>Almost Classified Guide to CIA Front Companies, Proprietaries &amp; Contractors</i> lists more than a thousand names with a label for each and no sources. "
 "It is used here as a list of leads. A name is shown only if CIABASE names it too and a note uses a word such as proprietary, front, conduit or CIA-funded close to the name. Each box shows what the notes say, with the guide's label beside it. "
 "The rest of the guide is not on the map.</p>\n") % n
anchor = "<p>How firm each record is follows the same three grades as the entries."
both(anchor, about + anchor, 1)

method = ("<p><b>Front companies.</b> The guide was supplied as photographs of the printed book. The copy was incomplete: it ends on page 385, at the start of the letter U. "
 "The pages were read by machine, which makes mistakes, so a name was taken only where the heading and its label could be read clearly, and the first 25 pages of entries were read by eye. "
 "About 1,250 names were read. Each was searched for in the text of the 36,347 CIABASE notes. A match was kept only if the name was distinctive, so that a word such as Foundation or Aviation could not match by accident, "
 "and only if a note used the words proprietary, front, conduit, cover, dummy, cut-out, subsidised, or CIA-funded, CIA-owned, CIA-backed and the like within about forty words of the name. %d bodies passed. "
 "The test is mechanical and can be wrong in both directions: a note may use one of those words about a different body in the same sentence, and a real proprietary that McGehee spelt differently will have been missed. "
 "Three matches were removed by hand because the word that passed the test was about something else: Udall Research Corporation, Continental Air Services and The New Leader. Well-known names that could not be read or matched, and are therefore missing, include Intermountain Aviation, Zenith Technical Enterprises, Western Enterprises, the Robert R. Mullen Company and Frederick A. Praeger. "
 "Names left out because CIABASE mentions them without calling them a front include the New York Times, the Associated Press, the Ford Foundation, Freedom House, the Heritage Foundation and Greenpeace, all of which the guide labels a CIA partner. "
 "The guide's entries with no match in CIABASE, roughly a thousand, are not shown in any form, because the book gives no source for them and many name real organisations. "
 "Each record's dot is placed by hand in the country or region where the notes say the body was based or did its work; a foundation that only passed money on is placed in the United States. The records are marked reported and counted in the totals.</p>\n") % n
anchor = "<p>The dots for all of these are placed at a random fixed point inside the country, as the note dots are."
both(anchor, method + anchor, 1)

out = head + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + tail
open(SRC, 'w', encoding='utf-8').write(out)
print('written', len(out), 'records', n, 'rep later', old + n)
