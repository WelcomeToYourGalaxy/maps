# pa-laws — the "Legal threats inside and near protected areas" rows of invasion-of-nonhumans.html

- `rundowns.py` — the hand-written rundowns (law, rating, threats so far, undoings and re-enactments, what is coming, people, bodies, sources). Each sentence carries the number of a source in its entry. Writes `pa-laws/rundowns.json`:
  `python3 pa-laws-src/rundowns.py pa-laws/rundowns.json`
- `build_lists.py` — per-jurisdiction lists of protected-area and public-land laws, picked by title from the law atlas (enviro-atlas: FAOLEX and Climate Change Laws of the World). Writes `pa-laws/index.json` and one file per country:
  `python3 pa-laws-src/build_lists.py /path/to/enviro-atlas pa-laws`
- `flag_rundowns.py` — run monthly by `.github/workflows/pa-laws-refresh.yml` after it rebuilds the lists from the atlas. For each rundown it records new entries on that country's law list and the last month's press (GDELT, or Google News RSS when GDELT refuses the runner), writes `pa-laws/flags.json`, and keeps one issue, "Protected-land rundowns to review", up to date. It never edits a rundown. A flag clears when that entry is edited in `rundowns.py`:
  `python3 pa-laws-src/flag_rundowns.py /path/to/last-month's/pa-laws pa-laws`

- `press_by_country.py` — run weekly by `.github/workflows/pa-laws-press.yml`. Keeps `pa-laws/press.json`, each country's newest headlines from Google News RSS for the last 30 days under the same words the map asks GDELT for. The live feed row shows it while GDELT refuses a search and when it never answers:
  `python3 pa-laws-src/press_by_country.py pa-laws`
- The international and regional list is `pa-laws/GLOBAL.json`, not `_GLOBAL.json`: GitHub Pages leaves out files whose names start with an underscore.

Read live by the map itself, nothing stored here: US Federal Register API, Câmara dos Deputados Dados Abertos, GDELT DOC API, and PADDDtracker's copy in culprits-tiles-more.

## Keeping the rundowns current

- `checked.json` — the day each rundown was last read against its sources. The build copies it into each entry as `checked`, the map shows it, and the build fails if a new entry has no date.
- `retired.json` — rundowns taken off the map, each with a day, a reason and a source. The entry stays in `rundowns.py`; the build writes it to `pa-laws/rundowns-archive.json` instead of `rundowns.json`.
- `upkeep_queue.py` — lists which rundowns are due for a re-read (every 3 months at rating 4 or 5, 6 at 3, 12 at 1 or 2; half that when flagged) and writes `pa-laws/upkeep.json`:
  `python3 -I pa-laws-src/upkeep_queue.py pa-laws 10`
- `UPKEEP_PROMPT.md` — what a scheduled run does: re-read ten, add up to three, retire what is finished, log it in `pa-laws/upkeep-log.md`.

## The automatic weekly update (no person, no AI)

