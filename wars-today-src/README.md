# Wars, Militaries and Weapons: the present-day additions

`build_today.py <path to wars_militaries_weapons.html>` does three things to the page, and can be run again to refresh the figures:

1. Keeps only the wars still being fought or ended in 2020 or later (the rest are on `who_invaded_whom.html`).
2. Adds UNHCR's end-of-year refugee figures (Refugee Data Finder API: by origin, by country of asylum, the origin-to-asylum pairs, UNRWA and IDMC totals).
3. Adds every organisation Wikidata records as listed as terrorist by a government (property P3461) or classes as a terrorist organisation (Q17127659), with a description put together from its record.

It reads saved query results from `../ext` (not kept in the repo). The Wikidata queries are the two `SELECT`s described at the top of the organisations section of the script.
