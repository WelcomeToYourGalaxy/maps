# legislative_bodies.html — Every Seat, Every Office

Live page: https://welcometoyourgalaxy.github.io/maps/legislative_bodies.html

A directory map to go with the story map `legislature.html` (The Vote Comes Last). The story map explains how the
parts of a legislature work on one another; this map shows which bodies exist in each country, who sits in them and
who heads them. The lawmakers alone are also on the Global Legislative Accountability Map (repository
`legislative-map`); this map takes its member files and adds everything else.

## What is on it
- Points: houses of national legislatures, legislatures of territories, committees, party groups and caucuses,
  audit offices, ombudsmen, election commissions, anti-corruption agencies, constitutional and supreme courts,
  libraries and research or budget offices, ethics offices, assemblies above the country, state and provincial
  legislatures, and (switched off at the start, read from a separate file) local councils.
- People, listed in each country's card and found by the search box, not drawn: heads of state and government,
  presiding officers, clerks, deputies, floor leaders, whips, committee officers, and every sitting member with a party.
- Shading: one house or two, people per seat, seats, staff per seat, standing committees, share of seats with a name.
- The page shell is the Infiltration Map's: the same five basemaps, globe or flat map, stars, Whole world button,
  boxes that pull up. The stylesheet is read from `../government-gangs-src/app_template.html` and the basemaps from
  `../secret-society-src/basemaps.js` at build time, so design changes there carry over on the next build.

## Files
- `legislative_bodies.html` (repo root): the page, with every point and the per-country summary inside it.
- `legislative-bodies/<ISO3>.json` (repo root): one file per country, read when a country is opened: houses in full,
  officers, members, parties.
- `legislative-bodies/councils.json`: the local councils. `legislative-bodies/people.json`: the name index for search.

## Rebuild
    python3 -I tools/fetch_parline.py RAW            # IPU Parline: chambers, specialised bodies, parliaments
    python3 tools/fetch_wikidata.py RAW              # Wikidata: one file per kind of body
    python3 tools/fetch_wikidata_extra.py RAW        # countries, places, bodies found by name
    (RAW/wd_classes_excluded.json: the classes under legislative term, former entity, historical, event and
     election; the query is at the top of the notes below)
    python3 -I prep_parline.py RAW                   # -> data/parline.json
    python3 -I assemble.py RAW OFFICIALS_DIR         # -> data/world.json and ../legislative-bodies/
    python3 make_plate.py                            # only when the Infiltration Map's plate changes
    python3 build.py                                 # -> ../legislative_bodies.html

`OFFICIALS_DIR` is the `officials/` folder of the `legislative-map` repository. RAW is about 80 MB and is not kept
in the repository. Wikidata's query service times out on the class search if several classes are asked for at once,
so `fetch_wikidata.py` asks for one class at a time and then reads properties 250 items at a time. The QLever mirror
is faster but allows ten minutes of query time an hour.

`wd_classes_excluded.json` is `{"term": [...], "former": [...], "hist": [...], "event": [...], "election": [...]}`,
each the result of `SELECT DISTINCT ?c WHERE { ?c wdt:P279* wd:<root> }` for Q15238777, Q15893266, Q3024240,
Q1656682 and Q40231.

## Rules the data follows
- Nothing typed in by hand. Every body links to its Wikidata item or its Parline code.
- A head is shown only where Parline names one. Wikidata's chair and office-holder statements seldom carry an end
  date (the Senate Energy Committee still listed a senator who left in 2025), so `assemble.py` blanks them.
- Officers from `../holders/` are kept only if the post's title names a legislature, a committee of one, a whip or a
  floor leader. Of the 752 kept, 668 are in Spain's parliament; the source carries no other parliament's committee
  posts in full.
- Watchdog bodies come from Wikidata by class, plus a name search for audit, ombudsman, budget and ethics offices
  (which have no dependable class). Laws, court cases, posts, internal audit units of armies and police, and NGOs are
  filtered out by class and by name; the list was not read one by one.
- Left out and counted on the Method page: legislatures with no level recorded, committees and groups with no
  country, items with no name in nine languages, bodies with no location (listed, no point).

## Not done
- Committees for most parliaments. Parline gives a count (4,246 standing committees) and names only those on seven
  subjects. A per-parliament harvest of committee pages would close this.
- Local councils outside the countries Wikidata volunteers covered. `../muni/` and `../world_lowest.topojson`
  (How To Reach Them) hold far more local bodies and could feed this layer.
- Subnational members and officers.
- The tests here ran the page in headless Chrome on all five basemaps, globe and flat, with country cards, search,
  the council layer and the shading.

## Commit routine
Add `legislative-bodies-src`, `legislative-bodies` and `legislative_bodies.html`, commit as
Claude <noreply@anthropic.com>, and push to main.