- `auto_update.py` — run every Wednesday by `.github/workflows/pa-laws-auto.yml`. Writes `pa-laws/auto.json`: headlines found since each rundown's `checked` date (10 newest, none older than a year), laws new in the catalogue matched to the rundown whose law number or name they repeat (`keys_of`/`matches`), own entries for those matching nothing (kept two years), and source links still failing a week after they first failed. The map shows the headlines and new laws in its "Live feed" row and the link marks in the "Threat rundowns" row. It never edits `rundowns.py`.
- Rewriting a rundown by hand and moving its date in `checked.json` clears its automatic list.
- `UPKEEP_PROMPT.md` is optional: the steps for a by-hand (or AI-assisted) re-read. Nothing runs it.
- `auto_extra.py` — helpers for the weekly update: a second press search in Spanish, Portuguese, French, German, Italian or Indonesian by country; words in a headline that suggest a decision; the Internet Archive's copy of each failing link; and `pa-laws/feed.xml`, an Atom feed of the 100 newest findings (the 40 newest are also in `auto.json` as `newest`, listed in the live feed row).
- Languages: the weekly update searches in the country's own language in 129 countries, 40 languages (`LANGS`, `COUNTRY` in `auto_extra.py`), each through that country's Google News edition. For languages in other scripts a place is searched by its Wikidata name in that script (`pa-laws/place_names.json`; a candidate counts only if Wikidata's country for it matches).
- `pa-laws/archive.json` — the Internet Archive's copy of each source page. Each run looks up to 700 pages up and asks the Archive to save up to 40 that have none.
- `registers_weekly.py` now also reads Denmark (Folketing bills and motions), Australia (Commonwealth Acts as made), the Scottish Parliament's bills (shown under the United Kingdom) and the European Parliament's adopted texts (key `EUU`, shown for every EU member).

## The two rows since 6 December 2026 (round nh27)

- "Threat rundowns" (`lawrun`): the written text, and at the foot of each write-up its own live feed from `pa-laws/auto.json` (`liveOf` in the map). The row's panel lists the newest findings across all write-ups and links `pa-laws/feed.xml`.
- "Live feed by country" (`lawlive`): the general reading of each country, not tied to the write-ups. Registers (7 read live by the page, 17 from the weekly copy), GDELT read live, and from `pa-laws/press.json`: `by` (Google News in English), `local` (the country's own language, 129 countries), `n` (headline counts the map shades by), `mongabay` (Mongabay's protected-areas feed filed by country name, kept 120 days). Newly catalogued laws for the country are listed there too (`newLawsBlock`).
- `registers_weekly.py` readers added that day: Poland (Sejm prints), Estonia (Riigikogu drafts), Iceland (Althingi), South Africa (PMG bills), Taiwan (Legislative Yuan draft laws), Israel (Knesset bills), Spain (BOE laws in force), Italy (Chamber of Deputies, SPARQL), Brazil (Federal Senate). Tried and not added: Germany (key needed), Spain's Congress, Argentina, Australia's Parliament (scripts refused), Ukraine (open file stops in 2024), South Korea and Hong Kong (no answer), France and Finland (no title search a script could use), the Library of Congress Global Legal Monitor (errors).
- Languages added that day: Hindi, Bengali, Nepali, Malay, Slovak, Slovenian, Lithuanian, Latvian, Estonian, Icelandic. Google News returned nothing current in Swahili, Urdu, Burmese, Khmer, Lao, Sinhala, Amharic, Mongolian, Georgian, Armenian, Albanian or Macedonian, so those are not searched.
- The three workflows no longer share one queue; each commit step retries its push.

## EJAtlas cases inside and beside protected areas (22 December 2026)

- `ejatlas_weekly.py` — run every Thursday by `.github/workflows/pa-ejatlas.yml`. Reads every case on the Global Environmental Justice Atlas's public map (`https://ejatlas.org/api/v1/conflicts/?format=geojson`) and tests each new or moved case's point against the World Database on Protected Areas: inside an area, or within 1 km of its boundary (measured on the globe). Every case is tested again when Protected Planet publishes a new monthly release; when nothing needs testing the database is not downloaded. Writes `pa-laws/ejatlas_pa.json` (for each matching case: the areas' id, name, designation, IUCN category, PA or OECM, distance) and `pa-laws/ejatlas_state.json` (where each case stood when tested, the day it was first seen). No EJAtlas text is kept: the map reads names, kinds and case sheets from EJAtlas live. `EJATLAS_RETEST=1` tests every case.
  `python3 pa-laws-src/ejatlas_weekly.py pa-laws`
- `lib/nhwdpa.py` is culprits-tiles-more's protected-area helper, copied unchanged; `lib/nhcommon.py` holds the three helpers it needs.
- `build_lists.py` now keeps `ejatlas_pa.json`, `ejatlas_state.json` and `fi_bill_titles.json` when it clears `pa-laws` (the Finland cache was being deleted by the monthly rebuild).
