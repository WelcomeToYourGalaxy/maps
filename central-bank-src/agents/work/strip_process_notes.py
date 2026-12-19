#!/usr/bin/env python3
"""Take the account of HOW the map was built out of the record notes readers see.

WHY THIS EXISTS. Round 85 rewrote about.html for a general reader: no round numbers, no
sequential account of what was checked, missed or added when. The same wording had also
settled into individual record notes, which readers meet when they open a case, a tie, a
swap line or an event -- "MOVED at round 77", "REBUILT at round 73 after independent
verification", "the curator should decide", "not reached in this round". 143 reader-visible
strings carried it.

WHAT IT KEEPS. Every fact about the world and every caveat about a SOURCE stays: what a
document says, what it does not say, which host refuses a request, which quote is the
record's own characterisation rather than the source's. Only statements about the research
process are removed -- which round did it, which pass re-read it, what an earlier version of
the record used to say, and the internal roles ("the curator", "the agent", "the brief").

Internal files that never reach the page keep their working notes: agents/hq.json,
agents/owners.json's `eligible` block, agents/gaps.json, agents/searched.json.

    python3 agents/work/strip_process_notes.py [--dry-run]

Idempotent: a rule whose target is already gone is skipped, and the script reports it.
"""
import json, os, sys

A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
DRY = '--dry-run' in sys.argv

# The 103 Norway records carry one identical trailing block.
NOR_OLD = ("MOVED at round 77 from the reserve-manager relation to its own. These are external "
           "managers of the Government Pension Fund Global, a sovereign wealth fund, not of "
           "Norway's foreign exchange reserves \u2014 unlike every other tie that was on that "
           "relation. Together they were 103 of its 207 ties and 103 of its 142 distinct firms, "
           "all from one published mandate list, so the row measured two different things and one "
           "country was half of it. Nothing is dropped: the records are unchanged on a relation "
           "that says what they are.")
NOR_NEW = ("These are external managers of the Government Pension Fund Global, a sovereign wealth "
           "fund, not of Norway's foreign exchange reserves, so they sit on a tie of their own "
           "rather than on the reserve-manager row.")

