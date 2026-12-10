# Finishing three rows: outside reserve managers, gold custodians, swap lines

A working brief for the central bank capture map's three priority rows only. It supersedes
`FINISH_TWO_ROWS.md` (round 77). For the build, the other six rows and the general rules, read
`HANDOFF.md`. Written at round 80, 9 December 2026, and updated at round 81 the same day. Every
figure came from a script; rerun the scripts before trusting it.

```
python3 agents/work/coverage.py
python3 agents/work/to80.py
python3 agents/work/rounds_to_ceiling.py
```

---

## 1. Where the three rows stand

```
                          start of 9 Dec      end of round 80     end of round 81
Outside reserve managers  100 of 144 = 69%    105 of 144 = 73%    111 of 144 = 77%   90 name a manager, 21 withhold the name
Gold custodians            61 of 108 = 56%     61 of 108 = 56%     63 of 109 = 58%   Zambia counted; Peru on the abroad state
Swap lines                 95 of 192 = 49%     97 of 192 = 51%     97 of 192 = 51%   not worked at round 81
```

**Round 81 met the managers target (76%).** See `agents/work/r81/ROUND81.md` and section 6 below.

Owner's targets: managers 76%, gold 100%, swap lines 80% or above (set 17 and 20 November 2026).
Gold cannot reach its target on any method this project has. The other two are explained below.

## 2. What is left on each row, honestly

### Outside reserve managers: 6 places to the 76% target

26 places are still open. About 11 almost certainly have nothing to find, because the bank
publishes no accounts: AFG CUB ERI IRN SYR TKM VEN YEM SSD MMR LBN. Five were read before and look
internally managed: ALB DNK SMR UKR UZB. That leaves about 10 worth a pass:

| Place | State at round 80 | Next step |
|---|---|---|
| Saudi Arabia | `Sixtieth_Annual_Report-EN.pdf` located on sama.gov.sa; host answers neither curl nor WebFetch | Open by hand, or in Chrome's PDF viewer and read by screenshot |
| Egypt | cbe.org.eg lists "Financial Statements" but exposes no file link | Hand check, or find the PDF via a search that returns a cbe.org.eg file |
| Algeria | `bank-of-algeria.dz/stoodroa/2025/09/Rapport-2024-fr.pdf` opens only in a real browser | Read the reserves chapter by screenshot |
| Guyana | bankofguyana.org.gy serves a verification page to every tool | Hand check |
| Madagascar | banky-foibe.mg does not answer | IMF French country report 1MDGFA2024001 (safeguards section) |
| Belarus | nbrb.by does not answer | IFRS statements via a mirror, or hand check |
| Vietnam | SBV annual reports reachable but carry no financial statements | Probably structural; the reserves decree names a mechanism, not firms |
| Indonesia (BIS) | RAMP filed; two BIS pools named with no figure | Bank Indonesia's 2025 statements, note D, past character 100,000 via WebFetch `offset` |
| Burundi, Jordan, Laos | Owner reports unavailable by hand | Leave |

At round 79's rate (4 a round) the 76% target is one or two rounds away if Saudi Arabia, Egypt or
Algeria can be opened. Without them, expect 74–75%. 80% needs 11 more places and is not realistic.

### Gold custodians: at its ceiling

Of 47 absent places, 43 have had their own documents read and name no location. Those cannot be
converted by reading more. The four open places are Burundi, Jordan, Laos (owner: unavailable) and
Algeria (URL above, browser only). Malta and North Macedonia sit behind Cloudflare that stops the
real browser too; their notes are classed as read, so they do not appear in the open count, but a
person opening them could still add a place. Realistic ceiling: 57–58%.

Three things could move it further, all owner decisions:

1. **Count Zambia as a gold holder.** Its 2025 accounts carry monetary gold, in custody at the Bank
   of England through a BIS gold account; the World Gold Council dataset the build uses has it at
   nil. Counting it: 62 of 109 = 57%. Rwanda's annual report says gold was approved for its
   reserves and the dataset also has it at nil.
2. **Refresh the gold-holdings dataset** (`out/core.json` is built from it). That would bring Zambia
   and any other new buyers into the denominator together.
3. **Freedom-of-information requests** to the banks whose accounts are silent. Not research; a
   different job.

### Swap lines: no fixed ceiling, and the cheap leads are used up

A line needs a willing lender, and the lenders are few. Searches at rounds 79 and 80 for lines
signed in 2025–2026 returned only renewals already filed (PBoC with Egypt, Mongolia, Qatar, South
Africa; CBUAE with Egypt, Bahrain, Türkiye, Ethiopia) and two new places, Montenegro and
Bangladesh. These looked like leads and are NOT swap lines:

- CBUAE with Kenya (June 2025) and with Seychelles: memoranda on local-currency settlement and
  payment links only.
- Kenya's 2025 conversion of China Exim railway loans into yuan: a debt-currency swap with a lender,
  not a central bank line.
- Central Bank of Jordan with the Central Bank of Iraq: a cooperation agreement, no swap.

Most of the 96 absent places are small African, Caribbean and Pacific banks that have probably
never had a line. Remaining leads worth a round: the Bank of England's and the Reserve Bank of
Australia's provider lists (never enumerated), the Arab Monetary Fund's own bilateral-swap paper
(amf.org.ae, 2024) for Gulf and Arab lines, and the Bank of Russia's lines with Central Asian and
African banks. Expect perhaps 10–20 more places over several rounds, not 80%.

## 3. Method that works (learned rounds 78–80)

