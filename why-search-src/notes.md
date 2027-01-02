# Why search: notes

Decisions, checked facts and rule notes, newest round last.

## Round 1 (2026-12-18)

### Situation list
Commander approved 21 merges and 5 adds (344 -> 328). Where a draft item was really one *reason* for another item (laundering through cash businesses is a reason cash-only shops cluster), it was folded in as a reason, so its cases stay in the library. Adds: one internet provider in town, sports betting ads everywhere, junk food ads aimed at kids, lead pipes or unsafe tap water, college tuition rising.

### Rule notes for the Standing brief
- **More source types.** The brief lists court, regulator, government, study, investigative report. The samples needed honest labels for four more: `news report` (ordinary reporting, not an investigation), `company filing` (company press releases and SEC/EDGAR filings), `law firm summary`, and `fact check`. build.py accepts all nine.
- **Flows need two different places.** A flow whose two ends land on the same point (money paid inside one city or one country centroid) was dropped, since it draws nothing. Siemens' payments were made by local subsidiaries (Siemens Argentina, Venezuela, Bangladesh), so a Munich-to-country flow would overstate the source; no flow was drawn.
- **Court cases tied to where it happened.** Odebrecht pleaded guilty in a Brooklyn federal court, but the case is placed in Brazil (country precision) so readers in Brazil see it first.
- **Policies as evidence of harm.** Band 3 in #19 uses government measures (Ireland's bulk-purchase stamp duty, Dutch buy-up protection, the US ROAD to Housing Act limit) as cases showing governments treated the harm as real. Commander may prefer band 3 to use only studies.
- **Allegations go in band 5** even when a settlement exists, if the settlement does not name a violation (RealPage and the DC rent-software settlements).

### Checked by the lead session (spot checks of subagent research)
- FTC v. Invitation Homes: "agreed to a proposed settlement order", $48 million, 24 Sep 2024. https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-takes-action-against-invitation-homes-deceiving-renters-charging-junk-fees-withholding-security
- FTC and four states v. Progress Residential and Pretium: "will pay $49.75 million to settle charges", Nov-Dec 2026, case status pending. https://www.ftc.gov/node/338879
- ROAD to Housing Act: became law 11 July 2026 without a signature; limit applies at 350 or more single-family homes; ends after 15 years. https://www.mayerbrown.com/en/insights/publications/2026/07/housing-legislation-banning-large-institutional-investors-from-purchasing-single-family-homes-becomes-law
- Siemens 2008: payments of about $31,263,000 (Argentina), at least $18,782,965 (Venezuela), at least $5,319,839 (Bangladesh), made by the local subsidiaries. https://www.justice.gov/archive/opa/pr/2008/December/08-crm-1105.html
- Northern Minerals: AAP (May 2026) reports six holders ordered to sell 17.5% within 14 days; suspicions are officials' beliefs. Treasury release on the 2024 orders: https://ministers.treasury.gov.au/ministers/jim-chalmers-2022/media-releases/court-action-regarding-2024-northern-minerals-disposal

### Open points
- Two Madrid sources disagree on the total price of the 2013 public housing sale (idealista about 128M euros, elDiario 72.8M euros). Only the per-home figure from elDiario is used.
- The Brazil donations figures come from the 2011 working paper, not the 2014 journal version.

## Round 2 (2026-12-18)

### Commander's feedback on the samples
- **Whys only.** A reason must answer "why would they do this?". Effects and associations do not belong (example given: landlords held responsible for ignoring repairs). Applied: #19 went from 10 reasons to 7. Rent rises became "power to raise local rents"; fees, deposits and upkeep became one profit-per-home reason; the eviction study and the bulk-buying limits (Ireland, Netherlands, US) moved to a hidden `effects` list, and those limits now show as legality by country under the bulk-buying reason. #70 and #166 kept their reasons, reworded to lead with the motive.
- **Summary on top.** Each reason has a `short` label; the answer opens with "All the possibilities", one line per reason, marked by band.

### Rule changes for the Standing brief
- Reason: add `short` (a few words, under 80 characters). Every reason must be a motive, not an effect; effects found in research go in the situation's `effects[]`, not shown.
- Map: the shared basemap module now runs on maplibre-gl 5.24.0 directly (as finance.html does), not through Leaflet.
- Source types: as noted in Round 1.

### Page decisions
- Markers carry the band number as well as the band colour, so bands can be told apart without colour.
- Cases at the same place are fanned out around the point.
- A flow line fades in from its origin and ends in a dot at its destination. Clicking it opens the case.
- Typed text sets the pickers ("in Ireland", "mayor", "school board"). "my town" does not set a level, because housing and shop questions use it too.
- Stubs can be found by title and are marked "not built yet".
- Not checked here: the look of the basemap tiles, because this build machine cannot reach the tile hosts. Markers, flows, panel and phone layout were checked in a headless browser.

### Round 2b: layout change asked by Commander
- No sidebar. The page follows how_to_reach_them.html: dark panels, search box up front in the middle with a short explanation, then boxes over the middle of the map, with back/forward, close, Whole world, Cases and zoom buttons. This replaces the side-panel layout described above.
- Atlas cartouche text set to WHY / SEARCH.
- Fonts (DM Sans, Marcellus) load from Google Fonts, as how_to_reach_them.html does.

