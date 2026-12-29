#!/usr/bin/env python3
"""Patch: add the source 'Front companies and funding channels named in CIABASE and in
Wayne Madsen's guide' to us_interventions.html.

Usage: python3 fc.py us_interventions.html fc_list.json fc_place.json fc_book.json

fc_book.json is every name read from the guide: [name, the guide's label, country code or null, how it was read].
Names not kept by the CIABASE test go into a second, optional source that is off by default.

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
BT = 'The Almost Classified Guide to CIA Front Companies, Proprietaries & Contractors'
D['cty']['USA']['n'] = 'United States'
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
    plain = ('CIABASE is the database of research notes kept by Ralph McGehee, a former CIA officer. %d of its notes %s %s%s. '
             '%d of them %s it as CIA-run or CIA-paid: the note uses a word such as proprietary (a company the CIA owned in secret), front, conduit (a channel for passing CIA money on) or CIA-funded within about forty words of its name. '
             'Wayne Madsen\'s book, %s, lists it as "%s". The notes quoted in this box are the evidence for this record. The book gives no source and is used only as a second place where the name appears.') % (
        len(idx), 'mentions' if len(idx) == 1 else 'mention', name,
        (', and they cover the years %d to %d' % (y0, y1)) if y0 and y1 != y0 else ((', dated %d' % y0) if y0 else ''),
        len(strong), 'describes' if len(strong) == 1 else 'describe', BT, labw)
    fields = [["Name", name], ["Label in Wayne Madsen's book, " + BT, labw], ["CIABASE notes that mention it", len(idx)],
              ["Of those, notes that describe it as CIA-run or CIA-paid (proprietary, front, conduit, CIA-funded or a like word within about forty words of the name)", len(strong)],
              ["Placed on the map in", ", ".join(D['cty'][c]['n'] for c in top)]]
    recs.append([SI, top, y0, y1, name, (('%d to %d' % (y0, y1)) if y0 and y1 != y0 else (str(y0) if y0 else '')), fields, text, '', 'rep', 0, plain])

recs.sort(key=lambda r: r[4].lower())
n = len(recs)
print('kept', n, 'dropped', dropped)
X.extend(recs)
ys = [y for r in recs for y in (r[2], r[3]) if y]
D['xsm'].append({
    "id": "fc", "opt": 0, "lb": "Front company or funding channel, named by two sources", "ol": "",
    "nm": "Front companies and funding channels named by both CIABASE and Wayne Madsen's book, " + BT,
    "one": "Front company or funding channel",
    "col": "#5d7f8c",
    "cite": "Ralph McGehee, CIABASE (notes to 2000), for everything said about each body. Wayne Madsen, " + BT + " (copyright 2017 to 2019).",
    "u": "",
    "d": [
        "A proprietary is a company the CIA owned in secret. A front is a body set up or kept going so that the CIA's part in something stays hidden. A conduit is a foundation that passed CIA money on to someone else. Air America, the airline that flew for the CIA in Laos, is the best-known proprietary.",
        "Two sources were put side by side. The first is CIABASE, the 36,347 research notes of Ralph McGehee, who worked for the CIA for 25 years and then spent years typing up what books, newspapers and the hearings of Congress said about it. Every note gives the place it was taken from. CIABASE is the main source of this map. The second is Wayne Madsen's book, " + BT + ", an A to Z list of about 1,600 companies and organisations, each labelled a CIA front, proprietary, partner or contractor. The book gives no source for any entry.",
        "A body appears here only if it passes this check. First, its name must be in the book. Second, the same name must appear in a CIABASE note. Third, that note must describe the body as CIA-run or CIA-paid: it must use a word such as proprietary, front, conduit, cover, dummy, subsidised or CIA-funded within about forty words of the name. For example, one note reads ZENITH TECHNICAL ENTERPRISES A PROPRIETARY, so Zenith Technical Enterprises is here. The New York Times is in the book and in 172 notes, but the notes cite it as a newspaper and do not call it a front, so it is not here. %d bodies passed." % n,
        "What each box shows comes from CIABASE: how many notes mention the body, how many describe it as CIA-run or CIA-paid, and up to three of those notes word for word with their sources. From the book the box takes two things only, the name and the label.",
        "These records are graded reported, the middle of the map's three grades. Documented means a government record or an official inquiry states the fact. Reported means a named book, newspaper or researcher states it. A CIABASE note is McGehee's summary of what such a source said, and for this list the original books and articles behind the notes were not opened again. Some of these bodies are also documented beyond doubt, in the Church Committee's reports for instance; others rest on a single author.",
        "The names in the book that did not pass the check are a separate set. They can be switched on with the box under this line in the legend."],
    "n": n, "y": [min(ys), max(ys)], "sh": "front companies",
    "lg": "Company, foundation or organisation that CIABASE describes as a CIA proprietary, front or conduit and that Wayne Madsen's book, " + BT + ", also lists",
    "cd": "Bodies named both in CIABASE and in Wayne Madsen's book, " + BT + ". Each box shows what the CIABASE notes say."})
for c, a in D['xsc'].items(): a.append(0)
for r in recs:
    for c in r[1]:
        D['xsc'].setdefault(c, [0] * SI + [0])[SI] += 1
# ---- the rest of the guide, as an optional source that is off by default ----
import re as _re
def _n(x): return _re.sub(r'[^a-z0-9]', '', x.lower())
kept = {_n(r[4]) for r in recs}
BOOK = json.load(open(sys.argv[4]))
SO = SI + 1
orecs = []
PH = {'based': "Read by machine from the book's entry, which says where the body was based, registered or founded",
      'first': "Read by machine: the first country named in the book's entry",
      'eye': "Read by eye from the book's entry",
      'known': "The part of the entry that could be read names no country, so the dot is put in the country where the organisation is commonly known to have its head office"}
for name, lab, iso, how, ph in BOOK:
    k = _n(name)
    if k in kept: continue
    cs = [iso] if iso and iso in D['cty'] else []
    plain = ('Wayne Madsen\'s book, %s, lists %s as "%s". The author gives no source for this. '
             'CIABASE either does not mention the name or does not describe it as CIA-run or CIA-paid, so nothing on this map supports the claim. It is shown as the book\'s claim and nothing more.') % (BT, name, lab)
    fields = [["Name", name], ["Label in Wayne Madsen's book, " + BT, lab], ["Source the book gives", "None"],
              ["Placed on the map in", D['cty'][cs[0]]['n'] if cs else "Nowhere: no country could be found for it, so it has no dot"],
              ["How the place was found", PH[ph] if cs else "Not found"],
              ["How the name was read", "By eye from a photograph of the page" if how == 'eye' else "By machine from a photograph of the page"]]
    orecs.append([SO, cs, 0, 0, name, '', fields, '', '', 'all', 0, plain])
orecs.sort(key=lambda r: _n(r[4]))
no = len(orecs)
X.extend(orecs)
D['xsm'].append({
    "id": "fco", "opt": 1, "lb": "", "ol": "Also show the names that only Wayne Madsen's book gives, with no source",
    "nm": "Names given only by Wayne Madsen's book, " + BT + ", with no source",
    "one": "Name given only by Wayne Madsen's book, unsourced", "col": "#a8909c",
    "cite": "Wayne Madsen, " + BT + " (copyright 2017 to 2019). The author gives no sources.",
    "u": "",
    "d": [
        "These are the other names in Wayne Madsen's book, " + BT + ": %s companies, foundations, newspapers, churches, parties and armed groups that the book labels a CIA front, proprietary, partner or contractor. The author gave no source for any of them." % format(no, ','),
        "None of these names passed this map's check against CIABASE: either CIABASE does not mention the name, or it mentions it without describing it as CIA-run or CIA-paid. Many are real and well-known organisations. Being listed here is not evidence that any of them worked with the CIA. Each record gives the name and the book's label. The book's own descriptions are not copied.",
        "They are switched off until the reader ticks the box in the legend, and they are left out of every total on the map. The reason is the author's standing as a source. Wayne Madsen is a former United States Navy officer and a writer on intelligence whose columns have run in American newspapers. He is also widely described as a conspiracy theorist, by the Atlantic, Salon and CBS among others, and in 2013 the Observer in London withdrew a front-page story that rested on him alone. An unsourced list from such an author does not meet the standard the rest of this map is held to.",
        "Each dot is placed in one country. For most it was read by machine from the opening words of the book's entry. Where the entry names no country, the dot is put where the organisation is commonly known to have its head office, and the record says so. %d names have no dot because no country could be found. The names were read from photographs of the printed pages, about two in five by eye and the rest by machine." % sum(1 for r in orecs if not r[1])],
    "n": no, "y": [0, 0], "sh": "unsourced names in Wayne Madsen's book",
    "lg": "Name that Wayne Madsen's book, " + BT + ", labels a CIA front, proprietary, partner or contractor, with no source given and no support in CIABASE",
    "cd": "Names given only by Wayne Madsen's book, " + BT + ". The author gave no source. Not counted in any total."})
for c, a in D['xsc'].items(): a.append(0)
for r in orecs:
    for c in r[1]:
        D['xsc'].setdefault(c, [0] * (SO + 1))[SO] += 1
print('other names', no, 'with a dot', sum(1 for r in orecs if r[1]))
old = D['stc']['rep'][2]
D['stc']['rep'][2] = old + n
D['meta']['built'] = '2026-12-29'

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
 """(isWd ? 'The Wikidata Record and the Check' : m.id === "fc" ? 'The Two Sources Side by Side' : m.id === "fco" ? 'The Entry in the Book' : 'The Record as Published')""", 1)
tail = sub(tail, """Put into a sentence by rule from the published figures below. Nothing is added.</div>';""",
 """Put into a sentence by rule from the ' + (m.id === "fc" ? 'counts' : 'published figures') + ' below. Nothing is added.</div>';""", 1)