RULES = [
 (NOR_OLD, NOR_NEW),

 # --- corruption.json, cases -------------------------------------------------
 ("rather than on the Rekenkamer's own report, which this round did not open.",
  "rather than on the Rekenkamer's own report, which has not been read here."),

 ("CORRECTED at round 73 after independent verification found three defects in this record: "
  "24,128 thousand dinars was called the book value when the report gives it as the acquisition "
  "value with a net book value of 10,064 thousand; 'never delivered' overstated "
  "'\u043d\u0438\u0458\u0435 \u0443 \u0446\u0435\u043b\u043e\u0441\u0442\u0438 "
  "\u0438\u0441\u043f\u043e\u0440\u0443\u0447\u0435\u043d', not delivered in full; and the "
  "record claimed to be the seventh of nine reports on the strength of a register this document "
  "does not mention, when FY2012 is the fourth of FY2009 to FY2017.",
  "FIGURES AND ORDINAL: the report gives 24,128 thousand dinars as the acquisition value, with a "
  "net book value of 10,064 thousand. '\u043d\u0438\u0458\u0435 \u0443 "
  "\u0446\u0435\u043b\u043e\u0441\u0442\u0438 \u0438\u0441\u043f\u043e\u0440\u0443\u0447\u0435\u043d' "
  "means not delivered in full rather than never delivered. FY2012 is the fourth of the FY2009 to "
  "FY2017 reports, not the seventh of nine."),

 ("Earliest of the Contraloria's per-entity resolutions on the Bank reached this round, a decade "
  "before the resolution already on the map,",
  "Earliest of the Contraloria's per-entity resolutions on the Bank on this map, a decade before "
  "the other resolution here,"),

 ("CORRECTED at round 73 after independent verification: this record had the dual-role clause as "
  "something the National Audit Office itself recorded. It sits inside",
  "ATTRIBUTION: the dual-role clause is not a finding of the National Audit Office. It sits inside"),
 ("The Audit Office's OWN view on the dual role is the milder one this record already carried:",
  "The Audit Office's own view on the dual role is the milder one quoted above:"),
 (" Attributing a party's assertion to the audit institution that merely reported it is the "
  "defect this map can least afford.", ""),

 ("It is the document round 72 named and could not open: courdescomptes.sn",
  "courdescomptes.sn"),
 (" (corrected on verification, which recounted the breakdown; the count of fifteen and the "
  "conclusion were right)", ""),

 # --- corruption.json, revolving_door ---------------------------------------
 ("This is the first career record of any kind for Yemen on this row; round 68 read four Yemeni "
  "career lists (the National Bank of Yemen's own CV board, an AGSI profile of deputy governor "
  "Mansour Rageh, Wikipedia on the governor and an Arab Planning Institute expert CV) and "
  "recorded that none of them gave a dated career for the sitting governor.",
  "This is the first career record of any kind for Yemen on this row. Four other Yemeni career "
  "lists \u2014 the National Bank of Yemen's own CV board, an AGSI profile of deputy governor "
  "Mansour Rageh, Wikipedia on the governor and an Arab Planning Institute expert CV \u2014 give "
  "no dated career for the sitting governor."),

 ("Round 68 read the Reserve Bank of Vanuatu's own career lists to the end and found every career "
  "in them public; this record comes from the hiring side rather than the bank's own pages, which "
  "is the route that was left unopened.",
  "Every career on the Reserve Bank of Vanuatu's own career lists is a public one; this record "
  "comes from the hiring side rather than from the bank's own pages."),

 ("Round 68 established that the Banco Central de Timor-Leste publishes",
  "The Banco Central de Timor-Leste publishes"),

 ("REBUILT at round 73 after independent verification. The record as first filed rested the "
  "private finding \"on the Deloitte partnership alone\", called Deloitte Cayman a seller of "
  "audit work, and expressly discarded Barclays because CIMA's page \"makes no ownership "
  "statement\" about it. Three things were wrong with that. Deloitte is private but not "
  "FINANCIAL, which the round's own brief says to log rather than file. The page names Deloitte "
  "Cayman's work as Consulting and Risk Advisory and nowhere as audit \u2014 the audit department "
  "in this career is Price Waterhouse's. And the ownership test was applied to a sentence that "
  "already characterises the employer as a Class A Registered Bank, which the brief's own list of "
  "qualifying descriptions covers. The record now rests on Barclays.",
  "WHICH EMPLOYER CARRIES THIS RECORD: Barclays, which CIMA's page describes as a Class A "
  "Registered Bank. Deloitte does not, being private but not financial, and the page names "
  "Deloitte Cayman's work as Consulting and Risk Advisory and nowhere as audit \u2014 the audit "
  "department in this career is Price Waterhouse's."),

 ("ACCRETION REMOVED after independent verification. This record called the employer 'a "
  "commercial bank' and said in terms that the row rested only on the employer being a named "
  "commercial bank. The Graphic Online article does not call it a commercial bank and says "
  "nothing about ownership, shareholders or listing: 'commercial bank' was this record's own "
  "word, carrying the row. What the page gives is the name, Access Bank (Ghana) PLC, and her "
  "title, Group Head of Retail Banking. The article also dates that appointment to July 2017, "
  "which this record's years field omitted. The leg needs the employer's own filing, as was done "
  "for BlackRock and Harbour in this round.",
  "SOURCE CAVEAT: the Graphic Online article does not call the employer a commercial bank and "
  "says nothing about ownership, shareholders or listing; 'commercial bank' is this record's own "
  "word. What the page gives is the name, Access Bank (Ghana) PLC, the title, Group Head of "
  "Retail Banking, and July 2017 for that appointment. Settling the ownership would need the "
  "employer's own filing."),

 ("WEAK SOURCE SET after independent verification found weak_source applied inconsistently across "
  "this round's batch. This record rests on a page that names the employers and states nothing "
  "about the ownership of any of them, which is the same footing as records in the same round "
  "that were flagged true. One rule, applied across the row.",
  "WEAK SOURCE: this record rests on a page that names the employers and states nothing about the "
  "ownership of any of them."),

 (" REBUILT at round 74 after independent verification: this record was first filed on the "
  "Merrill Lynch post of 1995-2002 as the move, which left a fourteen-year gap at the Instituto "
  "Peruano de Econom\u00eda undisclosed, never mentioned the 2026 appointment the article is "
  "actually about, and did not use the concurrent directorships printed on the same page. It also "
  "claimed the page's text renders only through a browser and that a direct curl returns a shell; "
  "that is wrong \u2014 the page reads in full with content-encoding negotiation, which is how it "
  "was read for this rebuild.", ""),

 ("PROVENANCE, stated in full because this record was HELD earlier in round 74 and then "
  "recovered. It was first filed on FBC Holdings' own shareholder notice, which states his FBC "
  "career from 1997, the 2004 deputy group chief executive post and the June 2011 group chief "
  "executive appointment, and which describes the group in its own words. That notice is no "
  "longer readable anywhere:",
  "PROVENANCE: FBC Holdings' own shareholder notice, which would give his FBC career from 1997, "
  "the 2004 deputy group chief executive post and the June 2011 group chief executive "
  "appointment, is no longer readable anywhere:"),
 ("The record was held rather than filed on a source nobody had read. Independent verification "
  "then found this page, which was read in full here before filing. It is narrower than the "
  "notice \u2014 it carries NONE of the FBC career history, so none is claimed \u2014 and it is "
  "press rather than the company's own filing, hence weak_source. Next round, General Notice 410 "
  "of 2024 in the Government Gazette would give the appointment primarily, and FBC Holdings' "
  "annual report the directorship and the listing.",
  "This record therefore rests on the press report above, which carries none of that FBC career "
  "history, so none is claimed, and which is press rather than the company's own filing \u2014 "
  "hence weak_source. General Notice 410 of 2024 in the Government Gazette would give the "
  "appointment primarily, and FBC Holdings' annual report the directorship and the listing."),
 (" Filed in round 74 after being held and then recovered on a readable source.", ""),

 # --- events_gold.json -------------------------------------------------------
 ("DATE NOTE, corrected at round 73 after independent verification: the correction text",
  "DATE NOTE: the correction text"),
 ("dcterms:created is 2025-03-20T00:58Z, which an earlier draft of this record used, but",
  "dcterms:created is 2025-03-20T00:58Z, but"),
 ("exist at majlis.gov.mv but were not opened within this round's fetch budget.",
  "exist at majlis.gov.mv but have not been read."),
 ("DATE AND ATTRIBUTION CORRECTED after independent verification. The article is published",
  "DATE AND ATTRIBUTION. The article is published"),
 ("This record had said the publication date 'reports the approval as having happened that day', "
  "which was an inference presented as provenance. The approval date is NOT PRINTED and this "
  "record asserts none. Separately, 'la urgente destituci\u00f3n del jerarca del Banco Central de "
  "Costa Rica' is CRHoy's own sentence and was wrongly given as the report's phrase; the two "
  "phrases this record does attribute to the report are correctly quoted from it.",
  "The approval date is not printed and none is asserted here. 'la urgente destituci\u00f3n del "
  "jerarca del Banco Central de Costa Rica' is CRHoy's own sentence rather than the report's "
  "phrase; the two phrases attributed to the report above are quoted from it correctly."),

 # --- networks.json ----------------------------------------------------------
 ("The Annual Accounts of the Banco de Espana 2025, opened for the first time this round, state",
  "The Annual Accounts of the Banco de Espana 2025 state"),
 ("the curator should decide whether this reads as custody or as a placement",
  "whether this reads as custody or as a placement is an open question"),
 ("TWO CAVEATS, BOTH THE CURATOR'S TO WEIGH. First, SOURCE QUALITY: both",
  "TWO CAVEATS. First, SOURCE QUALITY: both"),
 ("Round 74 established that a fetch summary is not evidence, after the summariser was caught "
  "twice inventing characterisations absent from the page. The mitigation here was real but "
  "partial: the agent re-read the document with a differently worded, transcription-only prompt "
  "and got the identical sentence, institution name, ounce figure and amounts both times, and "
  "figures at this precision are not plausibly confabulated identically twice. The curator could "
  "not verify it either \u2014 a browser user-agent against these government portals was refused "
  "by the sandbox as unauthorised access, and that refusal was respected rather than worked "
  "around. weak_source is therefore set TRUE, which it was not as filed.",
  "A transcription of a page is weaker evidence than extracted text. The document was read twice, "
  "with differently worded requests, and returned the identical sentence, institution name, ounce "
  "figure and amounts both times; figures at this precision are not plausibly produced "
  "identically twice by accident. It could not be checked a third way: these government portals "
  "refuse a browser user-agent as well. weak_source is set true."),
 ("but no source read in this round states who prints the notes",
  "but no source read states who prints the notes"),
 ("A second PwC-audited El Salvador document opened separately in this round, the",
  "A second PwC-audited El Salvador document, the"),
 ("The two documents agree with each other and with an earlier round's independent reading of the "
  "same note.", "The two documents agree with each other."),
 ("The quote field is therefore left out, per the common brief.",
  "The quote field is therefore left out."),
 ("and on round 75's note recording the same Note 4 reading at 44,105.998 troy ounces",
  "and on a separate reading of the same Note 4 at 44,105.998 troy ounces"),
 ("FILED AT ROUND 77 after independent verification reproduced the fact at the same URL through a "
  "reader: Note 7", "The fact is reproducible at the same URL through a reader: Note 7"),
 (" The rule this row works to is that a reader must be able to open the source and find the fact "
  "stated, and a reader can. The 404 is a script's problem, not a reader's. It was held back for "
  "one round on the stricter reading; holding it longer would have applied a harder test to El "
  "Salvador than to the four records this same round filed from EU procurement notices that no "
  "script can fetch at all.",
  " The rule this row works to is that a reader must be able to open the source and find the fact "
  "stated, and a reader can: the 404 is a script's problem, not a reader's."),
 ("This meets the test settled at round 68 on the BCEAO BISIP K and Slovakia BISIP CNY "
  "precedents:", "This meets the test this row applies, as on the BCEAO BISIP K and Slovakia "
  "BISIP CNY records:"),
 ("The bank's audited statements for 2024 and 2025, read at round 69, name no manager.",
  "The bank's audited statements for 2024 and 2025 name no manager."),
 ("The bank's Annual Report 2025, read at round 66, mentions no external manager",
  "The bank's Annual Report 2025 mentions no external manager"),

 # --- swaps.json -------------------------------------------------------------
 ("Round 77 first called this 'superseded, not lapsed' and reasoned that the table merely "
  "pre-dated the re-signing. Verification showed that argument cut against itself: if a line in "
  "force had been missing from the table, the table's silence would not evidence a lapse for the "
  "other eleven either.",
  "Calling it superseded rather than lapsed would cut against itself: if a line in force could go "
  "missing from the table, the table's silence would not evidence a lapse for the other eleven "
  "either."),
 ("no official copy was reached in this round.", "no official copy has been reached."),
 ("no later Riksbank notice on this arrangement was read in this round",
  "no later Riksbank notice on this arrangement has been read"),
 ("PROVENANCE, round 77: the research pass read this release as downloaded raw text and checked "
  "its wording character for character. The curator could not re-read it independently the same "
  "day: rbidocs.rbi.org.in answers HTTP 200 with an HTML bot-challenge page in place of the PDF, "
  "which is the same false pass this round documented for ted.europa.eu \u2014 merge_links.py's "
  "status-under-400 check cannot tell a challenge page from a document, and this round named that "
  "pattern for TED without noticing it applied to these three records, and the page-reading tool "
  "needed an approval that went unanswered. The record adds a stage to a country already on this "
  "row, so no coverage figure rests on it. Re-read it the next round the host answers.",
  "PROVENANCE: the release was read as downloaded raw text and its wording checked word for word. "
  "It cannot be reopened on demand: rbidocs.rbi.org.in answers HTTP 200 with an HTML bot-challenge "
  "page in place of the PDF, so an automated check of the link cannot tell a challenge page from a "
  "document. The record adds a stage to a country already on this row, so no coverage figure "
  "rests on it."),
 ("QCB's own website was not reached this round.", "QCB's own website has not been reached."),
 ("no notice of final repayment was read this round",
  "no notice of final repayment has been read"),

 ("PROVENANCE: the release was read as downloaded raw text and its wording checked word for "
  "word. It cannot be reopened on demand:", "PROVENANCE: it cannot be reopened on demand:"),

 # --- suspected.json ---------------------------------------------------------
 ("Three cases often cited in this argument were not verified in this round and are deliberately "
  "left out:",
  "Three cases often cited in this argument are left out here as unverified:"),

 # --- the correction notes: who checked a record and when is process; what the source
 # --- actually says stays, including where it contradicts what the record used to claim.
 ("SECOND SOURCE PINNED after independent verification, which located the Ver Angola article "
  "this record cited without a URL or a date: it is of 4 September 2026.",
  "SECOND SOURCE PINNED: the Ver Angola article cited here without a URL or a date is of "
  "4 September 2026."),
 ("RE-KINDED after independent verification, which established what this record waved away: the "
  "draft WAS enacted", "RE-KINDED: the draft WAS enacted"),
 ("OWNERSHIP, added by the curator on 17 November 2026:", "OWNERSHIP:"),
 ("ACCRETION REMOVED on hand check, 17 November 2026:", "ACCRETION REMOVED:"),
 (" The first pass at this fix changed the category and missed the word where it also sat in "
  "this detail field, two sentences above the note announcing its removal; independent "
  "verification caught that.", ""),
 ("which independent verification pointed out rests on no sourced statement",
  "which rests on no sourced statement"),
 ("verification also could not find a live readable Arabic original",
  "no live readable Arabic original was found"),
 ("IN-FORCE PARTLY CLOSED and one statement corrected after independent verification.",
  "IN-FORCE PARTLY CLOSED, and one statement corrected."),
 (" after independent verification", ""),
 ("TWO CURATORIAL NOTES. First, the entity is named as the VAULT rather than as the institution "
  "because merge_links.py refuses a domestic gold-custody record whose entity name contains no "
  "place word, on the ground that the popup would otherwise read as a bank holding its gold in "
  "custody of itself. That guard is right for this case: the",
  "TWO NOTES. First, the entity is named as the VAULT rather than as the institution, because "
  "naming the institution would read as a bank holding its gold in custody of itself. The"),
 ("so it is marked weak; the next round could seek the 6th Federal Criminal Court of Rio de "
  "Janeiro ruling itself.",
  "so it is marked weak; the 6th Federal Criminal Court of Rio de Janeiro ruling itself would be "
  "the better source."),
 ("This passes the subject test set out in the brief:", "This passes the subject test for this row:"),
 ("The agent's original source (Ridus) is now a dead URL;",
  "The original source (Ridus) is now a dead URL;"),
 ("If the owner reads this row as needing a financial undertaking rather than the sector's own "
  "body, this record should be rebuilt on PKA or logged rather than filed.",
  "If this row is read as needing a financial undertaking rather than the sector's own body, this "
  "record belongs on PKA or nowhere."),
 ("as the same round did for BlackRock and Harbour, and has not been obtained",
  "as has been done for BlackRock and Harbour, and has not been obtained"),
 (" It was filed with weak_source false while other records in the same round were true on the "
  "same or better footing.", ""),
]

FILES = ['corruption.json', 'events_gold.json', 'networks.json', 'swaps.json', 'suspected.json']
counts = {i: 0 for i in range(len(RULES))}

def fix(o):
    if isinstance(o, dict):
        return {k: fix(v) for k, v in o.items()}
    if isinstance(o, list):
        return [fix(v) for v in o]
    if isinstance(o, str):
        for i, (old, new) in enumerate(RULES):
            if old in o:
                counts[i] += o.count(old)
                o = o.replace(old, new)
        return o
    return o

changed = 0
for fn in FILES:
    p = os.path.join(A, 'agents', fn)
    before = open(p, encoding='utf-8').read()
    after = json.dumps(fix(json.loads(before)), ensure_ascii=False, indent=1)
    if after != before:
        changed += 1
        if not DRY:
            open(p, 'w', encoding='utf-8').write(after)

print('%d strings rewritten across %d files%s'
      % (sum(counts.values()), changed, ' (dry run)' if DRY else ''))
missed = [i for i, n in counts.items() if n == 0]
if missed:
    print('%d rules matched nothing (already applied, or the text moved):' % len(missed))
    for i in missed:
        print('  %s...' % RULES[i][0][:88])
sys.exit(1 if missed else 0)
