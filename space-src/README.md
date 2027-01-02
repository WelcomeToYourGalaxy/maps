# space_industry.html — Who Runs Space

Source for `space_industry.html`: a map of every upcoming launch, every spaceport, and the agencies, companies and people of the space industry, with a story map that explains the industry from the top down. Built on the shared story-map engine (taken from `offshore.html`).

The page opens on the map. The story opens from the Story map button at the bottom of the screen. The Read aloud control shows only while the story is open (`add.css`).

- `story.py` — the story: 11 chapters, 40 slides, one paragraph each, in four levels: international bodies, space agencies, builders (with space mining companies and factories) and the ground (crew training, the journey to the pad, launch sites, control rooms, antennas, landing grounds, archives). Three chapters then follow what runs through every level: the money, the contracts and the law. Say that a control room steers or controls a craft after launch, never that craft are "flown from" it. The sixth argument of `F` is the chapter's own one-line recap, which the page shows at the top of the next chapter
- `common.py` — the slide and chapter helpers, the places used for the camera and pins, the source links, and `MOVED`, the launch sites where a source records that people were moved or bought out. `build.py` checks the percentages in the Method text against it (11 of 29 land sites that have reached orbit, 21 of 229 in all) and prints the whole list in the Method text
- `orgs.py` — the directory: `O`, 144 bodies in eleven kinds, including agency centres, factories and test stands, the largest service contractors and two launch regulators; `P`, 35 people, each with post, body, start date where the source gives one, and the dated source the post was checked against (December 2026); `LINKS`, what each body pays for, owns or controls, drawn as lines from its card
- `records.py` — the hover glossary: terms, bodies, programmes, rockets and craft, matched as written in slides, chapter boxes, cards and guides. The list of documented records is empty; `build.py` leaves their switch, index and counts out of the page
- `essays.py` — the reference library. It reads `data/guides.md` and `data/critiques.md`, four guides each. **Every guide makes a criticism of the industry, in its title as well as its text.** The first four began as the map owner's own text and were turned into critiques in January 2027
- `money.py` — the Money and contracts box and the matching lines on directory cards. NASA's contracts come from `data/nasa_awards.json`, a saved search of USAspending.gov (60 largest contracts with an order since October 2025, read 30 December 2026); `SKIP` lists those left out, which are Earth-watching satellites and one aircraft. `BUDGET` is also the shaded series on the slide What Governments Spend
- `prep.py`, `prep2.py`, `prep3.py`, `wpsites.py`, `prep4.py`, `headliners.py` — the data steps described below; unchanged
- `build.py` — assembles everything into `../space_industry.html`, writes the About and Method text from the counts, letters the Atlas plate and checks every figure quoted from the data files
- `add.js`, `add.css` — the spaceport layer, the launch box, the guide headings and the hollow swatch for people
- `data/series.json` — counts from the CelesTrak satellite catalogue (file of 28 December 2026), and the Wikipedia lists of Artemis Accords signatories (79) and International Lunar Research Station members (13), read 30 December 2026. The slide The Two Moon Groups shades both lists, and the slide The Treaty Everything Rests On shades the parties and signatories of the Outer Space Treaty; the four countries in both are shaded with the second group
- `data/entities.json` — 753 space organisations and spaceports from Wikidata (CC0), 30 December 2026; 310 are drawn as small dots after satellite-only operators are filtered out in `build.py`
- `data/industry.json` — 403 more companies and bodies drawn in the same layer. `s`: `J` listed in Jane's Space Systems and Industry 2010-2011, `A` added for this map. `k`: c builder or launcher, p supplier, g public body, m military, s launch body or range, r laboratory, u university, o association, f money or analysis, e museum. Descriptions are written for the map. Firms that only make or run satellites are not in it
- `data/spaceports.json` — 229 launch sites merged from five public lists, 30 December 2026
- `data/launches.json` — 495 upcoming launches from Launch Library 2 and 6 added by hand, 30 December 2026. The page asks Launch Library 2 for the current list when opened and keeps the answer for six hours
- `plate.webp` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License; the font file is read from `../stock-market-src/`)