tail = sub(tail, """<div class="desc"><a href="' + m.u + '" target="_blank" rel="noopener">The source online</a>'""",
 """<div class="desc">' + (m.u ? '<a href="' + m.u + '" target="_blank" rel="noopener">The source online</a>' : '') + ''""", 1)
tail = sub(tail, """' <a href="' + m.u + '" target="_blank" rel="noopener">The source online</a></div><div class="hp-h">Every Record</div>""",
 """(m.u ? ' <a href="' + m.u + '" target="_blank" rel="noopener">The source online</a>' : '') + '</div><div class="hp-h">Every Record</div>""", 1)
tail = sub(tail, """(m.id === "wdo" ? '' : ' <span class="tag qm2" """.rstrip(), """(m.id === "wdo" || m.id === "fco" ? '' : ' <span class="tag qm2" """.rstrip(), 1)
tail = sub(tail, """if (!isWd && r[11]) h += '<div class="hp-h">What This Record Says</div>""", """if (m.id === "fco" && r[11]) h += '<div class="hp-h">What the Book Claims</div><div class="hp-desc"><p>' + esc(r[11]) + '</p></div><div class="desc">The author of the book gave no source for this entry.</div>';
    if (!isWd && m.id !== "fco" && r[11]) h += '<div class="hp-h">What This Record Says</div>""", 1)