**The "blocked host" label was mostly wrong.** Many places marked "document not obtained" carried
a round-68 note saying "never opened", not a refusal. And several bank sites are JavaScript apps:
the shell gets an empty page, but the PDF itself downloads with plain curl once its link is known.

1. Open the bank's publications page in Chrome (Claude in Chrome tools).
2. `find` the report, then `read_page` on that link's ref to get its `href`.
3. `curl` the PDF from the shell, `pdftotext` it, grep the reserves and gold notes.

This converted Rwanda (bnr.rw/anreports), Zambia (boz.zm/publications/bank-of-zambia-annual-reports),
the Dominican Republic (bancentral.gov.do/a/d/2565-estados-financieros, files on
cdn.bancentral.gov.do), and reached Kuwait, the PMA and Algeria's file. Tajikistan's statements are
linked from nbt.tj's English home page under "Financial Reports" with no browser needed.

Other notes:
- Multi-column PDFs (the Dominican one): use `pdftotext -raw`; the default mode scrambles sentences.
- Arabic text layers (Kuwait): `unicodedata.normalize('NFKC', t)` and strip bidi marks and tatweel
  (U+0640) before grepping.
- A bank's own presentation slides count as its own source (Indonesia, round 80), but say in the
  record that they are slides, not audited accounts.
- Do not inject scripts into a bank's page to extract a PDF, and do not spoof user agents. Both
  were refused and are not to be routed around (see `agents/work/r78/browser_method.md`).
- The BIS investment-pool test stands: a BIS manager tie needs the fund, the manager and a figure.
  RAMP ties have been filed without amounts when the bank's own document names the programme.

## 4. Owner decisions, settled at round 81 (delegated: "use your best guess")

1. **Zambia gold: counted.** The bank's own audited accounts outrank a third-party table that lags
   them. `gaps.json['gold_holders_own_accounts']` carries ZMB; `coverage.py` and `mk_have.py` add it
   to the places that hold gold. The World Gold Council table in `events_gold.json` is untouched and
   no tonnage is invented. Rwanda stays out: "approved for its reserves" is not a holding.
2. **Peru gold: the abroad-undisclosed state, not a custody tie and not excluded.** The bars are
   physically abroad and the holder is withheld, which is the third state's test, and Ukraine's
   entry ("Gold in foreign banks generating interest") is the same arrangement. The Bolivia rule
   (gold in accounts for yield is not custody) stops a NAMED bank becoming a custody tie; with no
   bank named there is no tie to stop. The vault coins could still be filed as an own-vault tie.
3. **`dup_parties.py`: done.** 'white' and 'house' are in GENERIC; the run drops exactly that one
   pair (359 groups to 358).

## 5. Each round, in order

`mk_searched.py` → `coverage.py` → `to80.py` → research → write `agents/work/rNN/*.json` →
`normalise_agent_output.py` → `merge_links.py --dry` then without → `merge_swaps.py` for swaps →
retire the matching `gaps.json` `*_unavailable` note → update `writeups.json` for every place and
party touched → `build_final.py` → `fix_record_index.py` → `audit_data.py`, `check_about.py`,
`check_nodes.py`, `check_handoff.py`, `check_prose.py`, `mk_completeness.py --check`,
`check_scores.py` → fix stale figures in `about.html` and `HANDOFF.md` by hand → diff the page's
data keys → commit source and built page → push a branch and open a pull request.

Report each round as percentages with a start-of-day column (owner's standing request).

## 6. Round 81 on the managers row: what worked

Six places moved, none of them from the open list in section 2. All six came from places already
marked "tested, source silent", by reading a DIFFERENT document from the one earlier rounds read:

- **The bank's own press release, not its accounts.** Iraq (CBI media office, 3 September 2019: a
  banking relationship with RAMP) and Uzbekistan (CBU release, 18 September 2026: RAMP since 2020).
  Both banks' annual reports and statements had been read and were silent.
- **The bank's own web page or side report.** The UAE (reserve-management page: External Fund
  Management Policy, mandates awarded to asset managers) moved from the uncounted trade-press entry
  to counted. Singapore (MAS Sustainability Report 2021/22: five externally managed mandates, US$1.8
  billion from the reserves) reverses round 69's blank, which rested on the Finance Ministry's page.
- **An older annual report.** Nigeria's 2009 report (five more Asset Managers approved) and 2011
  statements (reserve on fund managers' investments). Round 66 read only the 2022 report.
- **Press quoting the bank's own official.** Ukraine: deputy governor Churiy, January 2018, up to
  one billion dollars handed to the World Bank to manage. Filed against World Bank Treasury, not
  RAMP, because no source names the programme.

Confirmed blank: Poland (equities built internally through futures and ETFs, per its own official).
Leads not converted: Saudi Arabia (Bloomberg, June 2026, says SAMA pulled money from at least two
managers and quotes a SAMA spokesperson on "mandates"; firms unnamed, and a spokesperson quoted in
the press is not the bank's own document — and the 58th annual report's reserve section, read
through the fetch tool's summary only, describes in-house staff managing the reserves); Oman (the CBO's own page says a portion "may be earmarked"
for external fund managers, which is permission, not a statement that it happens); Malaysia (its
reserves template counts "investment in BIS-ABF" inside a larger figure, which fails the BIS test);
Vanuatu (a 2019 "Funds managers'" fee line, but the 2024 report says the bank manages the reserves);
Macao (external managers run the Fiscal Reserve, a government fund, not the exchange reserves).

**The method for the next round:** for each "tested, source silent" place, search the bank's own
press releases and web pages for RAMP, "external fund manager" and "mandate", and read annual
reports from 2005 to 2015, when many programmes were announced, before calling the place closed.
