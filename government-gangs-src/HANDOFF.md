# Government Gangs — handoff

Live page: https://welcometoyourgalaxy.github.io/maps/government_gangs.html
Build output: `government_gangs.html` (repo root). Sources: `government-gangs-src/`.

## What the map is
A MapLibre globe, built on the Infiltration Map's page shell, of groups nested inside
governments: people bound by family, friendship, party, clan, sect, military service or shared
schooling who hold public posts together and use them for the group. It covers nepotism,
cronyism, patronage and clientelism, lawful or not, and collective holdings of the state by
officer corps and by sectarian or regional blocs. It is a present-tense map: a group is in if it
holds its posts today, or has lost them but left fortunes, appointees, debts or habits.

It differs from the Infiltration Map in one respect: no outside party is required. A record that
fails the Infiltration Map's test because nobody from outside got in (Moritomo, Kake, a
minister's relatives winning a contract) belongs here.

## The test for a record
Three things from a source: who the members are and what ties them; which posts, contracts or
funds they hold; and either how they came by them (a relative's appointment, a rule changed to
fit, a party committee) or what was done with them for the group. Not here: a single bribe from
an outsider; a politician who merely has a well-known relative; an allegation with no named
source.

## Build
    python3 make_template.py   # only when ../secret-society-src/app_template.html changed
    python3 build.py           # writes ../government_gangs.html

`make_template.py` derives `app_template.html` from the Infiltration Map's shell by exact
replacements, and stops if any one of them no longer matches. `basemaps.js`
is read from `../secret-society-src`, so there is one copy; the Atlas plate is this map's own. Design changes made to the
Infiltration Map's shell therefore carry over here on the next `make_template.py` run.

## Data (data/)
- `cases.json`: the groups. Written by `research/assemble.py`; edit the region files in
  `research/`, not this file. Fields as on the Infiltration Map, with `inf` meaning the tie
  (family, crony, party, clan, sect, security, circle), `bk` where the group sits, `y` the year
  it took hold, `int` how much of the state it holds, `tags` the patterns it belongs to,
  `inside` the "Put simply" line, `undone` the "Where it stands" note.
- `patterns.json`: each pattern lists `tags`; a group is in a pattern if it carries one of them.
  `root: true` puts a pattern under "Past".
- `bts.json`: country accounts, one for every country with a group.
- `global_summary.json`: the top-centre writeup. `{braces}` are filled in `build.py`.
- `hypotheses.json`: the "Potential" list. Forecasts, not records.
- `vdem.json`: the shading. V-Dem v16, values for 2025, rescaled 0-10 with 10 worst:
  Neopatrimonial Rule Index, Clientelism Index, Regime Corruption Index, and appointment
  criteria in the state administration (inverted). Extracted from `vdem.RData` in the
  vdeminstitute/vdemdata GitHub repository. 22 small states V-Dem does not score are unshaded.
- `glossary.json`, `iso3.json`.

## What was checked, and what was not
`research/check_status.json` lists, by title, the records whose every `v`/`v2` check matched the
text of the cited article, and those with at least one check that could not be run. The second
list is there because Wikipedia throttled the build machine, not because a check failed: no
record is on the map with a check that ran and did not match. Run `research/fetch.py` for the
missing article titles (see `research/README.md`), then `research/assemble.py`, and fix or drop
anything that then fails. Until that is done, the unchecked records rest on the primary source
named in their `cite`.

Events after mid-2026 were checked where they decide a record's status: Orbán's defeat (April
2026), Maduro's capture (January 2026), Bangladesh's election (February 2026), Gibran's
resignation as Indonesia's vice-president (November 2026), Sonexay's move to the National
Assembly (October 2026), Le Pen's appeal, Kim Keon-hee's sentence, Porras leaving office.

## Scope, as the owner restated it (30 December 2026)
Not a map of corruption cases. It is about nesting inside government that is not infiltration from
outside: cronyism, nepotism, clientelism, patronage and the like, lawful or not. A case may also be
a corruption case, but that is never why it is here. The map is to hold 100% of the major examples
worldwide and to say so.

