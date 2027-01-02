# required_by_law.html — Required by Law

**Since round 14 the map's entries are the 94 legal regimes in `regimes.txt`. Read "Round 14" at the end first; earlier sections describe layers that are now only the record.**

Source for round 7 (1 January 2027). The page is built on the shared story-map engine as it stands in `stock_market.html`.

Run from this folder:

    python3 prep.py ../        # world data for the slides  -> data/series.json
    python3 verify.py          # checks the menu against Wikidata and Oyez -> data/wiki.json
    python3 build.py ../ ../required_by_law.html

- `menu.py` — the twelve families of law, the kinds of instrument, the four tests, and the entry helper
- `inst_a.py` to `inst_f.py` — the menu: 292 legal instruments, each with what it does, the reason its makers gave and, for the 153 in red, the test that reason fails and the evidence. `inst_e.py` is round 3: entries added by the reach of their consequences worldwide
- `writeups_1.txt`, `writeups_2.txt`, `writeups_3.txt` — the account shown on each instrument's page, as prose; the what, why and fail fields in the `inst_` files are the working notes behind it
- `reach.txt` — the last paragraph of each instrument's page: how far it reaches beyond its own case or country. The number after the name grades it: 3 much of the world, 2 several countries or a world market, 1 mostly its own country, 0 little beyond itself (shown as 1)
- `places.py` — the building or town where each person is drawn; coordinates from Wikidata, or from OpenStreetMap where Wikidata has none
- `grey.py` — which of four kinds of grey each grey entry of rounds 1 and 2 is (a check on the red rules, a building block, a reason that stands, disputed)
- `who.py` — a short account of each named person, shown on that person's page
- `people.py` — more people tied to red entries (signers, sponsors, heads of government)
- `story.py` — parts, chapters, slides and the connecting line shown beside the story
- `orgs.py`, `records.py` — the organisations, drawn as small buildings and the documented records
- `pages.py` — the About and Method text, filled with counts by `build.py`
- `engine.py` — the changes made to the engine for this map
- `prep.py` — builds the world data series
- `verify.py` — existence of each Wikipedia article and coordinates of each place (Wikidata), votes in sixteen Supreme Court rulings (Oyez)
- `wp.py` — cached fetches; replies are kept in `cache/`, which is not committed
- `make_plate.py` — letters the Atlas plate's cartouche; run inside `data/` as `python3 ../make_plate.py plate0.webp`

What changed in round 2

- The map now starts from a menu of the whole field: twelve families of law, with the rules whose stated reasons fail a test marked in red and the rest listed without judgment. The button "The whole picture" opens it.
- Every entry gives the reason its makers gave. Red is decided by four tests: taken back, disproved, stretched, one-sided.
- People tied to the red entries are named on each card and listed under "The people".
- Each slide shades the world by a measure that bears on it. Sources are in the Method box and in `prep.py`.
- Each entry is one dot at its own place; entries that share a place share a dot. Bodies are drawn at their own addresses. Nothing is fanned out in a ring.
- The On the map box narrows when folded.

Data read on 30 December 2026

- Series reused from this repository's other story maps, read out of their pages: `police_corruption.html` (V-Dem access to justice, bribes to ministers, compliance with courts; World Justice Project sub-factor 2.3), `legislature.html` (V-Dem power by wealth), `real_estate.html` (Land Matrix), `offshore.html` (EU Tax Observatory profit shifting, Tax Justice Network secrecy score), `finance.html` (value of listed companies), `insurance.html` (out-of-pocket health spending), `intellectual_property.html` (UPOV membership)
- World Bank API: mineral rents, oil rents, safely managed drinking water, new business density; Doing Business 2020 (source 1): ease of shareholder suits, extent of director liability, insolvency recovery rate
- Our World in Data: prison population rate, cocoa bean production
- International Labour Organization, ILOSTAT: trade union density
- CIA World Factbook open-data mirror (github.com/factbook/factbook.json): the "Legal system" field of each country
- UNCTAD investment treaty and dispute files kept from the first build (`data/iia.json`, `data/isds.json`)
- Wikipedia: the vote on the UN Declaration on the Rights of Indigenous Peoples (`data/wikipedia_undrip.json`) and the table of laws on board seats for workers (`data/wikipedia_board_representation.json`)
- `data/cinzel.ttf` — Cinzel, SIL Open Font License


