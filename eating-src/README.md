# Nutrition layer for the eating page

`slavery_pain_death_free_eating.html` carries a nutrition table and a full-day combo
calculator. Both live in one block at the end of the page, between the markers
`<!-- NUTRITION:START -->` and `<!-- NUTRITION:END -->`. Nothing else on the page is touched
except one hook in the food row.

## Adding foods to the page

Nothing needs doing. When the page loads it links every food to the table by its Latin name
or its name key, so a food added later gets its figures, and joins the combos, on its own.

## Refreshing the block

    python3 eating-src/apply_nutrition.py slavery_pain_death_free_eating.html

Safe to run any number of times. It needs no downloads. A GitHub Action
(`.github/workflows/eating-nutrition.yml`) runs it whenever the page or anything in
`eating-src/` changes, and commits the result only if the page changed.

Run it after changing any of these:

| File | What it holds |
|---|---|
| `nutrition/reference.json` | Every figure, per 100 g fresh weight, one entry per source food. Built by `make_reference.py`. |
| `nutrition/targets.json` | Daily targets and upper limits, with where each comes from. |
| `nutrition/manual_map.csv` | Hand links for foods with no Latin name (animal parts, honey, eggs, salt, oils) and what the figures are for. |
| `nutrition/name_aliases.csv` | Old or misspelt Latin names in the sources, with the current name. |
| `nutrition/regions.json` | Country to part-of-the-world table. |
| `nutrition/static.html` | The explanatory text in the panel. |
| `nutrition/panel.js`, `panel.css` | The panel and the solver. |

`nutrition/provenance.json` is written on each run. It records which source entry each
figure on the page came from. The page itself names no sources.

## Adding or replacing a source table

1. Download the raw tables into one folder:
   - `duke/`: Duke-Source-CSV.zip, unzipped (https://ndownloader.figshare.com/files/43363335)
   - `usda/srleg/`: SR-Leg_ASC.zip, unzipped (https://www.ars.usda.gov/ARSUserFiles/80400535/DATA/SR-Legacy/SR-Leg_ASC.zip)
   - `other/biofoodcomp4.xlsx` (https://www.fao.org/fileadmin/templates/food_composition/documents/BioFoodComp4.0.xlsx)
   - `other/wafct2019.xlsx` (https://www.fao.org/fileadmin/user_upload/faoweb/2020/WAFCT_2019.xlsx)
2. `python3 eating-src/nutrition/make_reference.py /path/to/that/folder`
3. `python3 eating-src/apply_nutrition.py slavery_pain_death_free_eating.html`

To add a new table, write one function in `make_reference.py` that returns entries shaped like
the others (`id`, `src`, `name`, `cls`, `raw`, `desc`, `n`) and add it to `main()`.

## Rules the figures follow

- Per 100 g fresh weight of the food as analysed. Nothing is estimated.
- A nutrient with no figure is left blank and counts as nothing in a combo.
- Where two tables cover one species and part, the order is USDA, West African table,
  BioFoodComp, Duke; a later table only fills nutrients the earlier ones lack.
- Duke gives amounts in parts per million, often as a low-high pair. The low figure is taken
  as fresh weight only when the pair differs by the water share Duke records for that part.
  Every other Duke figure is shown on the food as recorded and is not counted.
- Duke's beta-carotene is turned into vitamin A at 12 µg to 1 µg.
