# legislative_bodies.html — Every Seat, Every Office

Live page: https://welcometoyourgalaxy.github.io/maps/legislative_bodies.html

A directory map to go with the story map `legislature.html` (The Vote Comes Last). The story map explains how the
parts of a legislature work on one another; this map shows which bodies exist in each country, who sits in them and
who heads them. The lists of lawmakers used to sit on the Global Legislative Accountability Map (repository
`legislative-map`) and now live here.

## What is on it
- Points: houses of national legislatures, legislatures of territories, committees, party groups and caucuses,
  audit offices, ombudsmen, election commissions, anti-corruption agencies, constitutional and supreme courts,
  libraries and research or budget offices, ethics offices, assemblies above the country, state and provincial
  legislatures, and local councils (on at the start, read from a separate file).
- People, listed in each country's card and found by the search box, not drawn: heads of state and government,
  presiding officers, clerks, deputies, floor leaders, whips, committee officers, and every sitting member with a party.
- Shading: one house or two, people per seat, seats, staff per seat, standing committees, share of seats with a name.
- The page shell is the Infiltration Map's: the same five basemaps, globe or flat map, stars, Whole world button,
  boxes that pull up. The stylesheet is read from `../government-gangs-src/app_template.html` and the basemaps from
  `../secret-society-src/basemaps.js` at build time, so design changes there carry over on the next build.

## Files
- `legislative_bodies.html` (repo root): the page, with every point and the per-country summary inside it.
- `legislative-bodies/<ISO3>.json` (repo root): one file per country, read when a country is opened: houses in full,
  officers, members, parties.
- `legislative-bodies/councils.json`: the local councils. `legislative-bodies/people.json`: the name index for search.

## How it stays current
- `.github/workflows/legislative-bodies-refresh.yml` rebuilds everything every Monday (and on any push to this
  folder): Parline, Wikidata, each parliament's own committee list, then `assemble.py` and `build.py`. It follows the
  same `tools/live.py` routine as the other weekly jobs. A run whose members, placed bodies or councils fall by more
  than 15% is refused and last week's map stays.
- In the browser, two things are read from Wikidata's query service when a card opens: a country's head of state and
  government, and whether a body is now recorded as dissolved or replaced. IPU Parline cannot be read from a browser
  (it sends no cross-origin header), so it is weekly.
- Members come from `officials/` in this folder. `refresh_members.py` first brings the lists that OpenSanctions carries
  (source `os`, 186 lists) up to date from `../holders/`, then puts in the lists of `data/members_read.json`, which
  `tools/fetch_members.py` reads every week from Wikipedia's member lists and parliaments' own pages for houses
  OpenSanctions lacks. Add a house, or a new term's page after an election, in its `SOURCES`. Any other list
  (`wd`, `wp`, `wl`, `of`, without a `read` date) stays as read in December 2026. Officeholders come from
  `../holders/` and the government charts from `../govtree/`, both rebuilt on Sundays by their own jobs.
- `data/members_hand.json` holds the houses with no page that can be read again: one list each, found in the press, a
  gazette or an election commission's results. The page shows the date and a link beside each. `until` is the month to
  look again; the run log then says "members to look up again". A working row for the same house in SOURCES wins.
  Not read, and why (2 January 2027): Central African Republic (only provisional first-round names are public),
  Djibouti (the candidate decree gives a 404), Cambodia's Senate (scanned images), Maldives (refuses automated access),
  Namibia's National Council, Yemen's Shura Council (only the 2001 members), Ethiopia's House of the Federation.
  Eritrea and Haiti have no sitting parliament. Malawi's seats in Mangochi East and Nsanje South were annulled.
  Nigeria votes in early 2027: renew both houses in June.

## Pulled from How To Make A Law (how_to_reach_them.html)
- `../govtree/Q*.json`: every body Wikidata places under a country's or a first-level division's legislature. Houses
  of regional legislatures, committees, party groups and staff offices (kind `service`) are taken; anything else is
  left. Coordinates the charts lack are read by `fetch_wikidata_extra.py` (`wd_gt_coords.json`).
