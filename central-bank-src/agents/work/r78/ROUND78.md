# Round 78 — gold custodians and outside reserve managers

Worked 20 November 2026, filed 1 December 2026. A first version of this round (PR #2) was closed
unmerged; this version carries only the parts that do not change how a row is counted.

## Environment notes for the next round

The scripts hardcode `/root/cb`. In a fresh container: `ln -sfn <repo>/central-bank-src /root/cb`,
`unzip geo/cities1000.zip` in place (gitignored, 32 MB), and
`pip install --break-system-packages pycountry shapely`. Then `build_final.py` runs clean.

- `mk_have.py` writes into `agents/work/r68/` unless given a directory. Pass the round directory,
  or it overwrites round 68's artifacts.
- `mk_targets.py` knows only corruption_cases, revolving_door and governor_removals. Neither of
  this round's rows can be sliced with it, so the tool that enforces derived target lists does
  not cover them.
- `mk_searched.py` does not read `gaps.json`. On the managers row, most of the 29 places `to80.py`
  calls "never worked" — MNE, MDV, SMR, BMU, KGZ, UZB, ALB, DNK, TUR, MAC, WSM, FJI, NPL, BHR,
  SDN, POL, SRB, UKR, GMB and others — have a `managers_unavailable` record and were worked and
  found internal. Fix that before planning a round against those 29.

## Outside reserve managers: 81 to 82 of about 144, 56% to 57%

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

**Not adopted: a third state for this row.** `PROPOSAL_managers_external_undisclosed.json` lists 19
places whose own published source says outside parties run part of the reserves and names none
of them: AZE BHS BRN CHE CHN CYM FIN HKG HRV HTI IND MOZ MUS NAM NLD PAK THA ZAF, plus ARE on trade
press only. Counted the way gold counts `gold_abroad_undisclosed`, the row would read 101 of about
144 = 70%. It is not in `gaps.json` and not counted. If it is ever adopted, `to80.py` must
subtract those places from its absent list before classifying — the same double-count gold hit
at r77 — and `rounds_to_ceiling.py` must not fold the jump into its research rate.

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

## Gold custodians: 60 of 108 = 56%, no change, ceiling lower than recorded

Three of the fifteen blocked-column places were misclassified. None is filed here because none
converts; details in `gold_findings.json`.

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

Located, not yet read: Malta (Annual Report 2025, Part III Financial Statements) and North
Macedonia (audited IFRS statements at nbrm.mk/content/, e.g. Finansiski_izvestai_2018_NBRSM.pdf).
