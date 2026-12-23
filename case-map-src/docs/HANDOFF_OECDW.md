# Handoff: finishing the OECD Watch register in five wide rounds

> **Status, 22 December 2026: the register is finished. No lead is open.** All 503 complaints carry a
> recorded outcome in `docs/leads_oecdwatch.json`: **209 are named in a case**, the rest dropped with
> the test and the reason. The last three were settled in round 53 (see *The three open leads* below).

This file governs one job and nothing else: **turning the unworked OECD Watch complaints into
cases on the Globalization Case Map, or dropping them, across five wide rounds.** The queue stood at
389 when this file was written and stands at **387** since 20 Nov 2026, when two leads already named
by a case were marked. It is
self-contained — a new chat needs no other file to run a round from it. `docs/HANDOFF.md` remains the
map's general handoff and carries the round-by-round history; nothing here replaces it.

**The owner's decision, 19 Nov 2026: these five rounds, and the 389 leads they cover, are the work.
Not the other registers.** The 26-round programme settled on 17 Nov had BankTrack, the Business &
Human Rights Resource Centre's Chinese-company allegations and ICIJ's possible-displacement rows
behind OECD Watch. Those are now out of scope. The all-or-nothing rule still applies to what is left:
**all five rounds, or do not start.** A register worked to 40% leaves the map with a bias nobody can
state, because the cases that exist are the ones that happened to be reached first and the coverage
row cannot say whether the rest would have converted at the same rate or at a tenth of it.

---

## Where the map stands, as the five rounds begin

Read off the rendered page after round 47, not computed from the data. **1,189 cases in 137 countries
and territories**, 29 patterns, 31 suspected patterns of which 8 are graduated, 26.0 MB,
`loan-condition cases matched 173 of 173`, zero page and zero console errors. 676 cases `documented`
against 513 `contested`.

The row these five rounds exist to move is the one for foreign company projects, and it is the
thinnest on the map:

| Kind of money | On the map | Published total | Share |
| --- | --- | --- | --- |
| Foreign company projects, 2021-2023 | 11 | 20,032 | 0.05% |
| Complaints recording harm, inside a case | 453 | 502 | 90% |
| OECD Watch complaints named in a case | 115 | 503 | 23% |

**Why this register and not another.** Every other large queue attaches harm to a *lender*. OECD
Watch attaches it to a foreign company, which is the one kind of money on this map with no register
of harm anywhere else. At round 46's measured conversion the five rounds put roughly 110 new cases on
the map and take the OECD Watch row from 23% to somewhere near 100% of what the register can give.

---

## The queue: 389 leads are 282 events

**This is the finding that sizes the rounds, and it was not known when the 26-round programme was
written.** OECD Watch files one complaint per respondent. The same event filed against a parent, a
subsidiary, a lender and a pension fund is four complaints. Clustering the 389 open leads on subject,
country and filing year gives **282 distinct events in 47 clusters covering 154 leads**. The largest
is fourteen complaints over one copper and gold mine expansion in Indonesia; seven over four
Colombian electric utilities; six each over Brazilian coffee farms, UK companies in the DRC, UK
telecom companies and New Zealand earthquake-damaged homes; five over Korean companies and the
Myanmar military.

**Research the event once.** Unflagged, the Indonesian cluster is one case written fourteen times.
A hundred and four of the 389 records name a related complaint in their own text, which is the
cheapest way to spot a cluster the key missed.

`docs/oecdw_wide_plan.json` holds the clustering and the round assignment: every event with its
leads, tier, flags, respondents, contact points and statuses, and **every one of the 389 open leads
assigned to exactly one event and one round.** Build each round's batches from it.

### The tiers, and why the order runs this way

Sorted so the evidence gets harder, not so the volume gets smaller. A tier ranks; **it never drops**
— that rule was measured and is not negotiable (see *What must not be given up*).

| Tier | Events | Leads | Worked in |
| --- | --- | --- | --- |
| A severe harm flag, harm outside a rich country | 85 | 123 | 48, 49 |
| A harm flag, harm outside a rich country | 75 | 107 | 49, 50 |
| No harm flag recorded, harm outside a rich country | 62 | 82 | 50, 51 |
| A severe harm flag, but harm in a rich country only | 33 | 44 | 51, 52 |
| Harm in a rich country only, no severe flag | 27 | 33 | 52 |

A flag is a regular expression over the allegations text. **It is not evidence, and its absence is
not an absence of harm** — tier three holds 62 events whose harm is real and whose wording the regex
missed, which is why they are worked rather than screened out.

### The five rounds

| Round | Events | Leads | Clusters | Countries | Expected cases |
| --- | --- | --- | --- | --- | --- |
| 48 | 57 | 90 | 17 | 27 | 15-25 |
| 49 | 57 | 75 | 10 | 40 | 15-25 |
| 50 | 57 | 76 | 3 | 34 | 10-20 |
| 51 | 57 | 87 | 11 | 37 | 10-20 |
| 52 | 54 | 61 | 6 | 15 | 5-15 |

**The yield figures are assumptions and one measurement.** Round 46 converted **7 of 24 leads on
genuinely new ground, 29%**, below the 30-60% `ceiling.py` assumes for complaint registers. That rate
was measured per lead across a tranche that itself contained clusters, so **the per-event rate is
higher than 29% and nobody has measured it.** Round 48 is the first round that can: report
conversion per event and per lead separately, and write both into this file. Do not rewrite
`ceiling.py` until two rounds have reported.

---

## What decides a case

Three tests, unchanged across the map. All three must hold.

1. **An outside funder or foreign owner is tied to what happened.** Here that is the foreign company
   named in `defendant` or `company_in_violation`, operating outside its home country. A complaint
   against a company in its own country is not this map's subject unless a foreign parent is tied to
   the harm.
2. **The harm actually happened to people or to a named ecosystem.** A failure to disclose, to
   consult or to answer a letter is not harm. Neither is a protest, unless something happened to the
   people in it.
3. **The timing overlaps.** The company's involvement and the harm fall in the same period.

### The precedent chain, and it belongs in every writer brief

Round 46 proved these are decided wrong by default, and deciding them in the brief is the single
largest available gain in conversion: it spent three cases' worth of research on leads the precedent
had already disqualified.

**The ordering: owner, then lender or insurer, then buyer, then licensor. The line sits above buyer.**

- A **contractor, supplier or buyer** fails test 1.
- A **paid auditor, certifier, consultant, ratings agency or law firm** fails test 1. Round 46 cut
  the Rana Plaza case on this: a certifier monetises a representation about risk and carries none of
  the loss, which is the element that makes an insurer a funding tie. It fails even where reliance on
  the certificate was real.