- The offices that direct those bodies (`a` / `al` in the charts) become "Posts that exist inside the legislature",
  with the holder from `../holders/` where there is one. Posts that are plain membership are left out.
- `../tools/local_bodies.json`: the council and head the law gives every local unit, shown in the country card.

## Committees from the parliaments themselves
`tools/fetch_official.py` has one function per parliament that publishes its committees as open data. Its list
replaces Wikidata's for that parliament's national houses, and a chair is shown where the data names the current one.
Read so far: United Kingdom (and the Scottish Parliament), United States, Poland (with chairs), Norway, Netherlands,
Iceland, Israel, Brazil (Chamber), Chile (Chamber). The last good copy is `data/official_committees.json`.
`tools/committee_pages.py` reads the rest from web pages: one row per list in `PAGES` (country, house, address, reader,
fewest committees to accept), from a parliament's own site where it can be read and from Wikipedia where it cannot. A list
that cannot be read, or comes back shorter than its floor, keeps its last good copy. Nigeria's two lists are documents:
the House's is read each week, the Senate's is a scan dated 7 August 2023 and was typed out once, and both say so.
`assemble.py` joins a committee that is on both a parliament's list and Parline, and keeps Wikidata's committees for a
house whose own list was not read.
`data/committees_hand.json` holds the lists found once (2 January 2027: 60 lists, 1,112 committees, 52 countries), for houses
the job cannot read: the address, the date of the source (`on`), the month to look again (`until`), the names as published,
the chair only where the source is recent enough to trust, and `same`, which ties a name to Parline's English one. A list
read each week always wins over one kept by hand. When `until` passes, the committees stay, the chairs are hidden and the run
log says "to look up again". Best way to renew one: search the news in the country's language for the committees being formed.
Refuse automated reading (403): Uruguay, Chile's Senate, Mexico's Senate, Malta, Portugal, North Macedonia, Moldova, Iraq,
Georgia, Malawi, Morocco's lower house. Certificate or timeout: Pakistan's National Assembly, Romania's Deputies, Zambia,
Uganda, Nepal, Botswana, Eswatini, Zimbabwe, Jordan, Costa Rica, Panama, Egypt. No list in the page as sent: Austria, Hungary,
Slovakia, Montenegro, Albania, Guatemala, Tunisia, Canada's Senate, Latvia, Argentina's Senate, Kenya's Senate. Wikipedia's
lists for Bangladesh and for Nigeria are out of date and not used. Partial in the hand file: both houses of Liberia, Eswatini's
Senate, Austria's Federal Council. Still without a list: Uruguay, Yemen, North Macedonia, Portugal, Papua New Guinea, Palau,
Barbados, Botswana, Algeria, Bhutan, Ethiopia (new house of October 2026), Iran, Bahrain, Namibia, Nicaragua, Tajikistan,
Equatorial Guinea, Paraguay's Senate, Guinea-Bissau, and no sitting parliament in Afghanistan, Myanmar, Haiti, Kuwait and Sudan.
Not tried or not written: Denmark (no end dates in its data), Finland, France, Germany, Italy, Switzerland, Brazil's Senate, Taiwan.

### Who chairs each committee
`tools/committee_chairs.py` opens the page each committee has on its parliament's site and takes the chair's name: one row
per list in `RULES` (the words that mark the chair, and how many lines from them the name stands), `SHARED` for
parliaments that put every committee on one page, `PAGE` where the names are on a sub-page. Sites are read side by side, one
page every 1.5 seconds each, robots.txt obeyed. The open-data adapters in `fetch_official.py` give the chair themselves
(UK, Scotland, US, Poland, Brazil, Netherlands, Iceland, Lithuania). In `committee_pages.py`, `chair=True` marks a Wikipedia
table that is of the sitting term (Bulgaria, Spain, Philippines, Russia's Duma); **after an election check the term before leaving it on**.
Not used because the table is of an older term: Australia, India, New Zealand, Venezuela, Thailand. A chair not read this week stays 35 days.
No chair to be had: pages of Trinidad, Vanuatu, Lebanon, Cuba, Oman, Bosnia, Peru's Senate, Colombia's House and Turkey name none;
Paraguay's robots.txt says no; Iceland's and Chile's sites answer 403 (Iceland's open data has it); Tanzania's certificate fails.
Not written yet: Norway, Croatia, Israel, Chile (Chamber).

