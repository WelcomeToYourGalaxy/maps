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
   - `other/iodine/`: IODINE_RELEASE_4.zip, unzipped (https://www.ars.usda.gov/ARSUserFiles/80400535/Data/Iodine/IODINE_RELEASE_4.zip)
   - `other/cnf/`: Canadian Nutrient File, all files, unzipped (open.canada.ca, dataset 1b6139bd-ed7e-4043-bc28-ff00e10f3109)
   - `other/cofid.xlsx`: McCance and Widdowson's Composition of Foods Integrated Dataset 2021 (gov.uk)
   - `kalac/k16.txt`: Kalač (2016) Edible Mushrooms, turned to text with `pdftotext -layout book.pdf k16.txt`
2. `python3 eating-src/nutrition/make_reference.py /path/to/that/folder`
3. `python3 eating-src/apply_nutrition.py slavery_pain_death_free_eating.html`

To add a new table, write one function in `make_reference.py` that returns entries shaped like
the others (`id`, `src`, `name`, `cls`, `raw`, `desc`, `n`) and add it to `main()`.

## Rules the figures follow

- Per 100 g fresh weight of the food as analysed. Nothing is estimated.
- A nutrient with no figure is left blank and counts as nothing in a combo.
- Where two tables cover one species and part, the order is USDA, Canadian, West African table,
  BioFoodComp, the UK table, Kalač, Duke; a later table only fills nutrients the earlier ones lack.
- The UK table gives no Latin names; only the foods hand-linked in `nutrition/cofid_names.csv` are read.
- Mushroom figures from Kalač are per 100 g dry matter. A row that also gives the dry matter share is
  turned into fresh weight; a species with no such row stays on a dry-weight basis and is marked dried.
- Energy is worked out from protein, fat and carbohydrate (4, 9, 4 kcal per gram) where a food has those
  three on record and no energy figure. The food is marked.
- `reference.json` also holds `fallback`: for each nutrient, the richest raw foods in each group of foods
  that fail the page's rules, ordered from least harm to most. The order is set in `TIERS` in
  `make_reference.py`.
- Duke gives amounts in parts per million, often as a low-high pair. The low figure is taken
  as fresh weight only when the pair differs by the water share Duke records for that part.
  Every other Duke figure is shown on the food as recorded and is not counted.
- Duke's beta-carotene is turned into vitamin A at 12 µg to 1 µg.

## Where plants live without humans needed

`nutrition/make_wild.py` turns Kew's World Checklist of Vascular Plants into `wild_names.tsv.gz`,
`wild_dist.tsv.gz` and `areas.json`. They cover every plant species in the checklist, so a plant added
to the page later is picked up the next time `apply_nutrition.py` runs (the workflow runs it on every
push). Run `make_wild.py` again only to take in a newer checklist.

## Recipes

`recipes/dishes.json` holds the known dishes and the fill-in templates. An ingredient is a Latin name
(or `=Name` for a food with no Latin name; `a|b` takes the first one found where the viewer is). The
page looks each ingredient up among its own foods when it loads, so a dish appears, drops out or changes
with the foods on the page and the place chosen. To add a dish, add an entry and run `apply_nutrition.py`.
The templates name roles (sweet fruit, mushroom, sour, oil and so on); `recipes/recipes.js` works out
each food's roles from its category, how it is eaten, and its figures, so new foods join the mixes on their own.

## The other chat's export

`raw/export/nutrient_figures.csv` is read by `kuhnlein_entries()` in `make_reference.py`. Only its "table row"
figures are used (Kuhnlein and Turner's per-100-g-fresh tables). Fruit, flower, mushroom and seaweed rows become
food figures; leaf, shoot, root and seed rows feed the outside-the-rules lists. The export's line-read rows are
not used: they have not been checked page by page.

## Wild animal parts (added)

`make_reference.py` reads the McGill "Traditional Animal Foods of Indigenous Peoples of Northern North America"
nutrient tables (put the `nutrients-*.xls` files in `<raw>/tafi/`). Raw samples only. For each animal-part row on the
page it takes the median across species (each species first reduced to the median of its own samples). Vitamin A, D
and E cells carry their own unit and are converted; selenium is printed in mg and turned to micrograms; "trace",
"<x" and "below detection limit" stay blank. In `manual_map.csv` a link can now name two sources joined with `+`
(`tafi:Liver+usda:13325`): the first supplies every nutrient it has, the second fills only what the first lacks.
`provenance.json` records which source each figure came from.

AnFooD 2.0 (`<raw>/other/anfood2.xlsx`) is read by the same function as BioFoodComp.

## Per-animal figures, the animal chooser and the all-figures table (added)

`reference.json` now carries `animals`: one line per animal measured for each animal-part row (wild animal tables,
uFiSh 1.0 raw fish and shellfish in `<raw>/other/ufish1.xlsx`, the BioFoodComp meat sheet for insects and a few more
wild animals, and the wild meat sheet in `<raw>/wildmeat/input_data.csv`). `use: 0` lines are shown but never counted:
kept or farmed animals, and the wild meat sheet, whose units are not printed (read as g per 100 g wet weight; figures
over 100 times off their column are left blank and named in the note). The page embeds the list as `N.D`.
`panel.js` uses it for the "Animal found" chooser (swaps a part row's figures for one animal's or one group's) and for
the spread table under each animal food. `nutrition/sheet.js` is the "All Nutrition Figures" table: every food, every
nutrient, sortable, with the per-animal lines optional.

## Line-read figures: what the check found

The other chat's export holds 6,304 figures read from running text (not tables). 1,432 concern a species on the page;
338 of those (87 passages) are for a fruit, pulp, flower or pod with a per-100-g basis. All 87 passages were read
against the source text. Most fail: the figure belongs to a neighbouring species or to the leaves or seeds, the
weight basis is missing, or the scan is garbled. One source only repeats the Kuhnlein and Turner tables already in
use. Six passages pass and are in `nutrition/checked_passages.json`. Not yet read: rows whose basis is given only
as "fresh", "dry" or a percentage without "per 100 g".

## Wild meat sheet: now counted (changed)

Its rows are counted like any other animal, with minerals read as g per 100 g wet weight. The earlier rule that
blanked figures 100 times off their column's median is gone: it wrongly flagged four deer livers whose phosphorus
(about 400 mg) was right. `WM_FIX` in `make_reference.py` now lists each changed cell by hand, with the reason, and
every change is written into the row's note with the printed figure. Each animal-part profile is now the median over
all counted animals from all sources (`part_entries()`), same-Latin lines reduced to one first.

## ASEAN table, recipes box, stars (added)

`asean_entries()` reads the ASEAN Food Composition Database (2014) from `<raw>/asean/asean.txt`
(`pdftotext -layout` of the PDF). Only rows that come out as exactly 22 figures are used. Fruit, fruit-vegetable,
flower and mushroom rows, raw only. The Recipes box now lists every recipe (known dishes A-Z, raw then cooked, then
the mixes by rule); the place-based recipe finder is gone, and the calculator's "Sort this combo into dishes" button
is unchanged. `panel.js` paints a fixed star field behind the map (the map draws nothing outside the Earth).

## Norwegian table (added)

`norway_entries()` reads the Norwegian Food Composition Table 2026 (`<raw>/norway/mvt2026.xlsx`, downloaded from
Mattilsynet). It has no Latin names, so `NOR_NAMES` ties 19 raw berries and mushrooms to one species each by hand.
Each cell's source code is checked: estimated, imputed, borrowed-from-a-similar-food, cooking-loss and
below-measurement figures are dropped; natural zeros are kept. It comes after the other tables in `SRC_ORDER`, so it
fills only nutrients they lack. The Finnish (Fineli) and Danish (Frida) downloads are still refused from this workspace.
`make_mushroom_minerals.py` stays out of use: its X-mark reading misplaces marks (it gave Boletus edulis calcium as
both "under the lowest" and "over the highest" range) and the book's figures are dried-weight ranges anyway.

## Water on the map, drag line, recipe types (added)

`panel.js` adds a Map button to Water (every lake, river, stream, pond and drinking-water tap from OpenFreeMap's
OpenStreetMap tiles, drawn to street level) and to the sea salts (the sea). A draggable line sits between the
foods on the map and the full list. Each dish in `dishes.json` has a type `t` (`types` lists their order); the
Recipes box is grouped by type. Cooked dishes flag foods with small swallowed seeds: cooking kills them, so they
must come out first; foods whose seeds are spread through the flesh (`HARDSEED` in recipes.js) get a stronger
warning. Common figs are exempt because their seeds are empty shells. `PAGE_EDITS` also carries the found-dead wording.

## Hardiness zones and mineral deposits (added)

`zones/make_zones.py tnn.nc` turns the World Bank CCKP ERA5 "tnn" layer (coldest night of each year, averaged
1991-2020, `wbg-cckp.s3.amazonaws.com/data/era5-x0.25/tnn/...annual-mean...1991-2020.nc`) into `zones/zones.png`:
one grey pixel per 0.25 degrees, value = USDA half zone (1 = 1a ... 26 = 13b), 0 = sea (global-land-mask).
`zones/make_food_zones.py pfaf_*.json EcoCrop_DB.csv` gives each plant a zone range: the "Hardiness" column of
Plants for a Future's genus search lists (pfaf.org/user/DatabaseSearhResult.aspx?LatinName=<genus>), else FAO
EcoCrop's killing temperature at rest (KTMPR, github.com/OpenCLIM/ecocrop) as "this zone and warmer".
The page draws the zone layer as tiles made in the browser (protocol `zonetile://`), so it works on the globe.
`minerals/make_minerals.py` (see the next section) makes the dots and shaded areas behind the Map buttons on rock salt,
baking soda, slaked lime and edible clay.
Water's Map button shows OpenStreetMap fresh water (OpenFreeMap tiles); the sea salts show the sea.

## Ratings from the records, food bars, zone switches, world ground layers (changed)

The page no longer shows an "ease and speed of growing" rating. The second digit of each row's seven-digit rating
string is still there, because other sessions add rows in that shape, but nothing reads it.

`panel.js` now works out two ratings itself when the page loads, for every food with records on the map, so a food
added later is rated by the same rule (foods with no records keep the digits typed on their row):
- Availability: 3 = recorded in 100 or more map squares in three or more of the six parts of the world
  (`regions.json`); 2 = 25 or more squares; 1 = fewer. A situational food is always 1.
- Who it can feed: points (up to 7) from map squares (300+ = 3, 100+ = 2, 25+ = 1), months in season (6+ = 2,
  3 to 5 = 1), keeps when dried or ground to meal (1), and energy per 100 g (100 kcal or more = 1, under 30 = minus 1).
  Strong takes 3, 4, 5, 6 points for one person, family, community, beyond; possible takes 1, 2, 3, 4.
  A situational food is never above possible for one person. Each food's own points are listed under
  "Who it can feed" on its row. Records per square were tried as a measure of how common a food is and dropped:
  they follow how many people use the recording apps, not how many plants there are.
  Not counted, because no worldwide figures were found: yield per plant, and what animals take first.

`seasons/make_seasons.py PAGE` fetches the months: iNaturalist observations annotated "fruits or seeds" (fruit
categories) or "flowers" (flower, pollen and nectar categories), and GBIF records by month for mushrooms, each for the
half of the world (north or south of the equator) where the food has more map squares. It writes `seasons/seasons.json`
and skips names already there, so it can be stopped and run again. It takes about an hour from empty. `apply_nutrition.py`
embeds it as `N.S`: a month counts when it holds at least half the records of the busiest month; names with fewer
than 40 dated records are left out and show "season not known". Run it again after new foods are added.

Each food in the list is now a closed bar (name, Latin name and part, verdict, Map and + Add buttons) that opens to
its details; "Open foods" in the menu opens them all. "+ Add" is always shown. The hardiness-zone line sits beside the
region line. The zone key on the map has one button per zone to switch it off or on, plus All and None.

`minerals/make_minerals.py mrds.csv minfac.csv whymap_karst__v1_poly.shp clay_15-30cm_mean_5000.tif` now joins:
USGS MRDS deposits (mostly United States), USGS mineral operations outside the United States (minfac), Wikidata places
typed as salt mine, salt pan, salt dome, salt deposit, salt lake, soda lake or limestone quarry (`--wikidata` refreshes
`wikidata_sites.json`), and two world layers written to `minerals/rocks.png` (1/8 degree a pixel; bit 1 limestone-type
rock and bit 2 salt-bearing rock from the World Karst Aquifer Map, BGR/IAH/KIT/UNESCO 2017; bit 4 soil that is 35% clay
or more at 15 to 30 cm from SoilGrids 2.0). The page draws the grid as shaded areas under the dots (`rocktile://`).
No world layer was found for soda minerals, so baking soda and natron has dots only.

The calculator's "share of sugar a helper blocks" setting and its paragraph in Helpers and Pairings are gone.

## More mineral places (added)

`make_minerals.py` now also takes `--med MED_export.csv` (Mineral Evolution Database: localities where halite, a soda
mineral, calcite or aragonite, or a clay mineral is listed at the place itself; its localities come from mindat.org to 2019),
`--ores "Mineral ores round the world.csv"` (a reduced copy of USGS MRDS; adds nothing new over mrds.csv but is read anyway)
and `--rocks complete.csv` (Global whole-rock geochemical database, Gard et al. 2019: samples named limestone, chalk, marl,
travertine, calcrete, clay, claystone, kaolin, bentonite, evaporite, halite or trona). The mineral lists are `MED_MIN` and
`ROCK_NAME` in the script. Foods with no map records now say on their row that their ratings were set by hand.

## Groups on the map, key boxes, recipe rows (added)

The page's own script (outside the nutrition block) now lets whole groups go on the map: "+ Map" on any category,
subcategory or food type, and "Show all listed foods on the map". A group is drawn in one colour from the occurrence map
service, its species split into requests of 250, and it follows the filters that are on. The "On the map" list sits under
the foods list with its own fold button. The density squares can be hidden. "Open foods" opens every group as well.
In `panel.js` the not-alive key and the zone key fold down without taking anything off the map, and each not-alive layer
has its own colour swatch and take-off button. In `recipes.js` every recipe is a closed row with its foods and energy;
the dishes sorted out of a combo open by default.

## No map limit, stacked zones, Safety Warnings (added)

Any number of foods and groups can be on the map at once; colours after the first eight are spread round the wheel,
skipping orange and yellow. Not-alive groups (the Not alive category, Water and minerals, its food types) have a
"+ Map" button that turns on their water, sea and ground layers. Several plants' hardiness zones can be shown together,
shaded darker where more of them overlap. The rule-built recipes in `recipes/dishes.json` now have names of their own
instead of repeating their type.

`hazards/fetch_pfaf.py PAGE RAWDIR` fetches the "Known Hazards" note from Plants For A Future for every plant on the page
that carries a warning (the raw notes stay out of the repo). `hazards/make_hazards.py RAWDIR/pfaf_hazards.json` writes
`hazards/hazards.json`: for each plant, the harmful substance or effect each note names, the parts it is tied to and the
conditions given (raw, unripe, in large amounts, known only in related plants, and so on), picked out by keyword. No
sentence is copied. `apply_nutrition.py` embeds it as `N.H`; each food with a warning shows the result under its warning,
and the "Safety Warnings" top button lists every food with a warning, searchable, grouped by subcategory.
Two rows carried a bare 1 as their warning; the page shows them the standard hazard line.

## Recipe order, animal search (added)

`recipes.js` counts, for each dish, how many of the essential nutrients (every daily target) it holds any of, from the
figures on record, and shows it on the dish's bar. The Recipes box has an Order menu: by type with the most-covered
dishes first inside each type (the default), or all dishes together, most covered first. Mixes by rule have no fixed
foods and come last. The calculator's "Animal found" is now a search box with a list of matches (animals, narrower
groups and broad groups; the hidden `#nuAnimal` select still holds the choice).

## Combos side by side, squares held to the wild test, recipe nutrient filter (added)

- Build combos works out 6 different sets at once and shows them as columns of one table (`grid()` in `panel.js`);
  More combos adds 6 more. Where no set reaches every target, the first set holds the short targets at the best
  reachable level and later sets may fall up to 5% further short, so they can differ.
- Squares picked on the map count a plant only if it is recorded in them and lives wild in a local area they lie in.
  `nutrition/make_cell_areas.py` writes `cell_areas.json` (which Kew/TDWG level-3 areas each map square touches) from
  `level3.geojson` in github.com/tdwg/wgsrpd; `apply_nutrition.py` embeds it as `CA`. Whole world counts a plant
  if it lives wild anywhere. The "Only the foods showing in the foods box" place choice was removed.
- A bar at the bottom of the map stays while squares are picked, with Change squares and Clear squares.
- Recipes: every dish has an "All essential nutrients" drop-down (amount, target, share), and the "Filter by nutrient"
  ticks at the top show only dishes holding the ticked nutrients, richest first.
- Calculator results come in two labelled parts: "All sets side by side" (the table) and "One set at a time"
  (one set in full, with Previous / numbered / Next set buttons).
- The boxes opened from the top buttons have Back and Forward buttons (main page script: boxHist in showInfo).