- An **event rights-holder, licensor, franchisor, promoter or sanctioning body** fails test 1, and
  sits below a buyer. Round 46 cut the Bahrain Grand Prix case on this: a local promoter pays a fee
  for the right to stage the event, so the money leaves the host country rather than entering it, and
  the rights-holder puts in no capital, holds no stake, insures nothing and sets no condition.
- **The OECD Guidelines' business-relationship reach is wider than test 1, deliberately.** The
  Guidelines bind a company that neither caused nor contributed to the harm. **An NCP accepting a
  complaint therefore says nothing about test 1**, and what an NCP accepts is often a shortfall in
  due diligence, policy or communication — which is not harm under test 2 either.

### What already fails on precedent, inside this queue

Named so no round pays for them twice. These stay in the queue and are **recorded as drops with the
precedent as the reason**, not deleted:

- **The four Formula One entities over the Bahrain Grand Prix.** Decided by the licensor precedent;
  round 46 cut the case. Ten Bahrain leads sit behind it and the rest need their own look.
- **The six New Zealand earthquake-damaged-homes complaints.** An earthquake caused the harm, so the
  money responded to harm rather than causing it — the same shape as the 143 disaster-relief rows the
  AidData rounds screened out, failing tests 1 and 3 outright. Rich-country harm as well. Tier five.
- **Any complaint whose respondent is an auditor or certifier.** `sector` does not mark these; the
  respondent's name and the allegations text do.

---

## The thing that will trip this register, and it is not the tests

**A complaint is an allegation by the complainant. The complaint is not the source.**

`allegations` is OECD Watch's write-up of the complainants' own filing. Quote it as what the
complainants alleged, never as what occurred. **Test 2 has to be met from outside the complaint** — a
court record, a state audit, a national newspaper, an inspection report, a company filing. Where the
only source is the complaint itself the case is `contested` at best, and a lead with nothing behind
it but the complaint is a drop.

The failure mode round 46 found, and the one to hunt first in every check: **a card citing as its
link evidence the very document that denies the link.** The Bahrain card cited the UK contact point's
assessment, which says at paragraph 26 that the information does not link the companies to any abuses
and at 28 that promoting a high-profile event which attracts protests does not itself link them.
**Read what a cited document concludes, not only what it describes.**

Two more that cost round 46 a card each:

- **A company's own annual report or filing counts as the company's answer.** "The company's position
  was not obtained" cannot be written while such a filing sits in `sources`.
- **Wikipedia is not acceptable where a primary or press source exists.** It reached five cards across
  two batches in round 46, and in every instance a primary source was available.

---

## Running one round

### 1. Desk work, before a single fetch

Build the batches from `docs/oecdw_wide_plan.json`, not from the lead file: the plan already carries
the clustering, and a writer sent to the lead file will write a cluster as several cases.

- **Six batch files of 9 or 10 events** at `rounds/rNN_batch_N.json`, each carrying the full lead
  record for every lead in the event. Do not make a writer go looking for its own leads.
- **Keep a cluster whole inside one batch**, and say in the batch which leads are one event. Round 46
  had fourteen-, seven- and six-lead clusters in this register and they are what a split batch turns
  into duplicate cards.
- **Re-run `dedupe_oecdw2.py`** before each round. Its stoplist was fixed in round 47 and it returns 0
  against today's cases, but every round adds cases and a later lead may match one of them. Leads
  settled as a false pairing carry `r47_false_match` and are skipped.
- **Pre-extract the deciding sentences** where a lead has an outcome text: the contact point's own
  findings, the dates, the respondent's stated role. Every writer who has had a sentence inventory
  said it was worth more than everything else combined.

### 2. The writer brief

Carries the three tests **and the precedent chain above**, the complaint-is-not-the-source rule, which
of the writer's own leads are one event, and the card fields to write on the first pass.

**Ask for `whole`, `conditions` and a settled non-`research` `ct` in the same pass.** Rounds 37 and 38
did and left no follow-on backlog; every ICIJ tranche that did not left a whole round behind it. It
costs the writer little because it comes out of the documents already open, and it retires a round
per tranche. This is the cheapest compression available.

Card conventions for this register: `lk` includes `fdi`; add `ncp` to `cp`; add the complaint to `cx`
as `["ncp", "<title exactly as in the lead file>", "<subtitle>", null, null]`. `killed` is **0, not
null**, where deaths were considered and not counted, with the account in `killed_note`; null reads as
not yet researched. Quotes under fifteen words, one per source. Where the company disputes the record,
that goes in `confidence_note` and the case stays `contested` — a disputed record is the field
working, not a sourcing failure.

### 3. Collision check, between writers and checkers

**Do not skip this.** Two writers in round 46 produced the same case independently under the same id
with different death counts, and `merge.py` prints `skip dup`, silently keeps the first and loses the
other's complaint links.

After the writers return and **before** dispatching checkers, compare ids, coordinates and place names
across all six outputs. Where two drafts describe one event, stage both in one file and give a
**reconciliation checker** the single question of settling them from the documents. Do not pick a
draft yourself and do not let the writers' disagreement reach the merge. Batching by event rather than
by lead is what prevents most of this; the check catches what the clustering key missed.

### 4. Checkers open every source themselves

**Six checkers, one per batch.** A checker that reads the card and judges it has done nothing. Round
46's checkers made 79 corrections across 13 drafted cases and cut 3; round 47's made 22 across 17
desk pairs and the whole family was claims reaching past the cited document — a conditional
recommendation written as a finding, a date lifted from a final statement and attached to the
agreement, a party named in a document that does not name it, two invented distances.

**Where a checker does writer-work — reshaping a case rather than correcting or cutting it — the new
shape has been checked by nobody and goes to a second reviewer before merging.** That is how round
46's Ayoreo case was handled; the review confirmed the source wording word for word and added two
reports.

### 5. Merge, build, test, chart

```
python3 case-map-src/merge.py rounds/rNN_chk_*.json
python3 case-map-src/build.py
python3 -m http.server 8766 &
NODE_PATH=$(npm root -g) node case-map-src/test_map.js > /tmp/rendered.txt
python3 case-map-src/coverage_chart.py --round NN --rendered /tmp/rendered.txt --write
```

Expect `loan-condition cases matched 173 of 173`, zero page errors and zero console errors.
**`--rendered` is not optional.** The script computes each row with `base.html`'s own expression and
then checks its own answer against the figures read off the rendered brief, row by row. It prints
`every row matches the page` or names the row that disagrees, and **a row that disagrees is the
script's fault, not the page's.**

