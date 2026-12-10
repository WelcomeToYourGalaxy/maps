# Round 79 — outside reserve managers, gold custodians, swap lines

Worked 9 December 2026. The owner reported Burundi, Jordan and Laos unavailable by hand, so those
three were not retried.

```
                       start of round      end of round
Outside res. managers  100 of 144 = 69%    104 of 144 = 72%   (86 name a manager, 18 withhold the name)
Gold custodians         61 of 108 = 56%     61 of 108 = 56%   Zambia filed, but outside the 108
Swap lines              95 of 192 = 49%     97 of 192 = 51%
```

## What changed the method

**The "blocked host" label on the managers row was mostly wrong.** Most of the 30 places classed
"document not obtained" carried a round-68 note reading "never opened", not a refusal. Three of
this round's four conversions were sites that are JavaScript apps: the shell gets an empty page,
so no link can be found, but the PDFs themselves download with plain curl once the link is known.
The working method: open the bank's publications page in Chrome, read the link's href with
`read_page` on the link's ref, then curl the PDF and grep it. That took Rwanda (bnr.rw/anreports),
Zambia (boz.zm/publications/bank-of-zambia-annual-reports), the Dominican Republic
(bancentral.gov.do/a/d/2565-estados-financieros, files on cdn.bancentral.gov.do) and the PMA
(pma.ps/annual-reports, files on a supabase.co bucket). Tajikistan's links are on nbt.tj's English
home page under "Financial Reports" and need no browser.

## Outside reserve managers: +4 places (TJK, RWA, ZMB, DOM)

- **Tajikistan** — World Bank RAMP. Note 14 of the 2025 consolidated statements lists "RAMP
  programme" at TJS 1,982,925 thousand. The note's dollar figures contradict each other ("214 340
  US dollars" for 2025, "108 412 thousand US dollars" for 2024); the record says so and does not
  resolve it.
- **Rwanda** — Crown Agents Investment Management and RAMP. Note 7, year to 30 June 2025: interest
  earned on "investments placed with Crown Asset Management Limited ("CAIM)", Reserve Advisory
  Management Partnership ("RAMP"), Bank for International Settlements". The firm's name is written
  wrongly in the source; filed under the canonical party with the source's wording kept. No BIS
  manager tie filed: the note does not say whether the BIS money is a managed pool or deposits.
- **Zambia** — RAMP. The 2025 credit-risk table (Table 4a) lists "World Bank (RAMP)" as a
  counterparty. No amount, no mandate description. The thinnest of the four; an IMF TA report of
  March 2019 separately refers to reserve assets "invested under pooled schemes (by the BIS and the
  World Bank)".
- **Dominican Republic** — RAMP since May 2007 (US$250,199,458 at end-2025), plus "otros gestores
  externos" since June 2022 (US$1,144,222,056), none named. Note 6(c). The PDF is ten pages of
  multi-up layout: `pdftotext -raw` gives clean sentences, the default mode does not.

Read and silent: Gambia (Annual Report 2024), Kuwait (2023/24), PMA (Annual Report 2024 is an
economic review with no statements). Located and unread: Algeria (below). Not reached: Guyana
(verification page to curl and WebFetch alike).

## Gold custodians: Zambia filed, row figure unchanged

- **Zambia** — Bank of England (custody) and BIS (gold account), from the 2025 accounting policy on
  monetary gold. **Zambia is outside the row's denominator**: the World Gold Council dataset the
  build uses has it at no holding, so `coverage.py` counts it among places with a custodian and no
  holding. The Bank's own accounts carry monetary gold. Refreshing the gold-holdings dataset would
  move Zambia into the denominator and the numerator together (62 of 109, 57%).
  **Owner decision, not taken here.** Rwanda is a second place whose annual report says gold has
  been approved for the reserves and which the dataset has at nil.
- **Kuwait** — confirmed blank. The 2023/24 report downloads with plain curl from the link round 78
  recorded (the file is Arabic despite the /en/ path; normalise with NFKC before grepping).
  Valuation rule only.
- **Dominican Republic** — confirmed blank, valuation only.
- **Algeria** — the Rapport annuel 2024 is at
  bank-of-algeria.dz/stoodroa/2025/09/Rapport-2024-fr.pdf. The host answers a real browser and
  nothing else, and the PDF viewer yields no text, so it would have to be read by screenshot. Not
  done. This is the one gold place left where a person can open a known URL.
- **Malta** — Cloudflare stopped the real browser again on 9 December.

**Gold, what is left:** Algeria (URL above) and Malta by hand; Burundi, Jordan and Laos reported
unavailable by the owner. Everything else absent is read-and-silent.

## Swap lines: +2 places (MNE, BGD)

- **Montenegro** — ECB EUREP repo line, up to EUR 250 million, set up June 2020, extended 23
  January 2025 to 31 January 2027. Filed as `repo` like the ECB's other lines.
- **Bangladesh** — as the lender: Bangladesh Bank to the Central Bank of Sri Lanka, USD 200
  million, drawn August–September 2021. Status unknown; CBSL's 2022 accounts still carry an amount
  due.

Checked and found already filed: every CBUAE line (Türkiye 2025, Bahrain 2026, Egypt renewal 2026,
Ethiopia 2024). The CBUAE–Seychelles signing is two MoUs on local-currency settlement and payment
links, not a swap. A search for first-time lines signed in 2026 returned renewals only (PBoC with
Egypt, Mongolia, Qatar) and Oman, which is filed.

## Pre-existing, not from this round

`dup_parties.py` exits non-zero on "White House National Economic Council" against "White House
Council of Economic Advisers". They are two different bodies, so this is a false positive in the
script's name test, not a duplicate.
