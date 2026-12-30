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
replacements, and stops if any one of them no longer matches. `basemaps.js` and `plate.webp`
are read from `../secret-society-src`, so there is one copy of each. Design changes made to the
Infiltration Map's shell therefore carry over here on the next `make_template.py` run.

## Data (data/)
- `cases.json`: the groups. Written by `research/assemble.py`; edit the region files in
  `research/`, not this file. Fields as on the Infiltration Map, with `inf` meaning the tie
  (family, crony, party, clan, sect, security, circle), `bk` where the group sits, `y` the year
  it took hold, `int` how much of the state it holds, `tags` the patterns it belongs to,
  `inside` the "Put simply" line, `undone` the "Where it stands" note.
- `patterns.json`: each pattern lists `tags`; a group is in a pattern if it carries one of them.
  `root: true` puts a pattern under "Past".
- `bts.json`: country accounts. 25 written so far, for the countries with several groups or one
  very large one. The other countries show their scores and groups only.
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

## Not done in the first round
- No live wire. The shell's wire box is hidden; `harvest_wire.py` on the Infiltration Map is
  the model if one is wanted.
- No organisations layer, backers or channels. The diamonds are the groups themselves.
- No worldwide-share percentages on the filter chips: nobody has measured the field by type,
  and the owner's rule is that such figures never come from the map's own sample.
- Coverage is the large national groups. Candidates held back for want of a checked source:
  Cameroon, Tanzania, Nigeria, Kenya, Ghana, Rwanda (Crystal Ventures), Ethiopia (EFFORT/METEC),
  Djibouti, Senegal, Serbia, Bosnia, Bulgaria, Romania, Czech Republic (Agrofert), Germany
  (Bavaria's 2013 relatives affair), Singapore, Vietnam, Mongolia, Kyrgyzstan, Israel, Jordan,
  Oman, Palestine, Canada, Peru, Dominican Republic, Jamaica, Fiji, and the western Libyan
  (Dbeibah) government, which the Libya account mentions without a record of its own.

## Owner's standing preferences (same as the Infiltration Map)
Strict no fabrication with sources; plain prose for novices, no purple prose or punchline
sentences, show not tell; no orange, yellow or neon; earthy muted palettes; sleek markers
matched to each basemap; no editorial filtering on the owner's behalf; what a reader sees
describes the map, not how it was made; nothing public carries the owner's name or machine
details; push updates straight to the repo.

## Commit routine
Add `government-gangs-src` and `government_gangs.html`, commit as Claude <noreply@anthropic.com>,
`git fetch && git rebase origin/main && git push` (the wire Actions commit often).