**Read the coverage rows with `textContent`, never computed and never grepped.** `#brief`'s parent
carries `display:none` while `S.kindOpen` is false, and `innerText` returns the empty string for
anything inside a hidden element. A figure computed from the data is a different measurement wearing
the same label: round 37 changed the Chinese row to 93 by counting `lk: "cn"` cases while the page
said 91, because `kindsOf()` builds that row from its own test.

Any computed figure gets checked against the rendered total before it is believed. Round 45's decade
split summed to 303 against the page's 305 because the year 2020 fell in no bucket.

### 6. Keep the About panel's prose true

`ABOUT_HTML` in `base.html` carries a "What this map shows, and what it does not" block making three
claims: thickest in 2004-2013 World Bank lending, every published complaint read, and most cases
resting on the lender's own documents. **Nothing computes that block, so nothing will catch it going
stale.** These five rounds add cases that rest on *outside* sources against *foreign companies*, so
by round 52 the third claim will need rewriting. Change it in the round that breaks it.

### 7. Report to the owner in the chat reply itself

Not only in a file. Give what converted, what was cut and on which test, **the per-event and per-lead
conversion rate on genuinely new ground**, and the whole completeness chart — the per-round rows and
the current state, not a summary and not a pointer to a file. A round that reports "coverage
unchanged" without printing the rows has not reported it.

---

## What a round costs, and what will stop it

Round 46 ran at a third of a wide round's width. Its three writers used 31, 70 and 84 tool calls and
147k, 220k and 215k tokens; its four checkers 25-71 calls and 134k-230k tokens. Writers ran 7-21
minutes, checkers 4-20. **Scaled to six and six, a wide round is roughly 2.2M agent tokens and
600-800 tool calls**, and with that much parallelism the wall clock is set by the slowest agent.

**Fetch approvals are the thing that stops a round, and this register is exposed to them.** Several
hosts return `PROVENANCE_REQUIRED`, which is an unanswered permission prompt, not a host refusal. An
agent waiting on one cannot continue, and a message does not answer the prompt. Round 46 lost a
Nominatim lookup, a Proceso article and The Wire entirely; two facts on the Kaziranga card rest on a
standfirst because of it. Round 47 hit four refusals on `oecdwatch.org` itself and survived only
because the harvest already held the text — **a research round has no such cushion.**

So: **run these five rounds while the owner is reachable**, or accept that some events come back
unresolved and requeue them rather than writing round their absence. An unresolved event is requeued,
never guessed.

**Host behaviour, per-host and stable enough to write down.** `oas.org` 403s behind a Cloudflare
challenge. `reuters.com` 401s; cite a mirror. `mining.com`, Zee Business and Mongabay 403 to plain
curl but serve through WebFetch. `thewire.in` and `tuv.com` serve their bodies by script, so curl
returns the headline only. `geonames.nga.mil` closes a curl tunnel mid-exchange through the proxy but
serves through WebFetch. **Never work around a refusal by altering a URL or spoofing an agent** — one
such attempt in round 46 was correctly blocked. Record the refusal.

**An absence is a finding only when the route is named.** This rule has been broken repeatedly: the
blocked-host list has been wrong ten times and a client-side render has been recorded as an absence
twelve. Round 38's writer concluded a Kenyan judgment "was never opened"; the endpoint behind that
page answers JSON unchallenged and held the judgment, five later rulings and eight years of litigation
nobody had found. Download a large PDF with `curl` and read it from disk with `pdftotext -layout`.

---

## What must not be given up

**Checkers scale one-for-one with writers. If a round is too big to check, it is too big.** The
checkers cut between a third and a half of what writers submit, and that is the mechanism that makes
this map trustworthy rather than large. It is the one thing here that must not be compressed. A
checker that writes a card has written a card nobody checked: round 38 sent a fourth agent at one
that stood at `killed: 2` with eleven corrections, three of four omissions favouring the card, after
the checker's own claim that everything cutting the other way was on the card proved false in three
places.

**The screen ranks. It never drops.** BRIEF22 told writers to drop a row on one sentence. Measured
blind against 57 settled outcomes it called 5 of 45 known cases a drop and caught only 4 of 12 known
drops — about one real case in nine destroyed, including the map's own Inspection Panel finding at
Kwabenya. It is withdrawn. The tiering in the plan file orders the queue and removes nothing, and a
drop is a writer reading the evidence and recording a reason, never a script deleting a row.

**Every drop is recorded in the lead file the same way a converted lead is**, so the queue count falls
honestly. Round 47's bookkeeping is the pattern: `already_on_map` set to the case id on conversion,
and a round key holding the reason otherwise. **Round 46 converted seven leads and flagged none of
them**; round 47 had to backfill it. A round that converts a lead marks the lead in the same round.

---

## Defects: four cleared on 20 Nov 2026, one still open, one that was not a defect

1. **CLEARED. The complaints layer was keyed on the complaint's title; it now carries the OECD Watch
   slug.** All 362 `ncp` records were re-keyed to `ncp:<slug>` and all 116 `ncp` links on cases
   rewritten to carry the slug. Nothing was guessed: every one of the 362 records holds its own
   `u` field, so the slug came from the complaint's own OECD Watch URL, and the three links that
   had no URL were settled by matching their subtitle against the lead file. The convention changes
   with it — **a complaint goes in `cx` as `["ncp", "<the OECD Watch slug>", "<subtitle>", null, null]`
   and its record as `k: "ncp:<slug>"`.** The subtitle in position 2 is what the page displays
   (`h[2] || h[1]`), so it must not be left empty now that position 1 is a slug. `merge.py` now
   asserts the slug shape on every incoming `ncp` record and prints `COLLISION` where an incoming
   record shares a key with a stored one but disagrees on office, year, URL, place or status —
   the silent `continue` is what lost round 46's second draft.

   **What the title key was actually costing, which was worse and smaller than it looked.** Two
   opposite errors were cancelling each other in the published figure:
   - `kibali-bandayi-mege-demolitions` carried **two links with the same title**, one for the 2024
     complaint and one for the 2026 one. The coverage set counts `h[0]+"|"+h[1]`, so the two
     counted as one, and both "Open the complaint" buttons resolved to whichever record
     `findIndex` reached first.
   - `lundin-block-5a-sudan` carried **three links for two complaints** — the Aker ASA and Aker BP
     complaints are genuinely separate filings with separate slugs, and one of them was present
     twice under a truncated title variant.

   Net: 116 links became 115, and the number of distinct OECD Watch complaints named in a case
   stayed **115**. The published figure does not move, but it was right by accident. Both leads the
   title key had left unmarked are now marked.