## Audit offices, ombudsmen, election bodies, courts, anti-corruption agencies, libraries and budget offices
`tools/office_lists.py` reads lists that name one office per country into `data/office_lists.json`:
- ombudsman: the International Ombudsman Institute's directory (a PDF, with incumbents and addresses) and GANHRI's members
- audit: Wikipedia's list of supreme audit institutions. election: International IDEA's 215 country pages (every 28 days)
- court: Wikipedia's "List of national supreme courts" and "Constitutional court", with Wikidata's website and location
- anticorruption: Wikipedia's "Anti-corruption agency", then `tools/offices.json`
- research: the front page of every national parliament (a link to its library, budget office or research service, every 28 days),
  the World Directory of Library and Research Services for Parliaments at bcn.cl (slow, every 28 days), the EU fiscal institutions' network
- intl: `tools/offices.json`

`tools/offices.json` holds offices no list names, each confirmed by hand with the page that says so. Those with a Wikidata number are
read there again each week and leave the map once Wikidata marks them ended; the others have to be looked at by a person.
Closed to automated readers, do not retry: INTOSAI, Council of Europe, IMF, OECD, iaaca.net. UNODC's agency directory is gone and its
GlobE network names no members in public. `assemble.py` adds an office only where the country has none of that sort at that level, and
gives an office already on the map the head the directory names. `tidy()` in the same file drops private groups and closed offices
Wikidata has in these classes and corrects national/regional.

## Who leads those offices
`tools/leaders.py` reads, each week, into `data/leaders.json`: the African (AFROSAI-E) and Caribbean (CAROSAI) audit associations' member
pages; the fact boxes of the articles named in `tools/leader_pages.json`, on the office (`off`) and on the post (`post`); and Wikidata's
dated holders of the post (`wd`) or head of the office (`own`) through QLever. `choose()` settles between them: the post's article, then the
office's, then a dated Wikidata holder of the last six years; a newer start date on Wikidata beats an older page; a page not edited for 18
months is not used; a person the page's own list shows as gone is replaced by the one it shows sitting.
In `leader_pages.json`, `text` allows a sentence or list where there is no box, `not` names people known to have left whom a page still
shows, and `hand` is the successor with the report that says so, used until a source names somebody else. Look at `not` rows first when
adding names: on 1 Jan 2027 about one page in ten was behind. Not readable: OLACEFS (403), PASAI (401), EUROSAI (certificate), ASOSAI (404).
`loc` and `field` are an article in another language and the field of its box that names the leader (`as`: how the name is
spelled there and in Latin letters, without which a name in another script is not used; `t` the title in English). `site` is a page
of the office's own website and the name confirmed there: the job looks for that name again each week (`see` is its spelling on the
page), keeps it up to 90 days after it scrolls off a news page, and logs `no longer on its page` after that. Official pages can be
stale too, so check the term dates before adding one. `hand` rows end two years after their report (`report too old` in the log).
`list` is for a ministry that runs the elections: the country's file in `holders/` and how the post is called there (`as`: how it spelled
the minister when checked). The name confirmed by hand stays until that list names one other person, who then takes the office.
Names from memory are not good enough: of about 55 checked on 1 Jan 2027, about 15 had been replaced during 2026.
Ivory Coast's electoral commission (dissolved 6 May 2026) and Benin's (suspended July 2026) are off the map (`GONE` in
`tools/office_lists.py`); add the successors when they exist. Bangladesh's human rights commission had no members on that day.
CAROSAI answered on 1 Jan 2027 and refused (403) the same day; its last reading stays, with its date on the card, until it answers again.
Full-text search on Wikipedia is throttled hard; ask for exact titles in batches.

