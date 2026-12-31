# Built to Convict (courts_corrections.html)

Global map for the Courts and Corrections section of the Suppression page. Same shell, basemaps and
panel layout as `inequality.html`.

## Rebuild

    python3 verify.py     # fetches every cited source, confirms each entry's check strings are on the page
    python3 build.py      # writes ../courts_corrections.html; entries that failed verify.py are left out

Needs `pycountry`. `verify.py` needs network access and `pdftotext`.

## Files

- `shell_head.html`  styles, page shell and the basemap module, taken from `inequality.html`
- `app.js`           the map application
- `content.py`       mechanisms, hand-researched entries with their sources and check strings, companies, glossary
- `build.py`         joins the data, writes the from-data entries and overviews, emits the page
- `verify.py`        the no-fabrication check
- `data/wpb.json`    World Prison Brief, one page per prison system (tools/parse_wpb.py), read December 2026
- `data/geo_wpb.json` prison administration addresses placed with Nominatim (tools/geocode.py)
- `data/wjp.json`    World Justice Project Rule of Law Index, factors 7 and 8, from World Bank Data360
- `data/amnesty_*`   Amnesty International, Death Sentences and Executions 2025: status lists and report text
- `tools/hrw.py`     pulls justice-system sentences from Human Rights Watch World Report chapters, for research

## Adding a country entry

Add an `e(mechanism, ISO3, text, [source keys], [(source key, "string on the page"), ...])` line to
`content.py`, add the source to `SRC` if it is new, then run `verify.py` and `build.py`.
