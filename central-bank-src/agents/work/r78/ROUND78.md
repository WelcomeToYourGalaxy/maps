# Round 78 — gold custodians and outside reserve managers

Worked 20 November and 1 December 2026. A first version of this round (PR #2) was closed
unmerged. The owner then approved the managers third state on 1 December, and it is included.

```
                       start of round      end of round
Gold custodians        60 of 108 = 56%     61 of 108 = 56%    ceiling 70% -> 61%
Outside res. managers  81 of 144 = 56%    100 of 144 = 69%    third state adopted (+18);
                                                              without a blocked host: 73%
```

**Most of the drop in both ceilings is not new evidence. It is old evidence the classifier could
not see.** `mk_searched.py` now reads `gaps.json`'s `*_unavailable` maps (427 entries), and
`to80.py` recognises the negation phrasings rounds 66-67 used ("no firm is named", "no external
manager named", "without naming"). Cyprus, Saudi Arabia, Libya and Paraguay on gold, and about
fifteen manager places, had been read and found silent rounds ago and were still being counted as
open. The ceilings were overstated; they are now what the recorded evidence supports.

## Environment notes for the next round

The scripts hardcode `/root/cb`. In a fresh container: `ln -sfn <repo>/central-bank-src /root/cb`,
`unzip geo/cities1000.zip` in place (gitignored, 32 MB), and
`pip install --break-system-packages pycountry shapely`. Then `build_final.py` runs clean.

- `mk_have.py` writes into `agents/work/r68/` unless given a directory. Pass the round directory,
  or it overwrites round 68's artifacts.
- `mk_targets.py` knows only corruption_cases, revolving_door and governor_removals. Neither of
  this round's rows can be sliced with it, so the tool that enforces derived target lists does
  not cover them.
- **`mk_searched.py` was silently dropping blanks, fixed this round.** Round 77's blanks key the
  place as `cb_iso3`, which the script never read, so all nine of its managers blanks (MUS ISL ARE
  IND FJI CAN OMN BRA GMB) were discarded without a word; and a file named `managers.json` matched
  no row fragment, so its blanks went to "unknown". Both fixed. The managers row's "never worked"
  count fell from 29 to 24 and its silent column rose from 48 to 53. One one-off name is still
  unmapped: `r69/svk_bis.json` (a managers file) sends a Slovenia blank to "unknown".
- `mk_searched.py` still does not read `gaps.json`. Most of the 24 remaining "never worked" places
  on the managers row (MNE, MDV, SMR, BMU, KGZ, UZB, ALB, DNK, TUR, MAC, WSM, NPL, BHR, SDN, POL,
  SRB, UKR and others) have a `managers_unavailable` record from rounds 66-67 and were found
  internal. Those rounds wrote their findings straight into `gaps.json` rather than into a round
  file with `blanks`, so the accumulator cannot see them.

## Outside reserve managers: 81 to 82 of about 144, 56% to 57%

**76 per cent is not reachable on the named-firm rule without beating blocked hosts.** With the
lost blanks restored, `rounds_to_ceiling.py` puts the most this row reaches from places that are
merely unworked at 107 of 144 = 74%, 13 rounds at the observed 2.0 a round with no decay, and it
never gets there with decay. The 76 per cent target needs either blocked hosts or the third state
below.

**Philippines, filed as a Bank for International Settlements tie.** BSP Note 8 "Investment
Securities - Foreign", 31 December 2024, splits foreign investment securities into internally
and externally managed funds and itemises the external side as "Managed funds" of
PHP1,460,838,280,412 and "Bank for international settlements" of PHP102,542,968,069. The
narrative names the Bank for International Settlement Investment Pool at PHP56.096 billion.
That names the fund, names its manager and gives a figure — the test settled at r68 on the
BCEAO BISIP K and Slovakia BISIP CNY precedents. Read in Chrome; bsp.gov.ph is robots-disallowed
to WebFetch. The negative stays beside the tie with an `ALSO_FILED` note, because the far larger
commercial share is still unnamed.

**The vein this opens.** A bank's own accounts will name the BIS and give a figure even when they
hide every commercial manager. The same test run over notes already read for other questions may
convert several places at once.

**Adopted on the owner's instruction, 1 December 2026: a third state for this row.**
`gaps.json['managers_external_undisclosed']` holds 19 places whose own published source says
outside parties run part of the reserves and names none of them: AZE BHS BRN CHE CHN CYM FIN HKG
HRV HTI IND MOZ MUS NAM NLD PAK THA ZAF, plus ARE on trade press only, carried with `weak_source`
and not counted. The row now reads 100 of about 144 = 69%: 82 name a manager, 18 state the fact
and withhold the firm. `coverage.py` reports the two apart and then together, as gold does;
`mk_completeness.py` takes the combined figure into the chart; `to80.py` subtracts the counted
places from its absent list (the r77 double-count, avoided); `rounds_to_ceiling.py` lists the jump
as r78b and keeps it out of the research rate. To the 76% target: 10 places, 5 rounds at the
observed 2.0 a round, about 9 with decay; 73% is reachable without beating a blocked host.

The same reading of `managers_unavailable` sorts its other records: most are banks read and found
managing **internally** (ARG, AUS, AUT, BEL, BLZ, BRB, BTN, CAN, COD, COM, DEU, DJI, ESP, ETH, FJI,
GIN, GRC, IRQ, NPL, SDN, SMR, STP, SUR, SWE, TUN, TUR, VUT, WSM and others). Those are true
negatives, not withheld names.

Also worked: India (RBI half-yearly report — external managers used, none named), Portugal (a
manager for others, not a client: it runs two ECB reserve portfolios with Lietuvos bankas and two
Cabo Verde sovereign funds), Norway's reserves (NBIM's 2025 GIPS report: no external managers in
the Reserves Fund equity portfolio since March 2005; the 103 managers belong to the pension fund).
TED is a dead end for this row: structured winner fields are empty before 2023, and none of
Denmark, Finland, Poland or Croatia appears under CPV 66140000 or 66150000.

## Gold custodians: 60 to 61 of 108, 56%; ceiling 70% to 69%

**Pakistan, filed: gold held with the Reserve Bank of India.** The State Bank of Pakistan's
audited statements for the year to 30 June 2026, accounting policy note 4.4: unrealised
appreciation or diminution on gold reserves held with the Reserve Bank of India is not
recognised, pending transfer of these assets to the Bank subject to final settlement between the
Governments of Pakistan and India. The same wording is in the 2022 statements. It is a
Partition-era holding awaiting a settlement between the two states, not an operating custody
mandate, and the record says so. No quantity is given for that part; note 6 gives only the whole
holding, 2,084,131 troy oz, Rs 2,334,001,810 thousand at 30 June 2026. Read through WebFetch
(sbp.org.pk returns 403 to curl), filed with `--url-ok`, quote marked `verbatim_unverified`. The
stale blocked-host note in `gold_unavailable` was retired.

Three of the fifteen blocked-column places were misclassified, and are now recorded as blanks in
`gold.norm.json` so `to80.py` sees them:

- **PNG** served its 2024 annual report to an ordinary fetch. Note 1(k): "Gold reserves placed on
  deposit with a financial institution" — no institution, no location. Silent, not blocked.
- **PER** — the Incapsula wall does not stop a real browser. Memoria 2025, Nota 6 ORO, printed page
  215: 552,033 troy oz of commemorative coins in the Bank's own vault; 562,647 oz of good-delivery
  bars "depositadas en bancos de primera linea del exterior bajo la modalidad de deposito a plazo",
  no institution named, earning 0.01-0.15 per cent, interest booked to "Depositos en bancos del
  exterior". **Curator decision:** the third-state test, the gold-lending exclusion and the
  foreign-accounts exclusion point different ways. Left unfiled.
- **OMN** — the IMF's 2025 Central Bank Transparency Code review records that the CBO publishes
  quarterly position statements and not full audited annual statements with notes. If so, there
  is no gold note to obtain, which `to80.py` has no class for.

On that rate the browser job is ten or eleven hosts and the 70 per cent ceiling is itself too high.
`browser_method.md` records how the Peru read was done and what was refused (injecting pdf.js
into a bank's page — the same line the brief draws on user-agent spoofing).

**Uruguay, Paraguay, Kuwait.** Uruguay's 2025 statements (KPMG) are on the Finance Ministry's host,
which serves where bcu.gub.uy does not: confirmed blank on gold. The only custodian named is Bank
of New York Mellon for the bond portfolios, not stated to cover gold, so not filed. A note
31.2.3 concentration table may put gold under a USA column; unread, not filed. Paraguay's state
auditor (fiscal 2011) records '1) ORO EN EL EXTERIOR', 21,220 troy oz, no institution named: an
auditor's report, not the bank's accounts, and 2011, so not filed as the abroad-undisclosed state.
Kuwait's English 2022/23 and 2023/24 reports are listed but served as direct file downloads, which
neither tool reads; the browser attempt may have saved a PDF to the owner's Downloads folder.

**Gold, what is left:** Burundi, Algeria, Kuwait, Laos, Jordan. All five are host problems, not
research problems.

**Malta and North Macedonia: Cloudflare stops the real browser too.** Both centralbankmalta.org
and nbrm.mk serve a Cloudflare challenge to the Chrome extension, not only to scripts, and the
check does not clear on its own. It was not worked around. These two need a person to open the
page. North Macedonia's 2024 audited statements (auditor Grant Thornton) are at
nbrm.mk/content/Извештај-на-независниот-ревизор-и-Финансиски-извештаи-на-НБ_2024.pdf.

## Swap lines: Iran (two records, 92 → 93 places)

Iran had no swap record of any kind. Filed from agents/work/r78/swaps_iran.json:

- **Bank of Russia → CBI, 4 July 2024, active, weak_source.** Iranian statements only (Farzin via Trend; Vice Governor Karimi via TASS). The Bank of Russia's own release on the meeting (cbr.ru/eng/press/pr/?id=39867) does not mention a swap. No amount or term was published.
- **CBRT → CBI, October 2017, status unknown, weak_source.** TRY 5bn (about USD 1.4bn) and the rial equivalent, run through agent banks Bank Melli Iran and Ziraat Bank for one-year letters of credit. The fetch tools refused Eghtesad Online and Tasnim, so the text of both came through search results and the merge used `--url-ok`. Tasnim (20 Oct 2017) names the signing governors, Seif and Çetinkaya, and the 5bn-lira line; Eghtesad (23 Oct 2017) adds the dollar figure and the agent banks. Al-Monitor (24 Apr 2018) confirms the October signing and the first local-currency letters of credit. bne IntelliNews calls the deal "seemingly cancelled" after 2018, which is a report rather than a statement by either bank, so the status stays unknown and the record is not marked lapsed.

**Checker gap closed.** about.html said 106 swap lines in force when the data held 105. check_about.py read the total but never the in-force figure. It now checks both; the correct figure is 107: 105, plus Oman, plus Iran, with the Korea–Japan renewal replacing its old record.

## Swap lines: FLAR members Paraguay and Uruguay (93 → 95 places), plus Chile

The 1978 FLAR records say Paraguay and Uruguay are members but were not filed because the Costa Rica page used as the source does not name them. The Central Bank of Chile's release of 16 February 2022 on its own admission names the current members, Paraguay and Uruguay included, so all three are filed from it (agents/work/r78/swaps_flar.json). Paraguay's month (September 2013) is CEPAL's; Uruguay's year (2008) is from its Law 18.273 in the IMPO register. Chile already counted on the row through the PBoC and is filed for completeness. Same scope note as the other FLAR records: these are reserve-pool credits to central banks, not swaps.

## Gold: North Macedonia read, Peru decided (61 → 63 of 108, 56% → 58%)

- **North Macedonia.** nbrm.mk refuses this environment, so the owner opened the site by hand and supplied the audited 2024 statements (Macedonian, 91 pages, Grant Thornton Skopje, 3 March 2025). Note 2Ѓ defines monetary gold as gold deposits in correspondent banks plus bars in the bank's own vault. Note 20: sight gold deposits MKD 15.56bn, term gold deposits MKD 18.45bn at 0.1–0.55%, vault MKD 0.06bn; 221,617 oz in all. No bank is named. Filed in gold_abroad_undisclosed. The auditor record now covers the 2024 statements too. Nothing for the managers row: the statements do not mention outside managers, and the existing RAMP tie stands.
- **Peru.** Its gold abroad is term deposits at unnamed foreign banks. Counted in the third state on the Albania and Tajikistan precedent, which already counts gold in accounts at unnamed foreign banks. Recorded in rounds_to_ceiling as a counting decision, kept out of the research rate.

## Gold: Kuwait and Algeria read from owner-supplied documents (no change, 63 of 108)

- **Kuwait**: CBK Annual Report FY 2025/26, audited statements at 31 March 2026. Note 2 values gold at KD 12.5/oz (1978 decree) and gives fair value KD 3.55bn; no location, no institution. Confirmed blank.
- **Algeria**: Banque d'Algérie Rapport annuel 2024 (economic report, not audited accounts). No custody wording. The balance-of-payments table shows a "Swap d'or" liability of USD 0.554bn in 2024 with no counterparty named; noted as a lead only.
- Both leave the "open" list, so the gold ceiling falls from 68 to 66 of 108.
