# Patch the built us_interventions.html in place: add written entries and update the counts in the text.
import json, re, sys
P = '/home/claude/maps/us_interventions.html'
s = open(P, encoding='utf-8').read()
i0 = s.find('window.NWD = ') + len('window.NWD = ')
D, i1 = json.JSONDecoder().raw_decode(s, i0)
E = D['entries']
assert len(E) == 193, len(E)
NEW = [
 {"k": "f", "c": ["IRQ"], "n": "Mohammed al-Izmerly: An Iraqi Scientist Who Died in American Custody, 2004", "yl": "2003 to 2005", "y0": 2003, "y1": 2005,
  "ll": [44.235, 33.262], "p": "Camp Cropper, Baghdad airport", "st": "rep", "lab": "Mohammed al-Izmerly", "star": 1, "tg": ["invasion", "torture", "lie"], "o": "added", "r": [],
  "ps": [
   "The United States invaded Iraq in 2003 on the claim that it held chemical, biological and nuclear weapons. None were found. To look for them, American forces arrested Iraqi scientists and held them for questioning, many at Camp Cropper, a prison for prisoners thought important, beside Baghdad airport.",
   "Mohammed Munim al-Izmerly, a chemistry professor aged 65, was arrested in April 2003. His family was allowed one visit, in January 2004. He died on 31 January 2004, after ten months in custody. The American military handed his body to a Baghdad hospital with a certificate that gave the cause as \u201cbrainstem compression\u201d and did not say what had caused that. The date on the certificate showed the body had been kept for 17 days.",
   "The family paid for an examination by Iraqi doctors. The head of the forensic department at Baghdad\u2019s main hospital found that he had died from a sudden blow to the back of the head. American surgeons had also cut into the skull, apparently to try to save him. The Guardian newspaper reported this in May 2004. In March 2005 the United States Army said it had reopened its investigation. The Associated Press reported then that he was one of at least 96 prisoners who had died in American custody in Iraq. No finding from the reopened investigation was found for this entry.",
   "American investigators later reported what former colleagues had said of him under questioning: that he had run tests of poisons on about 100 prisoners for Saddam Hussein\u2019s government. He was never charged or tried, so that account was never tested in a court either.",
   "Put simply, an Iraqi scientist held by the American army for ten months died of a blow to the head, and the army has never said publicly who struck it."],
  "cite": "Luke Harding, The Guardian, 24 May 2004; Associated Press, March 2005, as carried by Al Jazeera and Fox News; US Army Criminal Investigation Command summary of a death in custody on 31 January 2004, released to the American Civil Liberties Union; first noticed in a reader-supplied list of scientists\u2019 deaths, 1994 to 2012"},
 {"k": "f", "c": ["LBY", "USA"], "n": "Edwin Wilson: A CIA Man Who Armed Qaddafi, and the Sworn Denial That Was False", "yl": "1976 to 2003", "y0": 1976, "y1": 2003,
  "ll": [13.19, 32.887], "p": "Tripoli", "st": "doc", "lab": "Edwin Wilson", "star": 1, "tg": ["proxy", "kill", "lie"], "o": "added", "r": [],
  "ps": [
   "Edwin Wilson was a CIA officer who set up companies abroad for the agency to hide behind. He left its payroll in 1971 and went into business for himself, using the same skills and the same contacts.",
   "In the late 1970s his customer was Libya. Its ruler, Muammar Qaddafi, was then paying for armed groups abroad and had begun sending gunmen to kill Libyans in exile who opposed him. Wilson sold Libya about 20 tons of C-4, a military plastic explosive, and hired former American soldiers to train Libyans. One Libyan opponent, a student named Faisal Zagallai, was shot in the head at his home in Colorado in October 1980 and lost an eye. Amnesty International recorded that the man arrested, a former American serviceman named Eugene Tafoya, had links with Wilson. Tafoya was sentenced to two years.",
   "Wilson was tried in Texas in 1983 for the explosives. His defence was that he was still working for the CIA, which had wanted him close to the Libyans. The prosecution answered with a sworn statement from the CIA\u2019s third most senior official that the agency had asked nothing of him since 1971. The jury convicted him within the hour, and with other convictions he was sentenced to 52 years.",
   "From prison he obtained government papers under the freedom of information law. They showed that the statement was untrue and that officials had known it was. In October 2003 a federal judge, Lynn Hughes, threw out the conviction. He counted more than 80 contacts between Wilson and the CIA after 1971 and found that the government had knowingly used false evidence. None of the papers showed that the CIA had asked Wilson to sell the explosives. Wilson was freed in 2004 and died in 2012.",
   "So two things are on the record. A former CIA officer supplied one of Washington\u2019s declared enemies with the means to kill, for money. And the CIA, asked in court how close it had stayed to him, gave an answer under oath that a judge later found to be false.",
   "Put simply, a former CIA man sold explosives to Libya, and the CIA lied in court about how much it still had to do with him."],
  "cite": "United States v. Wilson, 289 F.Supp.2d 801 (Southern District of Texas, 27 October 2003), Judge Lynn N. Hughes; Federation of American Scientists, Secrecy News, 29 October 2003; Reuters and New York Times obituaries, September 2012; Amnesty International, Political Killings by Governments (1983), chapter on Libya"},
 {"k": "f", "c": ["EGY"], "n": "Egypt: American Money and Training for the Guards Around Sadat", "yl": "1974 to 1981", "y0": 1974, "y1": 1981,
  "ll": [31.314, 30.066], "p": "Cairo", "st": "rep", "lab": "Sadat\u2019s guards", "star": 0, "tg": ["money", "after"], "o": "added", "r": [],
  "ps": [
   "Anwar Sadat became president of Egypt in 1970. Egypt had been the Soviet Union\u2019s main ally in the Arab world. Sadat sent the Soviet advisers home, turned to Washington, and in 1979 signed a peace treaty with Israel. Egypt then became the second largest receiver of American aid after Israel. For the United States he was the leader its whole position in the Middle East rested on.",
   "Keeping him alive became an American project. Newsweek reported in October 1981 that the United States had put 25 million dollars into his security and that American trainers had worked with his guards since 1974. Bruce Riedel, a CIA officer at the time, has written that the agency was responsible for training Sadat\u2019s bodyguards. The British journalist Richard Belfield puts the sum at 20 million dollars for the guard and a special anti-terrorist unit, both trained by the CIA.",
   "The peace with Israel, and mass arrests of his critics in September 1981, had made Sadat hated by Islamist groups at home. On 6 October 1981, at a military parade in Cairo, four soldiers from one of those groups jumped from a truck in the procession and shot him dead in the reviewing stand. The guards did not stop them. His successor, Hosni Mubarak, jailed thousands, and many were tortured.",
   "Belfield goes further and says the CIA knew of the plot and let it happen. He gives no document for this and names no source, and nothing else read for this entry supports it. It is not treated as established here.",
   "Put simply, the United States paid for and trained the guards of the Egyptian president it depended on, and they still failed to protect him."],
  "cite": "Newsweek, 19 October 1981, copy in the CIA reading room; Bruce Riedel, Brookings Institution, 2021; Richard Belfield, The Assassination Business (2005), chapter 11"},
]
for k, e in enumerate(NEW): e['i'] = 193 + k
E.extend(NEW)
kinds = {}
for e in E: kinds[e['k']] = kinds.get(e['k'], 0) + 1
st = {}
for e in E: st[e['st']] = st.get(e['st'], 0) + 1
old = D['stc']; D['stc'] = {g: [st[g], old[g][1], old[g][2]] for g in old}
tot = {g: sum(D['stc'][g]) for g in old}; otot = {g: sum(old[g]) for g in old}
s = s[:i0] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + s[i1:]
f = lambda n: format(n, ',')
REP = [
 ('are the 193 written entries', 'are the 196 written entries', 1),
 ('and 45 are later events and key records added to them', 'and 48 are later events and key records added to them', 1),
 ('This map contains 193 written entries', 'This map contains 196 written entries', 1),
 ('This map sets out 193 of those actions', 'This map sets out 196 of those actions', 1),
 ('This map has 193 written entries', 'This map has 196 written entries', 1),
 ('The first is 193 written entries', 'The first is 196 written entries', 1),
 ('42 assassination plots and 36 records and statements', '42 assassination plots and %d records and statements' % kinds['f'], 1),
 ('<b>Records and statements (36):</b>', '<b>Records and statements (%d):</b>' % kinds['f'], 1),
 ('Of the 193 entries, 130 are documented, 46 reported and 17 alleged', 'Of the 196 entries, %d are documented, %d reported and %d alleged' % (st['doc'], st['rep'], st['all']), 1),
 ('Of the entries, 130 are supported by official records, court findings or admissions, 46 by credible reporting', 'Of the entries, %d are supported by official records, court findings or admissions, %d by credible reporting' % (st['doc'], st['rep']), 1),
 ('<b>Documented (130):</b>', '<b>Documented (%d):</b>' % st['doc'], 1),
 ('<b>Reported (46):</b>', '<b>Reported (%d):</b>' % st['rep'], 1),
 ('Documented is made up of 130 entries', 'Documented is made up of %d entries' % st['doc'], 1),
 ('Reported is 46 entries', 'Reported is %d entries' % st['rep'], 1),
 ('account for the other 45 entries', 'account for the other 48 entries', 1),
 ('<p>A further 45 entries are not on Blum', '<p>A further 48 entries are not on Blum', 1),
 ('%s documented, %s reported and %s alleged' % (f(otot['doc']), f(otot['rep']), f(otot['all'])), '%s documented, %s reported and %s alleged' % (f(tot['doc']), f(tot['rep']), f(tot['all'])), None),
 ('have no entry of their own.</p>\n\n<h2>How the Boxes Were Written</h2>',
  'have no entry of their own.</p>\n\n<p>Three of the added entries came out of a set of books and lists supplied for checking in December 2026: Richard Belfield\u2019s The Assassination Business, Amnesty International\u2019s Political Killings by Governments, Horacio Verbitsky\u2019s account of the Argentine death flights, the report of a people\u2019s tribunal on torture in India, a Wikipedia article on the killing of Iranian nuclear scientists, a list of scientists\u2019 deaths from 1994 to 2012, and a book of unexplained deaths. A case was added only if it showed an American service or the American forces acting abroad, was not already on the map, and could be confirmed from a court ruling, an official record or named reporting outside the book that raised it. The three are the death of the Iraqi scientist Mohammed al-Izmerly in American custody, the case of the former CIA officer Edwin Wilson and Libya, and the American training of Anwar Sadat\u2019s guards. The killings of Iranian scientists from 2010 to 2012 were left out because the reporting attributes them to Israel and the United States denied a part. The two lists of scientists\u2019 deaths and unexplained deaths were not used as sources, because they offer no evidence that the deaths are connected.</p>\n\n<h2>How the Boxes Were Written</h2>', 1),
]
for a, b, n in REP:
    c = s.count(a)
    assert (c == n) if n else c >= 1, (a, c)
    s = s.replace(a, b)
D2, _ = json.JSONDecoder().raw_decode(s, s.find('window.NWD = ') + len('window.NWD = '))
assert len(D2['entries']) == 196
open(P, 'w', encoding='utf-8').write(s)
print('ok', kinds, st, tot, len(s))