Round 3: the whole picture and the people open in one box in the middle of the map, with a page for each rule and each person and back and forward buttons; 84 entries added; grey entries say why they are grey; 194 people, each with an account of who they are.

Round 4: each instrument's page is now one written account with no headings or tags; the 194 people are drawn on the map at the place each worked from; twelve slides and two chapters added so that the story covers the instruments added in round 3; About and Method rewritten without repetition; the chapter and slide boxes keep clear of the How the Parts Connect box.

What changed in round 5

- The 28 red entries that named no one now name at least one person each (42 people added, 236 in all), with a rundown, a place and a mention in the account. Where no author is on record the head of government or agency in office is named and the page says so.
- Every coordinate that had been typed by hand was looked up again in Wikidata or OpenStreetMap.
- Corrected: the India-Mauritius treaty was signed in 1982; the European Commission dropped its pledge on banned pesticide exports in June 2026; South Africa left the Special 301 list in December 1999.
- The chapter's opening box sits about 26 pixels right of centre at 1440 px, just clear of How the Parts Connect.

What changed in round 6

- Every instrument's page now ends with what it has to do with the rest of the field (`reach.txt`), and the list shows the same as small bars.
- The map moves by itself to the place of the page that is open; the buttons for that and the line on where a figure stands are gone. The box of a single page fits its text and sits below the marked place.
- The whole picture and The people are at the top centre. Read aloud is shown only while the story is open.

What changed in round 7

- Seventeen entries with little effect beyond their own case or country were taken off and seventeen with worldwide reach put in (`inst_f.py`, `writeups_3.txt`). The ones taken off are kept whole in `set_aside.md`, with how to put them back.
- The articles for the new entries were opened by hand and added to `data/wiki.json`, because Wikidata could not be reached; `verify.py` has not been run over them.

What changed in round 8

- A filter by reach (three levels) in the list and in the On the map box; `RCH` in `engine.py`.
- 150 rules added so that every rule with worldwide reach that could be named is on the map: 442 entries, 256 of them with the highest grade. They are kept whole in `round8_a.txt` to `round8_d.txt` (account, reach, people, places); `round8.py` explains the format and loads them. New entries are easiest to add there.
- Their places and article titles were put into `data/wiki.json` by hand, as were the votes in Ohio v. American Express and Argus Leader. `verify.py` needs Wikipedia and Wikidata, and has not been run over them. It writes `data/wiki.json` afresh, so keep a copy first.

What changed in round 9

- The box of every page stands in the centre of the map, and the map moves so that its place shows just above the box (`PIC.focus` in `engine.py`).
- A page for each of the 196 countries: `countries_1.txt` to `countries_5.txt`, "@ Name" and then one paragraph on each line. The build stops if a country is missing. It opens from a click on the map, the third button at the top centre, the index, or the country under an entry's title. Written from knowledge; about twenty facts that change were looked up.
- Every entry has to be a legal instrument or a set of rules. Fourteen were renamed and recast around the instrument, and two without one (Labour transfer programmes in Xinjiang, Doing Business rankings) were moved to `set_aside.md` and replaced by the EU Forced Labour Regulation and the WTO Anti-Dumping Agreement.
- About 290 passages that only alluded to laws, treaties or cases now name them.

## Round 10 (2 January 2027)
- People: only those behind a rule still in force. `past.py` lists who is taken off the map, by entry ("*" means everyone in it); they stay named in the accounts.
- `borders.py`: all country borders drawn, the country under the pointer lit, and small areas without a code sent to the page that covers them.
- `frames_1.txt` to `frames_5.txt`: the opening paragraph of each country page, which gives the whole picture. `countries_*.txt` hold the particulars, with every general claim backed by a named law, case or person.
- `territories.txt`: 29 territories with law of their own, "@ Name | iso | region | lon,lat", opening paragraph, then particulars.

## Round 11 (2 January 2027)
- What a page says can be done: `grip_entries.txt` (closing paragraph of each entry), `grip_countries_1..5.txt` and `grip_territories.txt` (closing paragraph of each country and territory). The build stops if a page has none. Written mostly from knowledge; about twenty events of late 2026 were looked up.
- `round8_e.txt`: 23 rules found and read in other languages. Their own last paragraph does the work of `grip_entries.txt`.
- Basis for rules that stay in one country (one bar): it governs a whole field or the whole public of a country, or of a state or province with its own law; it settles a question every country has to settle; and it is the deciding rule on it there, one per question, with the rule that checks it. Six American entries failed this and are in `set_aside.md`.
- Bare figures in `countries_*.txt` and `frames_*.txt` say what they mean for the reader.
- The story's connections are off until the story plays. Place names and Country borders stand beside Flat map. On a phone the Basemap and On the map boxes start folded.
- The Method holds no process or history of changes; that belongs here.

