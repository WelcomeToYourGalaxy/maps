# legislature.html — The Vote Comes Last

Source for round 3 (26 December 2026) of `legislature.html`. The scripts of rounds 1 and 2 were not kept, so this round starts from the page as it stood: `data/base_round2.json` is its story data and `data/template_round2.html` is the page without its data and its Atlas plate.

- `prep.py` — turns the downloaded sources into `data/series_round3.json` (the world maps added this round)
- `story3.py` — places, the slide helper, the paragraph merger, the new documented records and the conviction records
- `build.py` — reorders the story, writes the new slides and chapters, derives each chapter's countries and records, patches the engine and writes `../legislature.html`
- `round4.py` — the second pass of 26 December 2026, run by `build.py`: chambers that cannot refuse, the second chamber, obstruction, dissolution and war powers, the courts, auditors, disclosure rules and press, direct votes and the assemblies below the national level, plus more records and maps on earlier slides
- `static3.py` — rewrites the About and Method text from the counts
- `make_plate.py` — letters the Atlas plate's cartouche (THE VOTE / COMES LAST) into `data/plate.webp`

Run `python3 prep.py && python3 make_plate.py && python3 build.py`.

Data, all read on 26 December 2026:

- `data/vdem_2025.csv`, `data/vdem_elsys_latest.csv` — V-Dem Dataset version 16, from the `vdemdata` R package (github.com/vdeminstitute/vdemdata): the 2025 row for each country, and the latest coded election for `v2elparlel`
- `data/vdem_2025_round4.csv` — 26 more V-Dem variables for 2025; category wording is from the codebook in the same package; `data/counts_round4.json` holds the counts quoted in the text
- `data/factbook_gov.json` — the "Government type" field of every entry in the CIA World Factbook, from the open-data mirror github.com/factbook/factbook.json
- `data/wikidata_convictions.json` — result of a Wikidata query: people born since 1925 who held a seat in a legislature (position held, any subclass of legislator), with the property "convicted of" and an English Wikipedia article. `story3.py` keeps the corruption and financial offences
- OECD Trust Survey 2023 country figures (as tabulated by Ireland's Central Statistics Office), Janda (2009) table 2 and Smith (2018) chapter 1 are typed into `prep.py`
- `data/cinzel.ttf` — Cinzel, SIL Open Font License

Engine changes made by `build.py`: a data series may carry its own class colours (`cols`); a slide that marks more than eight records shows a count in place of the list and brings the points in as the slide plays; records with status `listed` are labelled "Listed in Wikidata".

## Round 5 (28 December 2026)

- `round5.py` (run by `build.py` after `round4.py`): legislature before executive, the outline chapter (people and offices, systems, the ten stages of a bill), a "Where we are" line on every chapter and an "In everyday terms" sentence on every slide, 17 more world measures (`data/vdem_2025_round5.csv`, made by `tools/extract_vdem_round5.py`), the supplied United States passages, the chapter on illegal corruption, and the data for the bird's-eye diagram (`D.bev`).
- `engine5.py`: the diagram box (Mermaid, with a plain-list fallback), the folded widths and positions of the boxes, and the country panel that reads `../legislature-members/<ISO3>.json`.
- `static5.py`: the About and Method text.
- `tools/build_members.py WORKDIR vparty.RData data/vdem_2025_round5.csv` writes `../legislature-members/`. WORKDIR holds `qiso.json`, `posts.json`, `party.json` and `gap.json`, made by `tools/collect_posts.py` and the two `fetch_wikidata_*` scripts (run from WORKDIR). Members come from the repo's `holders/` files (OpenSanctions, CC BY-NC 4.0) with gaps filled from Wikidata; party positions come from V-Party (`vparty.RData` in the vdemdata package) and are matched to parties by name.
- Lines are drawn only where the text describes a connection. Two countries that are both examples get labels and no line.

## Round 6 (28 December 2026)

The lists of members and the party ratings moved to the Global Legislative Accountability Map (repository
`legislative-map`, folder `officials/`, built by its `tools/build_officials.py`). This map keeps the description of
each country's legislature only. `tools/build_members.py` now takes a fourth argument, a folder for the full files
that the other map's build reads; `legislature-members/` receives descriptions only.
