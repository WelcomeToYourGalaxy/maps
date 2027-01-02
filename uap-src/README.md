# uap.html: Nothing to See Here

A raw map of reported UFO sightings and the industry around them. It replaced the story-map version on 31 December 2026; that version is in the git history.

Rebuild: `python3 build.py`, which writes `../uap.html`.

- `entries.py`, `entries_more.py`: every organisation, programme, company and person, and the money and headcount comparisons, each with its sources. `entries_base.py` describes the form of an entry
- `entries_third.py`: the entries of round nine. Their descriptions are the finished text
- `entries_fourth.py`: round ten, the small clubs and newer bodies on the outside lists. Texts are in the file, as in `entries_third.py`.
- `entries_fifth.py`: round eleven, writers, broadcasters and witnesses, two magazines, early clubs, and Iran.
- `entries_sixth.py`: January 2027, 21 names from the outside lists found by searching them one at a time
- `entries_seventh.py`: January 2027, 62 clubs, societies and archives found in national histories of the subject
- `entries_eighth.py`: January 2027, 64 more clubs and contact faiths, mostly from Spain, Poland, Slovakia, Italy and the United States
- `levels.py`: how far each entry reaches, for the level filter
- `coverage.py`: the map compared with five outside lists, and the names still missing
- `figures.py`: founding years and headcounts found in round twelve, laid over the entries after `prose.py`. A whole agency's or company's staff goes in the wording only and never sizes a marker.
- `checked.py`: corrections from reading the older entries against their sources, laid over the entries after `figures.py`
- `latest.py`: founding years, headcounts and replacement sources found in round fourteen, laid over the entries last
- `connect.py`: who paid for, founded, worked for or investigated whom, one line for each connection with the source it rests on
- `sorts.py`: the types of UFO, their texts, sources and credited pictures
- `hand.py`: the types of the pre-1900 accounts, underwater cases and government-file cases, set by reading each text. Run `typepoints.py`, then `rates.py`, after changing it
- `typepoints.py`, `data/types.json`, `../uap-types/`: sorts every drawn report into the types and writes one file of positions for each, by recorded shape and encounter code. Run it with the path of culprits-tiles-more after that repo's corrections change
- `data/uso.json`: reports of objects in, entering or leaving the water. A radius above zero means that only an area is known
- `scores.py`: yearly money, the size score and the influence score for the colour and size choices
- `prose.py`: the text shown in each entry's box. Change it together with the facts in the entry
- `locate.py`, `regions.py`: work out where each UFOSINT report happened. Writes `data/places.json` (counts), `data/located.json` (not kept in git) and `ufosint/corrections.json` for the culprits-tiles-more repo, which draws the circles. Run it again for each UFOSINT release
- `second.py`: a second round for the reports `locate.py` left uncertain or unplaced. Run it straight after. It needs GeoNames (the full list, as SQLite) and OurAirports; paths are at the top of the script
- `third.py`: a third round, which goes back to the catalogues UFOSINT was made from. Run it after `second.py`. It reads public copies at github.com/Coldsp33d/UFO-Awesome-v2, github.com/richgel999/ufo_data and github.com/jcarlosgarcia/mufon-crawler
- `fourth.py`: a fourth round, for misspelt, shortened and double town names and well-known bases. Run it after `third.py`, then `rates.py`
- `recent.py`, `data/recent.json`: reports from April 2023 on, from a public copy of NUFORC's index and GEIPAN's export. Run it before `rates.py`
- `method.html`: the Method text
- `page.html`, `app.js`: layout and behaviour
- `build.py`: checks the entries and joins the parts. The basemap code is copied from `../intellectual_property.html`
- `prep.py`, `data/ufosint_counts.json`: counts for the sightings layer; the circles are the UFOSINT tiles in the culprits-tiles-more repo
- `rates.py`, `data/rates.json`, `data/ratesby.json` (the same reports counted by kind in each hexagon, which the page adds up for the kinds picked), `data/border.json`: the three weighted sightings layers, reports against people, against connected people and against the rest of the same country, with ship traffic at sea, and the figures on each side of the United States borders. Run `locate.py` first. Sources are listed at the top of the script
- `parents.py`: what each entry falls under
- `official.py`, `data/official.json`: outlines of the countries with official work now. Run it again when a country is added
- `wargov.py`, `data/wargov.json`: cases in the files published at war.gov from May 2026, written and placed by hand. The command is at the top of the script
- `data/pre1900.json`: the accounts from before 1900, from `../site/site_ufo_pre1900.html`
- `make_plate.py`, `plate.webp`, `cinzel.ttf`: the title plate for the Atlas basemap

`where.py` holds where each marker sits and how exactly that is known. After adding an entry, run `python3 where.py <GeoNames cities500.json>` to refresh `data/centres.json`.
