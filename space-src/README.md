# space_industry.html — Who Runs Space

Source for `space_industry.html`: a map of every upcoming launch, every spaceport, and the agencies, companies and people of the space industry, with a story map that explains the industry from the top down. Built on the shared story-map engine (taken from `offshore.html`).

The page opens on the map. The story opens from the Story map button at the bottom of the screen. The Read aloud control shows only while the story is open (`add.css`).

- `story.py` — the story: seven chapters, 29 slides, one paragraph each, in five levels: groups of countries, space agencies, builders (with factories and test stands), the ground (training and transport, launch sites, control rooms, antennas, landing grounds, archives) and the people beside the pads, who are told with the launch sites. **Infrastructure only**: each slide describes standing parts (what it is, where, who owns it, what it connects to). The first chapter's introduction and the last chapter's are fixed texts; keep them as they are. Say that a control room steers or controls a craft after launch, never that craft are "flown from" it. The sixth argument of `F` is the chapter's own one-line recap, which the page shows at the top of the next chapter
- `common.py` — the slide and chapter helpers, the places used for the camera and pins, the source links, and `MOVED`, the launch sites where a source records that people were moved or bought out. `build.py` checks the percentages in the slide against it (11 of 29 land sites that have reached orbit, 21 of 229 in all) and prints the whole list in the Method text
- `orgs.py` — the directory: `O`, 133 bodies in eleven kinds, including agency centres, factories and test stands; cards say what a body is, makes, runs or owns, not its news; `P`, 35 people, each with post, body, start date where the source gives one, and the dated source the post was checked against (December 2026); `LINKS`, what each body pays for, owns or controls, drawn as lines from its card
- `records.py` — the hover glossary: terms, bodies, programmes, rockets and craft, matched as written in slides, chapter boxes, cards and guides. The list of documented records is empty; `build.py` leaves their switch, index and counts out of the page
- `essays.py` — the reference library: four field guides written to the reader (what it is, who decides, who carries the result, where to look it up). A paragraph starting with `# ` is a section heading
- `prep.py`, `prep2.py`, `prep3.py`, `wpsites.py`, `prep4.py`, `headliners.py` — the data steps described below; unchanged
- `build.py` — assembles everything into `../space_industry.html`, writes the About and Method text from the counts, letters the Atlas plate and checks every figure quoted from the data files
- `add.js`, `add.css` — the spaceport layer, the launch box, the guide headings and the hollow swatch for people
- `data/series.json` — counts from the CelesTrak satellite catalogue (file of 28 December 2026), and the Wikipedia lists of Artemis Accords signatories (79) and International Lunar Research Station members (13), read 30 December 2026. The slide Two Teams for the Moon shades both lists; the four countries in both are shaded with the second group
- `data/entities.json` — 753 space organisations and spaceports from Wikidata (CC0), 30 December 2026; 310 are drawn as small dots after satellite-only operators are filtered out in `build.py`
- `data/spaceports.json` — 229 launch sites merged from five public lists, 30 December 2026
- `data/launches.json` — 495 upcoming launches from Launch Library 2 and 6 added by hand, 30 December 2026. The page asks Launch Library 2 for the current list when opened and keeps the answer for six hours
- `plate.webp` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License; the font file is read from `../stock-market-src/`)

Run `python3 build.py` from this folder. It reads `../offshore.html` as the engine template and writes `../space_industry.html`.

## What changed on 31 December 2026 (second and third builds)

The story was rewritten twice as a plain rundown: first level by level, then with everything about the industry's activities taken out. The four library essays are kept as they were. Engine changes made in `build.py`: people are a kind of directory entry (`ppl`) drawn as hollow rings (`isPP`, `plFill`, `plStroke`), with their own card layout and an index of their own; a body's card lists its people and the bodies it pays, owns or controls; the title box leads with the map's counts and a Story map button, with the chapter list folded under it; the switch for the story's connecting lines is left out; `frameBox` centres on the middle of the area (the template counted the side panels twice).

People are only included where the current holder of the post could be confirmed from a source dated 2025 or 2026. When updating, re-check each entry in `P` and change the date in the card wording in `build.py` ("checked against the linked source in December 2026").

## Scope, from 31 December 2026

The map covers the infrastructure of space exploration beyond Earth orbit: money, hardware, launch sites, people and destinations. It carries no chapters, records, essays or directory entries on satellites or on space law. Bodies that Wikidata records only as satellite operators are filtered out of the dot layer in `build.py`; `data/entities.json` still holds them. The launch calendar lists every launch. `headliners.py` holds the patterns that sort it: `BY` (bound beyond Earth orbit), `SEC` (flights for the two spy agencies) and `MIL` (military flights too new to be in the stored list). The page applies the same patterns to the live list.

Layout changes made in `build.py`, `add.js` and `add.css`: the title box and the library box are one width with a 6-pixel gap between them (`libSize`); the place-names switch sits beside the Flat map button; the launch box has a pull-up button, and a pulled-up box and the bar of buttons above it shrink to the same narrow width; every launch tab carries a day (`lzTab`), marked "no day set" where the calendar knows only a month, quarter or year; the rings ("Where rockets leave from") are on when the map opens and the spaceport layer is off.
Clicking a launch flies the map to zoom 6.8. Hovering over a category button in the launch box shows what it covers (`LZTIP` in `add.js`).

## Space law (the box, the network and the map layer)

- `laws.py` holds the 12 families, 151 entries, 25 bodies and the place of each. Every entry has one written page (`t`), one source link, the bodies behind it (`by`) and its ties to other entries (`rel`: id and the words that complete "this law ... that law").
- `lawbox.js` and `lawbox.css` draw the box: the whole picture (families with a find box), the network, and a page for each law, body and place, with back and forward arrows. The network is an SVG laid out when the page opens; labels give way to each other and more appear on zooming in.
- The map layer `laws` is off until ticked. Show on the map turns it on.
- `red=1` is kept for rules whose stated reason was dropped by their own makers, turned out mistaken, is stretched well beyond what it covered, or leaves out a larger cost to people who had no say. The page must say which, in words.
- Status letters: f in force, n agreed but not binding, d draft, w waiting for ratification, e ended, r decided.
- Check before reuse: the EU Space Act, Germany's and Switzerland's drafts, the FAA waiver rule, the UN draft principles on space resources, the learning period (to 1 January 2028) and launch indemnity (to 30 September 2028) will all move.
