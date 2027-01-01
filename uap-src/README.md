# uap.html: Nothing to See Here

A raw map of reported UFO sightings and the industry around them. It replaced the story-map version on 31 December 2026; that version is in the git history.

Rebuild: `python3 build.py`, which writes `../uap.html`.

- `entries.py`, `entries_more.py`: every organisation, programme, company and person, and the money and headcount comparisons, each with its sources. `entries_base.py` describes the form of an entry
- `towns.py`, `data/towns.json`: reports without coordinates, placed by the town they name
- `places.py`: the town finder that `towns.py` and `recent.py` share
- `recent.py`, `data/recent.json`: reports from April 2023 on, from a public copy of NUFORC's index and GEIPAN's export. Run it before `rates.py`
- `method.html`: the Method text
- `page.html`, `app.js`: layout and behaviour
- `build.py`: checks the entries and joins the parts. The basemap code is copied from `../intellectual_property.html`
- `prep.py`, `data/ufosint_counts.json`: counts for the sightings layer; the circles are the UFOSINT tiles in the culprits-tiles-more repo
- `rates.py`, `data/rates.json`: the two weighted sightings layers, reports against people and against connected people on land, and against ship traffic at sea. Sources are listed at the top of the script
- `data/misplaced.json`: from `towns.py`, the reports whose coordinates contradict their own text. `rates.py` reads it, so run `towns.py` first
- `parents.py`: what each entry falls under
- `official.py`, `data/official.json`: outlines of the countries with official work now. Run it again when a country is added
- `data/pre1900.json`: the accounts from before 1900, from `../site/site_ufo_pre1900.html`
- `make_plate.py`, `plate.webp`, `cinzel.ttf`: the title plate for the Atlas basemap