2. **PREPARED, not closed. Only 362 of the 503 complaints have a record in the complaints layer.**
   The missing 141 are now staged in **`docs/oecdw_cmp_stubs.json`**, grouped by round — 21 in round
   48, 21 in 49, 5 in 50, 33 in 51, 61 in 52 — with every field that comes from the harvest already
   filled (`k` on the slug, `o`, `t`, `y`, `place` as the complaint's country, `al`, `fi`, `st`, `u`,
   `company`, `ncp`) and each one carrying a `_you_must_add` block naming the five a writer can only
   take from the case: `lat`, `lng`, `pt`, `ap`, `h`, and `cs`. All 141 carry a title, year, status,
   URL and contact point, no stub key collides with an existing record, and every one is assigned to
   a round. It closes as the rounds convert leads, not before. Every one of the 115 complaints named
   in a case does now resolve to a record of its own, so this bites only on conversion, not on what
   is already published.

3. **NOT A DEFECT, and the brief that says it is will corrupt 282 events' worth of new records.**
   `ap` does not record whether the contact point accepted the complaint. `base.html` renders it as
   `(c.ap ? ' <span class="mute">(placed approximately)</span>' : "")` — **it flags an approximate
   map pin.** The data agrees with the page and not with the brief: of the 1,584 records across all
   offices whose `pt` text itself says "approximate", **all 1,584 carry `ap: true`**, and 97 of the
   99 `ncp` records whose complaint was rejected also carry `ap: true`, which no acceptance flag
   would do. Acceptance is already recorded, in `st`. So the five records named here are right and
   were left alone.

   **`docs/BRIEF47.md` line 93 and `docs/CHECK47.md` line 36 define `ap` as acceptance.** A round
   run on that definition writes acceptance data into a field the page publishes as pin precision.
   Round 48's brief must define `ap` as approximate placement, or the field should be dropped from
   the brief and left to the harvest.

4. **CLEARED. `webuye-interchange-traders` carried a company record inside `cp`.** `cp` holds office
   codes and now holds `["ip"]`. The entity record — the Kenya National Highways Authority, with
   `name`, `role` and `desc` — matches the shape of the 262 `companies` entries that carry exactly
   those three fields, so it was moved to `companies` rather than discarded. State bodies already
   sit in `companies` elsewhere on the map.

5. **CLEARED, and the scale is now known. Six `affected` lists carried OECD Watch's site navigation
   and cookie banner**, not one. Sixty lines of chrome each, 360 lines in all, in
   `community-members-in-bandayi-and-mege-drc-vs-anglogold-ashanti`,
   `individual-on-behalf-of-approximately-233-migrant-workers...`,
   `smallholder-cinchona-bark-farmers-in-south-kivu...`,
   `wellatota-farmers-organization-vs-kolon-global-c...`,
   `caring-work-group...vs-freeport-mcmoran-inc` and `former-employees-of-bralima-vs-heineken-2026`.
   In every one the tail was pure chrome against a list of the 52 known strings, so only the tail
   was dropped and the real entries kept. No other list field in the register carries it:
   `complainants`, `other_companies` and `countries` are clean across all 503 records.

---

## Round 48, run 20 Nov to 9 Dec 2026 — the measured round

Six writers, six checkers, one reconciliation checker. **55 events, 88 leads.**

| | Events | Leads |
| --- | --- | --- |
| New cases | 8 | 13 |
| Attached to a case already on the map | 11 | 14 |
| Dropped by a writer or checker | 34 | 56 |
| Dropped on precedent before the batches were cut | 2 | 5 |
| Unresolved | 0 | 0 |

### The conversion rate, which this round existed to measure

**On genuinely new ground: 15% per event and 15% per lead.** Counting attachments to cases already on
the map: **35% per event, 31% per lead.**

So the answer to this file's open question is that **the per-event rate is not systematically higher
than the per-lead rate.** On new ground the two are identical. The gap only appears once attachments
count, and it runs the way this file predicted — 35% against 31% — because the clusters that
converted carried several leads each. Within a single batch it goes either way: batch 3's big
clusters all failed, so clustering saved research without lifting the rate, while batch 4's two
converting events were both clusters.

Round 46's 29% per lead sits almost exactly on this round's 31% per lead *with attachments*, which
supports what batch 2's writer suspected: round 46 was counting already-mapped events as conversions
and never separated them. **Do not read 29% as a new-ground rate.** `ceiling.py` should not be
rewritten until round 49 reports, and when it is, the number to use is 15%, not 29%.

### What this does to the row the five rounds exist to move

**OECD Watch complaints named in a case went from 116 to 143**, of 503. Eight new cases produced 27
newly named complaints, because an attachment and a multi-lead cluster each name several. Cases 1,189
→ 1,197. Complaint records 3,004 → 3,010. Every one of the 143 named complaints resolves to a record
of its own, and `ncp` records carrying a case reference went from 107 to 134.

Open leads: **387 → 360.** 27 converted, 61 dropped, all 88 recorded in `docs/leads_oecdwatch.json`
under an `r48` key in the round that touched them.

### The checkers: 142 corrections, 0 cuts

Not one card was cut, against round 46's 3 of 13. The reason is that the corrections were almost
entirely one family — **a claim reaching past the document cited for it** — rather than cases that
fail a test. Worth knowing for the remaining rounds: a writer who reads the right documents and
overstates them produces a correctable card, and a writer who reads the wrong documents produces a
cut. This round had the first kind.

Two corrections were a worse family and are the only outright fabrications: **figures produced by
arithmetic no document contains** — a per-user cost from dividing one figure by another, and a span
of years out by one. Both read as sourced. Both briefs now say to recompute any ratio, difference or
span and cut it if no document gives it.

Three findings that cost a card each elsewhere and were caught here:
- **An outside source that is not outside.** The Krakatau POSCO card rests test 2 on a Mongabay
  report of respiratory infections rising 665 → 1,065. The complaint's own allegations carry the same
  figure, and both trace to health-centre records obtained by the complainants. A news report that
  relays the complainants' data is not independent of the complaint. **This is sharper than the rule
  as written in this file and applies to every round left.**
- **A judgment cited as exculpatory that convicts.** The Nitta Gelatin card led with two courts
  finding the pollution allegations unsupported. The same Tribunal judgment finds at paragraph 140
  that before the digesters were commissioned the company could not have treated the entire effluent
  to the prescribed parameters, and gives its directions to remedy "the injury caused to the
  environment". The writer had underrated its own case; the checker made it, with 26 corrections.
- **Wikipedia on a published card, twice, with opposite outcomes.** Xolobeni carried a 56%
  shareholding, a 2015 attack and a 2018 judgment on Wikipedia; all three replacements verified
  against the court record, Mining Weekly and Amnesty, so those citations can go. Shell Dock Sud's
  replacements do **not** cover the 1993 coke plant, the co-occupant companies or the coordinates, so
  those citations must stay. Both are handed on as reshaped; do not strip either without the research.