## State and provincial assemblies from the law
`tools/first_level.py` has one row per country whose law gives every province, region or county an assembly (`LAWS`: the
Wikidata class of the unit, the body's name, units expected, the article or page that says so, units to leave out). It
reads the units each week; `assemble.py` keeps the bodies Wikidata already has, moves the ones filed as local councils
(Japan, China, South Korea) up to this layer, and adds the rest. Last good copy: `data/first_level.json`.
Left out, for want of a source or because no council sits: Sri Lanka (dissolved 2017 to 2019), Finland's 21 wellbeing
counties (no usable class), Congo, Djibouti, Somalia, Tajikistan, the Maldives, Sudan, Syria, Yemen, Egypt, Zimbabwe,
Burkina Faso, Mali, Niger, Madagascar, Nouakchott, and South Jeolla with Gwangju. Taiwan's and Ireland's county councils
are on the map as local councils.

## Local councils from the law
`tools/local_units.py` reads every municipality, district and county that `../tools/local_bodies.json` says has a council,
from Wikidata (QLever, one question every ten seconds, for 25 minutes at most; the oldest lists first, so what is not reached
one week is read the next). Last good copy: `data/local_units.json`. `assemble.py` leaves out a place whose council has its
own Wikidata item, writes the rest to `../legislative-bodies/councils_law.json` (columns: name, latitude and longitude times
1,000, steps between item numbers), and drops Ukraine's councils from before the hromada reform. To add a country, add its
law to `local_bodies.json`; both maps then use it. Cards name the law, not seats or members, which are not known here.

`local_units.tidy()` runs when the map is assembled. It takes out units that Wikidata still lists but that no longer exist
(Estonia before 2017, Turkey's towns closed in 2014, England's areas planned for 2028) and second items for one place.
When a new country is added, compare its count with the official one and add a rule there if it is too high.

## Party groups and officers

`tools/house_boxes.py` reads the fact box of each legislature's article on the English Wikipedia: party groups with seats and
side, speakers, deputies, floor leaders, whips. `data/house_titles.json` says which article is which house; add a line there
for a house that is missing. The result is `legislative-bodies/houses.json`, loaded when a card opens. Where a list adds up to
more than the house, an alliance becomes the heading of its own parties, and a second way of counting the same members goes.

`tools/house_officers.py` fills in deputy speakers and group leaders the English article leaves out: parliaments' open data
(`OPEN`), their own pages (`PAGES`, one small reader each) and the same article in other languages
(`data/house_officer_titles.json`). `assemble.py` shows the parliament's own names first, then the English article's, then
`data/house_officers_hand.json` (confirmed by hand, each with a source and the day the term ends; the log says which to look up
again), then another language, which counts only when it names the same speaker and was edited within a year. Refuse or block
automated reading: Australia, Denmark, Iceland, Finland, Portugal, Moldova, Georgia, North Macedonia, Morocco's lower house,
France's lower house, Switzerland, the Philippines. Wikidata hardly records these posts.

## Rebuild
    python3 -I tools/fetch_parline.py RAW            # IPU Parline: chambers, specialised bodies, parliaments
    python3 tools/fetch_wikidata.py RAW              # Wikidata: one file per kind of body
    python3 tools/fetch_wikidata_extra.py RAW        # countries, places, bodies found by name, chart coordinates, excluded classes
    cp data/official_committees.json RAW/ ; python3 tools/fetch_official.py RAW ; cp RAW/official_committees.json data/
    cp data/first_level.json RAW/ ; python3 tools/first_level.py RAW ; cp RAW/first_level.json data/
    cp data/local_units.json RAW/ ; python3 tools/local_units.py RAW ; cp RAW/local_units.json data/
    python3 -I prep_parline.py RAW                   # -> data/parline.json
    python3 -I assemble.py RAW OFFICIALS_DIR         # -> data/world.json and ../legislative-bodies/
    python3 make_plate.py                            # only when the Infiltration Map's plate changes
    python3 build.py                                 # -> ../legislative_bodies.html

`OFFICIALS_DIR` is `officials/` in this folder. It moved here from the `legislative-map` repository on 30 December 2026, with the scripts that build it (`officials-tools/`, see its README). After `assemble.py`, run `python3 -I more.py` to write `../legislative-bodies/more/<ISO3>.json`: earlier members, candidates, party ratings and members scored on their own votes, which the country card reads when it opens. RAW is about 80 MB and is not kept
in the repository. Wikidata's query service times out on the class search if several classes are asked for at once,
so `fetch_wikidata.py` asks for one class at a time and then reads properties 250 items at a time.

## Rules the data follows
- Nothing typed in by hand, except the Nigerian Senate's committees (a scanned list). Every body links to its Wikidata item or its Parline code.
- A head is shown only where Parline, the parliament or the ombudsman directory names one. Wikidata's chair and office-holder statements seldom carry an end
  date (the Senate Energy Committee still listed a senator who left in 2025), so `assemble.py` blanks them.
- Officers from `../holders/` are kept only if the post's title names a legislature, a committee of one, a whip or a
  floor leader. Of the 752 kept, 668 are in Spain's parliament; the source carries no other parliament's committee
  posts in full.
- Watchdog bodies come from Wikidata by class, plus a name search for audit, ombudsman, budget and ethics offices
  (which have no dependable class). Laws, court cases, posts, internal audit units of armies and police, and NGOs are
  filtered out by class and by name; the list was not read one by one.
- Left out and counted on the Method page: legislatures with no level recorded, committees and groups with no
  country, items with no name in nine languages, bodies with no location (listed, no point).

## Where each layer stands (2 January 2027)
| Layer | On the map | Measured against | Next step |
| --- | --- | --- | --- |
| Houses, presiding officers, clerks | 286 houses | IPU Parline's own list: all of it | none |
| Sitting members | 45,365 (43,973 of 46,012 seats named, 96%) | seats in sitting parliaments; houses Parline marks suspended or replaced are not counted | the lists named under `members_hand.json` above; China's last 260; turn hand lists into weekly ones |
| Committees | about 4,500 | 4,124 standing committees reported to Parline by sitting houses; counting no country above what it reports, about 3,540 (86%) are on the map | more rows in `committee_pages.py` or `data/committees_hand.json`; the countries still without a list are named above |
| Party groups | about 6,000 with seats in about 947 legislatures, in the card of each house; 854 more with a point | Parline's per-house counts (1,478 groups in 198 national houses) | houses whose fact box has no list |
| Officers below the speaker | about 2,500 from the fact boxes, about 2,180 committee chairs, 752 others (668 of them Spain); a deputy speaker named in about 230 of 286 national houses, a group leader, floor leader or whip in 91 | every committee chair, whip and deputy | group leaders in about 195 national houses, mostly where parliaments print no list; deputy speakers in about 55; chairs for the lists named above as not written; deputy chairs |
| Staff offices | 107 | unknown | Wikidata only |
| State and provincial legislatures | about 2,270 | every unit in the 64 countries of `first_level.py` (1,385), and Wikidata's own list for the federations | the countries listed as left out above; seats and websites |
| Local councils | about 137,800 in 84 countries by law, plus Wikidata's own | 191,524 municipalities on Wikidata | laws not read yet: China, Iraq, Vietnam, Switzerland, much of Africa and Asia; United States cities and towns; Thailand (1,868 of 7,850), Senegal, Malta and Mozambique are part-read; Turkey's 388 small towns; Philippine barangays (4,670 of 42,000); Russia's rural settlements |
| Audit offices, ombudsmen, election bodies | a national audit office in 196 countries and territories, an election body in 201, an ombudsman or rights commission in 163 | about 195 countries each | leaders named: audit 156 of 201, election 135 of 210, ombudsman 209 of 251 |
| Highest courts | 206 countries and territories, every one of the 193 with a parliament | 193 | leaders named for 264 of 340 courts |
| Anti-corruption agencies | 133 countries | not every country has one; in some the ombudsman, the police or a prosecutor does the work | the 66 with a parliament and none on the map, to check one by one; leaders named for 74 of 146 |
| Libraries, research and budget offices | 85 countries | nearly every parliament has a library | 110 parliaments; 83 front pages refused the reader, timed out or failed on their certificate |
| Assemblies above the country | 57 bodies | no full list exists | seats of those without a fixed one; check against the IPU list of parliamentary assemblies |

## Commit routine
Add `legislative-bodies-src`, `legislative-bodies`, `legislative_bodies.html` and the workflow, commit as
Claude <noreply@anthropic.com>, and push to main.