Run `python3 build.py` from this folder. It reads `../offshore.html` as the engine template and writes `../space_industry.html`.

## What changed on 31 December 2026 (second and third builds)

The story was rewritten twice as a plain rundown: first level by level, then with everything about the industry's activities taken out. Engine changes made in `build.py`: people are a kind of directory entry (`ppl`) drawn as hollow rings (`isPP`, `plFill`, `plStroke`), with their own card layout and an index of their own; a body's card lists its people and the bodies it pays, owns or controls; the title box leads with the map's counts and a Story map button, with the chapter list folded under it; the switch for the story's connecting lines is left out; `frameBox` centres on the middle of the area (the template counted the side panels twice).

People are only included where the current holder of the post could be confirmed from a source dated 2025 or 2026. When updating, re-check each entry in `P` and change the date in the card wording in `build.py` ("checked against the linked source in December 2026").

## Scope

The map covers the whole space industry, with its finances, contracts and law. **Satellites are the only part left out**: who builds them, runs them and uses them, and the debris they leave. Complete lists (the launch calendar, government budgets, company totals, the list of laws) keep their satellite entries. Bodies that Wikidata records only as satellite operators are filtered out of the dot layer in `build.py`; `data/entities.json` still holds them. `headliners.py` holds the patterns that sort the launch calendar: `BY` (bound beyond Earth orbit), `SEC` (flights for the two spy agencies) and `MIL` (military flights too new to be in the stored list). The page applies the same patterns to the live list.

Layout changes made in `build.py`, `add.js` and `add.css`: the title box and the library box are one width with a 6-pixel gap between them (`libSize`); the place-names switch sits beside the Flat map button; the launch box has a pull-up button, and a pulled-up box and the bar of buttons above it shrink to the same narrow width; every launch tab carries a day (`lzTab`), marked "no day set" where the calendar knows only a month, quarter or year; the rings ("Where rockets leave from") and the spaceport layer are both on when the map opens.
`layOn` and `visLay` in `add.js` decide what is drawn and what the ticks say. On the main map a layer follows its tick. In the story a slide draws only its own layers until the reader ticks or unticks one (`LAY_USER`), and that choice holds until the story is closed.
Chapter boxes sit in the middle of the map (`midBox`). The forward button on the last slide opens a closing box with a way back to the main map (`showOutro`, `chapBox("end")`).
Clicking a launch flies the map to zoom 6.8. Hovering over a category button in the launch box shows what it covers (`LZTIP` in `add.js`).

## Space law and money (the box, the network and the map layer)

- `laws.py` holds 12 subject headings, 165 entries, 49 bodies and the place of each. Every entry has one written page (`t`), one source link, the bodies behind it (`by`) and its ties to other entries (`rel`: id and the words that complete "this law ... that law").
- **Laws are not rated or marked.** Write each page for a reader new to the subject: say what a term means, what the text does, why it was made, and who objects and on what ground.
- `lawbox.js` and `lawbox.css` draw the box: the list with a find box, the network, the money and contracts lists, and a page for each law, body and place, with back and forward arrows. The list has the same filters as the network (`WEB.panel`). Every box opens in the middle of the screen, and the map moves so that the place shows in the clear strip above it (`snap` in `cards.js`). The network is an SVG laid out when the page opens; labels give way to each other and more appear on zooming in. One notch of a mouse wheel zooms by about two thirds.
- The map layer `laws` is off until ticked.
- Status letters: f in force, n agreed but not binding, d draft, w waiting for ratification, e ended, r decided.
- Check before reuse: the EU Space Act, Germany's and Switzerland's drafts, the FAA waiver rule, the UN draft principles on space resources, the learning period (to 1 January 2028), launch indemnity (to 30 September 2028), and every figure in `money.py` will all move.