### New classes the precedent chain should name

Nine came out of this round. Three pass test 1 and six fail it, and the failures are not all failures
for the same reason, which is why they want naming separately.

**Pass:**
- **A state export credit agency acting only as guarantor.** Teghut is the clean instance: EKF stood
  behind a US$62m PensionDanmark credit and carried the loss, without lending. The insurer logic
  applies and it sits above the line.
- **A state energy-security body holding equity through a joint venture.** JOGMEC, half of MEPMOZ,
  behaves as a co-owner, not a lender. The chain has no entry for it.
- **A guarantor generally**, by the same reasoning — the chain names lender and insurer and stops.

**Fail, each for its own reason:**
- **A seller of goods to a state that then uses them to harm its own population** — execution drugs,
  tear gas, surveillance systems. Disposed of under *supplier*, but it wants its own line, because
  the pull is the severity of the harm rather than any ambiguity about the role, and because a contact
  point's willingness to accept such a complaint reads as support for test 1 when it is not. Eight
  leads this round.
- **A government service contractor on a state facility** (G4S at Guantánamo). Now dispatched to
  three separate writers across three rounds. Naming it would stop the fourth.
- **A cargo handler or port authority**, below buyer. Paid a handling fee to move someone else's
  cargo; no stake in the producing country, nothing insured, no condition set. Three leads.
- **A paid technical adviser whose advice is the alleged harm** (Pöyry). Covered by *consultant*, but
  the Finnish contact point's final statement is the cleanest statement in this register of why
  business-relationship reach is wider than test 1: it confirmed consulting firms are covered and then
  found no breach.
- **A platform or service provider whose service was used by the party that caused the harm**
  (Facebook). Below even a buyer: no capital, no stake, nothing lent or insured, a free service and
  advertising revenue. And the register invites the opposite reading — it reports the UN fact-finding
  mission as having found Facebook's role causal, where paragraph 74 says the role of social media was
  significant and then that the extent to which it led to real-world violence "must be independently
  and thoroughly examined". It declines the finding.
- **An ESG index or benchmark provider**, which is a ratings agency. Four MSCI/S&P/FTSE complaints
  read as investment-adjacent and could be mistaken for the owner or lender rung. Already added to
  BRIEF48's chain.
- **Formal foreign incorporation without operational or strategic decision-making is not an owner.**
  Three leads turned on this and three independent reads agreed. The Luxembourg contact point's
  assessment of 21 November 2019 finds Pharmeg a non-operative legal construct with no operational
  activity, no strategic decision-making and no workforce, whose main shareholders are the managers
  active in Congo; the ULiège thesis adds that Roche divested in 1998 to two of its own former
  employees. **So test 1 reads foreign ownership substantively, not formally** — it asks for a foreign
  owner *tied to what happened*, and nothing about what happened was decided, funded or staffed
  outside Congo. Name it beside the buyer precedent, not under it: a buyer is in the wrong place on
  the chain, a letterbox holding is in the right place with nothing in it. **The caution that must go
  with it:** a holding that genuinely raised third-party capital still passes. Pharmeg falls because
  its capital-raising produced no outside investor.

### Hosts, and the blocked-host list was wrong twice more

`oecdwatch.org` is **inconsistent, not closed** — curl got 200 where WebFetch gave
PROVENANCE_REQUIRED, and WebFetch served where curl hit Cloudflare, same host same day. Try both
before recording a refusal. Through WebFetch it serves the prose and returns **every metadata field
blank**, so a checker working only that way concludes the pages name no companies: use the harvested
lead in the batch file.

Two routes this file told writers were closed and are not:
- A contact point instance that 403s at `mneguidelines.oecd.org/database/instances/<id>.htm` often
  serves at `www.oecd.org/en/networks/national-contact-points-for-responsible-business-conduct/database/<id>.html`.
- A Strasbourg judgment needs no mirror: `hudoc.echr.coe.int/app/conversion/docx/html/body?library=ECHR&id=<itemid>`.
  HUDOC's metadata carries no finality date, which is where this round's invented "final 11 January
  2019" came from.

Refused and recorded: `businessconduct.dk` 522, and `web.archive.org` blocked both ways, so the
Danish NCP's own statement was never read — the card attributes that conclusion to the register, not
to the statement. `mining.com` 403 to both. `wrm.org.uy` and `landmatrix.org` served challenges.
`eco-business.com` PROVENANCE_REQUIRED — and the article behind it turned out to be a different case,
so POSCO's answer to this complaint is still not found. `mozambiquelng.co.mz` moved its uploads from
`/wp-content/uploads/` to `/app/uploads/`. `mongabay.co.id` needs curl on the no-www host **with no
user-agent string**; a browser agent is Cloudflare-blocked. WebFetch caps quoted material at about
125 characters, so exact wording needs the PDF.

### Four items handed on as reshaped, for a second reviewer before they merge

1. **Xolobeni** — removing the superseded Wikipedia text and sources. The research is done and
   verified; the job is the removal, with `merge_textfix.py`.
2. **Shell Dock Sud** — the same, except the replacements do not cover three facts. Research first.
3. **Nitta Gelatin's funders.** The card says "no lender and no loan condition", while the annual
   report already cited on it lists an external commercial borrowing from the Japanese parent, a
   secured term loan from the Kerala State Industrial Development Corporation and an SBI term loan
   with a first charge over the plant. Whether those belong in `lenders` changes who the funders of
   the case are. The corporation's managing director also sits on the company's board and convenes
   the clearance board that issued the plant's no-objection certificate over the downstream
   panchayat's refusal, and `lk` has no key for a domestic state development corporation.
4. **The Cesar cluster.** Seven complaints rightly dropped as cases, about a displacement the map
   already carries at `cesar-coal-hatillo-plan-bonito-resettlement` and
   `drummond-la-loma-union-killings`, with no links emitted — so seven register records leave no
   trace. Checker 6 recommends linking them and cites the map's own precedent: a certification body
   is already linked at `mitr-phol-oddar-meanchey` and a service contractor at
   `manus-g4s-reza-barati`. `cx` is the record of grievance routes taken about an operation, not a
   claim about the funding chain. The same question covers Andritz and Pöyry against
   `xayaburi-dam-thai-banks`, whose `cx` and `cp` are both empty.

### Pipeline changes this round made

- `merge.py`: `companies_add` on extend, mirroring `lenders_add`; a `COLLISION` print where an
  incoming record shares a key but disagrees; an assertion that `ncp` keys are slug-shaped
  (`[a-z0-9_-]+` — one real slug contains an underscore).
- `merge_ct.py`: a verified type now replaces the `research` placeholder, which it previously
  refused, so Batang's `safeguard` landed. Any other existing `ct` is still left alone. Research
  placeholders: 83 → 82.