### Round 3: situations 1-18 (A. Everyday)
- All 18 built: 159 reasons, 248 cases, every situation has all five bands. Research ran in subagents under the same brief; each case rests on a page that was opened.
- Spot-checked against the live source pages (all matched): Householder sentencing (A018), Vote Leave fine (A018), Stonehenge A303 ruling (A015), Toronto Ombudsman (A010), Kennedy v. Zanesville (A012), Denbighshire school ruling (A013).
- Band placements made on source wording: settlements, voluntary agreements and letters with no finding of a violation sit in band 3 (I-45 Houston, Lowndes County, Oakland); retracted findings sit in band 5 (Phoenix). The Conseil d'Etat identity-check case stays in band 4 because the court found discrimination, though it refused to order changes.
- Known thin spots: A003 phone shops, A012 bid-rigging and A014 Newark bribery are loose fits to the exact situation and say so in their text; several band 5 reasons rest on labelled allegations only. Some sources are secondary (news or law-firm reports of a ruling).
- Records: no records files added this round. The 13 existing country files only cover the three samples; records for domain A and for 16 newly appearing countries are still to do.
- 152 unverified leads from this round are in _meta.json unverified[].
- `related` filled for A001-A018; 14 search test questions added for domain A.

### Design pass after Round 3 (Commander's notes)
- White boxes; no subtitle; no "Try one" examples; one line of search guidance under the search bar; larger "Or browse all" link.
- Every situation has a `question` field (the title as a question), shown everywhere a title was shown. `title` stays for data and search.
- Browse list: keyword filter box, every category open, no "built so far" line.
- Answer page shows only "The possibilities". Each opens its own page (view type `reason`): reason, how it works, signs, what would confirm or rule it out, then "Examples". No legality tag. Related situations are a list.
- "Show map" then "Open answer" reopens the same page at the same scroll position (`back` on the map view).
- A weak search match (top score under 0.5) lists the nearest questions with a "No close match" note instead of opening an answer.
- A case may have `year: null` when its source page carries no date.

### Round 4: situations 20-36 (B. Housing and land)
- All 17 built: 155 reasons, 251 cases, all five bands in each. B032, B033 and B034 had a second top-up research pass because the first pass ran out of search budget.
- Spot-checked against the live pages (all matched): Huizar sentencing (B024), Arkansas ChemChina order (B028), BlueTriton water board order (B029), Permanent TSB fine (B032).
- Band 4 entries that rest on settlements or proposed consent decrees with no admission, worded as the releases word them: RealPage and Greystar (B020), Wells Fargo, Countrywide and the 2012 servicing agreement (B032), Opendoor and MV Realty (B033). Ukraine land registry verdict (B028) is under appeal. Hurstwood v Rossendale (B021) left liability as a triable issue.
- Overlap to consider: B034 r4 and the heirs' share reason added in the top-up cover the same ground from two sides.
- 201 unverified leads from this round are in _meta.json unverified[].
- Limit learned: web searches are capped per working turn across all subagents (about 200); a full round of 17 situations uses nearly all of it.