## Second round (30 December 2026)
- 55 records added (157 in 113 countries). They are in `research/c2_*.py`. The build machine could
  not reach Wikipedia, so they were not regex-checked: each was read against the page in its `url`
  on the date in its `vr` field, and `check_status.json` lists them under `read`. Jordan rests on
  its constitution only and sits under `unchecked` with the 37 from round one.
- `data/coverage.json`: nine published lists (Wikipedia's Nepotism, Family dictatorship, Political
  machine, Patronage, Crony capitalism, Spoils system, Neopatrimonialism, Cronyism, Clientelism),
  each item tied to a record by country and a piece of its title. `build.py` fails loudly on stderr
  if an item's record goes missing. `new: 1` marks items added after the list was first checked, so
  the page can give both the share now (70 of 70) and the share at first check (44 of 70). To claim
  more, add more lists here; never raise the figure any other way.
- `data/orgs.json`: organisations (circles) and lines. Each names the record it belongs to by the
  start of its title and may say nothing that record does not. Cite and link are taken from the record.
- `data/field_estimate.json`: the percentages on the filter chips. An estimate with ranges, not
  from the map's sample; the reasoning is in `about.py`.
- `harvest_wire.py` and `.github/workflows/government-gangs-wire.yml`: the live wire, every six
  hours, writing `government_gangs_wire.json` at the repo root through `tools/live.py` like the
  other wires. The gate could not be run against live feeds from the build machine.
- `data/bts.json` now has an account for every country with a group.

## Round 3 (30 December 2026)
- 14 records added in `research/c3_round.py` (171 in 117 countries), each read against its source.
- International level: records with `bk="intl"` are drawn at the seat of the body (Washington,
  Brussels, Strasbourg, London, Copenhagen). The 'International level' button sits under the global
  summary; its text and the body names for the chips are in `data/intl.json`. The button's card can
  filter the map to those groups alone.
- The Atlas plate is now this map's own: `make_plate.py` repaints the cartouche of the Infiltration
  Map's plate and letters it 'Government Gangs', writing `plate.webp` here, which `build.py` reads.
  Re-run it if the Infiltration Map's plate changes.
- The 'On the map' box narrows to its heading when minimised (`#legBox.min`).
- International candidates looked for and not confirmed from a source that could be read: the African
  Development Bank president's 2020 whistleblower complaint, the African Union Commission staff memo
  of 2018 on appointments, the custom that gives each permanent member of the Security Council a
  UN under-secretary post, FIFA and the Olympic movement, Interpol's presidency.

## Round 4 (30 December 2026)
- 11 records added in `research/c4_round.py` (182 in 126 countries): FIFA (international, Zurich),
  the US Schedule Policy/Career reclassification, Moldova, Panama, Iran's officials' children,
  Latvia, Ireland, Eritrea, Botswana, Israel, Gambia.