- **`merge.py` resolves paths relative to `case-map-src/`; `merge_whole.py` and `merge_ct.py` resolve
  them relative to the working directory.** Both forms are in step 5 below and it is not a typo.
- **An extend only appends** (`c[k] = old + ' ' + new`), and `sources_add` only adds. The mechanism
  for removal is `merge_textfix.py`, which no brief had ever mentioned. Both briefs now specify it.
- `extend` and `complaint_links` are read from the **top level** of a round file. The reconciliation
  file carried them nested inside `parts[]`; merged as written, all three extends and all three links
  would have been skipped silently and the script would have printed `extended 0`.

### The rendered check still has not run, and this round is not closed without it

`coverage_chart.py --rendered` has not been run and **no coverage figure above has been checked
against the page.** `test_map.js` needs a Chromium binary and a local HTTP server; this environment
refuses the server and `playwright install chromium` fetches nothing through the proxy. Writing the
chart from figures computed over the data is round 37's error, so it was not done. The figures above
are computed from `base.html` and `globalization.html` and agree with each other.

What did verify: `build.py` clean, `loan-condition cases matched 173 of 173`, 26.0 MB, 29 patterns,
1,197 cases and 3,010 complaint records in both the source and the built file, all 368 `ncp` keys
unique and slug-shaped, all 143 named complaints resolving to a record, no non-string value in any
`cp`. **Run step 5 on a machine with a browser before merging the branch to the live file.**

### What round 49 should do differently

1. **Search the existing map before researching every event** — it is step one of BRIEF48 now, and it
   is there because the one writer who skipped it produced two duplicate cases, one of which nobody
   else had flagged.
2. **Round 46's drops were never recorded**, so 15 of its 19 sat in the queue and were re-dispatched
   into round 48. Two writers independently re-decided a lead round 46 had already settled, and one
   reached the same verdict, which is corroboration bought at the price of a research slot. Before
   cutting round 49's batches, read `rounds/r46_out_*.json` for `drops` and mark them.
3. **The verdict vocabulary is `case`, `already_on_map`, `drop`, `unresolved`.** Writers used `case`
   for attachments and the reconciliation file used `same_event`, which made the first count of this
   round wrong by four.

---

## Rounds 49 to 52, run 19 to 22 December 2026 as two passes

**Why two passes and not four rounds.** The owner asked for the fewest rounds that keep the quality.
A batch of 8 to 12 events per writer, one checker per writer and a collision check before the
checkers are what carry the quality; the size of a "round" carries none. So rounds 49 and 50 ran as
one pass of twelve batches, and rounds 51 and 52 as a second, which took the first pass's rulings
into its brief (`docs/BRIEF51.md`). Items checkers handed on went to separate writers and checkers
(the follow-ons, files `r49f_*` and `r51f_*`).

### What came out

| | Rounds 49-50 | Rounds 51-52 | Follow-ons | Total |
| --- | --- | --- | --- | --- |
| Leads | 151 | 148 | (re-reviewed) | 299 |
| New cases on the map | 22 | 11 | +3, minus 2 cut | 34 net |
| Leads linked to a case already on the map | 7 | 4 | +2 | 13 |
| Cases cut by checkers or second reviewers | 2 | 1 | 2 | 5 |
| Leads left open | 3 | 4 | 3 after review | **3** |

Cases 1,197 to **1,231**; countries 136 to 143; OECD Watch complaints named in a case **143 to
207 of 503**; documented 683, contested 548. Every figure here was read off the rendered page:
zero page and console errors, `loan-condition cases matched 173 of 173`, and `coverage_chart.py
--rendered` printed `every row matches the page`. **Correction to round 48's figures:** round 48
reported 360 open leads after it; the true figure was 299, because it subtracted its conversions
and not its 61 drops.

