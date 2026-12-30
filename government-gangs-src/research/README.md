# Research files for Government Gangs

`c_<region>.py` hold the records as they were written, one dict per group. Three keys are for
checking and are stripped before the record goes into `data/cases.json`:

- `page`: the English Wikipedia article the record's `url` points to (alternatives separated by `|`)
- `v`: regular expressions that must each be found in that article's text
- `v2`: `(other article, regex)` pairs for facts that sit on a related article

`assemble.py` reads the region files, runs every check against a local cache of article text
(`wiki_cache/`, not committed), prints what matched, what did not and what has no cached page
yet, and writes `../data/cases.json`. `fetch.py "Title" ...` fills the cache. Wikipedia rate-limits
hard from shared addresses: `fetch.py` waits about 11 seconds between pages and backs off when
refused, so a full refill takes about an hour.

A regex check confirms that a name, date or figure appears in the cited article. It does not
confirm every clause of a record. Records whose facts come from a primary document that the
article does not repeat carry that document in `cite`.