**Law filters.** The end of `laws.py` sorts every law by type of instrument (`f`), branch (`b`), level (`r`) and effect (`e`), and every body by role. `lawbox.js` draws the network from these: shape, core colour, outline colour, dashes for pending, and the panel of filters. The scope text at the top of the law list is in `build.py` (`SCOPE`), with its figures counted at build time. Words for effect are kept neutral (gatekeeping, double-edged, protective, administrative) and are not ratings. `TIE()` in `laws.py` ties a body to a law with the reason shown on the law's page; `EDGE` holds the two edges of the four double-edged treaties.

## January 2027: the audit, the cards and the new kinds

- `audit.py` — what the audit changed in the smaller dots: `SAME` (a body already drawn elsewhere is never drawn twice; `build.py` stops if a name is in both layers), `SATS` (firms that only make or run satellites, left out), corrections of country, town and kind. `data/wdtext.txt` holds the descriptions that replace Wikidata's two or three words
- `data/places.json` — the position of every body: `O:` directory keys, `P:` small dots, each with `b` building or site, `s` street, `t` town, `c` only the country known, dot at the capital. **Add a line here for every new body.** Found with OpenStreetMap's Nominatim (one request a second), the United States Census address finder and Wikidata. Look a town up with its state or county: a bare "Arlington" or "Hutchinson" finds the wrong one
- `data/more.json` — 210 entries in the kinds added in January 2027, from law firms to trade unions. Letters for `k` are in `INDK` in `build.py`, which turns each into a kind of `kinds.py`
- `data/nst.json` — bodies added in January 2027 from the New Space Tracker directory (`s` is `N`) and six from the lists of major bodies (`s` is `A`). `k` is a key of `kinds.py`; `x` marks one that no longer operates. Kinds and descriptions were written for this map, not copied
- `data/lists.json` — bodies added in January 2027 from six more lists. `s` names the list: `P` Space Atlas, `X` SpaceNexus, `B` Space Bandits, `I` members of the International Astronautical Federation, `L` the NewSpace Index table of small launchers, `U` NASA awards on USAspending.gov, `A` single additions. `k` is a key of `kinds.py`. Kinds and descriptions were written for this map, not copied. `counts` holds the figures the Method page uses, including the two test lists (`tests`) behind the estimate for the whole industry: share = found / named, size = organisations on the map / share
- `data/more2.json` — 5,300 more bodies added in January 2027. `s`: `T` NASA's TechPort, `E` CORDIS, `F` Factories in Space, and two letters beginning with `d` for fourteen national and regional lists (`DIRS` in `build.py` names and links them; `OSRC` in `cards.js` words them on the cards). `y` is the founding year, `city` holds towns put right for older entries, `test` the share of the directories' names that were here before they were added, and `dropped` the bodies left out because no place was known. Descriptions say only what the source says
- Positions of this round also come from the Overture Maps places file (release 2026-12-16) and national address services; towns from GeoNames. A one-person firm's registered address is never used: the dot stands in the town
- `cards.js`, `cards.css` — one layout for every card (`cardHtml`, `facts`, `sect`, `foot`), the flight to a place (`snap`, which fetches the destination's tiles while the map is still moving) and the side-by-side drawing of people and bodies that share an address (`SHARE`)
- Speed: relief tiles are drawn at 512 pixels and imagery at 320, more pictures load at once, and the boxes have no blur
- `SCOPE` in `build.py` sets each countable part of space law beside the best outside count (United Nations collection, OECD, NASA). The assertions there fail when the list changes, so that the text is checked again

## One layer of organisations

- `kinds.py` — the one list of kinds (29, and people) that every organisation is sorted into, under six headings with one colour each on each basemap. `PL` and `SORT` move single bodies to a kind other than the default of their source. **The reader sees one layer, Organisations and people.** In the page the large dots are still the map layer `players` (from `orgs.py`) and the small ones `schools` (from the data files), and one tick, `S.players`, switches both
- `leg.js` — the On the map box, its headings and kinds, and the hover text of a dot
- On by default: every spaceport, the rings, organisations and people. Off: space laws. The lines between places are drawn in the story only (`S.flows` is false)

## How much of the industry is mapped

- `coverage.py` — the figures in the title box and the Method page. Major: everything named by four outside lists (orbital launch sites, agencies of governments spending 100 million dollars or more, organisations on the launch calendar, holders of NASA's largest contracts). Directory: New Space Tracker. Whole industry: the share of two lists not used to make the map (SatBase and SpaceIDB, satellite firms left out) that was already on it, in `build.py` (`CVF`, `CVN`, `CVA`, `CVT`). If names from a test list are ever added, test on a new list. The build stops if a major body is missing
- `data/coverage.json` — all 1,816 names in the directory (Creative Commons Attribution 4.0, file of 7 October 2026), each with the body on the map it is ("@" for the spaceport layer) and why: see `why` in the file

## January 2027: entry boxes and points

- Entry boxes: kind and back/forward/close in one line at the top, facts in one line under the name, no story section. Guides and law pages keep their own layout.
- `ctyText` in `cards.js` writes a country's figures (Moon programmes, budget, treaty) as sentences.
- `stackAt` and `openList`: where several organisations stand on one point, a click lists them.
- People have one fixed position, 32 metres from the body they lead (`sharePos`), at every zoom.
- The place-names switch hides the symbol labels and the raster label layer (`applyNames`). The OpenStreetMap points of interest of the engine are not drawn.


## The fifth round, 2 January 2027

- `data/more3.json`: 492 organisations. `s` is the list: dF the French space agency's catalogue, dK China's commercial space consortium (names translated by hand where the firm gives no English one), dJ the JAXA catalogue, dR Sorabatake, dP the Spanish directory of 2014, dT the TEDAE yearbook of 2024, dB Flemish Space Industry, U firms NASA paid under space contracts, S winners of NASA small-business awards since 2010, I International Astronautical Federation. `test` is how many names on the country lists were here before (187 of 492, TEDAE left out). `drop` holds second entries taken off the map. `city` holds towns put right.
- **Positions.** 680 older dots moved from a town or capital to a street or building, from the SBIR register of addresses (Census geocoder), Overture Maps (near names and web addresses), Wikidata coordinates, IAF member addresses, the French company register and points already confirmed on the satellite map. 183 American firms of one or two people are left at their town on purpose, because the registered address may be a home. Do not "fix" them.

## Facts on the cards

`data/facts.json` is keyed `P:<name>` for small dots and `K:<key>` for the main bodies. `build.py` turns names into row numbers and puts the facts in the 13th place of a `pts` row, or in `f` on a player. `recHtml` in `cards.js` draws them. Leave out what is not known; never write "unknown".

| key | what |
|---|---|
| z, i | size and influence: total and parts. Counts, not ratings. Bands are on the Method page |
| st, ss | staff, year, source; staff in space work |
| rv | revenue, currency, year |
| pa, ow, ch | parents, owners, bodies under it |
| sx, fu, rd, bk | stock listing, sum raised in dollars, latest round, lead investors |
| na, nn, us | NASA contracts and grants since October 2007 (sum, awards, years, USAspending id), a note, space contracts of all agencies |
| sb | small-business research awards: number, dollars, years, how many from NASA |
| eu, tp | EU space projects and NASA technology projects: number, years, two recent ones |
| lb, ln | 2025 lobbying on all subjects; number of reports that name NASA or spaceflight, and the latest |
| hw | rockets, launches, engines, crew ships, deep-space craft, from Jonathan McDowell's GCAT |
| wh, own | the NASA, contract and lobbying sums are for this whole company; `own` marks the company itself. Subsidiaries never carry the parent's revenue, staff, size or influence |
| iy, l, y, w | IAF member since, other lists it is on, founded, website |

Names were matched exactly after dropping legal forms, and by country. Check the top of each figure for wrong matches after every rebuild: short names and old subsidiaries are where it goes wrong.