The five cuts: Banco del Trabajo, Peru (dismissals only in the complainants' account); Marine
Harvest, Chile (the 2005 diver death is not the complaint's event); Amazon's Québec closures (nothing
beyond a lawful closure shown); **round 48's Jerusalem light rail case** (the land takings belong
to a different line from CAF's contract); and McDonald's UK (no document ties the harassment to the
restaurants McDonald's runs itself rather than its franchisees).

### Conversion, per event and per lead, on genuinely new ground

| | Per event | Per lead |
| --- | --- | --- |
| Round 48 | 15% | 15% |
| Rounds 49-50 (harm outside rich countries) | 22% (24 of 108) | 17% (25 of 144) |
| Rounds 51-52 (rich-country tiers, no harm flag) | 10% (12 of 115) | 10% (15 of 144) |

`ceiling.py` now carries the measured yield (10-22%) and the 7 leads open when it was written (now
3), not the assumed 30-60%.

### The checkers

About 190 corrections in the first pass and 145 in the second, almost all the family round 48
named: **a claim reaching past the document cited for it** — a date credited to a document that
does not carry it, an NGO's relay of an official finding written as the finding, a quote of exactly
fifteen words, an invented head-office coordinate. Checkers also opened the documents behind drops,
which writers often had not, and changed nine verdicts: four drops became links, one drop became
unresolved, one unresolved lead became a drop, and three drops changed test.

**Three decisions reversed on the evidence.** The seven Cesar coal complaints are about the
1996-2006 paramilitary displacement around Drummond's and Prodeco's mines, not the 2010 resettlement
already on the map; they became a case of their own
(`cesar-coal-parcelaciones-paramilitary-displacement`), which passes test 3 because both companies
operated beside the communities from 1988 and 1995 and the land was never returned. Santa Fe was
taken off that card (Glencore arrived in 2004, after the sales). Round 48's Jerusalem case was cut.

### New rulings, all written into BRIEF51

The linking rule (a failing respondent's complaint goes on the case that already carries its
operation), the operation's foreign owner counting even when the respondent fails, a privatised
utility operator passing test 1, and about twenty named respondent classes and test-2 readings.
Read BRIEF51's three class sections before working any lead.

### Round 48's open items, all closed

- **Xolobeni**: Wikipedia removed; the 56% stake, the 2015 attack, the 2018 judgment and the 2007
  start re-sourced; both accounts of where Rhadebe was shot are on the card.
- **Shell Dock Sud**: re-sourced to academic studies and the Nizkor report; the pin moved to the
  position Argentina's ports office gives; Wikipedia removed.
- **POSCO Merauke**: each concession size dated to its permit.
- **Nitta Gelatin**: the Japanese parent's 2016 loan recorded in `lenders`; the KSIDC and SBI loans
  are for other plants or unnamed assets, so they stay off.
- **Xayaburi**: the Pöyry and Andritz complaints linked.
- **Cesar**: see above.
- **The `ap` definition**: BRIEF49 and BRIEF51 define it as approximate placement.
- **Round 46's drops**: all already settled in round 48; none sat in the remaining queue.
- **19 cases** named a complaint office in `cx` that was missing from `cp`; `fix_cp_from_cx.py`
  adds them and is safe to rerun.
- **The About panel** no longer says there is no harm register for foreign companies, or that most
  cases rest on lenders' reports (three in five cite one; 63 rest on them alone). The coverage brief
  no longer calls OECD Watch "not yet worked through".

### The three open leads: all settled in round 53, 22 December 2026

One writer, one independent checker (25 corrections, no cuts). Files `rounds/r53_*`.

- **United Water, Gary: now a case** (`united-water-gary-sewage-grand-calumet`, contested). PACER was not
  needed: the federal complaint of December 2016 against the city and its sanitary district is free on
  justice.gov, says United Water ran the works until about 15 July 2010, and sets out over-limit
  discharges and dry-weather overflows from the district's own reports. The Federal Register says the
  2014 settlement with United Water covered the same set of violations.
- **Cermaq, Chile: now a case** (`cermaq-mainstream-calbuco-pregnant-workers`, contested), about pregnant
  workers, not fish disease or divers. Test 2 rests on Labour Inspectorate fines and court rulings as
  reported by Yemaya (July 2009) and a 2012 bill in the Chamber of Deputies. **It is the thinner of the
  two:** most of the detail traces to one group, Ecoceanos, which the complaint also cites, and no
  inspectorate or court file was opened. The card says so. If one is ever found, use it.
- **UPM Docelles: dropped, test 2.** A lawful closure. The contact point's findings were read in its own
  activity table and in Graphiline; its final statement still refuses.

### Pipeline changes

- `merge.py`: a new case's own `cx` sets `cs` on existing complaint records; a link to a complaint
  with no record now prints a warning instead of vanishing.
- `build_oecdw_batches.py` cuts batches from the plan, keeps events whole and balances by research
  effort. `oecdw_pass_tools.py` does the collision check, the verdict audit and the lead-file
  bookkeeping.
- `cut_case.py` removes a case cut after merging. `apply_scalar_structural.py` applies pin moves and
  removes lenders, which no merge script can. `fix_cp_from_cx.py` as above.
- **A checker may return per-lead verdicts for a cluster.** `oecdw_pass_tools.py audit` will not
  catch a whole cluster marked `already_on_map` when only some of its leads were linked; round
  51's batch 1 did this and was split by hand. Check `lead_verdicts` before booking.
- **The web-search allowance is shared across all agents** and ran out mid-pass. Checkers worked
  from direct fetches of cited documents, which is the stronger check anyway.

### Hosts

Refusing plain curl and serving through WebFetch: `business-humanrights.org`, `mofa.go.jp`, the
Chilean *Diario Oficial*, La Jornada, the Inquirer, Mining Weekly, `bayer.in`,
`bundeswirtschaftsministerium.de`, the Japanese contact point's PDFs. Chile's SNIFA serves PDFs through WebFetch and
its search grid answers plain POSTs at `/Sancionatorio/ObtenerResultadosGrid`. The gov.uk APIs
(`/api/search.json`, `/api/content/...`) answer curl and list every UK contact point statement.
The D.D.C. court's `show_public_doc` URLs serve PDFs to curl; CourtListener refuses. Refused both
ways: `bverwg.de`, `tem.fi`, `seco.admin.ch` (404s), IJGlobal (now behind a login), the Belgian
contact point (bot challenge). `ncp.or.kr` presents a certificate for the wrong name; do not bypass
it. OECD database pages fetched through WebFetch often show their content only from about
character 100,000. `web.archive.org` is blocked by the egress policy.

### The completeness chart, after round 52

Rows 49 and 51 carry each pass's additions, including the follow-ons, which are filed under round
49. Rows 50 and 52 are empty because each pair ran as one pass.

| round | cases | World Bank projects, all years | IMF arrangements | Chinese state loans, 2000-2021 | Foreign company projects, 2021-2023 | Treaty lawsuits | Aid activities | Private bank and bond lending | Payment services | documented | contested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 15 ~ | 586 | 177 (1.1%) | 147 (8.7%) | 1 (1 in 20,985) | 5 (0.02%) | 3 (0.23%) | 0 (1 in 1,500,000) | 1 | 0 | -- | -- |
| 16 ~ | 587 | 177 (1.1%) | 148 (8.7%) | 1 (1 in 20,985) | 5 (0.02%) | 3 (0.23%) | 0 (1 in 1,500,000) | 1 | 0 | -- | -- |
| 17 ~ | 621 | 181 (1.2%) | 152 (9.0%) | 14 (0.07%) | 6 (0.03%) | 3 (0.23%) | 2 (1 in 750,000) | 4 | 0 | -- | -- |
| 18 ~ | 621 | 181 (1.2%) | 152 (9.0%) | 14 (0.07%) | 6 (0.03%) | 3 (0.23%) | 2 (1 in 750,000) | 4 | 0 | -- | -- |
| 19 ~ | 621 | 181 (1.2%) | 152 (9.0%) | 14 (0.07%) | 6 (0.03%) | 3 (0.23%) | 2 (1 in 750,000) | 4 | 0 | -- | -- |
| 20 ~ | 648 | 182 (1.2%) | 152 (9.0%) | 18 (0.09%) | 8 (0.04%) | 4 (0.30%) | 2 (1 in 750,000) | 4 | 0 | -- | -- |
| 21 ~ | 666 | 182 (1.2%) | 152 (9.0%) | 18 (0.09%) | 8 (0.04%) | 4 (0.30%) | 12 (1 in 125,000) | 8 | 3 | -- | -- |
| 22 ~ | 666 | 182 (1.2%) | 152 (9.0%) | 18 (0.09%) | 8 (0.04%) | 4 (0.30%) | 12 (1 in 125,000) | 8 | 3 | -- | -- |
| 23 ~ | 691 | 182 (1.2%) | 152 (9.0%) | 20 (0.10%) | 8 (0.04%) | 4 (0.30%) | 12 (1 in 125,000) | 11 | 3 | -- | -- |
| 24 ~ | 712 | 182 (1.2%) | 152 (9.0%) | 20 (0.10%) | 8 (0.04%) | 4 (0.30%) | 22 (1 in 68,182) | 14 | 5 | -- | -- |
| 25 ~ | 928 | 211 (1.3%) | 159 (9.4%) | 83 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 26 ~ | 1086 | 353 (2.2%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 27 ~ | 1086 | 353 (2.2%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 28 ~ | 1086 | 353 (2.2%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 29 ~ | 1086 | 353 (2.2%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 30 ~ | 1086 | 353 (2.2%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 31 | 1130 | 397 (2.5%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 32 | 1165 | 432 (2.7%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 33 | 1165 | 432 (2.7%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 34 | 1167 | 434 (2.8%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 35 | 1167 | 434 (2.8%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 36 | 1167 | 434 (2.8%) | 159 (9.4%) | 84 (0.40%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 37 | 1174 | 434 (2.8%) | 159 (9.4%) | 91 (0.43%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 38 | 1180 | 434 (2.8%) | 159 (9.4%) | 97 (0.46%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 39 | 1180 | 434 (2.8%) | 159 (9.4%) | 97 (0.46%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 40 | 1180 | 434 (2.8%) | 159 (9.4%) | 97 (0.46%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 41 | 1182 | 435 (2.8%) | 160 (9.5%) | 97 (0.46%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | 674 (57%) | 508 |
| 42 | 1182 | 435 (2.8%) | 160 (9.5%) | 97 (0.46%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 43 | 1182 | 435 (2.8%) | 160 (9.5%) | 97 (0.46%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | 674 (57%) | 508 |
| 44 | 1182 | 435 (2.8%) | 160 (9.5%) | 97 (0.46%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | 674 (57%) | 508 |
| 45 | 1182 | 435 (2.8%) | 160 (9.5%) | 97 (0.46%) | 9 (0.04%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 46 | 1189 | 435 (2.8%) | 160 (9.5%) | 97 (0.46%) | 11 (0.05%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | -- | -- |
| 47 | 1189 | 435 (2.8%) | 160 (9.5%) | 97 (0.46%) | 11 (0.05%) | 4 (0.30%) | 35 (1 in 42,857) | 80 | 5 | 676 (57%) | 513 |
| 48 | 1196 | 435 (2.8%) | 160 (9.5%) | 97 (0.46%) | 12 (0.06%) | 4 (0.30%) | 35 (1 in 42,857) | 81 | 5 | 677 (57%) | 520 |
| 49 | 1220 | 435 (2.8%) | 160 (9.5%) | 97 (0.46%) | 12 (0.06%) | 4 (0.30%) | 35 (1 in 42,857) | 83 | 5 | -- | -- |
| 50 | 1220 | 435 (2.8%) | 160 (9.5%) | 97 (0.46%) | 12 (0.06%) | 4 (0.30%) | 35 (1 in 42,857) | 83 | 5 | -- | -- |
| 51 | 1231 | 435 (2.8%) | 160 (9.5%) | 98 (0.47%) | 12 (0.06%) | 4 (0.30%) | 35 (1 in 42,857) | 85 | 5 | -- | -- |
| 52 | 1231 | 435 (2.8%) | 160 (9.5%) | 98 (0.47%) | 12 (0.06%) | 4 (0.30%) | 35 (1 in 42,857) | 85 | 5 | 683 (55%) | 548 |

---

## Leads already characterised, worth putting at the front of round 48

Round 47 closed eleven wrong pairings and left the leads open. Six came back with the operation
named, which is most of a writer's work already done:

- **The Krakatau POSCO coal-fired steel mill, Cilegon, Banten.** Three complaints filed 19 August
  2026 — POSCO Holdings, POSCO, and the National Pension Service — seeking changes to that mill's
  blast furnaces. Nothing at Cilegon is on the map. One event, three records.
- **The Wafi-Golpu Joint Venture**, tailings into the Huon Gulf, Morobe Province. The Australian
  contact point's final statement of 29 August 2025 carries 28 recommendations and findings of
  non-compliance.
- **The Cirebon coal plant**, Units 1 and 2, West Java. **Keep it apart from the Jawa-1 case on the
  plant name** — both turn on fishers' lost catch in West Java and a machine pass will re-propose the
  pairing.
- **Freeport's 2017 labour dispute**, Timika, Mimika, Papua: over 3,000 PT Freeport Indonesia workers
  dismissed after a strike. Still at Filed with the US contact point.
- **The Golden Youth plantation**, Bumitama Agri Group, West Kalimantan.
- **A companion complaint against Electric Power Development Co. Ltd.** over the Batang plant, named
  inside the Itochu complaint's own record. Confirm it is in the register and not dropped.

Two leads found while dropping others in round 46, both cheap: **Anglo American held about 41-42.6% of
AngloGold Ashanti**, which would make Obuasi a foreign-owner case on ActionAid's own evidence; and
**Carlos Casado S.A., a subsidiary of Spain's Grupo San José**, holds a second ranch on Ayoreo land
per Survival International, 2016.

---

## Write back into this file, every round

A round that does not leave these behind has made the next one pay for its work again:

- **The measured conversion, per event and per lead**, on genuinely new ground.
- **What was cut and on which test**, and any new class of respondent the precedent chain should name.
- **Every host that refused and how**, and every fetch lost to an unanswered prompt.
- **The completeness chart**, pasted in full.
- **Which leads were converted and which dropped**, in `docs/leads_oecdwatch.json`, in the same round.

## Files

| | |
| --- | --- |
| The queue, clustered and assigned | `docs/oecdw_wide_plan.json` |
| The lead records | `docs/leads_oecdwatch.json` |
| **Round 48's writer brief and check brief** | **`docs/BRIEF48.md`, `docs/CHECK48.md`** |
| **Round 48's six batches, and its precedent drops** | **`rounds/r48_batch_1..6.json`, `rounds/r48_precedent_drops.json`** |
| **The 141 missing complaint records, staged by round** | **`docs/oecdw_cmp_stubs.json`** |
| Round 45's brief, for this register | `docs/BRIEF45.md` |
| Round 47's brief and check brief — note the `ap` definition in both is wrong | `docs/BRIEF47.md`, `docs/CHECK47.md` |
| **Rounds 49-50 and 51-52: briefs** | **`docs/BRIEF49.md`, `docs/CHECK49.md`, `docs/BRIEF51.md`, `docs/CHECK51.md`** |
| **Their batches, drafts and checked files** | **`rounds/r49_{batch,out,chk}_1..12.json`, `rounds/r51_{batch,out,chk}_1..12.json`** |
| **Second reviews and follow-ons** | **`rounds/r48_review_*.json`, `rounds/r49f_*`, `rounds/r51f_*`** |
| Batch cutting, collision check, audit, bookkeeping | `build_oecdw_batches.py`, `oecdw_pass_tools.py` |
| Post-merge fixes | `cut_case.py`, `apply_scalar_structural.py`, `fix_cp_from_cx.py` |
| The second-pass dedupe | `dedupe_oecdw2.py` |
| The map's general handoff and round history | `docs/HANDOFF.md` |