tail = sub(tail, "Dov Levin, PEIG; Wikidata leads checked for this map.", "Dov Levin, PEIG; Wikidata leads checked for this map; front companies named by CIABASE and by Wayne Madsen, The Almost Classified Guide to CIA Front Companies, Proprietaries &amp; Contractors.", 1)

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
both("Built 28 November 2026.", "Built 29 December 2026.", 1)

about = ("<p><b>Front companies and funding channels</b> (%d records). The CIA has owned companies in secret, set up bodies to hide its part in things, and passed money through foundations. "
 "Two sources were put side by side to list them: CIABASE, and Wayne Madsen's book, <i>The Almost Classified Guide to CIA Front Companies, Proprietaries &amp; Contractors</i>, which lists about 1,600 names with a label for each and no sources. "
 "A name is shown under the main switch only if it is in the book, it is also in a CIABASE note, and that note describes it as CIA-run or CIA-paid, with a word such as proprietary, front, conduit or CIA-funded within about forty words of the name. Each of those boxes shows the notes themselves, with the book's label beside them. "
 "The other %s names in the book can be switched on with the box under that line in the legend. The author gave no source for them and this map found no support for them, and each record says so. They are off to begin with and left out of every total, because Wayne Madsen is widely described as a conspiracy theorist and an unsourced list from him does not meet the standard of the rest of the map.</p>\n") % (n, format(no, ','))