### Design pass after Round 4 (Commander's notes)
- Globe is the default view; a "Flat map" / "Globe" button switches. The flat map can be zoomed out to -2 and dragged past its edge (same approach as how_to_reach_them.html). Stars are a canvas behind the map plus the style's sky.
- A click on the map away from any icon clears the highlighted possibility and shows every icon again.
- Boxes have square corners (2-3px), a thin accent line on top and a lighter shadow.
- Browse list: categories start closed; typing in the keyword box opens the ones with matches.
- Removed: the country, branch and level pickers (they only reordered examples and chose records), the "Records you can check" section, and two About paragraphs. records/ files stay in the repo but are not shipped in the page.
- Added "Where it is documented" on every band 2-5 possibility: countries, levels and branches counted from that possibility's own examples, most frequent first. It is a count of the cases on file, not a measure of where it is most common worldwide.
- "White corruption" is a real term (Heidenheimer's black, grey and white corruption, 1970), so the band 2 wording stays.

## Round 5 (2026-12-19)
- Situations 37-53 (C. Prices) built: 133 reasons, 199 cases. 191 leads left out as unverified (in _meta.json, round 5).
- Spot-checked against live pages, all matched: Ticketmaster deferred prosecution agreement ($10 million), Gambling Commission v. Entain (17 million pounds), ACCC undertaking from HP, US v. City National Bank (over $31 million, proposed consent order), Tennessee v. FCC (6th Circuit reversed the FCC order).
- Thin spots: C040 (USA, GBR, AUS only), C051 (11 cases), C053 has no reason for "racing to win customers early" because no page with spending figures was opened, C052 has no reason for overstated coverage maps (only a proposed fine was found).
- Wording to know: several outcomes are proposed settlements or allegations and are worded that way (Agri Stats, Deere July 2026 proposed order, FTC v. Live Nation 2025, Baltimore v. DraftKings and FanDuel). The 2024 DOJ suit against Live Nation is described as of April 2025 and may be out of date.
- The same case is used under two situations where it fits both (ACCC v viagogo in C041 and C050).

## Design pass after Round 5 (2026-12-19)
- Jurassic is the default basemap. Place names can be hidden with a button (hides every text layer and the names picture; names painted into the Atlas plate image itself cannot be hidden).
- On screens 1000px or wider the answer box sits on the right and the map is centred in the space to its left. On narrower screens the box stays in the middle.
- Opening the map hides the answer box. The example box has "Back to the answer", and Previous/Next move between examples of the same possibility.
- "All questions" button added in the box header. "See these examples on the map" sits beside the Examples title.
- Band 5 labels say "(not proven)" where they said "(suspected)". "(alleged)" labels are unchanged.
- "Where it is documented" lists countries only.

## Round 6 (2026-12-19)
- Situations 54-69 (D. Jobs) built: 130 reasons, 197 cases. 120 leads left out as unverified (in _meta.json, round 6).
- Spot-checked against live pages, all matched: Qantas $90 million penalty (law firm summary), SEC v. KBR, Hamburg fine on H&M, Washington v. GEO Group, Deliveroo France.
- Thin spots: D067 return-to-office is almost all USA; D065 mostly USA; D059 has 9 cases; D058 covers only USA, UK and EU.
- Placement calls made by the research and kept: Tornetta v. Musk in band 3 (remedy reversed by the Delaware Supreme Court in December 2025); P&O Ferries in band 3 (chief executive's own statement, no court finding opened); proposed OSHA penalties (Bacardi, Amazon 2022) sit in band 4 with outcomes worded as proposed; EEOC consent decrees are worded as settlements.
- The EU appears as "European Union" (code EUU) in one law note for D058.
- Same case under two situations where it fits both: Walmart Jonquiere (D055, D059), Ikea France (D059, D064), the 2010 high-tech no-poach case (D058, D060), Consulting Association blacklist (D059, D066).

## Round 7 (2026-12-29)
- Situations 71-88 (E. Companies) built: 149 reasons, 212 cases. 156 leads left out as unverified (in _meta.json, round 7).
- Answer box max height reduced (100vh - 164px) so it ends above the map buttons; measured 19px clear at 850px and 700px window heights.
- Four legal-home search phrases moved from D056 to E081 (reincorporating, leaving Delaware, tax inversion, Ireland for tax), so the search sends them to the legal-home answer.
- E087: the research first used a Wikipedia page for the two Olympus cases; both were replaced with opened news reports (CNN Money 2013, Channel 4 News 2011) and reworded to what those pages say.
- Thin spots: E082 renaming (6 reasons, 8 cases, USA/GBR/AUS only); E083 dividends on debt (3 countries, one case in band 3); E079 spin-offs (USA and South Korea only); E085 SPACs mostly USA.
- Placement calls kept from the research: Illumina/Grail in band 3 (EU decisions withdrawn 2024 after the Court of Justice ruling); J&J's LTL in band 3 in E079, band 4 "dismissed" reason in E080 and band 5 in E081; GoMechanic in band 4 on a co-founder's public admission, not a court finding; Google France 2019 in band 4 though the agreement "does not carry a conviction"; DOJ Section 8 resignations and ValueAct in band 4 with outcomes worded as no admission / proposed settlement; Samsung merger case in band 5 with the July 2025 not-guilty ruling.
- Andrew Left (Citron) is recorded as found guilty by a jury in June 2026 per the DOJ release; sentence not checked.

## Round 8 (2026-12-29): situations 89-103, F. Banking, money and debt
- 127 reasons, 195 cases, 143 unverified leads moved to _meta.json. 104 of 328 built.
- Spot-checks that matched the live page: Finansinspektionen/Klarna SEK 500m, DOJ v. Rogers (38 months), CPS R v Ojiri, Washington AG v. Providence $157.8m, 2026 FCA 6 (Canada).
- F093 BAE/Corner House outcome completed from part 2 of the Lords judgment.
- Placement calls to confirm with Commander: F097 band 4 (forex cartel, Venezuela bribes) are weak whys for a fast fall; F098 band 4 is a leak case, not an illegal rate decision; F101 Klarna fine gives no motive and the Philippines case is an advisory; F102 Mpati is a commission finding; F095 Navient 2024 rests on a proposed order; F090 Obiang, F092 Cash Converters, F094 South Africa garnishee in band 4 on settlements or undertakings; F099 cases mostly do not say the buyer paid cash; F100 Nigeria case is bank accounts.
- Thin: F089 (6 reasons), F102 (7 reasons, 10 cases), F095 (USA and GBR only), F097 (seven single-case reasons).

## Round 9 (2026-12-30): situations 104-117, G. Technology, data and media
- Tool renamed "The why search engine" (public_name in _meta.json; Atlas cartouche relettered by make_plate.py).
- 115 reasons, 166 cases, 157 unverified leads moved to _meta.json. 118 of 328 built.
- Spot-checks that matched the live page: FTC v. Fashion Nova $4.2m, Irish DPC v. Twitter EUR 450,000, CMA orders Meta to sell Giphy, Competition Bureau on Postmedia/Torstar (41 swapped, 36 closed), Levitt v. Yelp (9th Cir. 2014).
- Fixes after research: EU-wide cases use country EUU; the Northeastern phone-listening study moved from Barcelona to the university (Nominatim); G107 "keeping young users on longer" kept in band 3 with the "(alleged)" tag removed from its label (text still says these are allegations).
- Placement calls for Commander: G104 Bundeskartellamt 2019 in band 3 and Giphy in band 4; G105 FTC 2011 Facebook settlement in band 4; G109 Entergy paid actors in band 3 despite a $5m council fine; G110 Berlusconi tax fraud weak as a why for buying; G111 Marion raid in band 3; G112 2011 FCC notices are proposed fines; G113 SEBI case is a loose fit; G115 band 5 motive (UK Afghan leak) is our framing; G116 CMA guidance used as a case.
- Thin: G113, G114, G115 (10 cases each), band 2 has a single reason in most situations.

## Round 10 (2026-12-30): situations 118-131, H. Health, food and drug industries
- Commander decided to delete the hidden `effects` entries: 28 removed from the library; the research brief no longer asks for them.
- 112 reasons, 185 cases, 124 unverified leads moved to _meta.json. 132 of 328 built.
- Spot-checks that matched the live page: ANSM fines on 11 drug companies, CMA hydrocortisone fines, TGA v. Mundipharma, Kenya High Court Pumwani ruling, US v. Kapoor (Insys).
- Search tests: the baby formula question now belongs to H126; phrases adjusted on A003, H128 and F103 so older questions still land.
- Placement calls for Commander: band 4 cases resting on settlements with no admission (H123 Centene, H126 Abbott consent decree and EU Aspen commitments, H128 Juul agreement, H130 both cases, H124 Dannon); H121 Sutter in band 3; H123 FTC insulin consent orders in band 3; H125 Sudan I is a recall not a court finding; H131 Coca-Cola La Ronde and Bauducco rest on advocacy-group reports.
- Thin: H119 (6 reasons), H121 and H124 (10 cases), H128 and H130 lack cases outside USA/GBR/AUS/CAN.

## Round 11 (2026-12-30): situations 132-149, I. Energy, environment and resources
- 159 reasons, 246 cases, 197 unverified leads moved to _meta.json. 150 of 328 built.
- Spot-checks that matched the live page: Rondonia slaughterhouse ruling (AP), Reporter Brasil "Fire Day", Mongabay Indonesia fire fines, DOJ DC Solar sentence, Southern Water 90 million pound fine. Three more checks were refused when the hourly page-open budget ran out.
- Leads that changed on opening the source: Eni's 2020 green diesel fine was overturned in 2024 and Santos won in 2026 (both now "not proven" examples in I135); REDcycle charges were withdrawn (I146, band 3); Kilmore East settled without admission (I139, band 5).
- Placement calls for Commander: I136 Redwater ruling in band 4 with nobody fined; I145 merger divestitures in band 4 though the deals went ahead lawfully; I148 band 4 cases (Philip Morris v. Australia, World Duty Free v. Kenya) are not environmental; I149 Thames Water dividend penalty is a weak fit for tap water; I137 Chicago in band 4 on a noncompliance letter; I140 US sanctions in band 4.
- I148 leans on one UN report read through an automated summary (nine cases); worth a manual check.
- Thin: I147 (10 cases, USA/DEU/CHN only), I136 one case per reason.

## Round 12 (2026-12-30): situations 150-165 and 167-168, J. Political money and influence
- 140 reasons, 230 cases, 157 unverified leads moved to _meta.json. 168 of 328 built.
- Spot-checks that matched the live page: KT / Kim Sung-tae Supreme Court ruling, Philippine PDAF ruling (14-0), Obiang conviction upheld, Berlin court on AfD sanction, Kawai sentence, Skelos sentences.
- Leads that changed on opening the source: Jim Wright (charges, resigned before a hearing) and Cuomo book order (struck down on other grounds) sit in band 5; Householder release names "energy companies", FirstEnergy only for its agreement; Bridge to Nowhere figure is $231 million per the source; Clay County uses the 2013 pleas only.
- Placement calls for Commander: J167 (vote buying) bands 2 and 3 hold reasons whose conduct is illegal everywhere, since the bands sort motives; J153 Owen Paterson in band 4 on a code-of-conduct breach; J155 Japan amakudari in band 4 on ministry discipline; J162 Lintner verdict not final; J168 Kosovo coded XKX; J156 Fillon is an official paying his own wife, not a company hire; J164 LH land case and J157 LH case are land dealing by a state company's staff.
- Thin: J153 (6 reasons), J157 (USA and KOR only), J161 (9 cases), J165 (6 reasons), J167 (10 cases).

## Banding fix (2026-12-30, Commander: "whatever's most accurate")
- Settlements, consent orders and undertakings with no admission and no finding: 77 cases moved out of band 4 into band 5 twins of their reason, labelled "(alleged)". Kept in band 4: pleas, convictions, deferred prosecution agreements, court or regulator findings (e.g. ComEd, Airbus, Tronox, Baltimore police findings, CMA hydrocortisone).
- Crime topics: reasons describing illegal conduct sit in band 4. Applied to J167. E076 and H130 now have no band 4 reason.
- The rule is appended to research_brief.md for later rounds.

## Round 13 (2026-12-30): situations 169-182, K. Elections and parties
- 113 reasons, 195 cases, 154 unverified leads moved to _meta.json. 182 of 328 built.
- Spot-checks that matched the live page: Le Pen appeal ruling (July 2026), Louisiana v. Callais (6-3, 2026), Senegal Constitutional Council (15 Feb 2024), Artiles ghost candidate sentence, Brazil TSE fine on the Liberal Party, Nigeria Supreme Court on Zamfara.
- Leads that changed on opening the source: Le Pen's conviction was upheld on appeal with the ban cut so she can run in 2027; Callais is decided; FairVote now counts 37 recounts and 3 reversals; Franken margin 225 per FairVote; Milwaukee had 182 sites.
- Placement calls for Commander: band 4 cases resting on preliminary injunctions (K170 Sanchez, K171 Common Cause Indiana, K176 Yang); K171 New York purge admission is from a news report; K178 Romania annulment read through AP only; K181 Inter-American Court opinion is advisory; K182 Brazil fine moved to band 4; K180 Le Pen appears in bands 1 and 5.
- Thin: K174 (6 reasons), K178 (7 reasons, 10 pages opened), K171 and K172 have no legality_by_country.

## Round 14 (2026-12-30): situations 183-196, L. Legislatures
- 112 reasons, 176 cases, 139 unverified leads moved to _meta.json. 196 of 328 built. Page fixes in the same round (open on search bar, title case, example zoom, map buttons top right).
- Spot-checks that matched the live page: Hawaii senator English plea, Illinois airport tax break ruling (6-1), Tax Practitioners Board ban on the former PwC partner, Kenya house allowance ruling, GAO B-337375.
- Placement calls for Commander: L183 German heating-law case in band 4 rests on a preliminary order (court did not rule on rights), Kenya Finance Act 2023 in band 5 since the Supreme Court later upheld it; L187 Scott Benton in band 4 on a Commons rules breach, mensalao from a mid-trial report; L188 Sita Soren and Chaytor are immunity rulings; L189 Ley Televisa in band 3; L191 Palestine Action ruling in band 4 though under appeal; L192 Texas HB 2127 in band 3; L194 SEC v. New Jersey in band 5; L195 Chaytor expenses plea is a loose fit; L196 Public Citizen report labelled investigative report.
- Thin: L187 (9 cases), L184 and L194 (three countries), L196 (9 of 12 cases US national), L195 (four countries).

## Round 14 follow-up (2026-12-31, Commander: "whatever's best")
- Thin spots topped up: L184 (+6 cases, DEU AUS NGA PHL), L187 (+7), L194 (+6, KEN PRT BRA AUS), L196 (+7, PHL BRA CAN ZAF).
- Placement: L183 German heating-law case moved to a band 5 "(alleged)" twin (early order, no finding). L195 false expense claims reason removed (not a why for a pay rise). Kept in band 4: Benton (Standards Committee finding), Palestine Action (court finding, appeal noted), L188 immunity rulings (worded as such).
- Rule added for agents (/tmp/work/limits.md): an early court order with no finding on the merits goes in band 5.

## Round 15 (2026-12-31): situations 197-215, M. Executive branch and agencies
- 161 reasons, 243 cases, 198 unverified leads moved to _meta.json. 215 of 328 built.
- The hourly page-open limit was the bottleneck; M207, M208 and M209 needed a second pass.
- Spot-checks that matched the live page: Yoon insurrection verdict, Learning Resources v. Trump, Manuel Chang sentence, Dutch Clearview fine, David Drumm conviction. A sixth was refused by the page limit.
- Placement calls: M207 Fujimori pardon in band 5 (2018 annulment later revoked); M202 Yoon drone case in band 5 (motive only argued by prosecutors); M204 Chicago video in band 4 on a judge's release order; M215 Kenya railway in band 3 (Court of Appeal finding, Supreme Court 2023 judgment unread), JPMorgan/Jefferson County in band 5; M210 Voice of America in band 2; M199 SARS/Nugent in band 4 on an inquiry finding; M208 Deokaran murder in band 4 though no court finding on who ordered it; M214 Serco tagging fraud left out as not a why.
- Thin: M200 (USA and GBR only), M198 (10 cases), M199 (10), M205 (mostly one case per reason), M215 band 2 (one case).

## Round 16 (2026-12-31): situations 216-226, N. Courts, prosecutors and police (first half)
- 86 reasons, 147 cases, 116 unverified leads moved to _meta.json. 226 of 328 built. Two research agents at a time, 8 searches each.
- Top-ups to round 15: M198 +5 (BRA, HUN, first city cases), M200 +5 (AUS, BRA, CAN, EU), M205 +5 (ZAF, DEU, POL, city and police level).
- Spot-checks that matched: Pointes Protection (unanimous), John Bills sentence, Alabama judge-shopping sanctions, Zuma v DA (13 Oct 2017), Baltimore Gun Trace Task Force convictions, SEC v. J.P. Morgan Securities ("without admitting or denying").
- Placement calls: SEC whistleblower-agreement cases (N217) in band 5 as "(alleged)" since settled without admitting or denying, same as JPMorgan/Jefferson County in M215; N216 Energy Transfer v. Greenpeace and Mineral Sands in band 5 (no finding the suit was abusive); N220 Eric Adams in band 5, SNC-Lavalin in band 4 though the prosecution was not dropped; N221 India's Enforcement Directorate in band 5; N223 Judge David Jones in band 5 (complaint closed on resignation); N224 LTL/Johnson & Johnson in band 3; N225 Brookside 2026 settlement in band 5, Timbs in band 3; N226 Philadelphia settlement in band 5, NCA v. Baker in band 3.
- Thin: N218 (9 cases, mostly USA), N222 (9 of 11 cases USA), N219 (USA, CAN, DEU).
- Search test changed: "why do rich people give free trips to judges" now expects N222 (was J159), since N222 is the closer question.

## Round 17 (2026-12-31): situations 227-236, N. Courts, prosecutors and police (second half)
- 81 reasons, 136 cases, 87 unverified lead entries (many list several leads) moved to _meta.json. 236 of 328 built; domain N complete.
- Top-ups to round 16: N218 +5 (IND, GBR), N219 +6 (GBR, KOR, FRA, JPN; new reason on state-backed patent funds), N222 +3 (UKR, ITA, GBR).
- Spot-checks that matched: Kniaziev plea (June 2026), Jimmy Lai sentence, Kate Wilson v. Met Police, Commission v. Hungary C-286/12, City of Seattle v. SPOG, Ken Anderson plea.
- Placement calls: N233 Marion County raid in band 4 on special prosecutors' finding, Toronto G20 in band 2 despite police regret, NYC 2020 protest settlement in band 5; N235 New Zealand inquiry in band 3 (code breaches, no unlawful conduct found), UK Undercover Policing Inquiry in band 4, NYPD Raza settlement in band 5; N234 Henley review in band 3, Marcellus Williams in band 5; N232 Venezuela and El Salvador in band 3 (no court finding opened), Tunisia in band 4; N229 Ferguson in band 4; N222 Palamara in band 5 (indictment only; 2023 plea not confirmed), Kniaziev in band 4; N228 Illinois record-destruction ruling in band 4.
- Left out as not a why: Brook House findings (N230), Ed Mullins fraud plea (N236), Kelly Goodlett plea (N227), Corona and Varma (N222).
- Thin: N230 (6 reasons, 9 of 11 cases USA), N227 (USA and ZAF), N228 and N236 (two countries), N234 (three countries).

## Round 18 (2026-12-31): situations 237-252, O. Local government
- 126 reasons, 202 cases, 137 unverified lead entries moved to _meta.json. 252 of 328 built; domain O complete.
- Top-ups to round 17: N227 +3 cases and a new reason on Mexico's National Guard (FRA, GBR, MEX); N228 +5 (AUS, IRL, CAN); N230 +2 (JPN); N234 +2 cases and a new reason on missing review bodies (CAN, NZL, AUS, CHN); N236 +4 cases and a new reason on officer identification (CAN, GBR, BRA, DEU, ESP).
- Spot-checks that matched: Andre Spivey plea, Martin Sandoval plea, Suffolk County $112 million verdict, Crawford County library ruling, Carignon sentence (ICIJ), Byrd-Bennett sentence.
- Placement calls: Ontario Greenbelt in band 3 (auditor found bias, no illegality); Westferry in band 4 (conceded apparent bias), the donation claim in band 5; O240 Delray Beach in band 3; O242 LAUSD iPad and Limpopo textbook tender in band 5; O243 Bright Tribe in band 3, Epic in band 5, ECOT in band 4 on auditor findings; O246 New Miami in band 3 (refund order reversed on appeal); O248 Tyler v. Hennepin in band 4; O249 Denmark C-417/23 in band 5 (question left to the Danish court), Aylesbury and Melbourne towers in band 1; O250 Llano County and Forsyth County in band 5, Arkansas Act 372 in band 4 (appeal outcome unread); O251 East Whiteland in band 2 (reversed by the state Supreme Court); O252 UK super-complaint in band 3, 2025 funding threat in band 2; N227 Mexico National Guard in band 3.
- Left out as not a why (verified cases, list in /tmp/work/r18_leftout.json at the time): O244 Falaschi water theft plea; O246 Missouri and Italian rulings voiding camera fines; O247 two sitting London councillors employed by lobbying firms (source reported no rule breach); O251 Apa Nova Bucharest charges (about price rises, not the sale); N227 Rio raid rules (no equipment in the source); N230 HMP Birmingham, Mt Eden and GEO pay cases (reasons rested on inference).
- Thin: O249 and O251 (6 and 5 reasons); O240 (13 of 14 cases USA); O247 (USA and GBR only); O239 and O246 (three countries); O237 and O238 share four cases (Huizar, Westferry, Greenbelt, Canterbury).
- Agent prompt error: the N228 top-up prompt described court sealing; the agent researched the real topic (police misconduct records) and logged the court leads as unverified.

## Round 19 (2026-12-31): situations 253-264, P. Military, intelligence and security
- 113 reasons, 183 cases, 95 unverified lead entries moved to _meta.json. 264 of 328 built; domain P complete.
- Top-ups to round 18: O240 +6 cases in 5 new reasons (GBR, DEU, AUT, CAN, ZAF); O247 +1 (FRA); O249 +8 cases, 4 new reasons (ITA, DEU, SGP, GBR; now has "managed decline" in band 5); O251 +6 cases, 3 new reasons (DEU, GBR, IDN; now has a band 5 reason, DELCORA).
- Spot-checks that matched: Heckler & Koch appeal, Raytheon agreement, CACI reversal (Aug 2026), Colombia base agreement ruling, Gupta sentence, Spain Kitchen verdict, UN report 57 per cent figure.
- Spain reserved funds (P262): added the later rulings from the Official State Gazette (Supreme Court 2004 and Constitutional Court 2011 rejected Rodriguez Colorado's challenges).
- Placement calls: P253 US emergency sales in band 3, Rafale and Al-Yamamah in band 5; P254 TransDigm in band 3, Booz Allen in band 5; P255 Chagos in band 4 on an advisory opinion (worded as not binding), Kadena noise in band 3, Space Command in band 5; P256 Assab in band 4 on UN expert findings, Ream in band 5; P257 Crypto AG in band 3, ToTok in band 5; P258 Lumumba in band 3 (moral responsibility); P260 cover for invasion in band 4 (motive from a news report, the court finding is on the war); P261 Cambodia bombing in band 3; P262 Brazil in band 4, Kitchen in band 4 (not final); P263 Pannun and Nijjar in band 5 (no finding against India's government), Soleimani in band 4 on a UN expert finding.
- Left out as not a why: P259 Moura and CACI (neither shows why a government hired outsiders; CACI verdict overturned); O247 former Amsterdam district chair (city saw no reason to investigate).
- Thin: P254 and P264 (four countries), P255 (five); from round 18 O246 (two countries), O239, O241, O242, O244, O248 (three each), O247 (no band 5).

## Round 20 (2027-01-01): situations 265-280, Q. Criminal organizations and illegal markets
- 162 reasons, 235 cases, 97 unverified lead entries moved to _meta.json. 280 of 328 built; domain Q complete. Safety rule for this domain: causes and how people were caught only, no methods, amounts, routes or tools.
- Top-ups: O239 +7 cases (AUS, IRL, GBR, CAN, PSE), O242 +4 (NZL, HUN, AUS), O246 +6 (GBR, FRA, POL, CAN), P254 +7 (IND, CHE, DEU, USA), P264 +5 (JPN, FRA, POL, RUS, UKR; now has a band 4 reason from a UN inquiry).
- Spot-checks that matched: Garcia Luna sentence, Vasinskyi sentence, Ovidio Guzman Lopez plea, AliExpress fine, NCA paper on Evil Corp. Corrected: Think Pink (Sweden), appeal court cut the longest sentence to five years and the Supreme Court refused the case in 2026.
- Placement calls: crime-for-money reasons in band 4; Brazil Carbono Oculto (Q265), captagon and China subsidy claims (Q268), Iran and Swedish gangs (Q270), UAE and Sudan (Q275), MSC (Q276), Bishnoi listing (Q277), North Korea and Evil Corp state links (Q278), Fito (Q279) in band 5; Hernandez conviction in band 4 with the 2025 pardon stated (Q280); Italy's trattativa in band 5 with the acquittals stated; Georgia prisons (Q279) in band 3.
- Left out as not a why: Q267 Walgreens and NRF store-closure claims (about closures, not thefts); Q279 Manchester and Long Lartin inspections (demand inside prison).
- Thin: Q278 (weak on recent cases such as LockBit, Colonial Pipeline, Scattered Spider), Q280 (about 8 events), Q268 (half USA or EU), O241, O244, O248 (three countries each).

## Round 21 (2027-01-01): situations 281-294, R. Fraud, scams and white-collar crime
- 135 reasons, 197 cases, 83 unverified lead entries moved to _meta.json. 294 of 328 built; domain R complete. Causes and how people were caught only, no methods.
- Top-ups: O241 +4 cases (JPN, CAN, BRA, GBR), O244 +4 (ZAF, DEU, USA; now has a band 4 reason), O248 +6 (PHL, IND, SVN, USA), Q268 +4 (JPN, CHN, GBR, USA), Q278 +7 (NLD, FIN, CRI, USA), Q280 +6 (NLD, ECU, ITA, GBR, ZAF); R292 +6 (NGA, KEN, BRA, ARG, DEU) before first publication.
- Spot-checks that matched: Lindberg sentence, Aimee Bock sentence, Credit Suisse Services plea, Christina Chapman sentence, Dentsu Supreme Court dismissal, Hayes and Palombo quashed convictions.
- Brought up to date: Evergrande founder life sentence (Aug 2026), Winia chairman four years on appeal (Nov 2026), Chen Zhi trial in China (July 2026, no verdict found), Martin Frankel plea and sentence, Garcia Luna conviction upheld (7 Dec 2026, Q280).
- Placement calls: R282 BurnLounge in band 4, Neora in band 5; R284 Tembisa in band 4 on interim investigator findings (no court ruling), Kaiser in band 5; R285 Wirecard in band 5 (no verdict yet); R287 LIBOR in band 3 with the quashed convictions stated, Texas influencers and Jane Street in band 5; R288 Trump Foundation in band 4 (admissions and a judge's finding), Cancer Fund in band 5, Fashion for Relief in band 4 on charity misconduct with Campbell's ban quashed and named 'entirely honest'; R290 two South African contracts in band 4 on tribunal rulings; R291 Coles in band 2 (liability not decided); R294 Boeing in band 4 on the 2021 agreement with the later dismissal stated, GSK motive and DuPont in band 5.
- Left out: R282 Herbalife China bribery and O241 Polish veto (not a why for the question); Q268 Reading nitazene dealer (source page is mainly about unrelated child abuse offences, unsuitable for young readers).
- Recheck soon: Wirecard verdict due 14 January 2027 (R285-r9); South Africa's Madlanga Commission final report due by 25 January 2027 (Q280); Coles appeal (R291); Duque and Lao trial (R290).
- Thin: R293 and R294 (four countries, R294 leans on one 2009 US testimony for three reasons), R288 (four countries), R283 (no band 5), R282 (half USA).

## Round 22 (2027-01-01): situations 295-312, S. International
- 177 reasons, 271 cases, 135 unverified lead entries moved to _meta.json. 312 of 328 built; domain S complete. Same standard applied to all governments; each government's stated reason is given next to critics' claims.
- Top-ups: R293 +6 cases, 3 new reasons (GBR, AUS, IND, USA); R294 +5 cases, 4 new reasons (IND, DEU, JPN); R288 +9 cases, 3 new reasons (FRA, IDN, ISR, IRL, CAN, SGP, CHN). Gaps filled before first publication: S300 (Brazil tariffs and the Bolsonaro case), S306 (election politics, Belarus), S308 (African bloc, Pacific, China aid, Yemen).
- Spot-checks that matched: ICC sanctions ruling (Dec 2026), Latvia v Aven and Fridman (17 Dec 2026), Commission v. Malta, Portillo plea, Lu Jianwang conviction (verdict only; a Swedish TV page reports the 30-year maximum as the sentence, which the Justice Department page does not support), UK-India agreement, IMF Mozambique visit, City Harvest final appeal (added).
- Placement calls: S298 Fridman and Aven in band 1 (court review), ICC order in band 4 for the part ruled unconstitutional, Gertler in band 5; S301 Western Sahara in band 4, Qatargate in band 5; S302 Pergau in band 4, pocket rescission in band 5; S304 Malta, Cyprus inquiry and Sambi in band 4, Cyprus trial in band 5 with the acquittals stated; S305 and S311 Donetsk and Luhansk in band 4 on the General Assembly resolution (worded as not a court); S306 Bil'in route ruling and Hungary fine in band 4; S307 South Africa's ICC notice in band 4; S309 Rio 2016 in band 5 (convictions annulled); S310 Eritrea tax methods in band 4 on a Swedish court ruling; S312 Charles Taylor in band 4, Wagner and Iran-China barter in band 5.
- Left out as not a why (cases verified): S295 COSCO Chancay court cases (about oversight, not why the port was bought); S309 Maracana kickbacks (do not show why Brazil bid).
- Recheck soon: UNIFIL drawdown during 2027 (S311); Haiti force mandate to 31 March 2027 (S311); Italy-Albania final EU ruling (S306); Cyprus acquittal appeal (S304); Ecuador Coca Codo Sinclair appeal (possible band 4 for S297).
- Thin: S297 (five countries, no band 4), S308 (no Latin American vote of its own, no band 4), S296 (influence and image reasons rest on US and campaign-group critics of Saudi Arabia), S311 (8 reasons), S300 (six places).

## Round 23 (2027-01-02): situations 313-328, T. Nonprofits, religion, universities and philanthropy
- 145 reasons, 229 cases. All 328 situations built. Same neutral tone for every faith, university and political side.
- Top-ups: S297 (Kenya, Belarus, Pakistan, and Ecuador's dam bribery case as its first band 4), S308 (India, Brazil, Iraq for the G77, Argentina; new reason on a new leader picking different allies). Before first publication: T315, T325, T326, T327 widened.
- Opened and matched: Fai plea, Han Hak-ja appeal sentence (24 Dec 2026), Vedanta University ruling, Victor Rivera sentence, Pottstown Hospital ruling, 568 case appeal. Opened and added: Kids Company High Court ruling (2021) clearing the directors, Coca Codo Sinclair convictions.
- Placement calls: T313 Trump Foundation in band 4 (court-ordered outcome; shows use, not why it was set up), Yayasan Akalbudi in band 5; T314 Viralam in band 4 (civil tax ruling, donor-directed account); T316 Tokyo 2020 bribery in band 4 (an event, not a building); T318 Walsh and Greenwood in band 4 (universities were the victims); T319 Vatican property in band 5 (mistrial), Ensign Peak in band 5; T320 Italy property tax in band 4, Brazil 2022 act in band 5; T321 Life Esidimeni in band 4; T326 Branch Ministries in band 4, Jakarta and Ayodhya rallies in band 3; T328 568 case in band 5.
- Left out as not a why (cases verified): T317 Mama Ngina University school land (how land moved, not why a university wants it); T320 fake church tax cases, US (not why governments exempt religion).
- Recheck: 568 case (trial had been set for 4 Nov 2026; no result found), Han Hak-ja at the Supreme Court, Vatican retrial, Moreno appeal, Ukraine church case, Bridge appeal in Uganda.
- Thin: T322 (no band 4, half US), T325 (10 of 19 cases US), T317 (9 of 13 US), T314 (half US), T326 (no case found from Europe except Ukraine).

## Round 24 (2027-01-02, done): outside recheck of domains A to G
- A and B done (518 examples, 17 packets, fresh agents). 406 ok, 112 fixed, 0 unsupported, 0 unreadable. Every change: project file why-search-audit/round-24-changes-A-B.md.
- Common faults: settlements with no admission shown as band 4; one figure or quote tied to the wrong thing; proposals or plans written as done; the council marked as 'judicial' when the High Court heard the case.
- Calls made: A008-r5 (plate readers) moved to band 4 on an audit and a court ruling; B028-r8 (Ukraine farmland) to band 5 because a new hearing was ordered; B034-r8 and B035-r8 to band 4 because both examples ended in convictions or an inquiry finding. Empty bands after this: A002, A005, B020 no band 4; A008 no band 3; B035 no band 5.
- Coordinates: all A-G places compared with the gazetteer by distance; no wrong points found.
- Method files: /mnt/project-files/why-search-audit/ (instructions, packets source rows.json, verdicts).
- C and D done (396 examples). Change table: why-search-audit/round-24-changes-C-D.md. Calls: Wal-Mart Jonquiere to band 5 (court found a working-conditions breach, not an anti-union motive); Ikea France, Toyota, Entain, Signal and the UK construction blacklist to band 4 (court, regulator or admission); PetSmart training debt kept in band 3 for the repayment clause. Empty after this: 37 no band 3; 46 and 51 no band 4.
- E, F and G done (592 examples). 482 ok, 110 fixed, 0 unsupported. Change table: why-search-audit/round-24-changes-E-G.md. Calls: settlements with no admission moved to band 5 (ValueAct, Satyam, SPAC Digital World, Providence, Navient, Epic Games, Facebook 2011, Devumi New York, Amazon Alexa, GM, Genshin Impact and others); SEC orders are always band 5 unless admitted; CFPB orders that state findings stay band 4 (Encore, Portfolio Recovery). Hollinger and Wonga to band 4 (court ruling, regulator finding); GAO prepackaged news and Bundeskartellamt/Facebook to band 4; Meta/Giphy to band 3 (merger blocked, no law broken). Empty after this: 74, 76, 77, 103, 114 no band 4; 107 no band 3.
- Round 24 totals: 1,506 examples, 1,235 ok, 271 fixed, 0 unsupported, one duplicate removed (Telefonica in C052).
- Still to check: Andrew Left's sentence (was due 31 August 2026, no report found); Genshin Impact developer court approval; Nexon ruling 17 February 2027.