- Looked for and still not confirmed: Tanzania (the president's daughter is an MP; her husband's
  cabinet post was not on a page that could be read), Kosovo 'Pronto', Croatia, the African
  Development Bank complaint (not on the president's page).

## Round 5 (30 December 2026)
- 11 records added in `research/c5_round.py` (193 in 127 countries), all regional or family groups:
  Greece (Mitsotakis), Kenya (Kenyatta), Colombia (Char), Argentina (Kirchners in Santa Cruz), Nigeria
  (Saraki in Kwara), St Vincent (Gonsalves), and five Indian states (Punjab, Telangana, Karnataka,
  Jammu and Kashmir, Maharashtra).
- Not found on a readable page: Antigua's Bird family (three prime ministers), which belongs here.

## Round 6 (30 December 2026)
- 26 of the 38 unchecked first-round records were read against a page and are now `read`
  (`vr` added in the `c_*.py` files). 'Read' here means the record's main claims were confirmed on
  the page; finer details rest on the cited primary source. Four were corrected: the Marcos record
  (Romualdez arrested September 2026), the Yoon record (his wife's later sentences), Suharto
  (never stood criminal trial), the Biden pardons (final hours, not minutes).
- 12 remain unchecked because no page for them could be reached: Colombia (Merlano testimony),
  Spain (Andalusia job-loss aid), Austria (state holding job), Brazil (secret budget), DR Congo
  (bank), Honduras (family posts), Iraq (party shares), Italy (broadcaster), Jordan, Montenegro,
  Mozambique (hidden loans), Papua New Guinea (wantok).

## Round 7 (30 December 2026)
- 8 records added in `research/c7_round.py` (201 in 129 countries): Antigua (Bird), Tanzania
  (president's son-in-law and daughter), the Philippines (Ampatuan, Singson), Brazil (Barbalho in
  Pará, Magalhães in Bahia), Malaysia (Mahathir's son in Kedah), Lebanon (Hariri).
- Read but not written because the family tie was not on the page: Mexico's Monreal brothers
  (Zacatecas) and Moreira brothers (Coahuila), Suriname (the president's wife on state boards).

## Round 8 (30 December 2026): second tier begins
- Owner asked for a second tier beyond the 201 first-tier groups. Second-tier records carry
  `tier=2` (file `research/c8_tier2.py` onward) and their cards say 'second tier'. They are single
  appointments, ministers' and aides' circles, state- and province-level families, and past cases
  whose effect is still felt. First batch: 12 records (213 in 129 countries).
- The live wire box narrows to its heading when minimised (`#wire.min`).
- Second-tier candidates not yet written: Mexico's Moreira brothers (Coahuila), Chile (Caval),
  Germany (Graichen), Colombia (the president's son), Austria (Casinos/Sidlo), Italy (Rome's
  transport-company hiring), Suriname, plus state-level families in the US, Brazil, Mexico,
  Indonesia, Nigeria, India and the Philippines.

## Round 9 (30 December 2026)
- Second-tier batch two, `research/c9_tier2.py`: 17 records (230 in 131 countries; 28 second tier).
  The Nehru–Gandhi family went in as first tier. Read and not written: Senegal (the president's
  brother; no page), West Bengal (page was a disambiguation), New Jersey's Menendez family (the
  son's seat is not the father's).
- The global summary was rewritten as a plain talk by pattern, with no counts or method notes; keep
  it that way. Pattern membership was audited record by record (40 tag changes).

## Round 10 (30 December 2026)
- Second-tier batch three, `research/c10_tier2.py`: 17 records (247 in 132 countries; 45 second tier).
  Read and not written (page too thin or did not support the tie): Nigeria (Buhari's nephew), Serbia
  (the president's brother), Cuba (Raúl Castro's son), Rwanda (Kagame's children), UK (Dido Harding;
  the court rejected the connections claim).

## Round 11 (30 December 2026)
- Second-tier batch four, `research/c11_tier2.py`: 20 records (Mojtaba Khamenei is first tier).
  Read and not written (page did not support the tie, or the first tier already covers it): Franck Biya,
  Nabih Berri, Jyotiraditya Scindia, Min Aung Hlaing's children.
- Nóos record: the start year 2004 is not on the page read; check it.

## Round 12 (30 December 2026)
- Second-tier batch five, `research/c12_tier2.py`: 14 records.
  Read and not written: Simón Gaviria (page gave no party post), Daley family (the Chicago record covers it),
  Tarique Rahman, Mutharika, Jugnauth, Gayoom, Sirleaf, Michel (first-tier records already cover them).
  Pages not found: 'Papandreou family', 'Caso Caval'.
- The first-tier Bangladesh record should be checked against Tarique Rahman becoming prime minister on 17 February 2026.

## Round 13 (30 December 2026)
- Second-tier batch six, `research/c13_tier2.py`: 14 records.
  Read and not written (the page did not carry the family or circle claim): Pedro Castillo, Chan Santokhi,
  Félix Tshisekedi, Silvio Berlusconi, Álvaro Uribe's sons.
- The first-tier Bangladesh record was checked and already has Tarique Rahman's premiership.

## Round 14 (30 December 2026)
- Second-tier batch seven, `research/c14_tier2.py`: 13 records. Chile is a new country.
  Read and not written (the page did not carry the family or patronage claim): Jean-Noël Guérini,
  Mintimer Shaimiev, Murtaza Rakhimov, Syahrul Yasin Limpo, Abbas El Fassi, Alberto João Jardim, Cid Gomes.
  Page not found: 'Carlos Fabra'. Already on the map: Karamanlis, Nguyễn Tấn Dũng's son, Azeb Mesfin.

## Round 15 (30 December 2026)
- Second-tier batch eight, `research/c15_tier2.py`: 16 records. Taiwan and Guinea are new countries.
  Not written: Tasila Lungu (page shows only her seats), Kim Hyun-chul (page is a disambiguation list),
  TAIF (page not found). Already on the map: Kaczyński, Papandreou, Guebuza, Cilia Flores, Bahrain's prime minister.

## Round 16 (30 December 2026)
- Second-tier batch nine, `research/c16_tier2.py`: 21 records. Namibia and Bolivia are new countries.
  Pages not found: 'Kim Hong-gul', 'Preecha Chan-o-cha'. Already on the map: Rafsanjani, Gemayel.
- Puerto Rico is filed under United States (no separate country key).

## Round 17 (30 December 2026)
- Second-tier batch ten, `research/c17_tier2.py`: 18 records. Cyprus, Benin and Mauritania are new countries.
  Not written: Jeff Radebe and Beppe Fenech Adami (pages too thin). Page not found: 'Jimmy Akena'.
  Already on the map: Haughey, Fukuda, Bobby Nasution, Dushyant Singh, Frangieh, Arévalo, Maia.

## Audit of 30 December 2026 (after round 17)
- The owner said many groups were incidental and that the map should hold the big nests. They also said
  many 'Put simply' lines lacked a so-what.
- `research/audit.py` now holds both fixes. `DROP` lists 71 titles left off the map (single appointments,
  one-off contracts, a seat or office inherited once with nothing else attached). `INSIDE` holds 50 rewritten
  'Put simply' lines. `assemble.py` applies both, so the source modules are unchanged and a dropped group can
  be restored by deleting its title from `DROP`.
- Bar for new groups from now on: a family, circle or party that holds several posts at once, or controls an
  institution, a region or a sector, or kept power through a conviction or a term limit. A lone inherited seat
  or a single favour is not enough.
- Every 'Put simply' line must say what the arrangement let the group do or what it cost the public. A line
  that only restates the title is not acceptable.
- Country accounts for Uruguay, Costa Rica, Namibia, Bolivia and Cyprus were removed with their only groups.

## Second audit, 31 December 2026: consequences
- The owner said cases that are objected to mainly as a precaution, with few real consequences, detract from
  the map. A further 47 groups went into `DROP` in `research/audit.py` (118 in all; 245 remain in 128 countries).
  These were families and appointments where the record showed posts held and nothing lost: no conviction,
  no money gone, no institution bent, no protest or fall of a government.
- Bar from now on, in addition to the first audit: the source must record a concrete consequence, such as
  public money lost, people harmed, a court or regulator captured, a conviction, sanctions, or a government
  brought down. A conflict of interest or a rule against relatives is not enough by itself.
- Knock-on edits: nine country accounts removed (Belgium, Portugal, Vietnam, Ireland, Botswana, St Vincent,
  Tanzania, Ecuador, Benin); the PKR organisation removed; the international section lost the two European
  Commission cases and the Commonwealth case; four items taken out of the published-list comparison, each
  named in that list's 'left out' note.

## Round 18 (31 December 2026)
- Four groups, each with a recorded consequence: the Gupta family and the Zumas (tier 1), Ravalomanana and
  Tiko, Sasikala and her relatives, Janardhana Reddy of Ballari (tier 2). 249 groups in 129 countries.
- Checked and already on the map under other spellings: Saleh (Yemen), Bakiyev (Kyrgyzstan), Jammeh (Gambia).
- Not taken: Bo Xilai, Montesinos (not read this round).

## Third audit, 31 December 2026: nests, not incidents
- The owner corrected the test used in the second audit. The question is not whether a case had a consequence.
  It is whether the record describes a nest (a family, circle or party that sits inside government over time)
  or a one-time incident (a narrow occurrence with no momentum or lasting effect). 'This map is a map of the
  nests, not incidents.' An incident may be mentioned inside the record of the nest it belongs to, never alone.
- All 367 records were re-judged. 53 nests removed earlier were restored (the lasting families and party
  dynasties). 8 incidents still on the map were removed: the Sri Lanka bond sale, the Moritomo land sale,
  presidential pardons of relatives, the UN agency loans, the Polish oil company chief, the Malaysian schools
  contract, the Spanish king's son-in-law, and the South Sudan vice-presidency. `DROP` now lists 73 titles.
- Round 18's four groups stay. Totals: 294 groups in 139 countries. The international section has three cases.
- Still out as single acts: both European Commission appointments, the Commonwealth contract, the Indonesian
  president's nephew, the Mexican president's son, and the first audit's lone successions and one-off deals.

## Round 19 (31 December 2026)
- Four regional nests: the Moreira brothers (Coahuila), the Ferreira Gomes family (Ceará), the Juárez couple
  (Santiago del Estero), the Sapags and their party (Neuquén). 298 groups in 139 countries.
- Read but not written, because the pages fetched did not support a nest: Carlos Fabra of Castellón (only the
  airport page loaded), the Shaimiev family of Tatarstan (the page names no relatives or holdings).
- The Juárez record rests on a short passage; his intermediate terms and the reasons for the 2004 removal
  were not on the page read and are not stated.

## Round 20 (31 December 2026)
- Three nests: Montesinos's network (Peru), the Scindia family (India), Jardim's Madeira (Portugal).
  301 groups in 139 countries.
- Read and not written: Mufti family of Jammu and Kashmir (father and daughter only), Syahrul Yasin Limpo
  (page names no relatives in office), Abbas El Fassi (page names no relatives). The Limpo and El Fassi
  families need a source that lists the relatives.
- Owner asked how many rounds are left. Answer given: about six to eight more at this size, roughly 30 to 40
  nests, most of them regional families that need better sources than the English Wikipedia page of one member.

## Round 21 (31 December 2026)
- Four nests: Berlusconi (Italy), the Mara family (Fiji, a new country), the Daley family (Chicago; the
  machine itself was already mapped), the Gemayel family (Lebanon). 305 groups in 140 countries.
- Read and not written: Félix Tshisekedi (page names no relatives in posts). Shaimiev family pages not found.

## Round 22 (31 December 2026)
- Four nests: the Khunpluems (Chonburi), the Saadis (Catamarca), the Remullas (Cavite), the Hakims (Iraq).
  309 groups in 140 countries.
- Read and not written: the Menem family (the page read names the brother and nephew but gives no offices
  for them and nothing on the Yoma in-laws; needs another source).

## Round 23 (31 December 2026)
- Four nests: Bozizé's relatives (Central African Republic, a new country), the Garcias of Cebu, the
  Arraes and Campos family (Pernambuco), the Santos family (Colombia). 313 groups in 141 countries.
- Read and not written: the El Fassi family again (Nizar Baraka's page gives only his grandfather);
  'Adeleke family' page not found.

## Round 24 (31 December 2026)
- Three nests in international sports bodies (bk='intl', added to `intl.json`): the Diacks at world
  athletics (tier 1, Monaco), Havelange and Teixeira (Rio de Janeiro), Jack Warner and family (Port of Spain).
  One province: the Zamora couple, Santiago del Estero. 317 groups in 143 countries; six international cases.
- Read and not written: the Samaranch father and son at the IOC (two people, no group around them on the
  page), Yury Chaika's sons (the page gives no detail of the 2015 allegations).
- That the athletics federation sits in Monaco is from general knowledge, not from the page read.
- Havelange's own dates as FIFA president were not on the page read and are not stated.

## Round 25 (31 December 2026)
- Three nests: Cilia Flores's relatives (Venezuela), the Al-Sabah family at the Olympic Council of Asia
  (international, drawn in Kuwait City), the Yunes family (Veracruz). 320 groups in 143 countries; seven
  international cases.
- Read and not written: César Acuña of Peru (party and universities but no relatives named), Musa Aman of
  Sabah (charges withdrawn; the page gives no offices for his relatives).

## Round 26 (31 December 2026)
- Four nests: the Collor de Mello family (Alagoas), the Romeros (Salta), the Hatoyamas (Japan), and
  N. Srinivasan's family in Indian and world cricket (bk='intl', drawn in Chennai). 324 groups in 143
  countries; eight international cases.
- Read and not written: Omar al-Bashir's brothers (the first 100,000 characters of the page do not mention
  them); 'Osmeña family' page not found.

## Round 27 (31 December 2026)
- Four nests: the Menems (La Rioja; two pages read), the Villafuertes (Camarines Sur), the Karamis
  (Tripoli), Ershad's family and the Jatiya Party (Bangladesh). 328 groups in 143 countries.
- Read and not written: Issa Hayatou (29 years at African football, brother a prime minister, but no
  group shown), Oluremi Tinubu (the page gives no posts for other relatives).
- The candidate list from memory is now nearly used up. Next sources to try: Wikipedia's national lists of
  political families, read one country at a time, and the handoff's older 'not yet written' names.

## 31 December 2026: 'Put simply' removed, write-ups refreshed, list of groups added
- Owner: 'get rid of the put simplys.' The cards no longer show the line and `build.py` no longer ships the
  `inside` field. The field stays in the source records and in `research/audit.py`; do not bring it back.
- New button 'All groups' beside 'About this map'. It opens the About page at a list of every group by its
  `who` name under its country; a click opens the card. The list is built in `story.py`.
- About now says the map holds lasting groups, not single events, and points to the International level
  and the list. Method has the nest rule and the two tiers. The Global summary gained a paragraph on world
  sport and lost the line that international bodies mostly show the 'circle' form. `intl.json` was rewritten
  for its eight cases. After any round that changes the international cases, reread `intl.json`.

## Still to do
- Check the 12 remaining `unchecked` records (run `research/fetch.py` somewhere that can reach Wikipedia).
- Candidates not yet written for want of a checked source: Palestine (not in `iso3.json`), Fiji, Croatia, Kosovo (the 2016 'Pronto' recordings), Slovakia, Burundi, Spain (the prime minister's brother's trial),
  France (grands corps), Hong Kong.
- More lists for `coverage.json`: country chapters of the Bertelsmann Transformation Index and
  Freedom House 'Nations in Transit', and Wikipedia's national lists of political families.
- The browser test here ran every card and filter with no script error, but map tiles were blocked,
  so the circles and lines have not been seen drawn on the globe.

## Owner's standing preferences (same as the Infiltration Map)
Strict no fabrication with sources; plain prose for novices, no purple prose or punchline
sentences, show not tell; no orange, yellow or neon; earthy muted palettes; sleek markers
matched to each basemap; no editorial filtering on the owner's behalf; what a reader sees
describes the map, not how it was made; nothing public carries the owner's name or machine
details; push updates straight to the repo.

## Commit routine
Add `government-gangs-src` and `government_gangs.html`, commit as Claude <noreply@anthropic.com>,
`git fetch && git rebase origin/main && git push` (the wire Actions commit often).

## 31 December 2026: country accounts checked against the groups now mapped

All 143 accounts were read against the titles on and off the map. Changed: Argentina, Brazil (second-tier paragraphs merged, counts fixed), Colombia, Costa Rica, Ecuador, India, Iraq, Lebanon, Libya (repeated sentences removed), Philippines, Syria, Tanzania, Venezuela (mention of the removed Maduro son post taken out). "Added in the fifth/seventh round" wording removed, since accounts describe the map and not how it was made. The others needed no change.