## Round 12 (2 January 2027)
- Two tests for every entry, from the site's owner: it governs companies, or government activity broadly (not one corner such as policing), and is a main route worldwide; and it is in force, or a rule in force still rests on it. 122 entries failed and are whole in `set_aside.md` under "second pass". No entry has one bar any more; rules of one country are told in `countries_*.txt`.
- `today.txt`: for entries whose instrument ended, was replaced or is often got round, a paragraph on what of it is alive. It stands right after the account.
- `round8_f.txt`: government procurement and states of emergency. The H-2A visa (`round8_c.txt`) replaced the Bracero Agreement.
- The build skips names in `people.py`, `past.py`, `who.py` and `places.py` that belong to entries no longer on the map, so an entry can be put back by pasting its blocks.
- The filter shows only the levels of reach that exist.

## Round 13 (2 January 2027)

- `lessons.txt` holds the one final text of each rule's page and wins over every older layer (`writeups_*`, `reach.txt`, `today.txt`, `grip_*`). Edit a rule's page there.
- Teaching order for every text: what the rule is in plain words, the reason given, how it works and who pays, how that reason held up, how it spread, where it stands today, what can be done. Nothing may rest on something explained later, and a legal term or body is explained at its first mention on the page.
- Organisations are small buildings, so that only rules are dots. Legends say what the size of a dot counts: the rules made at that spot.
- People, organisations, countries, territories and slides were read through on the same terms. A country page is frame, then particulars (`countries_*`), then what can be done (`grip_*`).
- Each slide ends by saying what its map shows and what a high or low figure means for people.

## Round 14 (2 January 2027)

- The site's owner: the map shows the legal regimes that companies and governments rely on to put profit ahead of people and land, not single laws that do so. `regimes.txt` holds them, 94 in all (79 red, 15 grey). A single act, ruling or treaty is told inside the regime it belongs to and has no page of its own.
- Format of `regimes.txt`: `@ name | family | mark | reach | year`, then `= law` lines naming the single laws it is made of (the first gives its place on the map), optional `+ person | law | role` lines, then one paragraph per line. Mark A, B, C or D is the red test it fails, Q or H a grey.
- `single_laws.txt` (formerly `lessons.txt`) keeps the whole former text of all 339 single entries and is not shown on the page. 332 belong to a regime. Seven belong to none and came off: the Vienna Convention on Diplomatic Relations, the Insular Cases, Trump v. United States, the domain name policy UDRP, CITES, Oklahoma House Bill 1123 and Russia's foreign agents law.
- `menu.py`, `inst_*.py` and `round8_*` still supply the data of the single laws: reference link, coordinates, people, votes. Their texts, `writeups_*`, `reach.txt`, `grip_entries.txt` and `today.txt` are no longer read.
- A person is on the map when they stood behind a law of a red regime and the regime's page names them.
- Opening a regime rings every place where one of its laws was made.
- Sequence: each paragraph must take up the point on which the last one ended, and none may go back to the top of the topic. In the country pages that holds from `frames_*` to `countries_*` to `grip_*`; an edit to the end of one needs a look at the start of the next.

## Round 15 (2 January 2027)

- Voice, set by the site's owner with a sample on pollution permits: plain, connected prose in which each paragraph follows from the last, with the logic stated, concrete cases, succinct and not boring, entirely accurate. Every page stays on how the law puts profit ahead of people and land. No alternatives, no advice on how to object, no "what can be done" endings; a page closes with a short line on where things stand.
- All 94 regimes in `regimes.txt`, all country and territory pages and the whole story were rewritten to that.
- `country_pages.txt` is the one text of each country and territory (`@ Name`, one paragraph per line, three to five). It replaces `countries_*`, `frames_*` and `grip_*`. `territories.txt` now holds only the header line of each territory.
- In `story.py` a slide's text may hold paragraphs, parted by a blank line (`\n\n`). `bridge` is empty in every chapter, so the intro no longer lists what the slides show.
- Former texts, not read by the build: `earlier_regimes_2jan2027.txt`, `earlier_country_pages/`, `earlier_story_2jan2027.txt`.