anchor = "<p>How firm each record is follows the same three grades as the entries."
both(anchor, about + anchor, 1)

method = ("<p><b>Front companies.</b> Wayne Madsen's book, <i>The Almost Classified Guide to CIA Front Companies, Proprietaries &amp; Contractors</i>, was supplied as photographs of the printed pages, 24 to 424. "
 "The pages were read by machine, which makes mistakes on a curved page. A heading was accepted from the machine only if every word in it was an ordinary word, or a word the machine read with high confidence, and the name fell in the right place in the alphabet; %s names came this way. "
 "Every other heading was cut out of the photograph and read by eye, as were all the headings on pages 25 to 49; %s names came this way. Thirty-two machine-read names that looked misspelt were then checked by eye: three were machine errors and were corrected, and the rest are spelt as the book spells them. Four headings could not be read and are missing. A few names were completed from a heading partly hidden at the edge of the photograph. "
 "Every name of two words or more was searched for in the text of the 36,347 CIABASE notes. A name passed if a note used the words proprietary, front, conduit, cover, dummy, cut-out, subsidised, or CIA-funded, CIA-owned, CIA-backed and the like within about forty words of it. "
 "The passes were then read one by one, because the test alone is too loose: a note can use one of those words about a different body in the same sentence. Names were kept where the note plainly describes that body as CIA-run or CIA-paid, and dropped where it does not, as with the New York Times, the Washington Post, the Associated Press, the Rockefeller Foundation and the National Endowment for Democracy. %d bodies were kept. A real proprietary that McGehee spelt differently from the book will have been missed. "
 "Each of these dots is placed by hand in the country or region where the notes say the body was based or did its work; a foundation that only passed money on is placed in the United States. These records are graded reported and counted in the totals. "
 "The other %s names are shown only behind the second switch. Each gives the name and the book's label, states that the author gave no source, and copies none of the book's description. "
 "Their dots were placed in three ways, and each record says which. For %s the machine read where the entry says the body was based, registered or founded. For %s it took the first country named in the entry, which is sometimes a place the body worked in and not its home. For %s the readable part of the entry names no country, and the dot was put where the organisation is commonly known to have its head office; this was done by hand and most of these are American companies. %s names have no dot because no country could be found. "
 "These records carry no grade and are in no total. They are off by default because of the author's standing: he is widely described in the press as a conspiracy theorist, and the book cites nothing.</p>\n") % (
   format(sum(1 for b in BOOK if b[3] == 'ocr'), ','), format(sum(1 for b in BOOK if b[3] == 'eye'), ','), n, format(no, ','),
   format(sum(1 for b in BOOK if b[4] in ('based', 'eye') and _n(b[0]) not in kept), ','), format(sum(1 for b in BOOK if b[4] == 'first' and _n(b[0]) not in kept), ','),
   format(sum(1 for b in BOOK if b[4] == 'known' and _n(b[0]) not in kept), ','), format(sum(1 for r in orecs if not r[1]), ','))
anchor = "<p>The dots for all of these are placed at a random fixed point inside the country, as the note dots are."
both(anchor, method + anchor, 1)

out = head + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + tail
open(SRC, 'w', encoding='utf-8').write(out)
print('written', len(out), 'records', n, 'rep later', old + n)
