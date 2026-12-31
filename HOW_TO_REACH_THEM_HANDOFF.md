# How To Reach Them — handoff

**Live:** https://welcometoyourgalaxy.github.io/maps/how_to_reach_them.html
**Files in this repo:** `how_to_reach_them.html` (one self-contained page),
`world_lowest.topojson` (48,263 jurisdictions), `atlas-plate-how-to-reach-them.webp`
(the Atlas basemap plate with this map's cartouche), `govtree/` (one
government chart per country, §0 round twenty-four), `contacts/` (670,845
buildings in 2° cells, §11), and `tools/completeness.py` and
`tools/keycheck.py`, which are the two measurements every round starts with
(§0). `tools/local_bodies.json` (built by `tools/build_local_bodies.py` and
`tools/build_local_bodies_41.py` and `_42.py`) is the council and head each
country's law gives every local unit (rounds forty to forty-two).

`muni/` (the contact shards, 513 files) and `tools/build_muni.py`, which
builds them, hold **100,725 records from sixteen sources** as of round
thirty-two: ten registers (Italy, Spain, Quebec, Poland, the United States,
France, the Netherlands, Norway, Brazil, Argentina), three worldwide fills
(OpenStreetMap boundary tags; the town hall inside a municipality's
boundary; the website of a place's own government body on Wikidata),
the US .gov register (`GOV`), Brazil's municipal address rule (`BRD`,
the one source whose address is built and then opened), and
`tools/hand_sites.json`, the countries and regions whose site was read by
hand from the government's own portal. Finland is the one register of the
original eight not rebuilt (§0000000).

The map answers one question: who can a member of the public contact to make a
law, where they live, at every level of government above them — and what can
each of those offices actually do about it, how do you reach them, which routes
work more often than others, and what stops them.

---

## 0. What every round does, in order

Do these four things in every round from here on. The first two are
scripts in `tools/` and take under thirty seconds between them; rounds
seven, twelve and nineteen each spent most of a round on work one of them
now does.

1. **Measure.** `python3 -I tools/completeness.py` (and `--cover` for how
   many municipalities show a council). Since round forty-two this answers
   from the sandbox too. It prints the chart
   below from Wikidata itself, per layer and per field, and then every
   country ranked by how many municipalities it holds with how much of
   each field. Paste both tables into this file under the round. Do not
   copy the previous round's figures forward: the underlying data moves,
   and three rounds in this file built on a number that had stopped being
   true.
2. **Ask which codes exist**, for whichever country the chart points at:
   `python3 -I tools/keycheck.py DEU POL HUN`. It lists every
   literal-valued property that country's municipalities carry, ranked,
   with the contact fields marked. Rounds seven and twelve both asked
   whether a country carried the code they expected, got a miss, and
   wrote the country off; Germany was written off twice that way and
   carries `P439` on 81%. Ten seconds against most of a round.
3. **Ship something.** Nine of twenty-one rounds shipped records; five
   shipped nothing at all but a sharper account of what was blocked. A
   survey is not a round.
4. **Audit, then chart, then record the round.** Open the eight standing
   places (§6), read every level of every chain, and finish with
   `python3 -I tools/completeness.py --record <N>`. That appends the
   round's figures to `tools/rounds.json` and prints the ledger below.
   The audit found four real faults the last time it was done as a round
   of its own; as a step it costs twenty minutes.

   **The ledger is not bookkeeping.** A single round's chart says where the
   map stands; only the ledger says whether a round moved it. Rounds five
   to eleven added no municipal records at all — the count went 42,870,
   42,866, 42,866 across six of them — and nothing written at the time
   said so, because each round reported what it had found rather than what
   the map now held. Paste the history table into the round's section.

### Maximising what a round returns

Everything here is drawn from what the twenty-one rounds already in this
file actually cost. **None of it comes from loosening a join** — the four
conditions in round fifteen, the ambiguity refusal in `put()`, and the
per-country floors (`CONCORD_FLOOR`, `CAN_NAME_FLOOR`, `BR_GATE_FLOOR`)
all stay exactly as they are. The returns come from not re-treading
ground and from doing in parallel what was being done in series.

**Fan the survey out and integrate in the same round.** A survey of one
country is: does Wikidata hold a code, does a register exist, does that
register carry that code, does it hold contacts. Four questions, no
judgement, and the answer is a go or a no-go. Round twelve answered them
for six countries and round sixteen for seven, each over a whole round.
Put one worker on each candidate, have each return only those four
answers plus the endpoint it found, and spend the round itself on the
ones that came back go. Ten candidates surveyed and two integrated beats
one country investigated thoroughly, because the investigation is the
cheap half.

**Bound the concurrency on every fetch and never fetch serially.** Round
twenty measured it: six at a time took 5,570 CNPJ lookups from
twenty-three minutes to four. The same applies to the verification pass
and to the parliament crawl.

**Classify what blocked a country, then route it by class.** Four
classes, and only one of them is work:

| Class | What it needs | Who can do it | Municipalities behind it |
| --- | --- | --- | --- |
| No register exists | nothing — it is closed | — | Mexico, the Philippines, Chile, Portugal, Colombia (per-city only) |
| Needs a credential | one application, once | the account holder | Sweden 292, Denmark 98 |
| Needs an identifier on Wikidata | one import, which unblocks the country permanently and for everybody | anyone with a Wikidata account | Slovakia 2,898, Estonia 1,238, Greece 940, Japan 1,812 |
| Host unreachable from this sandbox | the same script, run from an ordinary connection | a local machine | Russia 20,283, Receita's bulk files, Geofabrik, overpass-api.de, 118 of 193 parliament front pages. Poland was here and shipped in round twenty-four; Hungary's KSH answers as of that round |

The third and fourth classes are where the volume is, and neither is a
round of research. **An import is the highest-leverage thing in this
list**: the register already carries the code, the Wikidata item already
exists, and the join becomes exact for every future round and for anyone
else doing this work. The fourth class is a download run from the
MacBook rather than from here — round eight's Hungarian wall, round
twenty's Receita wall and round seven's Geofabrik wall are all the same
wall and all of them fall to an ordinary consumer connection.

**Prefer a code that already exists to a register that does not.**
Measured this round: **137,398 municipalities (72%) carry `P402`, the
OpenStreetMap relation id, and 93,014 of those have no email anywhere.**
Round seven rejected OpenStreetMap partly because "the contacts in OSM
are on the town hall object, not the boundary, so Tier B needs a spatial
join as well as a planet-sized download". Half of that objection is
gone: with `P402` the boundary relation is reached by a published id, not
by geometry, and the relation names its own `admin_centre`. The download
is still a download, which puts it in class four above. **This is the
only route that reaches the 55,488 municipalities in countries where no
register has been found at all**, so proving the yield on one country is
worth a round on its own — and must be run locally.

**Take the cheap half of a country rather than none of it.** Ontario
publishes a telephone number and a street address for 443 of its 444
municipalities and an email for two. Round nineteen measured that and
left it. Ship the telephone and the street: the chart has a column for
each field for exactly this reason, and a municipality with a switchboard
and no email is not an empty record.

**Never re-check a closed door without a reason.** Poland's open-data API
was checked in rounds seven, twelve and sixteen; Overpass in seven,
thirteen and fourteen; Bulgaria in thirteen, fourteen and seventeen. That
is five rounds of re-treading. The register below is the record; add to
it and read it before surveying anything.

### Closed doors, and what would reopen each

| Source | Last checked | Class | What would reopen it |
| --- | --- | --- | --- |
| Poland `api.dane.gov.pl` | round twenty-four | **open — shipped 2,411** | dataset 4431, the national contact base of local governments |
| Hungary `data.gov.hu`, KSH Helységnévtár | round twenty-four | data.gov.hu still unreachable; **www.ksh.hu answers** | find the Helységnévtár file on ksh.hu; key coverage is 99% |
| Receita Federal bulk CNPJ files | round twenty | paths not discoverable | the mirror works; find the real paths locally |
| Geofabrik, overpass-api.de, private.coffee | round twenty-four | unreachable here | a country extract downloaded locally |
| Marshall Islands government portal | round thirty | **the old address is squatted** | `rmigovernment.org`, still listed by US directories, now serves a betting site. The Office of the President publishes only a Facebook page. Nothing to record until it has a site. |
| `gob.pe`, `presidence.td`, `gob.mx`, `gov.ge`, `pcm.gov.lb`, `naurugov.nr` from the fetcher | round thirty | refuse automated fetching | confirmed from pages each site serves in search results; open them from an ordinary browser to recheck |
| A local web server for the browser check | round thirty | refused in this sandbox | run the Playwright check from the MacBook (`python3 -m http.server`) |
| QLever (`qlever.dev`) from this sandbox | round twenty-nine | allowance shared with other users; often spent | use WDQS first here; fine from GitHub Actions |
| Finland PRH open data | round twenty-nine | no company form for a municipality | another source for Finnish municipalities |
| overpass.kumi.systems, planet.openstreetmap.org | round twenty-four | **both answer** | the `P402` town-hall route, country by country through kumi |
| Rosstat | round twelve | self-signed certificate | locally, with OKTMO on 98% of items |
| Bulgaria IISDA | round seventeen | **publishes no contacts at all** | nothing. It holds post titles. Closed. |
| Spain DIR3 for autonomous communities | round seventeen | no `CONTACTOS` column | nothing in that file. Closed. |
| Italy IPA for provinces | round seventeen | no shared code | a province identifier on Wikidata |
| Japan National Tax Agency | round seventeen | no `P3548` on any item | the import |
| Slovakia RPO, Estonia Business Register | round fourteen | no organisation id on Wikidata | the import |
| Greece Di@ύgeia | round seven | keyed by VAT number | the import |
| Sweden Bolagsverket, Denmark CVR | round sixteen | account required | the account |
| TED (EU tender notices) | round fourteen | **joins perfectly, wrong payload** | nothing. A procurement officer's Gmail is not the council's address. Closed on purpose. |

### The completeness chart, every round

`tools/completeness.py` is the chart and it is not optional: it is what
says which country the next round should touch, and it separates the two
things this file has repeatedly confused — a municipality with no contact
published anywhere, and a municipality whose contact is published and not
joined yet. The first needs a source; the second needs a round.

It measures Wikidata live, through QLever first (round nineteen's reason:
Wikidata's own service has been answering `429 Aggressively rate-limiting
to 1 req / min`, which makes a census impossible, and QLever answers the
same dump in about a tenth of a second). It then reads `muni/` off disk
and reports what the registers have shipped on top. **If `muni/` is not
in the checkout it says so rather than reporting zero** — which is the
state this repo is in, and it is the first thing to fix.

As measured on the day this was written:

| Layer | Units | Website | Email | Telephone | Street address | Lawmaking body |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Countries | 205 | 171 (83%) | 1 (0%) | 1 (0%) | 0 (0%) | 203 (99%) |
| First-level divisions | 5,143 | 2,502 (49%) | 213 (4%) | 160 (3%) | 35 (1%) | 813 (16%) |
| Municipalities | 191,524 | 102,686 (54%) | 47,086 (25%) | 38,365 (20%) | 3,720 (2%) | 2,158 (1%) |

Jurisdictions of any level with a lawmaking body recorded: 5,091
territories and 857 governments — round eleven exhausted that source.

Three things in that chart are worth knowing before planning anything.
**The country row's email and telephone columns are not a gap in the
work**: a parliament's address comes from `nl` and the front-page crawl,
not from `P968` on the country item, and one country in 205 carrying an
email is what Wikidata holds rather than what the page shows. **The
first-level row is the thinnest real layer** — 4% email across 5,143
regions, and the only register that has touched it is Spain's eighteen
provincial councils. **The street-address column is 2% worldwide and
Brazil alone is 5,568 of it**, so a register that publishes a street and
no email still moves a column nobody else is filling.

---

## 00000000000000000000. Round forty-two: 54 more countries, names in the country's own language, and the count

**Asked (30 December 2026):** continue. This round took steps 1 and 4 of
round forty-one's list and the countries round forty left.

**The repository's history was rewritten on 24 December.** Commit ids quoted
in older rounds no longer exist. The site is now published by
`.github/workflows/pages.yml` ("publish the site"), and automatic jobs keep
their output outside the history (`tools/live.py`).

### The answer to "how much is left"

`python3 -I tools/completeness.py --cover`, new this round:

| Municipalities on Wikidata | Lawmaking body in the record | With round 41's rules | With round 42's rules |
| ---: | ---: | ---: | ---: |
| 183,347 | 2,115 (1%) | 125,487 (68%) | **134,377 (73%)** |

About 49,000 still show none. Where they are:

| Country | Still without | Why |
| --- | ---: | --- |
| United States | 20,375 | cities, towns, villages and townships: only counties have rules. Fifty state laws to read; the Census summaries used for counties do not describe city councils |
| Vietnam | 11,831 | one-party state, left out by the round-36 decision (so are China, Cuba, North Korea, Laos and Eritrea) |
| Madagascar 1,734, Mali 746, Bangladesh 363, Burkina Faso 359, Myanmar 349, Tunisia 298, Niger 253, Angola 203 | 4,305 | councils dissolved, suspended, never elected or under military rule |
| Cambodia 1,651, Azerbaijan 1,118, Cyprus 626, Lebanon 442, Mauritania 253, Israel 174 | 4,264 | elected councils; the national act has to be read (the constitution does not name the bodies) |
| Argentina | 1,554 | each province's own constitution or municipal law |
| Indonesia 548, Ukraine 503, Cameroon 371, India 299, Poland 287 | 2,008 | a class with no rule; much of it is stale (abolished Ukrainian councils, Polish auxiliary units) |

The table tests classes, not the `in` and `notin` lists. Swiss municipalities
(about 2,100) are outside it: Wikidata does not place their class under
"municipality". They have no rule either; the cantons decide.

### Shipped: `tools/build_local_bodies_42.py`

96 countries and 249 rules, from 42 and 159. New countries: ARG, ARM, AUT,
BDI, BEL, BLR, BTN, CMR, COD, DNK, DZA, ETH, EST, FIN, GBR, GEO, GHA, GMB,
GRC, GTM, GUY, HND, IRL, IRN, ISL, KAZ, LUX, LVA, MAR, MDA, MLT, MNE, MNG,
MOZ, MWI, NAM, NIC, NPL, NZL, PAN, PRY, SEN, STP, SVN, THA, TJK, TKM, TUR,
TWN, UGA, UZB, VEN, XKX, ZMB. New levels: Peru's regions, Albania's counties,
Ukraine's raions, South Africa's metropolitan and district municipalities,
South Korea's cities, counties and autonomous districts.

Most rest on the constitution's own article (Constitute Project). National
acts were read for Algeria, Denmark, Finland, Georgia, Greece (through the
ministry's circular), Iceland, Ireland, Latvia, New Zealand (2020 reprint),
Slovenia (through the government's page), Taiwan, Turkey and the United
Kingdom. Luxembourg cites the 2023 constitution, art. 122; Constitute still
has the 2009 text. Belarus (2004 text), Turkmenistan (2016) and Mongolia
(2001) are cited from older revisions, the newest Constitute has.

Every new country was checked against `tools/govprofile/subnational.json`:
all have an elected local council. The units reached: 20,341 on Wikidata
outside Algeria, 915 of them with a body in the record, plus Algeria's
1,557 communes.

A rule can now carry `first` (a state, province or region). The Every Seat,
Every Office build reads this same file weekly for its local councils and
skips those, because it draws them from its own list. Its next weekly run
will pick up the new countries' local councils.

### Shipped: the page

- `subdivByLocalName`: when a boundary's name matches no English label, the
  same list of units is asked for its names in the country's official
  languages and its other names. Toscana, powiat tatrzański and Karlsruhe
  (the Regierungsbezirk) resolve.
- Italy's first boundary level is five statistical areas (Centro, Sud); it is
  skipped, so the region is found.
- A step that does not resolve no longer stops the names below it.
- Taiwan, Kosovo, Greenland and Western Sahara had no country level: the
  page asks for items typed "country" and Wikidata types these otherwise.
- `completeness.py` falls back to one small query a field when the big one is
  refused, so the chart no longer needs the MacBook. Rounds 40 and 41 are not
  in `tools/rounds.json`; round 42 is.

### Checked in a browser

The user's Chrome was not connected, so the live page and a local copy were
driven by script (search box skipped: its service is blocked here; the place
was handed over by its OpenStreetMap id). Good: Zakopane (now with Tatra
County's council and starosta), Ladenburg, Esztergom, Leeds, Sivrihisar,
Quetzaltenango, Aarhus, Portoferraio, Choma, Hualien, Chefchaouen, Tartu,
Zagreb, Kyiv, Hakone, Boise, Washington. Not checked: Kosovo and Ghana (the
boundary service returned no match or refused).

### Completeness, this round

| Layer | Units | Website | Email | Telephone | Street address | Lawmaking body (Wikidata) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Countries | 204 | 203 (100%) | 1 (0%) | 1 (0%) | 0 (0%) | 202 (99%) |
| First-level divisions | 4,553 | 2,666 (59%) | 235 (5%) | 183 (4%) | 46 (1%) | 801 (18%) |
| Municipalities | 183,347 | 109,663 (60%) | 66,711 (36%) | 46,194 (25%) | 77,972 (43%) | 2,115 (1%) |

### Known, not fixed

- Pokhara, Kathmandu and Nepal's other metropolitan cities are typed only
  "big city", so no rule reaches them. Dublin city, most Maltese localities
  and Kuressaare are the same kind of gap.
- Singapore appears twice in its own chain.
- Bucha keeps the old Borodianka raion; Troms og Finnmark is still a boundary.
- Russian cities (Kazan) are separate items from their municipal formations.

### Next, in order

1. **Round 43: United States cities, towns and townships**, state by state,
   from each state's code, largest states first. It is two fifths of what is
   left.
2. Round 44: Cambodia, Azerbaijan, Cyprus, Lebanon, Israel, Mauritania,
   Cameroon's communes, Argentina and Switzerland by province and canton,
   Pakistan, Prince Edward Island and the Canadian territories, Guinea.
3. Round 45: replace the Census summaries behind the US county rules with
   the statutes; places typed only "city" (Pokhara, Dublin).

---

## 0000000000000000000. Round forty-one: federal countries, and round forty's leftovers

**Asked (18 December 2026):** check the Pages build, do round 41 (federal
countries), fix the known leftovers, and update this handoff.

**Pages build.** The last deploy before this round (06:29 UTC, commit
`baa93a3`) carried round forty; the live page had the new code. Every push
this round was checked with `gh run list` until its build finished.

### Leftovers, fixed

| Leftover | What was wrong | Fix |
| --- | --- | --- |
| Kyiv placed inside Kyiv Oblast | `normName` drops "Oblast", so the city and the oblast had the same key in Ukraine's subdivision list and the first won | `resolveUnitIn` scores the matches: exact name first at the region level, a name with a district word first at the district level (Maharashtra lists both Nashik the city and Nashik district) |
| Kyiv › Kyiv District › Kyiv | the boundary file has the city twice, as region and as unit | `fromWorld` reuses the region when the unit has its name; the chain drops a level equal to the searched place or to the level above |
| Hakone under Odawara; Bucha under Borodianka | a level found by one point can be a neighbour | `enterPlace` drops any level that holds less than a third of the searched place's outline (`geomSample`). Hakone now reads Japan › Kanagawa › Hakone. Bucha still has the old Borodianka raion above it: the boundary file is older than the 2020 reform, and that raion does hold most of the outline |
| Searching before the boundary file loaded | the chain began at the place: Kyiv drawn as a "National government" | `enterPlace` waits for `WORLD` |
| "City of Ballarat" | resolved to a cadastral parish called Ballarat | `normName` strips "City of", "Shire of" and the like before comparing |
| "City of Zagreb" above Grad Zagreb above Zagreb | an unresolved level named for the place | dropped when its name, without "city of"/"grad", is the place's or a resolved level's |
| Chairman of the Verkhovna Rada under Chambers | the chamber rule read "Rada" | the presiding-officer rule takes "chair of the … Rada/Sejm/Duma/…" |
| Representative of the President in the Cabinet under Members | "representative" | the member rule's `no` excludes a representative of the president, government or cabinet |
| Secretariat of the President of Ukraine | liquidated by presidential order No. 33/2010-rp of 18 March 2010, no end date on Wikidata | `notAnOffice` |
| Telegraf (a news site), Judicial system of Ukraine, State Fiscal Service (2014–2019) | a publication, an overview, a finished office | `RX_MEDIA_D` and "overview of" on the description; `closedSpan` reads a past year range in the description as ended |
| Croatian county and city bodies on the national chart | records, govtree nodes and holders posts that name a county or a city | `subnatBody` (`RX_SUBNAT`) on the national level in `classifyRows`, `govFromFile` and `govHolders`; courts and the District of Columbia are kept. Zagreb: 0 left, Agencies 208 → 113 |
| Washington's Agencies: 82 entries | 182 State Department posts from the department's own directory (`us-dos-…`) and 36 Navy posts sat at the national level; "Uniformed service of the United States" | `govHolders` hangs a post under the body its title names after a dash, or under its source department (`SRC_PARENT`); uniformed services dropped; a department's later posts land on the same box. Agencies now 2 (ANSI and the Cabinet) |
| An OpenStreetMap-only municipality listed no offices | `renderNoEntity` never drew them, and `enterPlace` did not mark the feature `osm` | both fixed; the page lists the law's offices as buttons |

New check found: Ladenburg sat under "Karlsruhe", which the resolver read
as the city of Karlsruhe (the boundary is the Regierungsbezirk), and the
town got a second municipal council from the city's rule. `lawOffices` now
skips a rule that matches a deeper level of the same chain. The chain fault
itself is not fixed (see below).

### Shipped: rules that hold in some states only

`tools/local_bodies.json` rules can carry `in` (the rule holds only inside
these units; the place's own chain is tested, so a county's own id works),
`notin` (left out) and `notcls` (a place that is also of this class is left
out: consolidated city-counties, `Q3301053`, and the boroughs of New York
City). `lawPick` takes the first rule whose class and place both match.
`loadLevelClasses` asks for `notcls` classes too. The round-41 rules are in
`tools/build_local_bodies_41.py`, run from `build_local_bodies.py`: edit
those, not the JSON. 42 countries, 159 rules.

| Country | Rules | Source read |
| --- | ---: | --- |
| Germany | 24 | Basic Law art. 28(1) for every Kreis and Gemeinde; each Land's Gemeindeordnung and Landkreisordnung for the names (13 Länder for municipalities, 10 for districts; Rhineland-Palatinate, Saarland and Saxony-Anhalt districts get the Basic Law's council only). Berlin, Hamburg and Bremen have no rule |
| United States | 47 | county governing bodies state by state from the Census Bureau's *Individual State Descriptions: 2022*, which summarises each state's law (the statute itself is not cited yet). None for Connecticut, Rhode Island or Vermont; Massachusetts only for Bristol, Dukes, Norfolk and Plymouth. Heads only where the summary names one (Arkansas county judge, Kentucky county judge/executive) |
| Canada | 9 | Ontario Municipal Act ss. 5, 224, 225; Quebec Municipal Code Title II and Cities and Towns Act; BC Community Charter ss. 114, 116; Alberta MGA; Saskatchewan Municipalities Act ss. 79, 93; Manitoba Municipal Act ss. 77–80; Nova Scotia MGA; New Brunswick Local Governance Act; Newfoundland and Labrador Towns and Local Service Districts Act. Toronto, Montreal, Vancouver and Winnipeg (own charters) left out; no PEI or territories |
| Australia | 7 | each state's Local Government Act (NSW, Vic, Qld, SA, WA, Tas) and the NT's; the ACT has no local government |
| India | 1 | Constitution arts. 243B, 243C(5), 243M: a district panchayat and its chairperson. Left out: Nagaland, Meghalaya, Mizoram, Manipur, Tripura, the union territories, Assam's Sixth Schedule districts, Darjeeling and Kalimpong, and the wholly urban districts (Kolkata, Mumbai City and Suburban, Chennai, Hyderabad) |
| Nigeria | 1 | Constitution s. 7(1): a local government council in every LGA (no head: the constitution names none) |
| Russia | 1 | Federal Law 33-FZ of 20 March 2025, art. 14(2): a representative body and a head in every municipal formation |
| Norway | 2 | Local Government Act 2018 ss. 5-1, 6-1, 6-2 (regjeringen.no translation; Lovdata still refuses fetching) |
| Philippines | 4 | Local Government Code (RA 7160) ss. 389–390, 443/446, 454/457, 463/467 |
| Poland | +2 | powiat: ustawa o samorządzie powiatowym arts. 8, 26, 27; voivodeship: ustawa o samorządzie województwa arts. 15, 31, 32 |
| Italy | +2 | provinces and metropolitan cities of the fifteen ordinary-statute regions: L. 56/2014 c. 7, 54, 55, 58 |

**Not done:** Pakistan. Art. 140A leaves local government to four
provincial acts, and Punjab's has been replaced several times since 2019;
none was read. Prince Edward Island and the territories in Canada.

### Checked live in Chrome

Kyiv (Ukraine › Kyiv; Presiding Officers: Chairman of the Verkhovna Rada;
no Telegraf, Secretariat or Fiscal Service), Washington (United States ›
District of Columbia › Washington; the State Department's bureaus under the
department), Zagreb (Croatia › Grad Zagreb › Zagreb; no county bodies),
Hakone (Japan › Kanagawa › Hakone), Ladenburg (Gemeinderat and Bürgermeister
from GemO BW § 23), Boise (Board of county commissioners of Ada County),
Guelph (head of council from the Ontario act; the council is already on
Wikidata), Ballarat (City of Ballarat resolved; council and mayor already on
Wikidata), Nashik (district panchayat and chairperson), Tromsø (municipal
council), Zakopane (marshal of the voivodeship; the gmina's council and
mayor), Ikeja (council already on Wikidata), Lucca and Kazan (see below).

### Completeness, this round

The law census for the new rules (`completeness.py --law` now reads `in`,
`notin` and `notcls`; counted here with one subclass hop and up to three
P131 hops to the state):

| Country | Rules | Units on Wikidata | Lawmaking body in the record | With the law applied | Head from the law too |
| --- | ---: | ---: | ---: | ---: | ---: |
| Australia | 7 | 710 | 267 (38%) | 710 (100%) | 710 |
| Canada | 9 | 3,026 | 29 (1%) | 3,026 (100%) | 3,026 |
| Germany | 24 | 11,818 | 82 (1%) | 11,818 (100%) | 11,750 |
| India | 1 | 670 | 1 (0%) | 670 (100%) | 670 |
| Italy (provinces, metropolitan cities) | 2 | 87 | 84 (97%) | 87 (100%) | 87 |
| Nigeria | 1 | 824 | 118 (14%) | 824 (100%) | 0 |
| Norway | 2 | 375 | 7 (2%) | 375 (100%) | 375 |
| Philippines | 4 | 6,387 | 26 (0%) | 6,387 (100%) | 6,387 |
| Poland (counties, regions) | 2 | 410 | 15 (4%) | 410 (100%) | 410 |
| Russia | 1 | 21,651 | 3 (0%) | 21,651 (100%) | 21,651 |
| United States (counties) | 47 | 3,033 | 24 (1%) | 3,033 (100%) | 195 |
| **Round 41** | **100** | **48,991** | **656 (1.3%)** | **48,991 (100%)** | **45,261** |

With round forty's 93,718 units, **142,709 local units** now get a
lawmaking body on their page, from the law where the record has none.
Massachusetts counts 0 in the census because its `in` list is the four
counties themselves, which the P131 test does not reach; the page matches
them. Russia is counted by direct instance only (the P279 walk timed out).

The layer census (`completeness.py --quick`) was tried twice this round
and refused both times: Wikidata's service gave up on the municipality
layer and QLever answered `429`. This round added no records, so the layer
figures are round forty's, measured the same day; run
`python3 -I tools/completeness.py --record 41` (and `--record 40`) from the
MacBook to put both rounds in `tools/rounds.json`.

| Layer | Units | Website | Email | Telephone | Street address | Lawmaking body (Wikidata) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Countries | 204 | 203 (100%) | 1 (0%) | 1 (0%) | 0 (0%) | 202 (99%) |
| First-level divisions | 4,418 | 2,665 (60%) | 234 (5%) | 183 (4%) | 46 (1%) | 801 (18%) |
| Municipalities | 183,316 | 109,639 (60%) | 66,714 (36%) | 46,195 (25%) | 77,975 (43%) | 2,115 (1%) |

### Known, not fixed

- Boundary names in the local language do not resolve: "Toscana" (Tuscany),
  "powiat tatrzański" (Tatra County). The P150 pass compares English labels
  only; the fix is to ask for the country's language too. Italian province
  rules need the region in the chain, so they wait on this.
- "Karlsruhe" (the Regierungsbezirk) resolves to the city; Bucha keeps the
  old Borodianka raion; "Troms og Finnmark" (split in 2024) is still a
  boundary.
- Russian cities are separate items from their urban okrugs, so Kazan gets
  no rule: the municipal formation is a different item.
- Washington's Agencies keep ANSI (a private standards body; its
  description does not say so) and the Cabinet (should sit with the head of
  government).
- US county rules cite the Census Bureau's summary, not each statute.

### Next, in order

1. Resolve boundary names in the country's own language (P150 labels in
   `lang` as well as English), then recheck Italy and Poland.
2. Pakistan, province by province, once each act's current text is read;
   Prince Edward Island; the Canadian territories.
3. US: replace the Census summary with each state's statute or
   constitution article, starting with the largest states.
4. Round 42 as planned: audit and chart.

---

## 000000000000000000. Round forty: a council and a head from each country's law

**Asked (18 December 2026):** open Zagreb, Kyiv, Washington D.C. and
Singapore in Chrome and check the diagram's groups after round thirty-nine;
then start round forty from "The next three rounds" below.

### The check: what round thirty-nine missed

The four national charts were read in Chrome (Claude in Chrome on the
user's machine, which reaches the live page; the sandbox still cannot).
The catch-all groups were gone, but the same kinds of entry were still
there, and **none came from `holders/`**: they are Wikidata records, most
of them imported from lists of politically exposed people, that name the
country as the place they apply to, so `classifyRows` and the country's
govtree file brought them in.

| Place | Still on the national chart |
| --- | --- |
| Zagreb | 86 municipal companies under Agencies ("… d.o.o.", "… Ltd."), presidential advisers and "Spouse of the President" under Head of Government, "Mayor of a place in Croatia", the Chamber of Counties (abolished 2001) and the Socialist Republic's three chambers |
| Kyiv | "Draft Law No. 9103", "Rules of Procedure of the Verkhovna Rada" (under Chambers), "Decree of the President", the VAT e-system, central bank governors, "Member of a local council (Ukraine)" |
| Washington | carrier strike groups, fleet and cyber commands, Navy Region Hawaii (Agencies); the Attending Physician and Physician to the President; the Secretary of State under Clerks and Registrars |
| Singapore | the President's aide-de-camp; Majlis Ugama Islam under Chambers |

### Shipped, part one: the same rules, applied to the live record

- **`notAnOffice(label)`** in the page, next to `isDefunct`. Staff,
  companies by legal form, documents and computer systems, classes of
  office ("… of a place", "… of a local council"), military units and
  commands, foreign missions named as a high commission or embassy,
  religious councils, Croatia's four abolished chambers, and — only when
  the title is a post — central-bank and intelligence governors and
  directors. A minister, a secretary of a department or a ministry is
  never dropped. Applied in `classifyRows` (so the panel and the markers
  lose them too), to the bodies in a govtree file (`govFromFile`), and to
  the posts in `govHolders`. Test: `node tools/test_notoffice.js` prints
  DROP or keep for the titles found in the check and for 19 that must stay.
- **`govNationalKind`**: a Secretary of State on a national chart is a
  minister, not a clerk.
- **One ministries group.** `govKindGroup` puts `exec/minister` into the
  country file's "Ministries and departments" where it has one. There were
  two groups side by side, with the Ministry of Health in one and the
  Minister of Health in the other.
- **`tools/tidy_holders.py`**: the military rule now takes fleets, named
  commands, task forces and staff codes (N82, J3); staff takes ADC and
  spouses. `holders/` rebuilt: 120,521 → 120,469 (51 military, 1 staff).

After it, Croatia's chart reads Legislative (Chambers, Presiding
Officers), Executive (Ministries and departments 67, Other bodies 8, Head
of Government 6, Agencies 211, Audit 1), Judicial; no company, spouse,
adviser or abolished chamber is left.

### Shipped, part two: `tools/local_bodies.json`

Per country, per level: the Wikidata classes that identify the level
(`cls`), the council and the head in English and the local language
(`c`, `h`), how the head is chosen where the cited text says (`hs`), the
law with a link (`law`), and `osm` on the level an OpenStreetMap-only
municipality falls back to. **A field is left out where the cited text
does not state it**: that is why many levels are council-only. Built by
`tools/build_local_bodies.py`; edit that, not the JSON.

Sources, in this order:
1. **The constitution's own text**, read from the Constitute Project's
   service (`https://www.constituteproject.org/service/html?cons_id=ID`),
   which answers from this sandbox. Each article on local government is
   tagged `mun`. 188 in-force constitutions were fetched; the extraction
   is a few lines of BeautifulSoup over `[id^="section/"]`.
2. **The national act** where the constitution names no body: France
   (CGCT L2121-1, L2122-1, Légifrance), Spain (LBRL art. 19, BOE), Italy
   (TUEL art. 36, Normattiva), Poland (art. 11a, Sejm ELI). Each was
   confirmed by a search result showing the article; Lovdata (Norway)
   refuses fetching, and three others are waiting on the user's approval
   for the fetcher, so Norway, the Philippines, Polish powiats and
   voivodeships, and Italian provinces are **not** in this round.

33 countries, 59 levels: ALB, BGR, BOL, BRA, CHL, COL, CRI, CZE, DOM,
ECU, ESP, FRA, HRV, HUN, IDN, ITA, JPN, KEN, KOR, LTU, MEX, NLD, PER, POL,
PRT, ROU, SLV, SRB, SVK, SWE, UKR, URY, ZAF.

### Shipped, part three: the page

- `loadLevelClasses()` asks once, for every level of the chain, which of
  the country's rule classes it is an instance of (`P31/P279*`, so a
  municipality of Catalonia is a municipality of Spain). Called from
  `loadChainPins`.
- `lawOffices()` adds, for each level matched to a rule, the council
  (`leg/chamber`) where the level's record has no `leg/*` office, and the
  head (`exec/head`) where it has no head. Nothing is added while that
  level's record is still being read (`lawLevelOffices` returns null), so
  nothing appears and then vanishes. Ids are `LAW:<q>:c` and `LAW:<q>:h`.
- `officeIndex()` includes them, so Who to Contact, the kind pages, the
  scope narrowing and the diagram (`govLevelOffices`) all carry them.
  `openPin` opens them; `entDetail` skips them (no record to read).
- The office page shows **"Listed from the law."**, the place, the local
  name, how the head is chosen, and the law linked (`lawRuleHtml`, style
  `.lawrule`). Contacts are the level's own: `LEVELSITE`, then the
  `muni/` record's website, email and telephone.

Checked live in Chrome: Vence (the council added, the mayor already on
Wikidata; councillors from France's register attach to it), Cuenca
(provincial council and town council), Hakone (town assembly; the chain
above it puts Odawara where Ashigarashimo District belongs — a chain
fault, not this round's), Itapira (municipal chamber), Bucha (oblast
council; Bucha is typed "city of regional significance", so Ukrainian
city classes were added after the check), Zagreb (Wikidata already has
the City Assembly, so nothing is added).

### Completeness, this round

The layer census (`completeness.py --quick`) answered on the second try,
after the first run failed on QLever's `429`. It is not yet recorded in
`tools/rounds.json`: run `--record 40` from the MacBook, where the
county-tier count (refused here) also answers.

| Layer | Units | Website | Email | Telephone | Street address | Lawmaking body |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Countries | 204 | 203 (100%) [84%] | 1 (0%) | 1 (0%) | 0 (0%) | 202 (99%) |
| First-level divisions | 4,418 | 2,665 (60%) [56%] | 234 (5%) [5%] | 183 (4%) [4%] | 46 (1%) [1%] | 801 (18%) |
| Municipalities | 183,316 | 109,639 (60%) [56%] | 66,714 (36%) [26%] | 46,195 (25%) [21%] | 77,975 (43%) [2%] | 2,115 (1%) |

Each cell is what the page shows, Wikidata or the register record; a
figure in brackets is Wikidata alone. The lawmaking-body column is
Wikidata's and does not count the law's councils, which the table below
does. Shards: 100,725 records across 16 sources, unchanged.

New this round, `python3 -I tools/completeness.py --law`: the units of
each rule class, and how many have a lawmaking body before and after the
law is applied. It times out here on the larger classes (P279* walks);
the figures below were counted with one subclass hop instead, and the
seven classes that timed out were counted class by class.

| Country | Level | Units on Wikidata | Lawmaking body in the record | Lawmaking body, record and law | Head from the law too |
| --- | --- | ---: | ---: | ---: | --- |
| ALB | municipality of Albania | 84 | 0 (0%) | 84 (100%) | yes |
| BGR | municipality of Bulgaria | 265 | 0 (0%) | 265 (100%) | yes |
| BOL | municipality of Bolivia | 341 | 0 (0%) | 341 (100%) | yes |
| BOL | department of Bolivia | 9 | 0 (0%) | 9 (100%) | council only |
| BRA | municipality of Brazil | 5,572 | 117 (2%) | 5,572 (100%) | yes |
| CHL | commune of Chile | 353 | 7 (1%) | 353 (100%) | yes |
| CHL | region of Chile | 16 | 16 (100%) | 16 (100%) | yes |
| COL | municipality of Colombia | 1,106 | 6 (0%) | 1,106 (100%) | yes |
| COL | department of Colombia | 35 | 31 (88%) | 35 (100%) | yes |
| CRI | canton of Costa Rica | 84 | 5 (5%) | 84 (100%) | council only |
| CZE | municipality of the Czech Republic | 6,260 | 1 (0%) | 6,260 (100%) | council only |
| CZE | region of the Czech Republic | 14 | 2 (14%) | 14 (100%) | council only |
| DOM | municipality of the Dominican Republic | 158 | 0 (0%) | 158 (100%) | yes |
| ECU | canton of Ecuador | 223 | 1 (0%) | 223 (100%) | yes |
| ECU | province of Ecuador | 24 | 0 (0%) | 24 (100%) | yes |
| ESP | municipality of Spain | 8,340 | 12 (0%) | 8,340 (100%) | yes |
| ESP | province of Spain | 57 | 4 (7%) | 57 (100%) | council only |
| FRA | commune of France | 34,930 | 0 (0%) | 34,930 (100%) | yes |
| FRA | department of France | 102 | 11 (10%) | 102 (100%) | council only |
| FRA | region of France | 22 | 7 (31%) | 22 (100%) | council only |
| HRV | municipality or town of Croatia | 676 | 0 (0%) | 676 (100%) | council only |
| HRV | county of Croatia | 20 | 0 (0%) | 20 (100%) | council only |
| HUN | municipality of Hungary | 3,151 | 0 (0%) | 3,151 (100%) | yes |
| HUN | county of Hungary | 19 | 2 (10%) | 19 (100%) | yes |
| IDN | regency of Indonesia | 416 | 415 (99%) | 416 (100%) | yes |
| IDN | city of Indonesia | 93 | 93 (100%) | 93 (100%) | yes |
| IDN | province of Indonesia | 38 | 38 (100%) | 38 (100%) | yes |
| ITA | comune of Italy | 8,358 | 16 (0%) | 8,358 (100%) | yes |
| ITA | region of Italy | 20 | 20 (100%) | 20 (100%) | yes |
| JPN | city of Japan | 793 | 220 (27%) | 793 (100%) | yes |
| JPN | town of Japan | 771 | 9 (1%) | 771 (100%) | yes |
| JPN | village of Japan | 208 | 0 (0%) | 208 (100%) | yes |
| JPN | special ward of Tokyo | 23 | 23 (100%) | 23 (100%) | yes |
| JPN | prefecture of Japan | 48 | 47 (97%) | 48 (100%) | yes |
| KEN | county of Kenya | 47 | 0 (0%) | 47 (100%) | yes |
| KOR | province of South Korea | 10 | 5 (50%) | 10 (100%) | council only |
| KOR | metropolitan city of South Korea | 5 | 5 (100%) | 5 (100%) | council only |
| LTU | municipality of Lithuania | 60 | 0 (0%) | 60 (100%) | council only |
| MEX | municipality of Mexico | 2,461 | 10 (0%) | 2,461 (100%) | yes |
| NLD | municipality of the Netherlands | 1,318 | 2 (0%) | 1,318 (100%) | yes |
| NLD | province of the Netherlands | 12 | 2 (16%) | 12 (100%) | yes |
| PER | district of Peru | 1,892 | 18 (0%) | 1,892 (100%) | yes |
| PER | province of Peru | 196 | 119 (60%) | 196 (100%) | yes |
| POL | gmina of Poland | 2,472 | 0 (0%) | 2,472 (100%) | yes |
| PRT | municipality of Portugal | 313 | 1 (0%) | 313 (100%) | council only |
| PRT | parish of Portugal | 3,347 | 1 (0%) | 3,347 (100%) | council only |
| ROU | commune, town or municipality of Romania | 3,181 | 1 (0%) | 3,181 (100%) | yes |
| ROU | county of Romania | 104 | 41 (39%) | 104 (100%) | council only |
| SLV | municipality of El Salvador | 48 | 0 (0%) | 48 (100%) | yes |
| SRB | municipality or city of Serbia | 206 | 0 (0%) | 206 (100%) | council only |
| SVK | municipality of Slovakia | 2,888 | 0 (0%) | 2,888 (100%) | yes |
| SVK | self-governing region of Slovakia | 10 | 0 (0%) | 10 (100%) | yes |
| SWE | municipality of Sweden | 290 | 0 (0%) | 290 (100%) | council only |
| SWE | region of Sweden | 21 | 0 (0%) | 21 (100%) | council only |
| UKR | hromada of Ukraine | 1,502 | 345 (22%) | 1,502 (100%) | yes |
| UKR | city of Ukraine | 458 | 21 (4%) | 458 (100%) | yes |
| UKR | oblast of Ukraine | 24 | 6 (25%) | 24 (100%) | council only |
| URY | department of Uruguay | 19 | 2 (10%) | 19 (100%) | yes |
| ZAF | local municipality of South Africa | 205 | 7 (3%) | 205 (100%) | council only |
| **All 33 countries** | **59 levels** | **93,718** | **1,689 (1%)** | **93,718 (100%)** | 81,889 units |

Read it as: across these 59 levels, Wikidata names a lawmaking body for
**1.8%** of units; with the law applied, every unit the page can match
to one of these classes gets one. The "100%" is the page's behaviour for a
matched unit, not a measured visit to each. Counts are Wikidata's and
include some stale items (Romania's 104 "counties" for 41 counties and
Bucharest). Heads come from the law for 81,889 of the units, wherever
the record has none.

### Known, not fixed

- Kyiv's chart still has "Chairman of the Verkhovna Rada" under Chambers
  (the classifier reads "Rada"), "Telegraf" under Agencies, and the
  Secretariat of the President, which ended in 2010 but carries no end
  date on Wikidata.
- Croatian county and city bodies (County Road Administration of Zadar
  County, Development Agency of the City of Benkovac) are filed under the
  whole country. They are real public bodies at the wrong level.
- Chains with a wrong middle level (Hakone under Odawara, Bucha under
  Borodianka, Kyiv under Kyiv Oblast) get that level's council too.
- A municipality found only on OpenStreetMap (no Wikidata id) gets the
  `osm` rule in `lawRuleFor`, but `renderNoEntity` does not draw the
  walkthrough, so the offices are in the index and not yet on screen.

### Next, in order

1. **Round 41 as planned** (federal countries), plus what this round could
   not fetch: Norway (Kommuneloven §§5-1, 6-1), the Philippines (Local
   Government Code, RA 7160), Polish powiats and voivodeships (ustawa o
   samorządzie powiatowym art. 8, województwa art. 15), Italian provinces
   (L. 56/2014 c. 54). Each needs its article read before it goes in.
2. The remaining unitary countries with a Constitute `mun` article that
   names the bodies: run the extraction over all 188 and add one country
   at a time, reading each article. Korean si/gun/gu, Estonian
   municipalities and Moroccan communes need their Wikidata classes found
   first (no exact English label).
3. Round 42 as planned.

---

## 00000000000000000. Round thirty-nine: the diagram's two catch-all groups removed

**Asked (18 December 2026):** the diagram was "full of extraneous or
uncategorized entries", especially under *Other offices* and *Posts named
in public records*; clean that up. Asked in the same message how many
rounds it would take to fill the municipal and county pages that say "No
office of any of these kinds is recorded for this place" — the plan is at
the end of this section and is **the next chat's work**.

### What was wrong, measured

- **Posts named in public records** was the per-branch group that took
  every OpenSanctions post `govHolders` could not hang on a box. Of the
  17,713 national posts, 15,600 carry no Wikidata id, so nearly all of
  them depended on title matching. Four faults fed it:
  1. `org_of()` in the builder took everything after the first comma as
     the body: "Minister of Communications, Innovation, & Digital
     Economy" became a box called "Innovation, & Digital Economy". 554
     boxes had a name of that shape.
  2. The same post twice: "President" and "President of the Republic of
     Latvia", "Minister for Justice" and "Minister of Justice", often the
     same person under two source ids.
  3. Posts that are not offices of the government: 745 missions abroad,
     477 military commands, 157 central-bank posts, 88 intelligence posts,
     24 police posts, 937 company boards (Croatia's municipal companies
     especially), 599 staff (private secretaries, advisers to, aides).
  4. 852 mayors and deputy mayors filed under the whole country (Croatia
     666, Brazil 145, Austria 41), so a town's deputy mayor sat on the
     national chart beside the president.
- **Other offices** was the branch `govOffices` drew for offices whose
  kind classified as `other/other`. The panel never listed them
  (`KINDORDER.other` is empty), and the user's standing rule is that
  unplaceable offices do not appear.

### Shipped

- **`tools/tidy_holders.py`** (new). `tidy(posts)` drops the classes in
  item 3 (a minister or secretary over any of them is kept: the Minister
  of Defence stays, the army's chief of staff does not; a parliamentary
  secretary is a junior minister and stays), re-reads `o` with a stricter
  `org_of()`, and merges two posts held by the same people (matched by
  folded name, not id) when the titles are the same post written twice
  (`same_post()`: equal after folding "for"/"of", "&"/"and" and the words
  of a country's formal style, or one is the other plus "of …").
  `relocate()` moves a town's mayor to the town's shard keyed `n:` +
  `place_key(place)`, `lv: "m"`, and for Brazil's "TOWN-UF" form sets `in`
  to the state, so one Bom Jesus is not shown in the next. Titles are not
  reworded, apart from spelling out a clipped "Min of".
  Run alone it rewrites `holders/` in place and rebuilds `index.json`'s
  per-country counts and shard counts (Croatia had no shards and now has
  them). It is idempotent: a second run changes nothing.
- **`tools/build_holders.py`** calls `tidy` and `relocate` on every list
  before writing, and its `org_of` is now the tidy one, so the Sunday
  rebuild comes out clean. The workflow also triggers on a push of
  `tools/tidy_holders.py`.
- **`holders/`** rewritten: 124,509 posts → 120,539.
- **Page, `govHolders`.** The catch-all group is gone. A post with no box
  goes into the group of its **kind**, classified by `classifyOffice` on
  the body it names (`o`), or on its title where it names none — so
  "Chairman, Central Provident Fund Board" is an agency, not a presiding
  officer. A post that classifies as nothing is left off, as are
  envoy, police and religious kinds. `hd` posts are always kept, as Head
  of Government unless the classifier says minister. Staff filed only
  under a ministry's initials ("MOH", Singapore) classify as nothing and
  drop out that way.
- **Page, `govOffices`.** `other/other` offices are skipped. The group
  building both functions share is now `govKindGroup()`, so an office and
  a post of the same kind land in one group in one order.

### How it was checked

The place lookup refused this sandbox after a few searches ("The place
lookup could not be reached just now"), so the chart was **not looked at
in a browser**. Instead the page's own `B[]`, `classifyOffice`,
`KINDLABEL`, `KINDORDER`, `GOV_BR`, `holdKey`, `govOffices` and
`govHolders` were cut out of `how_to_reach_them.html` and run in node on
every national file in `holders/` (the harness is a few lines; rebuild it
from this description if needed). JS parse check passes.

**Next chat: open Zagreb, Kyiv, Washington D.C. and Singapore in Chrome
first** and read the national chart's groups.

### Completeness, this round

| Measure | Before | After |
| --- | ---: | ---: |
| Posts in `holders/` | 124,509 | 120,539 |
| National posts | 17,713 | 14,227 |
| National posts in the catch-all group (harness, without each country's own chart boxes, so an upper bound) | 17,698 | 0 |
| Catch-all boxes | 11,393 | 0 |
| Boxes named from a broken title ("Innovation, & Digital Economy") | 554 | 0 |
| National posts placed in a kind group | — | 8,027 |
| National posts left off as unplaceable | — | 6,200 (5,325 of them Singapore's staff directory) |
| Mayors moved from the national chart to their town | — | 852 |
| "Other offices" branch on any chart | every country with an unclassified office | 0 |

Unchanged this round, and still to run from the MacBook:
`python3 -I tools/completeness.py` then `--record 39` (the census has
timed out here for six rounds).

### Left as they are

- Ukraine still shows "Prime Minister" and "Prime Minister of Ukraine"
  as two boxes: the sources name two different people, so one list is
  out of date. Not this map's to settle; it clears when the source does.
- Singapore's chart still carries ~170 agency boxes from its government
  directory. Each is a real statutory board; the directory is just deep.
- The diagram still shows audit offices, law officers and ombudsmen,
  dimmed, because the user asked for the whole government there (round
  twenty-four). Only the posts list's envoys, police and religious posts
  are left off.

### The next three rounds: an office on every municipal and county page

Measured in round thirty (§0, the chart): Wikidata records a lawmaking
body for **1% of municipalities and 16% of first-level regions**, and the
panel's office list is read live from Wikidata, so most municipal and
county pages say "No office of any of these kinds is recorded". The
councils exist; nobody has entered them.

The fix is to state each country's local government **from its law**,
not place by place: where a country's local-government act says every
commune has a municipal council and a mayor, every commune's page lists
those two offices, cited to the act.

- **Round 40 — countries where one law covers every place of a level.**
  Build `tools/local_bodies.json`: per country, per level of the
  boundary chain (first-level, second-level/county, municipality), the
  council's name and the head's title in English and the local language,
  whether the head is elected or appointed (round thirty-seven's
  `sub_hand.py` already holds this for 196 of 202 countries), and the
  law and article it rests on, with a URL. In the page, where a
  jurisdiction's live offices contain no legislative body (or no head)
  at that level, add the rule's council and head as offices (`leg/chamber`,
  `exec/head`), marked as drawn from the law, with the law shown on the
  office page, and the contact fields from `muni/` (website for 54% of
  municipalities, email 25%). Never add one where Wikidata already has
  one. Leave out the six one-party states (round thirty-six) and places
  with no local government (Singapore).
- **Round 41 — federal countries, where it varies by state or province.**
  The US (county forms by state; Connecticut and Rhode Island have no
  county government), Canada, Australia, Germany (Kreistag/Landrat,
  Gemeinderat/Bürgermeister by Land), India (panchayats and municipal
  bodies by state), Nigeria, Pakistan, Russia. Brazil and Mexico are
  uniform by their constitutions (Brazil art. 29, Mexico art. 115) and go
  in round 40.
- **Round 42 — audit and chart.** The eight standing places (§6) plus one
  municipality and one county in each continent; add a census line to
  `completeness.py`: lowest-level units with at least one office, before
  and after the rules.

**Every round reports the completeness chart** (§0 step 4): paste it in
the round's section and in the reply to the user.

Upkeep still open from round thirty-eight: run the census from the
MacBook and record rounds 35-39; recheck Guinea's Senate after 20
December 2026; the Conakry search result has no country above it.

---

## 0000000000000000. Round thirty-eight: the last eight countries, three new constitutions

**Asked:** continue round thirty-seven's list (step 1: the eight blank countries,
Myanmar's veto, Guinea's and Guinea-Bissau's new constitutions, Guinea's Senate,
Burkina Faso's chamber name).

**The census** (`tools/completeness.py`) timed out after 90 seconds, the fifth
round running. Run it from the MacBook: `python3 -I tools/completeness.py`, then
`--record 38`. No website, email or telephone field was touched this round.

**The build cache** rebuilt and matched the deployed profile exactly before any
change.

### Regional and local heads: the eight left blank (`sub_hand.py`, group 4)

Each read from national sources, with dates:

- **Haiti**: no local official elected since 2016; municipalities run by
  commissions appointed by decree (Port-au-Prince's on 7 February 2026),
  departments by appointed delegates (Constitution Art 85). Local elections sit
  in the national calendar, whose first round moved on 28 October 2026 to 18 July 2027.
- **Yemen**: the councils elected in 2006 formally remain (2012 elections
  postponed ever since); governors appointed by the Presidential Leadership
  Council in the areas it holds. Nothing is said about Houthi-held areas: no
  source was read for them.
- **Syria**: governors appointed by decree (four replaced 9 May 2026); local
  councils run by appointed temporary executive offices under Decree 107/2011.
- **Libya**: municipal councils elected in 119 municipalities, November 2024 to
  February 2026; each headed by a mayor (Law 59/2012). Provinces never set up.
- **Sudan**: governors appointed by the Sovereign Council and, in RSF-held areas,
  by the parallel administration (six named 17 November 2026).
- **Singapore**: no elected local government; the five mayors chair Community
  Development Councils and are appointed by the People's Association.
- **Kuwait**: the Municipal Council became fully appointed (12 members) by
  decree-law on 24 May 2026; governors appointed.
- **Qatar**: the 29-member Central Municipal Council is elected (22 June 2023) but
  only advises the Ministry of Municipality.

### Constitutions read (`clause_reads.py`)

- **Myanmar**, 2008 text, Sections 105-106: the President can return a bill
  with comments; the Assembly of the Union can pass it unchanged by resolution
  and it then becomes law. Veto set, override "the same simple majority".
- **Guinea**, 26 September 2025 text (Digithèque MJP `gn2025.htm`): Art 127
  veto, overcome by two thirds of the members of the chamber asked to
  reconsider. Art 117: no citizens' bills. Art 20 lets voters petition to put a
  subject on a chamber's agenda; that is not a bill and is recorded only in the note.
- **Guinea-Bissau**, Law 05/2026 (Boletim Oficial no. 8, 24 February 2026, on
  FAOLEX; approved by referendum 30 August 2026): Art 81(1)(c) veto, 81(3)
  overcome by two thirds of deputies in office; Art 108 no citizens' bills. The
  veto stays unset because no National Assembly has been elected under it.

### Profiles brought up to date (`hand_profiles.py`)

- **Hand profiles can now set the legislature's name** (`leg=`), which
  `compose.py` applies over the Factbook's. Guinea's page was still calling its
  legislature "the Transitional National Council" in every sentence that names
  it; it now says Parliament.
- **Guinea**: the Senate is not yet sitting. Two thirds of it are chosen by
  indirect election on 20 December 2026 (two days after this round) and a third
  appointed by the President. **Recheck after 20 December** and say it sits once
  it does.
- **Guinea-Bissau**: the 2026 constitution makes the President head of
  government and renames the legislature the National Assembly. Until one is
  elected, the National Transitional Council passes laws (it adopted the
  constitution), so `legislature` moved from `suspended` to `appointed`.
- **Burkina Faso**: the Charter of the Revolution (27 March 2026) renamed the
  assembly the People's Legislative Assembly and confirmed the dissolution of
  political parties (`parties='none'`). Head is now "President".

`node tools/test_govtext.js`: 202 countries, 6,097 texts, 0 problems. Not looked
at in a browser.

**Completeness, government profiles**

| Field | Round 37 | Round 38 |
| --- | ---: | ---: |
| Constitution cited | 191 | 192 of 202 (95%) |
| Veto rule (positive evidence only) | 119 | 121 of 202 (60%) |
| Override vote, or a sentence of its own | 107 | 109 of 202 (54%) |
| Citizens' initiative, each read by hand | 35 of 35 | 35 of 35 |
| Regional and local heads, elected or appointed | 188 | **196 of 202 (97%)** |
| Countries described as under military rule | 10 | 10 |

The six still blank are the one-party states (China, Cuba, North Korea, Laos,
Vietnam, Eritrea), left out on purpose (round thirty-six).

**Round thirty-three's list is finished.** What remains is upkeep, not a round:

1. **Run the census from the MacBook** and record rounds 35-38.
2. **Recheck Guinea's Senate** after 20 December 2026.
3. **Deploy check in Chrome**, done for Guinea through Kindia Region: the new
   profile text, "Parliament" and the 2025 constitution source all show.
   Guinea-Bissau, Burkina Faso, Myanmar and Singapore not opened yet.
4. **Fault found, not fixed: searching "Conakry" opens the city with no country
   above it** (no Guinea in the breadcrumb, 0 offices), so the panel shows the
   general world text instead of Guinea's profile. Kindia Region joins
   correctly. Find why the Conakry result has no parent chain; other capitals
   that are also first-level divisions may do the same.

---

## 000000000000000. Round thirty-seven: regional and local heads, read by hand

**Asked:** continue round thirty-six's list (step 1: military-rule countries,
the 27 small states V-Dem skips, a dozen spot checks).

**The census** (`tools/completeness.py`) was refused again, QLever HTTP 429,
the fourth round running. Run it from the MacBook: `python3 -I
tools/completeness.py`, then `--record 37`. No website, email or telephone
field was touched this round.

**The build cache** rebuilt in about five minutes and the rebuilt profile
matched the deployed one exactly before any change.

### New: `tools/govprofile/sub_hand.py`

Hand readings of whether regional and local heads are elected, applied by
`compose.py` on top of V-Dem (`subnational.json`). Each entry carries its own
sentence (`text`), V-Dem-style codes for the data, and its sources, which go on
the country's source list. An entry here is shown even under military or
one-party rule. 39 countries, in three groups:

- **Military and transitional rule (6).** Mali (councils being dissolved one by
  one; bills of 9 December 2026 would put appointed special delegations in every
  local government), Burkina Faso (all councils dissolved by Decree
  2022-004/PRES/MPSR of 1 February 2022), Guinea (municipal councils elected 31
  May 2026, mayors chosen July 2026, first regional councils chosen indirectly 29
  November 2026), Guinea-Bissau (no local government ever elected; first
  municipal elections promised for 2027), Madagascar (mayors elected December
  2024 still in most places; Antananarivo and Toliara put under appointed
  delegations in 2026), Myanmar (state and region assemblies elected 2025-26,
  met 20 March 2026; chief ministers appointed by the President).
- **The 27 small states and territories V-Dem does not cover, plus Barbados**
  (V-Dem codes it as having no local government, which hides its 30 appointed
  councils). Sources: the Commonwealth Local Government Forum country profiles
  for 12 of them and Barbados, the constitutions in the build cache for Andorra (Art 79),
  Monaco (Arts 78-80), Liechtenstein (Art 110), Palau (Art XI), Micronesia (Art
  VII) and the Marshall Islands (Art IX), and national sources for the rest.
  Vatican City, Curaçao and Sint Maarten carry no source beyond the Factbook:
  they have one tier of government, which the Factbook's "administrative
  divisions: none" already says.
- **Spot checks, twelve countries against national sources.** Togo, Ghana,
  Egypt, Liberia, Gabon, Benin and Sierra Leone match V-Dem and are not in the
  file. Four did not: **Chad** (V-Dem: nothing elected; provincial and municipal
  councils were elected 29 December 2024), **Tunisia** (V-Dem: councils
  elected; dissolved by Decree-Law 2023-9 in March 2023 and still run by
  special delegations in September 2026), **Zimbabwe** (V-Dem: heads appointed;
  mayors are elected by the councillors, Urban Councils Act s. 103, which
  V-Dem's own rule counts as elected) and **Senegal** (V-Dem: regional head
  appointed; departmental council presidents have been elected with the
  winning list since 2022, and the regions are administrative). Cameroon needed
  a qualifier: its regional councils were elected indirectly. Four wrong in
  twelve, on top of two in two last round, so **treat V-Dem's coding as a
  starting point for any country whose local government changed after 2020.**

### Profiles that had gone out of date

The research turned up four hand-written profiles describing a state of
affairs that ended in 2026:

- **Guinea**: said laws were passed by the appointed Transitional Council
  "until a new National Assembly is elected". The Assembly (147 members) was
  elected on 31 May 2026 and sat on 17 July 2026. Class moved from `mil` to
  `pres`, so the page no longer says Guinea "has no elected national government".
  The 2025 constitution also creates a Senate; whether it has been set up was
  not confirmed, so the text names it without saying it sits.
- **Myanmar**: stopped at the December 2025 election. Rewritten: the Assembly
  of the Union met 16 March 2026, a quarter of the seats held by the military;
  Min Aung Hlaing was elected President on 3 April 2026. Class moved to `pres`;
  `elections='restricted'` keeps the route text saying the elections are run by
  the military and parties banned. The 2008 constitution's veto (Art 106) was
  not read; left unset.
- **Guinea-Bissau**: said the transition was "for one year". The August 2026
  referendum and the postponement of elections to 26 November 2028 are in.
  Still `mil`. The constitution on its source list is the 1996 one; the 2026
  text is not on the Constitute Project.
- **Burkina Faso**: 13 regions, now 17 since July 2025.

### Page fault fixed

Liberia's upper chamber is stored by Parline as "The Liberian Senate", so the
page read "the The Liberian Senate". `emit_profile.py` now drops a leading
"The" from chamber names.

### Test now kept in the repo: `tools/test_govtext.js`

`node tools/test_govtext.js` slices the deployed page from `KINDWHEN` to the end
of `routeHere()`, runs it in Node with stubs for the DOM, and runs every
country-text function (profile, citizens, kind texts, stages, "when", routes)
for every country in `govprofile.json`. It fails on "undefined"/"null",
doubled brackets, doubled words, double full stops and spaces before
punctuation. This round: 202 countries, 6,097 texts, 0 problems. Not looked at
in a browser.

**Completeness, government profiles**

| Field | Round 36 | Round 37 |
| --- | ---: | ---: |
| Constitution cited | 191 | 191 of 202 (95%) |
| Veto rule (positive evidence only) | 119 | 119 of 202 (59%) |
| Override vote, or a sentence of its own | 107 | 107 of 202 (53%) |
| Citizens' initiative, each read by hand | 35 of 35 | 35 of 35 |
| Regional and local heads, elected or appointed | 154 | **188 of 202 (93%)** |
| Countries described as under military rule | 12 | 10 |

The 14 still blank: the six one-party states (China, Cuba, North Korea, Laos,
Vietnam, Eritrea; left out on purpose, see round thirty-six), Haiti, Yemen,
Syria, Libya and Sudan (war or no functioning government; each needs a hand
reading), and Singapore, Kuwait and Qatar (V-Dem codes no local government;
Singapore's mayors and Qatar's Central Municipal Council need a sentence each).

**Next**

1. **Close step 2** — under one round. Hand readings for Haiti, Yemen, Syria,
   Libya, Sudan, Singapore, Kuwait and Qatar. Read Myanmar's veto (2008
   constitution, Art 106) and, once texts are found, Guinea's 2025 and
   Guinea-Bissau's 2026 constitutions (neither is on the Constitute Project;
   try the Digithèque MJP, which had Chad, the Central African Republic and
   Gabon). Check whether Guinea's Senate is sitting. Burkina Faso's chamber is
   listed as the People's Legislative Assembly while the profile says
   Transitional Legislative Assembly; find which is current.
2. **Run the census from the MacBook** and record rounds 35-37.
3. **Deploy and audit** in Chrome, with `node tools/test_govtext.js` first.

**Total: one more round** for round thirty-three's list.

---

## 00000000000000. Round thirty-six: veto and initiative closed out; regional and local heads

**Asked:** continue round thirty-five's list. This round closed step 1 and
did the first part of step 2.

**The build cache** (`tools/govprofile/.cache`) does not survive between
sessions. `python3 tools/build_govprofile.py` rebuilds it in about five
minutes; the rebuilt profile matched the deployed one exactly before any
change this round, so the sources had not moved.

### Step 1, closed

- **Chad, the Central African Republic and Gabon** were read from the
  French texts on the Digithèque MJP (University of Perpignan), which carries
  all three current constitutions: Chad's 2023 text as revised on 3 October
  2025 (Art 87: a second reading that cannot be refused, no special
  majority; Art 142: bills from the Government and members only), the
  Central African Republic's of 30 August 2023 (Art 74: two thirds of all
  members of the National Assembly; Art 118), and Gabon's of 19 December
  2024 (Art 52: two thirds of members, and a bill passed again unchanged goes
  to the Constitutional Court before signing; Art 100). A new `src` field in
  `clause_reads.py` puts the text read on the page's source list, so these
  three now cite a constitution (191 of 202, from 188).
- **The 32 initiatives the automatic test passed** were read one by one.
  24 are citizens putting a bill to the legislature, now each with its
  article and number. Four are a different route and get a sentence of their
  own (new field `itext`): Switzerland (constitutional change only, Art 139),
  Kenya (constitutional amendment, Art 257), Palau and the Philippines
  (citizens pass a law by a vote of the people). Four are not citizens'
  initiatives and are now off: Ukraine and Uganda (a referendum request),
  Panama (municipal councils only), Taiwan (county matters; nationally the
  Referendum Act, not a bill). Uruguay, Venezuela and Nicaragua, which the
  test had passed on general wording, have real clauses (Arts 79, 204, 140).
- **The screen over the other classes.** The 62 countries with no veto
  recorded and no reading were searched in the full constitution text, not
  just the tagged clauses, which had missed most of them. 14 vetoes found
  and read: Greece (Art 42), Slovakia (Arts 84, 87), Russia (Art 107),
  Georgia (Art 46), Moldova (Art 93), Nepal (Art 113), Kosovo (Art 80),
  Jordan (Art 93), Guyana (Art 170), Malawi (Section 73), Botswana
  (Section 87), Liechtenstein and Monaco (the Prince's sanction, with no
  override), and South Africa (a referral on constitutional grounds only).
  The last five have a sentence of their own (`vtext`). Armenia, Austria,
  Croatia, Germany and Barbados were read and have none. Jordan's
  hand-written profile now carries its override.
  Fourteen republics still have no veto and no reading (Bosnia, Switzerland,
  Dominica, Fiji, Iraq, Israel, the Marshall Islands, Nauru, Palestine,
  San Marino, Somalia, Trinidad and Tobago, Vanuatu, Samoa); neither search
  found return wording in any of them, which is what is expected of these
  systems. The rest of the 83 are monarchies and realms (the page shows no
  veto for those classes) and military, one-party and absolute-monarchy
  classes, which the page describes differently.

Page wording fixed: a bracketed condition followed by the article printed
"(...) (Article 64)" in six countries, Austria included from last round;
the conditions are now written with commas. After a direct-vote route the
next sentence reads "Otherwise, until somebody with the right to introduce a
bill agrees to carry it...", since the citizens' route there needs nobody.

### Step 2, begun: whether governors and mayors are elected

**Source:** the V-Dem dataset (Varieties of Democracy, CC BY-SA 4.0), year
2025, from the `vdeminstitute/vdemdata` repository on GitHub, which this
sandbox can clone. Four variables V-Dem's own staff code as facts (type A,
not expert survey): whether a regional and a local government exist, and
whether their offices are elected (0 none, 2 council only, 5 council and
head). V-Dem counts a head chosen by an elected council as elected, and any
appointment as not.

`tools/govprofile/vdem_sub.py` extracts these into
`tools/govprofile/subnational.json` (175 countries, committed, so the build
does not need the 34 MB file or `pyreadr`). Run it again when V-Dem
publishes a new year; its docstring has the commands.

**Two codings were out of date, and both are corrected by hand in that
script with the evidence:** Niger (the junta dissolved every municipal, town
and regional council on 4 April 2024 and appointed administrators) and Sri
Lanka (no provincial council has been elected since the terms ran out in
2017-2019; still delayed in 2026). That is two wrong of the two checked,
both in places where councils were removed, so the rule is: **countries
under military rule show nothing** unless a hand reading says what
happened. Mali, Burkina Faso and Guinea are the next to read.

Also not shown: one-party states (V-Dem codes their single-list councils
inconsistently, Vietnam and North Korea "elected" at both levels and China at
neither, and the hand texts already describe them); V-Dem's "no regional
government" code (New Zealand and Nicaragua have regional councils it
counts as local); and the regional half for Kazakhstan, Saudi Arabia and
Afghanistan, whose hand texts already say it.

**Where it shows:** a sentence at the end of the profile's "Below the
national government" paragraph, in 154 countries, and the same sentence on
the Head of Government page, whose list holds governors and mayors as well
as the national head. Sources list a V-Dem entry. It is **not** printed
against any single office: a level can hold an appointed head and an elected
one side by side (a French region's prefect and its council president; an
Irish county's chief executive and Limerick's directly elected mayor), and a
per-office label tried this round called some of them the wrong thing.

**Completeness, government profiles**

| Field | Round 35 | Round 36 |
| --- | ---: | ---: |
| Constitution cited | 188 | **191 of 202 (95%)** |
| Veto rule (positive evidence only) | 102 | **119 of 202 (59%)** |
| Override vote, or a sentence of its own | 91 | **107 of 202 (53%)** |
| Citizens' initiative, each read by hand | 12 with an article | **35 of 35** (was 39 by test) |
| Regional and local heads, elected or appointed | 0 | **154 of 202 (76%)** |

Of the 119 vetoes, 12 have neither: France, Djibouti, Equatorial Guinea,
Morocco, São Tomé and Chad set no special majority (the page says "by
passing it again"), and Haiti, Yemen, Afghanistan, Madagascar, Niger and
Eswatini show no veto at all (no sitting legislature or absolute monarchy).

Tested by running the page's `kindText`, `routeHere`, `lawStage`,
`gpCitizens` and `govProfileHtml` in Node over all 202 countries: 2,563
texts, no errors, no "undefined", no doubled articles or brackets, no
repeated "national level". Not looked at in a browser.

**The Wikidata census** (`tools/completeness.py`) was refused again (QLever
429), the third round running. This round touched no website, email or
telephone field. Run it from the MacBook: `python3 -I tools/completeness.py`
in the maps folder, then `--record 36`.

**Next**

1. **Finish step 2** — about one round. Read Mali, Burkina Faso, Guinea,
   Guinea-Bissau, Madagascar and Myanmar by hand (military rule, nothing
   shown now). The 27 countries V-Dem does not cover are small states and
   territories (Andorra, Liechtenstein, Monaco, San Marino, Vatican City,
   Brunei, Aruba, Curaçao, Sint Maarten, the Cook Islands, Niue, and the
   Caribbean and Pacific states): most have at most one level of local
   councils, and a hand list of 27 is quick. Then spot-check a dozen V-Dem codings against
   national sources the way Niger and Sri Lanka were checked, starting with
   countries whose regions changed recently.
2. **Deploy and audit** — part of each round, ideally with the live page
   opened in Chrome.

**Total: one to two more rounds** for round thirty-three's list.

---

## 0000000000000. Round thirty-five: veto and initiative clauses, read one by one

**Asked:** continue round thirty-four's list. This round is step 1, the
veto and initiative clauses.

**`tools/govprofile/clause_reads.py`** is new. It records, per country,
what the constitution's own clause says, read from the full text in the
build cache (`.cache/cp/html/`, rebuilt by `build_govprofile.py`), with the
article and, where the answer is no or unusual, a note saying why. A
reading overrides the automatic Constitute tag; countries not in the file
keep the automatic result. Fields: `veto`, `vart` (article), `ovr` (the
vote needed to overturn, written to follow "with "), `vby: 'hog'` (the head
of government holds it), `vtext` (a sentence replacing the usual one),
`ini`, `inin`, `iart`, `note`. 101 countries are in it.

What was read:

- **Round thirty-four's 34 untagged vetoes.** 29 confirmed, each with its
  override vote. Ireland and Singapore have no general veto (Ireland's
  President refers bills to the Supreme Court or the people; Singapore's
  can refuse only bills touching the reserves or the President's own
  powers). Cyprus stays in `NOVETO`. Sudan and Guinea-Bissau are read but
  left unset: no legislature is sitting.
- **The 39 tagged vetoes with no override vote.** All read. 31 now carry
  the vote, worded in full ("a majority of all members", "a two-thirds vote
  of the members present, with more than half of all members attending").
  Across the round, eleven countries need only the same simple majority
  again, which the page now says, so a reader can see that veto is only a
  delay. Tonga's King can
  block a law until the next session; that has its own sentence (`vtext`).
  Haiti, Yemen, Afghanistan, Madagascar, Niger, Eswatini and Laos are read
  and left unset (no sitting legislature, military rule, or a class the
  page already describes differently).
- **The 23 untagged initiative candidates.** 7 are citizens' initiatives:
  Austria (100,000 voters, Art 41), Belarus (50,000, Art 99), Romania
  (100,000 spread over a quarter of counties, Art 74), Albania (20,000, Art
  81), Georgia (25,000, Art 45), Armenia (50,000, Art 109) and Kyrgyzstan
  (10,000, Art 85). The other 16 give the right to propose laws only to
  officials and bodies; Cape Verde's 30,000 can ask for a referendum, which
  is not a proposal to the legislature.
- **18 presidential and semi-presidential countries the screen missed**
  (found by listing those classes with no veto). 11 confirmed, among them
  France, Nigeria, Tanzania, Zambia, Zimbabwe, Namibia and Taiwan (where
  the Executive Yuan asks for reconsideration, with the President's
  approval). Indonesia and Sri Lanka have none. Suriname's text requires
  the President's approval without saying how a refusal works; left unset.
  **Chad, the Central African Republic and Gabon have no current
  constitution in the Constitute cache** (2023, 2023, 2024 texts); they
  need another source.

The 22 overrides read in round thirty-three (`FRAC_OK`) are rewritten into
the same full wording. "Absolute majority" is gone from the page: the five
countries that used it now say what it counts (four count all members;
Paraguay's clause does not say, so it reads "a majority in each chamber").

**Page fixes found while testing:**

- The veto sentence printed "with a absolute majority". It now prints
  `'with ' + f.override`.
- It always named the head of state. Togo's 2024 constitution gives the
  veto to the President of the Council (`vby: 'hog'`), and the profile
  paragraph there now says the head of government signs laws.
- No veto line where `gpSitting(P)` is false (Kuwait while its Assembly is
  suspended).
- Parliamentary countries with a real presidential veto no longer say "The
  head of state is not the office to persuade"; they say that office
  matters once a bill has passed.
- Monarchies of class `exec-mon` (Kuwait, Tonga, Bahrain, Morocco, Jordan,
  Monaco, Liechtenstein) said "the king leads the government, and the
  presidential signature...". They now name both heads correctly.
- A double space before "Until somebody with that right agrees..." when a
  country has no initiative.

Tested by running `kindText` from the page in Node over all 202 countries
for the head of government and member texts: no errors, no "undefined",
no doubled articles.

**Completeness, government profiles**

| Field | Round 34 | Round 35 |
| --- | ---: | ---: |
| Own overview | 202 of 202 | 202 of 202 (100%) |
| of which written by hand | 49 | 49 |
| Constitution clauses as evidence | 188 | 188 of 202 (93%) |
| Legislature named, or stated as not sitting | 193 | 193 of 202 (96%) |
| Veto rule (positive evidence only) | 62 | **102 of 202 (50%)** |
| Override vote read from the clause | 23 | **91 of 202 (45%)** |
| Citizens' initiative (positive evidence only) | 32 | **39 of 202 (19%)** |
| Courts | 190 | 190 of 202 (94%) |
| Chamber list current | 202 | 202 of 202 (100%) |

Head of state or government and regional divisions are unchanged from
round thirty-four (the rebuilt file matches the old one on both).

Of the 102 vetoes, 11 have no override wording. Six are Haiti, Yemen,
Afghanistan, Madagascar, Niger and Eswatini, where the page does not show a
veto at all (no sitting legislature, military rule, or absolute monarchy).
France, Djibouti, Equatorial Guinea, Morocco and São Tomé set no special
majority in the clause, so the page says only "by passing it again".

**The Wikidata census** (`tools/completeness.py`) was refused at the start
and the end of the round (QLever 429 both times), for the second round
running. Nothing this round touched the website, email or telephone
fields, so no figures are given and none are copied forward. It needs to
run from the MacBook: `python3 -I tools/completeness.py` in the maps
folder, then `--record 35`.

**Next**

1. **Close out step 1** — under half a round. Chad, the Central African
   Republic and Gabon from their current texts (Constitute will add them
   in time; otherwise the official gazette). Re-read the 32 initiatives
   that were tagged automatically: they passed a test for citizens' words
   in the clause, but nobody has read whether the citizens propose a law
   or only ask for a referendum, which Cape Verde showed is a real
   difference. The 100 countries with no veto recorded are mostly
   parliamentary systems where the head of state signs by convention; a
   screen over the parliamentary class, like the one this round ran over
   the presidential class, would confirm that.
2. **Subnational heads** (governors and mayors, elected or appointed, per
   country) — one to two rounds, unchanged from round thirty-four.
3. **Deploy and audit** — part of each round.

**Total: two to three more rounds** for round thirty-three's list.

---

## 000000000000. Round thirty-four: Kazakhstan, the Saudi council, browse mode

**Asked:** continue the five steps left by round thirty-three, and say how
many rounds they need in total.

**Done this round (steps 3, 4 and 5 of round thirty-three's list):**

- **Kazakhstan.** The constitution approved by referendum on 15 March 2026
  took effect on 1 July 2026; the Senate and Mazhilis ended that day and
  the first 145-seat Kurultai was elected on 23 August 2026. A hand entry
  in `hand_profiles.py` now describes it from the 2026 text (Constitute
  `Kazakhstan_2026`, Articles 49, 53, 56, 60, 70, 79, 88, 89): one chamber
  elected by party list, the President's objection overruled by two thirds
  of all members (three quarters for a constitutional law), bills put
  forward only by the President, members and Government, a Vice-President,
  the consultative People's Council, the Constitutional Court (citizens can
  apply about a law affecting their own rights), and regional akims
  appointed by the President with the maslikhat's consent. The IPU list
  (retrieved 17 November) still carried the Senate, so:
  - a hand entry can now set `ch` (the chamber list): `compose.py` passes
    it through and `emit_profile.py` prefers it to the IPU's;
  - `parlineChambers()` on the page keeps only the chambers the profile
    names, and keeps everything if none match. Checked worldwide: the only
    chamber it drops is Kazakhstan's Senate.
- **Saudi Arabia's Council of Senior Scholars.** The cause was the member
  rule in `B` matching "member of". A rule `exec/religious` now comes
  first, for councils of scholars and clerics only. It is not in
  `MAPKINDS`, so these appear in the government diagram and nowhere else.
  A wider pattern (mufti, fatwa) was tried and narrowed: it also took
  Malaysia's state mufti departments off the map, and a fatwa a Malaysian
  state gazettes binds as state law. Run over all 37,446 diagram titles,
  the rule matches one body.
- **Browse mode, checked live in Chrome** (the cloud browser has no WebGL
  and shows a blank map, so do not use it for this page). Three faults,
  all fixed:
  1. Choosing a country fitted its whole outline, so France (overseas
     departments to Réunion) stayed at world scale with its regions too
     small to click. `browseInto` now frames `mainlandBounds`, as the
     search already did.
  2. A boundary file that covers its parent in patches counted as a
     level. `FRA4` holds 664 units for all of France; inside the Caen
     arrondissement that is three, and the communes could never be
     reached. Below 60% of the parent's area the level is dropped and
     OpenStreetMap is asked instead. Measured: Caen 2% (dropped; OSM then
     returned all 200 communes in 37 s), Calvados and Normandy 100% (kept).
  3. The breadcrumb wrapped "Every country" onto two lines.
  The coarse border layer draws correctly at world scale; a dark band seen
  on the first frame was basemap tiles still loading.
- **Ireland's constitution had stopped joining**: Wikidata's English label
  is now "Republic of Ireland", so the name match missed. Pinned in `FIX`
  in `join_sources.py`. The rebuild otherwise reproduces the committed
  file exactly.

**Completeness, government profiles**

| Field | Countries |
| --- | ---: |
| Own overview | 202 of 202 (100%) |
| of which written by hand | 49 |
| Constitution clauses as evidence | 188 of 202 (93%) |
| Legislature named, or stated as not sitting | 193 of 202 (96%) |
| Head of state or government | 201 of 202 (100%) |
| Veto rule (positive evidence only) | 62 of 202 (31%) |
| Override threshold read from the clause | 23 of 202 (11%) |
| Citizens' initiative (positive evidence only) | 32 of 202 (16%) |
| Courts | 190 of 202 (94%) |
| Regional divisions | 195 of 202 (97%) |
| Chamber list current | 202 of 202 (100%) |

**The Wikidata census was refused this round** (`tools/completeness.py`:
QLever 429, then query.wikidata.org timing out on the municipality
counts), so no website/email/telephone figures are given and none are
copied forward; nothing this round touched those fields. Run it first
next round, from GitHub Actions or the MacBook if it is refused here
again.

**Next, and how big each is**

The screen below was run this round over the full constitution texts
(the cache from `build_govprofile.py`), so the counts are measured, not
guessed.

1. **Veto and initiative clauses** — about two rounds.
   - 34 constitutions have veto wording and no tag: IRL HUN POL PRT MEX
     KEN GHA BRA CYP TKM KOR BGD PHL TGO GNQ GMB GNB CMR CPV LBR MUS UGA
     STP SLE SDN SGP BHR TLS FSM MNG BOL KGZ MDV PAK. Some are not a veto
     (Ireland's President refers a bill to the Supreme Court; Cyprus is in
     `NOVETO`), which is why each must be read.
   - 39 tagged vetoes have no override threshold read (62 tagged, 23 in
     `FRAC_OK`).
   - 23 have initiative wording and no tag: AUT GHA CHN RUS BLR ROU BGR
     ALB GEO KAZ MLT TKM BGD GNB CIV CPV MWI SWZ ARM PRK YEM KGZ MYS.
     Several will turn out to be initiative by deputies or regional
     bodies, not citizens; only a citizens' clause counts.
2. **Subnational heads** (governors and mayors, elected or appointed,
   per country) — one to two rounds. Kazakhstan's is now in its
   profile; `ctryWhat` still applies only at level 0, so the page needs a
   per-country field for levels 1 and 2 as well as the data.
3. **Deploy and audit** — part of each round, not a round of its own.

**Total: three to four more rounds** for everything on round
thirty-three's list.

## 00000000000. Round thirty-three: every country's own government, and five fixes

**Asked:** the overview ("Government powers are commonly divided among
legislative, executive and judicial institutions...") and the office and
method texts were the same everywhere and wrong in many countries. Saudi
Arabia was told its laws are made by an elected legislature. Fix them per
country, worldwide. Also: centre the map on the jurisdiction, fix Beijing
sticking on "Resolving the offices", confirm search works in other
languages, add a browse-everything option, and retitle the diagram.

**`govprofile.json` (root), built by `tools/build_govprofile.py`.** One
record per country (202), each listing its sources:

- the CIA World Factbook government entry (public domain; mirror at
  github.com/factbook/factbook.json, current to early 2026): structure,
  how seats are filled, heads, parties, voting, courts, divisions;
- the country's constitution as tagged by the Constitute Project (188 in
  force): veto and override, citizens' initiative, referendum, judicial
  review, ombudsman, petition. **A tag is used only as positive evidence.**
  A missing tag is never written as "has no veto". The override thresholds
  ("two thirds") are printed only for the 22 countries whose clause was
  read (`FRAC_OK` in `compose.py`). Clauses that are not the head of
  state's veto are excluded (`NOVETO`: Ethiopia, Kiribati, Slovenia,
  Cyprus, Australia, Norway, Iceland).
- `parline.json` for chamber names, and `tools/govprofile/upper_houses.json`
  for how each second chamber is filled. Its `src` field is `cons` where
  the constitution's clause says so and `known` where nothing is tagged.
- official rosters, in `compose.py`, for the memberships that decide which
  complaint route is open: Council of Europe (46), EU (27), OECD (38) plus
  the 13 other Guidelines adherents, the Inter-American Commission, the
  African Commission, ECOWAS (12, after Mali, Burkina Faso and Niger left)
  and the EAC. The Factbook's own list is stale for some of these (it
  still shows Russia in the Council of Europe and the UK in the EU), so it
  is used only for the development banks and the ILO.
- `tools/govprofile/hand_profiles.py`: hand texts for 48 countries the
  general wording gets wrong, plus named corrections. These cover absolute
  monarchies, monarchies where the King holds real power, one-party
  states, military and transitional governments (including the 2025
  coups in Madagascar and Guinea-Bissau, Mali's dissolved parties and
  Niger's 2025 charter, all as the Factbook records them), Iran,
  Afghanistan, Switzerland, Bosnia, Bangladesh, and the Dutch and New
  Zealand associated states. Corrections where the Factbook is out of
  date: Georgia and Togo are parliamentary, Tunisia and Kyrgyzstan
  presidential, Barbados a republic, and in Gambia and Zimbabwe the
  president leads the government. UK, New Zealand and Netherlands courts
  cannot strike down an Act of Parliament.

**On the page:** "Some Context" became "How [country]'s government works",
drawn from the profile with its sources linked. `lawStage(k)`,
`kindWhen(k)` and `ctryWhat(o,w)` rewrite the office-type lines and the
national office subtitles. `routeHere(rt,o)` adds one country sentence to
each method's "Who can use it", and marks a method "Not open in X at
present" where it cannot be used: no elections, no parties, no legislature
sitting, no regional court, not a UN or ILO member, or an appointed or
hereditary seat. Nothing is filtered out. The general texts were corrected
too: "only a member can introduce a bill", "the head of government signs",
"for a ballot measure this office is the entire route", the US cost chips
and the Rule 14a-8 and APA wording.

**Rebuild:** `python3 tools/build_govprofile.py` (fetches about 60 MB into
`tools/govprofile/.cache`, which is not committed). `--no-fetch` rebuilds
from the cache. A rebuild with the same inputs reproduces the committed
file exactly.

**Other fixes this round**

- **Centring.** `fitToPins` now fits the selected jurisdiction's own outline into the strip
  between the bubbles and the panel, with half the diagram's height kept
  clear. It fits again once the bubbles arrive, unless the reader has moved
  the map (`LASTFIT`, `USERMOVED`). Measured: Pas-de-Calais centred at x
  483 against a strip from 188 to 782.
- **Beijing.** It loads in about 7 seconds when Wikidata answers. The
  hang was Wikidata being slow: three tries of up to 58 seconds each, with
  a silent spinner. After 10 seconds the panel now says so and offers "Try
  again now" (`retryJuris`, which drops the stuck request).
- **Search in other languages.** Photon indexes every `name:xx`, so 北京,
  München and Москва already find the right place. Nothing changed.
- **Browse.** "Or browse every country and region on the map" sits under
  the search box (`startBrowse`). Country, then region, then each level
  below, then OpenStreetMap municipalities. Nothing opens in the panel until
  the lowest place, which opens exactly as a search result does. This
  supersedes the search-only rule.
- **Diagram title.** "How the government of X is organised", with the
  full sentence on hover. The branch captions follow the profile
  (`govBrSub`).

**Completeness, this round's layer (government profiles)**

| Field | Countries |
| --- | ---: |
| Own overview | 202 of 202 (100%) |
| of which written by hand | 48 |
| Constitution clauses as evidence | 188 of 202 (93%) |
| Legislature named, or stated as not sitting | 193 of 202 (96%) |
| How seats are filled | 193 of 202 (96%) |
| Second chamber: how it is filled | 78 of 82 bicameral |
| Head of state or government | 201 of 202 |
| Veto rule (positive evidence only) | 61 of 202 (30%) |
| Citizens' initiative (positive evidence only) | 32 of 202 (16%) |
| Courts | 190 of 202 (94%) |
| Regional divisions | 195 of 202 (97%) |
| Regional human rights body named | 132 of 202 (65%); the rest have none |
| OECD contact point, yes or no | 202 of 202 |

Website coverage did not change this round; see round thirty-two.

**Next:** (1) read the veto and initiative clauses for the countries where
nothing is tagged (Brazil, Korea and Poland all have a veto) and widen
`FRAC_OK`. (2) Subnational heads: whether governors and mayors are
elected or appointed, per country. The profile describes only the
national level, so `ctryWhat` applies at level 0 only. (3) Kazakhstan's
2026 change to its parliament, once a source is reachable. (4) The
Wikidata classifier files Saudi Arabia's Council of Senior Scholars as a
legislature member.

## 0000000000. Round thirty-two: region and town websites, continued

The goal, in the user's words: keep adding region and town websites, and
only websites (no telephone, address or other fields).

### Measured

QLever answered 429 all round again. Regions were counted on Wikidata's
own service, one query for every live unit and one for those with a site,
plus `muni/`. The town census timed out there twice (the whole layer, then
country by country), so the town row is round thirty-one's census plus the
websites this round added to towns that had none, and says so.

| Layer | Live units | With a website, round 31 | Round 32 |
| --- | ---: | ---: | ---: |
| Countries | 204 | 203 | 203 (not touched) |
| Regions | 4,412 | 2,610 (59.2%) | 2,664 (60.4%), measured |
| Towns | 183,211 | 107,460 (58.7%) | 109,590 (59.8%), round 31 + 2,130 added |

Records with a website in `muni/`: 42,253 → 44,437. Records: 100,018 → 100,725.

### Shipped

| Source | Layer | Websites |
| --- | --- | ---: |
| `ARG`, REFEGLO, the Ministry of the Interior's register of local governments | Argentine municipios and comunas | 779 (653 where there was none; 126 replace an OpenStreetMap boundary tag) |
| `BRD`, Brazil's municipal address rule, every address opened | Brazilian municipalities | 1,483 (1,477 lent to the Brazil register's records, which carry no website) |
| `HND`, the hand list | regions in 17 countries | 54 |

**`ARG`** joins code to code to code, with no name in the join: the
municipality item's BAHRA id (P13052) → the Georef settlement of that id →
the INDEC local-government code Georef gives it → that code's row in
REFEGLO. Only items typed as municipalities are used; the first build took
every settlement and refused 10,604 rows as ambiguous, because a village
and its municipality reached the same government. Gate: REFEGLO's name
against the Spanish label, 1,317 of 1,361 (96.8%, floor 95%). The 44 that
failed are left out, and they are the right ones to leave out (Saldán
reaching "Córdoba", El Toro reaching "Susques"). REFEGLO also prints a
telephone and a postal address; neither was taken, per the brief. Some
sites are Facebook pages: that is what the government gave the register.

**`BRD`** is the one source in `build_muni.py` that builds an address
rather than reading it, and rule 1 at the top of the file now says so.
Brazil fixes every municipality's address as `<name>.<state>.gov.br`. For
each municipality with no website on Wikidata (1,932) the address is built
from the Portuguese label and opened; it is kept only if the page answers
and names both the municipality and a prefeitura (or "município de").
1,483 passed. Left out: pages that name neither (transparency portals, a
hosting company's page, redirects to a search engine, "Index of /"), and
pages that shorten the name ("Prefeitura Municipal de Santa Maria" for
Santa Maria do Tocantins). A sample of 25 read right. It runs every month
with the rest, so an address that stops answering drops out; this adds
about ten minutes, and the workflow's limit went from 45 to 75 minutes.
The page says, on these records, that the address follows the naming rule
and was opened.

**Regions.** Each candidate opened by script and kept only if the page
named the place and a government:
Montenegro 13 municipalities (its first level), Papua New Guinea 9
provincial governments, the UK's Wales, Montserrat, Turks and Caicos,
Anguilla, St Helena and the British Indian Ocean Territory, Turkey 4
governorships, Paraguay 5 departmental governments, Kyrgyzstan 2, Indonesia
2, Ethiopia 2, Moldova 2 district councils, the Federated States of
Micronesia 2, and one each for the Valencian Community, Kano State, Nandi
County, Galway City, Phnom Penh, Khatlon and Maguindanao del Sur. Left
out: Pljevlja (the server sends nothing back), Gusinje ("coming soon"),
Taraclia (the address is the town's, not the district's), Chuuk (the
address is a political campaign), Issyk-Kul (a district administration,
not the region's).

### Page changes

- `fillKind` and `regName` name two more sources. `GOV` records had been
  falling through to "matched on a reference number both sides publish",
  which was wrong: it is a name join, and now says so. `BRD` records say
  the address follows the national rule and was opened, and the
  "nothing here is composed" sentence is not shown on them.

### Fixes asked for after the round

- The title row is one column. The register's record sat in a second
  column, which held the name, the site links, the chain and the counts
  to 240px and stacked each on its own line.
- The basemap's points of interest (shops, cafes, schools, bus stops)
  are off on this map: they had nothing behind a click and read as
  offices. `placeLayers()` returns nothing here.
- Police, fire stations, prisons and diplomatic posts are skipped when
  `contacts/` loads (`LOCAL_SKIP`), and fire, rescue and ambulance
  services among the Wikidata offices stay off the map (`RX_EMERG`), as
  the police already did.
- Office text: the user asked for the generated definitions to go. The
  "What a city council does" block (the kind's encyclopaedia article,
  which for a US council was the German Stadtrat's) and the "Assembled
  from the statements…" line are gone. The description is not repeated
  under the title line, "The record classes it as" is gone, and the
  record's facts are one line (`factsLine`) that leaves out anything the
  title already says. A post ("position of the council") no longer gets
  "— the body that writes and passes the law here".
- "Where to do this": the official file is shown only for the office's
  own level (`portalRows`), so a city board no longer points at the
  national register of federal rules, and the repeat block "Where this
  is done in" under it is gone.

### Closed doors added

| Source | Round | What was found |
| --- | --- | --- |
| Iran's provincial governorates (`ostan-*.ir`, `ostandari.*.ir`) | 32 | no answer from this sandbox or from the fetcher; search returns only news. One, Razavi Khorasan, is on Wikidata as an organ of state (Q115624944) |
| Algeria's wilayas, Saudi Arabia's emirates, Iraq's governorates | 32 | the same: unreachable here and from the fetcher. Algeria's Interior ministry (`interieur.gov.dz`) too |
| Ethiopia's other regional states, Kazakhstan's `gov.kz` akimat pages | 32 | unreachable or drawn by script (gov.kz answers 429) |
| Ukraine, a register of hromada websites keyed by KATOTTH (P9435, 83% of items) | 32 | none found on data.gov.ua |
| Wikidata's own service for the town census | 32 | times out; QLever 429 |

### Not done, in order

| Next | Work |
| --- | --- |
| 33 | `completeness.py --record 33` from the MacBook or Actions, to replace the town estimate above with a census |
| 33 | Iran, Algeria, Saudi Arabia, Iraq from the MacBook: the candidate addresses are easy to find there and simply unreachable here |
| 33 | Mexico: another national list; INAFED does not answer here |
| 34 | Russia (Rosstat) and Vietnam, as in round thirty-one |

---

## 000000000. Round thirty-one: region and town websites

The goal, in the user's words: finish the region and town websites only,
nothing else (no telephone, address or email work).

**Round thirty had never reached the repo.** Its session could not push,
and the sandbox it ran in was gone. It was reapplied from that session's
transcript and pushed first (068e56c), with the same figures.

### Measured

QLever answered 429 to every request from this sandbox for the whole
round, so `completeness.py --record 31` could not run. The figures below
come from Wikidata's own service with one query per layer, counting a site
on Wikidata or in `muni/`, and were written to `tools/rounds.json` by hand.

| Layer | Units | With a website | Units, former units left out | With a website |
| --- | ---: | ---: | ---: | ---: |
| Countries | 205 | 204 (99.5%) | 204 | 203 |
| Regions | 5,221 | 2,633 (50.4%) | 4,412 | 2,610 (59.2%) |
| Towns | 193,629 | 108,551 (56.1%) | 183,211 | 107,460 (58.7%) |

**The chart now leaves out former units.** `completeness.py` skips any item
typed as a former administrative unit (`Q19953632` and below). Measured
before the change: 9,327 of the towns "without a website" were such items,
among them 1,844 of Germany's 2,485, 1,152 of Estonia's and 879 of
Switzerland's. Germany's real gap is about 630, not 2,485. A place with no
government cannot have a government website, so counting them made the
gap look larger than the work left.

### Shipped

| Source | Layer | Websites |
| --- | --- | ---: |
| `GOV`, the official register of .gov domains (CISA `dotgov-data`, daily) | US counties, cities, towns, villages, townships | 1,152 |
| `HND`, the hand list | regions: Cambodia 19, Angola 10, Tanzania 10, Algeria 7, Iraq 5, Tunisia 2, Ghana 1 | 54 |

**`GOV`** is the one join in `build_muni.py` made on a name, because the
.gov register prints no FIPS code. It is held to exact equality of the
name with "City of", "Township" and the like taken off, in the same state,
county with county only; a name two governments of one kind share in a
state is refused (1,197 such names), and so is an organisation holding two
domains that both carry its name. Domains with a sub-organisation (a
police department, a library) are skipped. A sample of 25 read right.

**Regions.** Each candidate address was opened by a script that kept it
only if the page named the region and a government (`HND` entries say
"opened by script"), or, where the site refuses scripts (Cambodia's
provincial sites, Tanzania's, whose pages are drawn by script), confirmed
from pages the site itself serves in search results. Rejected on the way:
Jordan's candidates (each was the governorate capital's municipality, not
the governorate), Médenine's default server page, Ben Arous and Béja
(no name on the page), Kampong Thom, Preah Sihanouk and Preah Vihear
(nothing confirmed).

### Closed doors added

| Source | Round | What was found |
| --- | --- | --- |
| Brazil, `repositorio.dados.gov.br/sgd/dominios` | 31 | lists only second-level `gov.br` domains (federal). Municipal sites are `<city>.<uf>.gov.br`, which it does not hold |
| Mexico, INAFED (`inafed.gob.mx`, `snim`) | 31 | no answer from this sandbox |
| QLever from this sandbox | 31 | 429 all round; the chart needs it for the town census |

### What is left, and why

Of the 75,751 live towns without a website, Russia (about 18,500),
Vietnam (11,759, mostly communes merged away in 2025 that Wikidata has not
yet closed), France (11,434, communes the national directory lists with no
site) and the US (about 6,200, mostly townships) hold 48,000. The rest are
spread thin: Brazil 1,855, Madagascar 1,730, Mexico 1,662, Cambodia
1,646, Algeria 1,533, Spain 1,463, Ukraine 1,271. Regions: 1,802 live
regions have none; most are in countries whose regions are run by the
national government and publish no site of their own (Dominican Republic,
Guatemala, Honduras, Nicaragua, El Salvador, Senegal, Panama).

| Next | Work |
| --- | --- |
| 32 | Run `completeness.py --record 32` from the MacBook or Actions, where QLever answers |
| 32 | Russia's municipal register from the MacBook (Rosstat refuses this sandbox) |
| 33 | Vietnam: close the merged communes on Wikidata, then the 2025 communes from provincial portals |
| 33 | Iran's 17 provinces (ostandari sites) and Algeria's remaining 50 wilayas, by search per province |

---

## 00000000. Round thirty: websites for countries, regions and municipalities

The goal set for this round, in the user's words: add a website only, for
countries, regions and municipalities. Nothing else was touched.

### Measured (step 1 and step 4)

| Layer | Units | Website | Email | Telephone | Street address | Lawmaking body |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Countries | 205 | 204 (100%) [84%] | 1 (0%) | 1 (0%) | 0 (0%) | 203 (99%) |
| First-level divisions | 5,221 | 2,579 (49%) [48%] | 234 (4%) [4%] | 183 (4%) [3%] | 46 (1%) [1%] | 813 (16%) |
| Municipalities | 193,627 | 108,085 (56%) [53%] | 66,745 (34%) [24%] | 46,217 (24%) [20%] | 78,026 (40%) [2%] | 2,159 (1%) |

At the start of the round: countries 180, regions 2,534, municipalities
107,336. The two lawmaking-body counts were refused by QLever (429) and
are left out, as the script allows.

| Country | Municipalities | Website | Email | Telephone | Street | Without a website |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| RUS | 20,341 | 8% | 0% | 0% | 0% | 18,697 |
| VNM | 11,775 | 0% | 0% | 0% | 0% | 11,759 |
| FRA | 35,036 | 67% | 99% | 99% | 99% | 11,438 |
| USA | 23,570 | 69% | 0% | 0% | 94% | 7,415 |
| DEU | 13,776 | 82% | 0% | 2% | 1% | 2,485 |
| BRA | 5,591 | 67% | 0% | 51% | 100% | 1,856 |
| MDG | 1,733 | 0% | 0% | 0% | 0% | 1,730 |
| ESP | 8,392 | 80% | 82% | 2% | 0% | 1,712 |
| MEX | 2,464 | 33% | 0% | 0% | 0% | 1,662 |
| KHM | 1,651 | 0% | 0% | 0% | 0% | 1,651 |
| DZA | 1,558 | 1% | 0% | 0% | 0% | 1,537 |
| EST | 1,238 | 7% | 0% | 0% | 0% | 1,154 |
| UKR | 2,304 | 51% | 0% | 0% | 0% | 1,140 |
| ARG | 1,613 | 39% | 0% | 0% | 0% | 991 |
| CAN | 3,591 | 75% | 31% | 31% | 31% | 912 |
| CHE | 1,391 | 36% | 0% | 0% | 1% | 889 |

### Shipped (step 3)

| Source | Joined on | Websites |
| --- | --- | ---: |
| Countries, read by hand (`HND`) | the country's own Wikidata item | 24 |
| Regions, read by hand (`HND`) | the region's own Wikidata item | 44 |
| The town hall inside a municipality's boundary (`OTH`) | the boundary's `wikidata` tag, plus a point inside a polygon | 1,066 offered: 352 new records, 395 lent to a register record with no website |

**Countries.** The 25 without a site were each opened at the government's
own portal: a head-of-government or cabinet office where there is no
single portal (Japan's Kantei, Iraq's Council of Ministers, DR Congo's
Primature), the national portal where there is one (gov.pl, gob.mx,
usa.gov, jordan.gov.jo). Six would not answer the fetcher and were
confirmed from pages the site itself serves. Libya gets the Government of
National Unity's site and the list says a rival government sits in the
east. **The Marshall Islands is the one left**: see the closed-doors table.

**Regions.** Most of the 2,687 region items without a site are not
governments that could have one: DR Congo's 191 are mostly territories,
Slovenia's 46 are city districts, Vietnam's 51 are provinces abolished
decades ago, the Philippines' 21 are administrative regions with no
government, and 815 items have no country at all. The ones that are real
were taken from official lists: all 19 of Uruguay's departmental
governments from the Congress of Intendants' own page, 23 of Peru's
regional governments from the Congress of Peru's list of state links
(each written at its site's root; one, Pasco, opened and current, the rest
not opened one by one, which the list says), and France's two regional
councils from their own pages.

**Municipalities.** `build_townhall` asks QLever's planet index for every
town hall with a website standing inside an administrative boundary that
names its Wikidata item (QLever's `spatialSearch` service with
`payload all`; without `payload` the town hall's own fields do not come
back). Measured: 22,177 such town halls fall inside a municipality, and
Wikidata already has a site for 18,718 of those municipalities, so this
route reaches hundreds of places, not the tens of thousands the plan
hoped for. The gates are in its docstring: deepest municipal boundary
only; no town hall that says it belongs to a district or county; one host
per municipality; and a check the join never touches, the place's name in
the host or the town hall's name (234 failed it, among them a gardening
cooperative tagged as a town hall). An encyclopedia page is refused as a
site. Facebook pages and directory pages are kept: that is what the town
hall publishes.

### A fault fixed: a first `--merge` of a new source wiped every website

`write_shards` builds `redo` from the old index's register names, and a
source merged for the first time looks itself up and gets nothing. That
empty value went into `redo`, and the line that strips a lent website
(`r.get("us") in redo`) then matched every record with no `us`: the
first `--merge OTH` stripped 39,700 register websites, and the build then
reported them as "lent" by the town halls. The chart caught it (website
records 40,548 → 839). `muni/` was restored from git, the empty value is
now kept out of `redo`, and both new sources were rebuilt. **After any
`--merge`, check the `u` count in the chart's shard line has not fallen.**

### Page changes

- The chain under the title gives each level above the searched place a
  small "site ↗" link to that government's own site, where one is known:
  the level's Wikidata value as read for it, else its `muni/` record. It
  opens the site in a new tab and does not open the level's page. Until
  now a country's or region's site was shown only when that place was the
  one searched, which is almost never. **Not checked in a browser**: a
  local web server was refused here. The logic was tested in Node. Check
  on the MacBook that a long chain (country › state › county › city) still
  fits on one line at 1080px, since §1 measured that area with no slack.
- `fillKind` and `regName` name the two new sources: the town hall inside
  the boundary, and the government's own portal read by hand.
- `muni-refresh.yml` also runs when `tools/hand_sites.json` changes. The
  monthly build runs every entry in `COUNTRIES`, so both new sources are
  in it with no other change.

### Not done, in order

| Round | Work | Websites it can add |
| --- | --- | ---: |
| 31 | Regions that are real governments with no site, country by country from an official list: Algeria's 58 wilayas, Cambodia's 25 provinces, Iran's provinces, Ghana's regions, the Dominican Republic's provinces, Guatemala, Honduras. Each needs the national list found and read. | a few hundred |
| 32 | Germany's state portals (2,485), Switzerland (889), Argentina, Mexico, Ukraine: one survey worker each for the four questions in §0. | a few thousand |
| 33 | Russia from the MacBook (the municipal register behind Rosstat), Vietnam's post-2025 communes from the provincial portals. | up to ~25,000 |

### The ledger

| Round | Date | Sources | Records in the shards | Municipal website | email | telephone | street |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 22 | 2026-11-17 | 2 | 8,995 | 54% | 25% | 20% | 2% |
| 23 | 2026-11-17 | 3 | 15,886 | 54% | 25% | 20% | 2% |
| 24 | 2026-11-20 | 4 | 18,297 | 54% | 25% | 20% | 2% |
| 28 | 2026-12-09 | 5 | 57,670 | — | — | — | — |
| 29 | 2026-12-09 | 11 | 99,544 | 56% | 34% | 24% | 40% |
| 30 | 2026-12-09 | 13 | 99,964 | 56% | 34% | 24% | 40% |

The municipal website figure rounds to 56% both rounds: 107,336 then
108,085.

---

## 0000000. Round twenty-nine: four more registers, a second fill, and a chart that counts them

**99,544 records in `muni/`, up from 57,670.** 40,817 of them carry a
website.

### Measured (step 1), with a rewritten `completeness.py`

| Layer | Units | Website | Email | Telephone | Street address | Lawmaking body |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Countries | 205 | 180 (88%) [84%] | 1 (0%) | 1 (0%) | 0 (0%) | 203 (99%) |
| First-level divisions | 5,221 | 2,534 (49%) [48%] | 234 (4%) [4%] | 183 (4%) [3%] | 46 (1%) [1%] | 813 (16%) |
| Municipalities | 193,627 | 107,549 (56%) [53%] | 66,745 (34%) [24%] | 46,217 (24%) [20%] | 78,026 (40%) [2%] | 2,159 (1%) |

Each cell is what the page shows — Wikidata read live, or the record in
`muni/`. The figure in square brackets is Wikidata alone. Until this round
only the bracketed figure was printed, which is why the ledger sat at 54%,
25%, 20%, 2% through five rounds of shipped records.

- The script asked one COUNT per layer per field, twenty-odd queries. It
  now asks **one query a layer** (every live item with one value of each
  field) and counts here, and tries Wikidata's own service first: that
  answered the 193,627-row municipal census in 13 seconds.
- **QLever's 600-seconds-an-hour allowance is shared.** The refusal names
  the client as a pool (`auto-…`, `label-dumper-swarm`), not this session,
  so the allowance can be spent by other people on the same network before
  a round starts. That is what cut round twenty-eight's chart off. From
  this sandbox, use WDQS first; from GitHub Actions QLever is fine.
- The two "jurisdictions with a lawmaking body" counts walk a very large
  class and are now optional: the chart prints without them when refused.
- The per-country table is ordered by municipalities still without a
  website, which is the list to work from:

| Country | Municipalities | Website | Email | Telephone | Street | Without a website |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| RUS | 20,346 | 8% | 0% | 0% | 0% | 18,741 |
| VNM | 11,775 | 0% | 0% | 0% | 0% | 11,760 |
| FRA | 35,036 | 67% | 99% | 99% | 99% | 11,562 |
| USA | 23,570 | 69% | 0% | 0% | 94% | 7,339 |
| DEU | 13,776 | 82% | 0% | 2% | 1% | 2,490 |
| BRA | 5,591 | 66% | 0% | 51% | 100% | 1,928 |
| ESP | 8,392 | 78% | 82% | 2% | 0% | 1,814 |
| MDG | 1,733 | 0% | 0% | 0% | 0% | 1,730 |
| MEX | 2,464 | 32% | 0% | 0% | 0% | 1,677 |
| KHM | 1,651 | 0% | 0% | 0% | 0% | 1,651 |
| DZA | 1,558 | 1% | 0% | 0% | 0% | 1,539 |
| UKR | 2,301 | 49% | 0% | 0% | 0% | 1,169 |
| EST | 1,238 | 7% | 0% | 0% | 0% | 1,154 |
| ARG | 1,613 | 30% | 0% | 0% | 0% | 1,131 |
| CAN | 3,591 | 75% | 31% | 31% | 31% | 913 |
| CHE | 1,391 | 36% | 0% | 0% | 1% | 890 |

80,661 municipalities with a country have no website; Russia and Vietnam
are 30,501 of them.

### Shipped (step 3)

| Source | Joined on | Records | Website | Email | Telephone | Address | Name check |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| France — annuaire de l'administration (DILA), live | INSEE code, `P374`, live communes only (`P31 Q484170`) | 34,847 | 21,684 | 34,476 | 34,817 | 34,847 | 99.61% |
| Netherlands — Register van Overheidsorganisaties, daily | CBS code inside the register's own `gm` id, `P382` | 341 | 341 | 323 | 341 | 341 | 99.12% |
| Norway — Enhetsregisteret, form KOMM, live | municipality number of the seat, `P2504` | 357 | 338 | 354 | 349 | 357 | 100% |
| Brazil — SICONFI then the revenue register (Minha Receita mirror) | IBGE code, `P1585`; legal form must be 1244, a municipality | 5,568 | 0 | 0 | 2,830 | 5,568 | 99.75% |
| Worldwide — a place's own government body (`build_wdgov`, key `WDG`) | a Wikidata statement, five conditions below | 980 offered, 800 written | all | — | — | — | per record |

- **France.** A row listing several INSEE codes is a merged commune's town
  hall naming the communes it absorbed; it joins only when exactly one of
  its codes is a live commune. Where a commune has several rows (annexes,
  district town halls) the row named for the commune alone is taken if
  there is exactly one; 20 communes had no such single row and were left
  out. 134 rows had no live commune on their code. The annuaire holds no
  website for 13,163 town halls, and most of France's 11,562 are those:
  small communes that have none.
- **Netherlands.** The export keeps municipalities merged away, with an end
  date at the organisation's own level (not inside `classificaties`, `raad`,
  `adressen`, `contact`, which carry end dates of their own). `NL_INNER`
  strips those blocks before the test. The first attempt tested the wrong
  place and dropped 14 current municipalities; removing the test shipped 21
  abolished ones.
- **Brazil.** 5,570 lookups, six at a time, about four minutes. As round
  twenty found, the revenue register holds no municipal email or website.
- **Finland is not rebuilt.** The PRH open-data API (`avoindata.prh.fi`
  v3) has no company form for a municipality and ignores an unknown one,
  returning all 831,669 companies. Whatever round twenty used is not
  recorded. 572 municipalities, 73% with a website already.
- **`build_wdgov`**: a place with no website on Wikidata whose executive
  body (`P208`) or a government with authority over it (`P1001`) has one.
  It is a typed statement, not a code, so every record must pass all of:
  the body is a kind of government (`P31/P279* Q7188`) with no end date;
  the place is a live country or administrative entity; the place's name
  is inside the body's name in the same language; the body is linked to
  that one place only; every body linked to the place gives the same host.
  1,343 candidates, 980 kept (279 failed the name test — one was a
  philharmonic society recorded as an island's executive). Most are UK
  parish councils, Peruvian municipalities, and eight countries.
  **The addresses are as typed on Wikidata and are not fetched to see
  whether they answer**; at least one in a sample of thirty had a typing
  error in it.

### A website can now be lent to a register's record

Round twenty-eight threw away 573 OpenStreetMap records that fell on a
government already in a register, because a record has one `src`. Spain's
and Brazil's registers publish no website and the US listing has one for
four in ten, so those were the records that most needed one. `write_shards`
now adds a fill's `u` to a record that has none and writes **`us`**, the
source of that one field. 332 records carry it (301 from OpenStreetMap, 31
from the government-body fill). The page prints it under the website:
"The register publishes no website for this government. This one is from
…". `index.json` gained `world_by`, the countries each fill reaches, so
`--merge OSM` does not forget the other fill's.

Order in a full build: registers, then OpenStreetMap, then the
government-body fill; a fill writes a record only where there is none.

### Page changes

- **A fault fixed: a town was shown a higher level's contacts as its own.**
  `render` took the record of the deepest level that had one
  (`muniLevel()`), so a place with no record was given its county's — and
  since round twenty-eight possibly its state's or country's — website,
  email and telephone on its own title line. It now reads `MUNI[CUR.q]`
  and nothing else.
- `regName(r)` takes the record and names that record's own `src`. It
  used to look the register up by country, which named the national
  register over an OpenStreetMap record and the wrong one for a level
  above. `fillKind(src)` says which fill a record is from; the note on
  `openGov` no longer claims "a reference number both sides publish" for
  a government-body record.
- Checked in a browser: a French commune searched by name opens with the
  annuaire's email, telephone, postal address and site on its title line,
  no page errors; `regName` returns the right words for a register
  record, a lent website and a government-body record.

### The monthly rebuild had been failing

Round twenty-eight's push started `muni-refresh.yml` and it failed in 75
seconds: Spain's register served an expired certificate, `get()` raised,
and the whole build stopped with nothing committed. One source being down
took every other source with it. The main loop now catches a source that
raises or falls under its gate, keeps the records it last shipped (the run
becomes a `--merge` of the sources that did build) and names it at the end
of the log. Certificate checking stays on. The run after that built nine
sources (Spain kept; OpenStreetMap kept, its query answered 403 to the
GitHub runner) and then failed at the last step, because `main` had moved
during the ten-minute build and a plain `git push` was refused; the commit
step now rebases and retries. **Look at the newest
`municipal registers` run before starting a round**:
`gh run list --workflow muni-refresh.yml -L 3`.

### Not done, in order

| Round | Work | Websites it can add |
| --- | --- | ---: |
| 30 | The 25 countries still without a site: Wikidata has two bodies with different hosts for some (the United States is one), none for the rest. Each needs its portal read from the government's own page, not recalled. Then regions: 2,687 without, 815 of them items with no country at all, the rest thin everywhere (DR Congo 191, Algeria 61, Vietnam 51). | ~25 + a few hundred |
| 31–32 | Town-hall objects in OpenStreetMap (`amenity=townhall` with a website) inside a boundary that names its Wikidata item. QLever's planet index answered the boundary-tag query in 2 seconds this round; the spatial join is the unknown. | unmeasured |
| 33 | Germany's state portals (2,490), Switzerland (890), Argentina, Mexico, Ukraine: one survey worker each for the four questions in §0. | a few thousand |
| 34 | Russia from the MacBook, Vietnam. | up to ~25,000 |

**Paris is not in the French build**: its item is not typed as a commune
directly. Worth one line next round.

### The ledger

| Round | Date | Sources | Records in the shards | Municipal website | email | telephone | street |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 22 | 2026-11-17 | 2 | 8,995 | 54% | 25% | 20% | 2% |
| 23 | 2026-11-17 | 3 | 15,886 | 54% | 25% | 20% | 2% |
| 24 | 2026-11-20 | 4 | 18,297 | 54% | 25% | 20% | 2% |
| 28 | 2026-12-09 | 5 | 57,670 | — | — | — | — |
| 29 | 2026-12-09 | 11 | 99,544 | 56% | 34% | 24% | 40% |

Rounds 22–24 are Wikidata alone; 29 counts the register records as well
(Wikidata alone that day: 53%, 24%, 20%, 2%).

The diagram layer was not touched this round; its figures are the ones in
§00 as rebuilt weekly by `govtree-refresh.yml`.

---

## 000000. Round twenty-eight: websites, towards every government having one

The goal set for this round and the ones after it: **a website for every
country, every region and every municipality.** 57,670 records in `muni/`
now, up from 18,297.

- **United States** (`build_usa`): the Census Bureau's Government Units
  Listing, 2022 Census of Governments — every county, municipality and
  township government. Joined on FIPS: state + place/county-subdivision is
  `P774`, state + county is `P882`. 36,846 of 38,640 joined; the name check
  against the English label agrees on 99.77%. Every record carries the
  government's mailing address (`o`); **4,001 carry a website for a
  government Wikidata holds none for.** The listing is a five-yearly
  census, so `u` is written only where Wikidata is blank and the live
  value stands everywhere else. 1,794 rows have no code on Wikidata.
- **Worldwide** (`build_osm`): website, email and telephone tags on
  OpenStreetMap administrative boundaries that name their own Wikidata
  item, read from QLever's planet index in one query (the Overpass wall of
  rounds seven and thirteen does not apply). 16,669 ids; 16,109 are live
  administrative entities; a field is written only where Wikidata has
  none and only when the boundary gives one value: 3,098 records across 62
  countries, 2,525 of them with a website. `index.json` lists those
  countries under `world`, and the page's `loadMuni` reads a shard for a
  country in either list. A register record for the same government
  replaces the OpenStreetMap one whole, so 573 of those records, which
  fell on a government already in a register, were not written — merging
  them field by field would need a source per field, which the record
  format does not have. **Written: 2,525 records, 1,988 with a website.**
  Websites added this round for governments that had none: 5,989.
- `regName()` names OpenStreetMap as the source for those records.
- The monthly `muni-refresh.yml` builds both with no change.

### Not measured this round

`tools/completeness.py` was started and cut off, and it spent QLever's
budget of 600 seconds of query time an hour, which then refused every
census query for the rest of the round. **The layer chart below is the
round twenty-four one and is stale**; the ledger row for this round
carries the shard counts and no Wikidata figures. Round twenty-nine starts
with `completeness.py --record 29`, run on its own with nothing else
querying QLever beside it. `completeness.py` also still counts Wikidata
alone: it should count a government as having a website when either
Wikidata or its `muni/` record has one, which is what the reader sees.

### Where the website gap is, and the rounds it takes

Last measured: countries 83%, first-level divisions 48%, municipalities
54%. 100% is not reachable for every level: a government with no website
has none to record, and Wikidata's class of first-level divisions holds
about 800 items with no country at all.

| Round | Work | Websites it can add |
| --- | --- | ---: |
| 29 | Measure. Countries and regions by hand from each government's own portal list (34 countries, the regions of the larger federations) | ~35 + several hundred |
| 30 | France, the Netherlands, Norway, Finland, Brazil rebuilt from the registers rounds four to twenty recorded | ~6,000 beyond Wikidata |
| 31 | The website of a government's council or executive (`P194`, `P208` → `P856`) where the place itself has none, read live | unmeasured |
| 32–33 | Town-hall objects in OpenStreetMap inside a boundary reached by `P402` | unmeasured; the boundary tags alone gave 1,988 |
| 34 | Germany's state portals, Russia (run from the MacBook), Vietnam | up to ~25,000, mostly Russia |

Six to seven rounds to reach what is published. Expect municipalities to
finish near 70–75% rather than 100%: Russia (20,283 at 8%) and Vietnam
(9,673 at 0%) hold most of what remains and publish little.

---

## 00000. Round twenty-seven: cleaning what is not an office

- `classifyRows` now drops, before classifying: records whose kind is not
  a body (`RX_NOTBODY`: Wikidata properties, legal forms, heritage
  listings, films, compacts, pandemic orders, school grades, programmes,
  companies, places…) unless the name or kind itself names a body
  (`RX_BODYWORD`, multilingual); names that say what they are
  (`RX_NOTBODY_L`: "… Compact", "… order", "… ID"); and the place's own
  government filed as one of its offices ("City of …", "State of …"
  recorded as the government of that place — `RX_SELFGOV_*`), which the
  chart already is. Anything left unclassified must name itself as a
  body to stay; the group is "Other offices", no longer "Unsorted".
  Armed forces and broadcasters stay on the diagram, off the map
  (`RX_MILMEDIA`). Descriptions such as "agency during the New Deal" count
  as defunct.
- Kinds too general to say anything (`GENERIC_CLS`: position,
  organization, public office…) are not named on office pages ("The
  record classes it as position" read as a slip) and get no "What a …
  does" paragraph.
- No success rating per method anywhere: the band pill and the bold band
  sentence are gone; the "How well it works" section keeps its evidence
  text and source line. `BANDS`/`rateBand` remain only to order methods.
- The level question's explanation and the About paragraph on the
  evidence are the user's wording (9 December). The officeholder
  paragraph keeps the OpenSanctions credit its licence requires.
- A box with nothing under it, clicked in the diagram, moves the map to
  it (`govPick`); clicked again, the map goes back to where it was before
  the first pick (`govUnpick`, `GOV.camBack`).

## 0000. Round twenty-six: speed, and a chart that can be read

- The chart is drawn one box at a time, top to bottom (`flowchart TD`):
  the way down from the country to the box in focus — each level of
  government under the one above, dashed — then everything directly
  under that box in rows (`govCols()` columns, rows held by invisible
  links), 60 at a time with "show more". Click a box to go in, a box
  above to go back up; the trail under the header does the same; the
  Find box searches every box and every holder's name (`govSearch`).
  Lit boxes from the panel set the focus to their parent; several lit
  (a kind at three levels) are stepped through from the header.
  Every box is still reachable — nothing is dropped — but the whole
  government is never laid out at once again: France's 3,300 boxes took
  18 s with the page frozen; a view now takes well under a second.
- Holders load side by side and never hold the chart back (`holdGet`
  caches each file's promise; the chart redraws when names land). They
  were fetched one file after another and held the chart up to 13 s.
- `loadChainPins` runs every level at once, both queries of a level at
  once, at most four queries in flight (`chainSlot`). A deeper level's
  claim on an office now goes by depth (`CHAIN_CLAIMED[id]` holds the
  level index), since levels arrive in any order. Lyon's offices: 23 s
  to 10 s.
- Marker boxes and hover cards say who holds the office now (`holdBrief`).

### Register round five: Italy, Norway, the Netherlands

| Country | Register | Bodies before → after | Confirmed current |
| --- | --- | ---: | ---: |
| Italy (Q38) | IndicePA (indicepa.gov.it), daily | 183 → 425 | 342 |
| Norway (Q20) | Brønnøysund, sector 6100 state administration (data.brreg.no), live | 279 → 659 | 624 |
| Netherlands (Q55) | Register van Overheidsorganisaties (organisaties.overheid.nl), daily | 140 → 1,966 | 1,900 |

- Italy: national categories only (ministries, constitutional organs,
  fiscal agencies, independent authorities, national non-economic public
  bodies, research bodies, police, autonomous administrations, public
  social security, extraordinary commissioners). No parent links in the
  register.
- Norway: the register's own hierarchy (`overordnetEnhet`); names are in
  capitals there and are put in sentence case.
- Netherlands: every national type, local types (Gemeente, Provincie,
  Waterschap, regional bodies) left to their own levels; parent is the
  ministry the register links (`relatieMetMinisterie`).
- For a register not in English, a matched body keeps Wikidata's English
  label and the register's own name is written as `on`, shown under the
  label: Wikidata's English label can be years stale (Norway's
  "Ministry of Local Government and Modernisation" is the
  Kommunal- og distriktsdepartementet now).
- That closes the five register rounds. Still without a usable register:
  Germany (none machine-readable), India (sites unreachable from here),
  Japan (needs a form token), Ireland (latest open file is 2022).

## 000. Round twenty-five: who holds each post

The government diagrams and the panel's office cards now name current
holders, from the OpenSanctions collection of politically exposed persons
(https://www.opensanctions.org/datasets/peps/). One download covers about
230 sources: national parliaments, regional assemblies, mayors' registers
(France's fr_maires, Spain's mayors and councillors, Luxembourg's
bourgmestres), cabinet and judiciary lists, the US Plum Book, Plural's
(OpenStates') state legislators, Brazil's PEP list from the Portal da
Transparência, EveryPolitician, Singapore's government directory, and
Wikidata.

Licence: CC BY-NC 4.0 — free for a non-commercial site, with credit.
The site is non-commercial (the user's answer, 25 November). Every list
of names carries the credit line `holdCredit()`; the About section names
the source. If the site ever earns money, OpenSanctions needs a paid
licence and holders/ must come off.

### Files

- `tools/build_holders.py` — downloads entities.ftm.json (~950 MB),
  keeps posts with a holder the source marks `current` (status exactly
  that), drops end dates already past, people with a death date,
  dissolved posts, party posts (topic pol.party, or "party" in the title
  outside "working party"), and another country's envoys filed under the
  host country ("ambassador of X to Y", nuncios). Reads only each
  holder's name, OpenSanctions id and start date — never relatives,
  associates, birth dates, addresses or ID numbers.
- `holders/index.json` — built date, source date, licence, per-country
  counts and shard count.
- `holders/<country Q>.json` — national posts, one per line.
- `holders/<country Q>/<n>.json` — posts below the country, keyed by the
  Wikidata item of their jurisdiction (P1001 on the post's item) or by
  `n:` + the folded place name; shard = FNV-1a(key) mod shard count.
- `.github/workflows/holders-refresh.yml` — Sundays 06:17 UTC, after the
  diagrams; also on push of the builder or the workflow.

### Rules that are load-bearing

- `place_key` (Python) and `holdKey` (page) must fold identically:
  parentheses removed, accents stripped, "'s" removed, split on
  non-letters, stopwords (municipality, city, county, of, de, council,
  office …) dropped, joined. Change both or neither.
- A source place written "Lyon, Rhône" keys on "lyon" and records
  `in: "rhone"`; the page shows it only where a level of the chain folds
  to "rhone". That is what keeps one Saint-Martin from the next.
- Name-keyed posts carry `lv` "s" (state) or "m" (municipal). A state's
  posts never land on the deepest level, a town's never on the first
  level under the country unless it is the deepest — so São Paulo the
  state and São Paulo the city keep their own.
- On the chart a post goes on the box whose record is the post (node q,
  head q, or a body's `a` aliases), else on the body its title names
  ("Judge, Sofia District Court"), else on the box where the same person
  already sits under another title, else in the group of its kind
  (Departments, Head of Government, Agencies…) classified by
  `classifyOffice` on the body it names, or on its title where it names
  none — and left off if that classifies as nothing. (Until round
  thirty-nine this last case went into a catch-all group "Posts named in
  public records"; see that round.)
  A register's council list ("Municipal council", `src` set) goes on the
  level's own council box — a legislative body or office whose label
  says council, conseil or assembly, preferring the body over the
  "councillor of" office.
  Holders are listed in the box's info line; the box shows a one-line
  count or the names.

### France's register of elected officials

`rne()` in the builder adds every municipal, departmental and regional
councillor and the single assemblies (Corsica, Martinique, Guiana) from
the Répertoire national des élus (data.gouv.fr, Licence Ouverte 2.0).
Places are keyed by Wikidata items found through their INSEE codes
(P374, P2586, P2585), with the folded name as fallback. Posts from it
carry `src: "rne"`; their holders have no record id, so names are not
links, and the credit line names the register. The sandbox this was
written in could not reach static.data.gouv.fr; the GitHub Action can,
and its log prints each file's columns. If the register's columns are
not recognised, the step prints so and the rest of the build stands.

### Not integrated, and why

- Paid services (World-Check, Dow Jones, ComplyAdvantage, Sayari, Orbis,
  Cicero, AML Watcher, Sigma360): need accounts.
- OpenStates, France's mayors, Brazil's PEP list, the UK Commons and
  Lords, EveryPolitician: already inside the OpenSanctions collection;
  read through it rather than twice.
- Relatives and close associates, asset declarations (Ukraine's NACP),
  procurement (OCDS, USASpending, TED): records about private people or
  contracts, not offices.

### Chain faults fixed in the same round

- A county whose centre falls in the sea (Suffolk, Boston) found no
  state: the state is now found from the searched place's own point.
- A level is dropped as "inside the place" only below half the place's
  area, not nine-tenths: a county drawn without water was being dropped
  under a city outline that includes it.
- Subdivision lists (P150) now leave out abolished units (P576, P1366);
  cache key `sub3:`.

## 00. Round twenty-four: the government diagram

**One Mermaid chart per country, in a smaller box hung off the panel's
bottom-left corner.** It shows how the searched place's country is
governed from the top down — head of state and government, the three
branches, the legislature's chambers and committees, the ministries and
the agencies under them, the courts — and then the levels below the
country (state, county, city…) down to the searched place. Opening an
office or a kind of office in the panel lights the matching boxes and
glides the chart to them, opening whatever was folded above them.

This brings back, on request, a diagram §14 records as removed. That one
was a fixed list of office *kinds*; this one is the government's actual
bodies, per country, and follows the panel.

### Files

- `govtree/<Q>.json` — one per country, keyed by the Wikidata id the page
  already resolves for `STACK[0]` (`ISO2Q`). `govtree/index.json` holds the
  per-country counts and the build date; the box falls back to it by ISO3
  when the id did not resolve.
- `tools/build_govtree.py` — builds them all from Wikidata through QLever
  (WDQS as fallback). About 30 minutes for every country. Its docstring
  says exactly what puts a body on a chart and what keeps one off.
  `python3 -I tools/build_govtree.py Q30 Q145` rebuilds just those.
- The page code is one block at the end of the script, headed **THE
  GOVERNMENT DIAGRAM**, and one block of CSS headed the same way.

### Node format in a country file

`n` maps a body's Q-id to `l` label, `b` branch (`leg`/`exe`/`jud`), `p`
parent (another Q-id, or `@min` ministries, `@agencies` national bodies
reached by no root, `@courts`), `d` description, `w` website, `a` the
offices that direct it (P2389) or sit in it (P361) — **this is what lights
a body when the panel opens one of those offices** — `s` a sort weight,
and `u` when nothing on the record shows the body still exists.

### Rules that are load-bearing

- **The levels below the country are not in the file.** They are built at
  run time from `officeIndex()`, so they are exactly the offices the panel
  lists, grouped branch → kind → office. Nothing below national level is
  researched separately.
- **Hooks, not edits.** The box follows the page by wrapping `render`,
  `renderOffice`, `openModal`, `closeModal`, `paintTrail` and `setPins` at
  `window`. Renaming any of those silently disconnects it; the wrapper
  warns in the console when a name is missing.
- **Folded by default, opened twelve at a time.** The UK file holds two
  thousand bodies and Mermaid lays out everything it is given before
  drawing, so the chart opens with branches, chambers and ministries
  showing. Anything lit is always shown, past the fold or not.
- **Clicks are bound by the page** (pointer-up on `#govvp`, node key from
  the element id with `GOV_IDRX`), for the reason §7 gives. Mermaid is
  pinned at 11.17.2 and loaded only when a place is searched. A version
  change can alter the element id format; check a click after any upgrade.
- **Long sibling lists stack in columns of eight**; a list with an open
  child goes side by side so the opened subtree has room.
- **Unconfirmed bodies are drawn, dashed, not dropped.** Wikidata gives most
  abolished ministries no end date (Japan's eighth-century ministries,
  Brazil's pre-2023 ones). A body counts as confirmed current if it has an
  official site, a chair or director with no end date, a heading office
  held since 2000 with no end date, or a founding date since 2015. Dropping
  the rest would also drop real ones — three current Australian departments
  have none of these. The info line tells the reader to check before
  contacting a dashed one.
- **Dropped outright:** ended bodies (P576, P582, P1366, or an end date on
  the statement placing them), diplomatic missions in any language, court
  cases filed as courts, committees named for one bill, caucuses, cabinets
  named for one leader, a state's own department filed under a national
  one, and anything whose parent was dropped.
- **A country's government can sit on a different item from its code.**
  The page resolves the Netherlands to the kingdom (Q29999); its
  government hangs off Q55. `--as Q29999 Q55` builds one and files it as
  the other. The full build prints every chart under ten bodies so the
  next one can be checked; the rest of that list is microstates whose
  record is genuinely thin.

### Second pass, same round: the whole government at every level

The first version drew the levels below the country from the panel's own
list, which `MAPKINDS` filters to offices with a part in making a law. The
chart is meant to be the whole government, with the lawmaking offices seen
in place among the rest, so:

- `classifyRows` now returns `all`, every office it recognises, before the
  `MAPKINDS` test, each marked `onmap`. `loadChainPins` keeps it per level
  in `LEVELALL`. Nothing else reads `LEVELALL`; the map, the panel and the
  search still see only what `MAPKINDS` lets through. Offices off the map
  are drawn dashed and the info line says why they are not on the map.
- **Regions have files of their own.** `build_govtree.py --regions` builds
  every first-level division of every country (3,715 — US states, Länder,
  Indian states, French regions…) the same way as a country, indexed in
  `govtree/regions.json`. The page fetches a region's file only when the
  index lists it. Below the regions the chart is built from `LEVELALL`.
- `--regions` drops the P17 requirement on ministries and agencies (a
  state's own departments carry the country in P17, which is the reason
  the national build needs it).
- The tree code is `govTree` → `govFromFile` (a file's government under a
  level) → `govOffices` (the level's offices, lit through a body where the
  file has one, otherwise by kind under their branch).

### The diagram layer, after the second pass

| Layer | Units with a chart | Bodies charted | Confirmed current | Charts of 10+ bodies |
| --- | ---: | ---: | ---: | ---: |
| Countries | 200 | 19,387 | 11,653 (60%) | — |
| First-level divisions | 1,612 of 3,715 | 13,002 | 8,748 (67%) | 223 |
| Counties and municipalities | every searched place | built from the offices read for it | — | — |

The standing chart is unchanged in Wikidata terms (this round edits nothing
there); the shards went from 15,886 records to **18,297** with Poland, and
the ledger has a row for round twenty-four.

**Pending:** the national files were built before the two filters added
this round (a law filed as a body; a ministry named for the leader who
formed it). Two full rebuilds timed out at the endpoints; `children()` now
splits a batch that times out rather than giving up. Rerun
`python3 -I tools/build_govtree.py` then `--as Q29999 Q55` first thing next
round. The regions were built with both filters.

### Getting the chart towards 100%, and how many rounds

Not every column can reach 100%. A country with no published register of
its municipalities (Mexico, the Philippines, Chile, Portugal, Colombia) has
nothing to join, and the "Lawmaking body" column measures `P194` on
Wikidata, which only edits to Wikidata move. The order below takes the
largest yield per round first; each line is one round unless it says
otherwise.

| Round | Work | Unlocks (municipalities, roughly) | Needs the user? |
| --- | --- | ---: | --- |
| 25 | National rebuild; France, the Netherlands, Norway, Finland from their registers (rounds 4–21 recorded the endpoints and join keys) | 36,000 | no |
| 26 | Brazil (Receita mirror) and Hungary (KSH now answers) | 8,700 | no |
| 27–29 | The OSM town-hall route through overpass.kumi.systems, country by country, for countries with `P402` and no register | up to 55,000 | no |
| 30 | Russia (Rosstat refuses this sandbox) — a script run on the MacBook | 20,000 | runs one command |
| 31 | Slovakia, Estonia, Greece, Japan — prepare the Wikidata imports as QuickStatements files | 6,900 | uploads them with a Wikidata account |
| — | Sweden and Denmark registers | 390 | applies for the two accounts |

About seven rounds for everything this sandbox can reach, two more that
need one action from the user, then the remainder is closed doors. The
municipal email and telephone columns would land somewhere around 55–65%
of all municipalities on Earth, not 100%, and the street-address column
rises with every register because most registers publish it.

### Third pass: one chart per level, and the box follows the reader

- **One chart per level.** The country, then each level below it, is its
  own Mermaid chart, stacked top to bottom in the box with a thin rule
  between them naming what the lower one sits inside. A county is not a
  branch of its state, and drawing it beside the state's three branches
  said that it was. `govRoots` lists the charts, `govSources` writes one
  source per chart with node ids running on across them, and `govDraw`
  redraws only the charts whose source changed (`GOV.svgs`). Node
  positions are read against `#govcv`, not against one svg.
- **The wheel scrolls** the charts, both ways; a pinch or Ctrl/Cmd with
  the wheel zooms. Drag still works.
- **A kind of office lights its box** at every level (`L:<i>:K:<kind>`),
  sorted top level first, and the chart goes to the first. It used to
  light every office of the kind and go to whichever came first in the
  index, which put a single county board in front of a reader who had
  only opened Chambers. One office is lit only when it is opened.
- **Opening an office from the panel's list or from the diagram moves the
  map to it** — to its marker through `bubFocusMain`, or for a body with no
  marker to the coordinates in its govtree record (`c`: `[lng, lat, hq]`,
  `hq` 1 when only the headquarters' town is known). An office opened
  from the map's own marker popup (`markerGo`) does not move the map.
  `tools/build_govtree.py` writes `c` from P625, or P159's P625.
  **The files on disk predate `c`**: the national rebuild from this
  sandbox stalled twice on the first batch of parts (QLever timing out on
  the class-instance union), so bodies move the map only after the next
  rebuild. Until then the offices with markers do. If it stalls again,
  lower the batch in `children()` from 400 or drop `tries` to 1 so a
  timed-out batch is split within minutes rather than after six retries.
- `GOV_GAP` keeps five pixels between the box and the panel.
- **Examples in this file and in the page's comments name no specific
  town, city or county.** Describe the case instead ("a large US county",
  "a city and the county named after it").

### Fourth pass: everything open, one chart per government, official registers

- **History rewritten, 24 November.** Every branch was rewritten with
  git filter-repo so that no version of this file or of the page, and no
  commit message, names the towns that had been used as worked examples;
  commit ids from mid-November on changed. **Any clone made before then is
  stale: clone again rather than pull.** The two pull-request refs on
  GitHub cannot be rewritten from a clone; GitHub Support can purge them
  and its cached views of the old commits.
- **Every box is open by default.** Charts run left to right (each rank a
  column, the top of the government at the left): fully open, a top-down
  United States chart measured 57,000 px wide; left to right it is about
  1,900 px wide and as tall as the list is long. `GOV_PAGE` no longer holds
  anything back. Clicking still folds a box.
- **One chart per government, not per tier.** `govGroups` merges levels of
  the chain that resolve to the same record, that Wikidata calls
  coextensive (`govtree/coextensive.json`, from P3403, built by
  `--coextensive`), or whose boundaries cover the same ground within 5%.
  The District of Columbia had been drawn as state, county and city;
  Berlin as Land, Kreis and Gemeinde; Paris as department and commune.
- **The chain itself.** A level smaller than the searched place is
  dropped (a search for London had put it under Westminster).
  `resolveUnitIn` now tries the subdivisions the level above lists (P150)
  without accents first, refuses abolished or replaced units (P576,
  P1366), and returns nothing rather than a non-government match (a
  boundary named without its accent had matched a school). Cache keys for
  these lookups moved to `unit2:`.
- **Bodies are placed.** 12,919 bodies across the charts carry
  coordinates (`--coords` patches charts on disk without a rebuild), so
  clicking one in the diagram moves the map.
- **Official registers** (`--directories`, `DIRECTORIES` in the builder):
  GOV.UK's organisations register for the United Kingdom (live/closed
  status and parent for 1,273 bodies: 141 confirmed, 529 added, 30 closed
  ones taken off) and the US Government Manual for the United States (the
  GPO's handbook, newest edition on GovInfo: 48 confirmed, 44 added).
  Joined on the official website, then on the name with the country's own
  name taken off. A body confirmed or added this way says so in the box's
  info line.
- `govtree-refresh.yml` rebuilds everything every Sunday: regions,
  countries, the Netherlands, the registers, the coextensive list.

The diagram layer now: 19,934 national bodies, 12,215 (61%) confirmed
current; regions unchanged at 1,612 charted.

Next register rounds, in order of size: France (api-lannuaire.service-public.fr),
Canada, Australia, Germany, India, Japan, Brazil — about two or three a round.

### Register round two: France, Canada, Australia

`DIRECTORIES` now reads five registers; each entry carries the
register's language, used to match the chart's bodies by their label in
that language as well as in English:

| Country | Register | Applied this round |
| --- | --- | --- |
| France | annuaire de l'administration (DILA, api-lannuaire.service-public.fr) | 151 confirmed, 2,651 added, 20 former ministries off |
| Canada | Government of Canada organization names and codes (TBS) | 282 confirmed, 254 added, 10 off |
| Australia | Australian Government Organisations Register (Finance, data.gov.au) | 1,031 confirmed, 8 more added on a second pass |
| United Kingdom | GOV.UK organisations register | 670 confirmed |
| United States | US Government Manual (GPO) | 92 confirmed |

Rules learned this round, all in `_apply`:
- **A key shared by several register entries identifies none of them.**
  Every sub-directorate of a French ministry gives the ministry's own
  site, and most ministries have a "secrétariat général": matching on
  those had joined 950 entries to a handful of bodies. Websites and names
  are used only where unique on both sides; the same site under another
  path counts when one body on each side uses that host.
- **Where a register lists a country's ministries, a ministry on the
  chart that it does not list comes off** (Wikidata rarely closes them:
  France had the Ministère de la Marine), and the bodies under it move to
  the country's other bodies rather than going with it.
- **The register's name replaces Wikidata's** for an English-language
  register (the old one is kept as `wd`): a department renamed since
  Wikidata was last edited shows under the name the government now uses.
- France is drawn three tiers deep (ministry, directorate,
  sub-directorate). The annuaire holds about five thousand bureaux below
  that; one Mermaid chart cannot lay them out in a browser.

National bodies now: 23,787, of which 16,109 (68%) are confirmed
current. Next: Germany, India, Japan, Brazil, then the large regional
governments (US states, Canadian provinces, Australian states).

### Register round three: Brazil, and the ones that would not open

- **Brazil**: SIORG, the federal executive's register of its own structure
  (estruturaorganizacional.dados.gov.br, one request, 96,539 units). Drawn:
  every órgão and entidade and the units directly under each órgão — 64
  confirmed, 1,045 added, 16 former ministries off. Matched on Portuguese
  labels as well as English.
- **Germany**: no machine-readable federal register of authorities found
  on GovData or at the Bundesverwaltungsamt. The chart stays on Wikidata
  (which covers the federal courts and ministries well).
- **India**: igod.gov.in did not answer from here and data.gov.in returned
  503. Try both from an ordinary connection before writing India off.
- **Japan**: the corporate-number register (houjin-bangou.nta.go.jp)
  classes national government organs as type 101, which is exactly the
  list wanted, but its full download sits behind a form token. A small
  script run locally could fetch it.

National bodies now: 24,798, 17,141 (69%) confirmed current. The first weekly rebuild ran on GitHub on 25 November and committed every chart with the filters, coordinates and registers above.

### Register round four: the first regional government

- **Ontario**, from two of its own lists on data.ontario.ca: the official
  names reference of current and former ministries, and the list of
  provincial agencies with the ministry each reports to and its website.
  9 confirmed, 158 added, 6 former ministries off. Region files take
  registers exactly as country files do: `DIRECTORIES` is keyed by the
  file's Q-id, whatever level it is.
- **Host-only matching now needs a shared word.** An Ontario agency and
  its ministry used one host between them, and the agency's name had
  overwritten the ministry's. A body matched on its host alone (not the
  full address) now also has to share a word of five letters or more with
  the register entry, leaving out words like "ministry" and "department".
- No US state, and few provinces or states anywhere, publish a list of
  their own bodies as data; each one found is one entry in
  `DIRECTORIES`. Candidates seen but not yet read: Ontario's FOI directory
  of institutions, and the state directories linked from directory.gov.au.

### The diagrams kept current, and towards complete

Everything below the regions is read live when a place is searched.
The country and region files are a snapshot of Wikidata; a weekly
rebuild (a scheduled GitHub Action running the three commands in §00)
keeps them within a week of it. Not yet added: adding a workflow that
pushes on a schedule needs the maintainer's say-so.

Official directories that answer live, checked this round, which would
replace Wikidata's guesswork for those countries — status, parent body and
all — and could be read in the browser at search time:

| Country | Source | Bodies | Says whether a body still exists |
| --- | --- | ---: | --- |
| United States | federalregister.gov `/api/v1/agencies` (CORS open) | 473, 226 with a parent | no; current list only |
| United Kingdom | gov.uk `/api/organisations` | 1,273 | yes, live or closed |
| France | api-lannuaire.service-public.fr | the whole administration | yes |

### Also this round: Poland

`tools/build_muni.py` gained `build_poland` and a `--merge` flag. The
national contact base of local governments (dane.gov.pl dataset 4431)
joins on TERYT (`P1653`): **2,411 Polish governments shipped**, each with
website, telephone and street address and all but two with an email; the
name check agrees on 99.9%. 414 rows did not join — the sixteen
voivodeships carry no TERYT on Wikidata, and the rest are worth a look next
round. `--merge POL` rebuilt Poland alone and kept Italy, Spain and Quebec
exactly as shipped; without `--merge`, a one-country run rewrites every
shard and would have dropped the other three.

### Known, not fixed

- Wikidata still holds some committees and offices that have ended
  without saying so — renamed US subcommittees appear twice; the UK's
  post-Brexit EU sub-committees are there. The dashed style catches some.
- The page's own classifier files Berlin's *Senate Departments* under
  Chambers (the word "senate"), so lighting Chambers lights them too. That
  is `B[]`'s behaviour, not the diagram's.
- Judiciary is the thinnest branch: 67% of countries have a court charted,
  and most have only the highest court.

### Completeness, this round

The diagram layer:

| Layer | Units | Head office(s) | Legislature | Ministries | Judiciary | Official site | Confirmed current | Lights from a panel office |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Countries with a chart | 200 | 200 (100%) | 190 (95%) | 192 (96%) | 134 (67%) | — | — | — |
| National bodies charted | 19,387 | — | 1,820 | — | 629 | 10,666 (55%) | 11,653 (60%) | 5,923 (31%) |

The standing chart (`tools/completeness.py --quick`, unchanged by this
round, which added no contacts):

| Layer | Units | Website | Email | Telephone | Street address | Lawmaking body |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Countries | 205 | 171 (83%) | 1 (0%) | 1 (0%) | 0 (0%) | 203 (99%) |
| First-level divisions | 5,167 | 2,502 (48%) | 213 (4%) | 160 (3%) | 35 (1%) | 813 (16%) |
| Municipalities | 191,581 | 102,699 (54%) | 47,086 (25%) | 38,365 (20%) | 3,721 (2%) | 2,158 (1%) |

**Every round from here on reports both tables**, the diagram layer
measured from `govtree/index.json`.

---

## 0a. Round twenty-three: Spain, and the ledger

**15,886 municipal records**, up from 8,995. Spain is 6,891 of them: an
email address for six and a half thousand councils that carry none anywhere
else, because Wikidata holds an email for 0% of Spanish municipalities and
a telephone number for 2%.

### Spain is the one country here joined on a name

Everything else in `COUNTRIES` joins on a code both sides publish. Spain
cannot: the contacts and the authority list are two registers kept by the
same ministry and they share no reference number.

- **REL**, the Registro de Entidades Locales, is the authority list. Its
  export is at `/REL/frontend/export_data/file_export/export_excel/
  municipios/all/all` — found by reading the export link out of the results
  page rather than guessing, which is what every earlier attempt did — and
  it is a legacy `.xls`, converted with LibreOffice. 8,134 municipalities,
  each with its official name and, inside `NUMERO_INSCRIPCION`, the INE
  code: `01`, the five-digit code, a check digit. Abánades is `01190019`
  against INE 19001. **The conversion drops the leading zero**, because it
  reads the column as a number, so the value is zero-padded to eight before
  the digits are cut out of it.
- **DIR3** holds the contacts. `Listado Unidades EELL.xlsx`, found through
  the downloads page at `/ctt/dir3/descargas`: 26,606 rows, of which 8,123
  are top-level `AY` units whose name begins "Ayuntamiento" — the file
  carries a regional IT company at that level too — and 7,026 of those
  publish a contact. It has a two-digit province, a tax number and an
  email, and no INE code at all.
- **The join is the official name inside the province**, exact, one-to-one.
  8,000 matched; 3 names claimed twice in REL and 1 in DIR3 were refused;
  128 REL municipalities are not in DIR3 under that name, which is recent
  renames and the same place written in the other official language.

**The gate is the part to keep.** The tax number is useless as a key and
useful as a check, because the join never touches it: a local-authority CIF
embeds five digits that are REL's own sequence, and both that sequence and
the INE code number a province's municipalities alphabetically from
different epochs. So they slip against each other — joining on them gives
59% of Spain a neighbouring town's address — but they still **order** a
province the same way. Of 821,908 pairs of municipalities within a
province, the two orderings agree for **98.32%**. A scrambled match would
sit near half. `CONCORD_FLOOR` is 0.95 and it is computed on every build.

**One class filter is load-bearing.** `P772` is the Instituto Nacional de
Estadística id and Spain puts it on twelve thousand other things —
districts, census areas, entities below the municipality. Asking for
Spanish items carrying it returned 37,317, which would have let a
non-municipality win a five-digit code. Scoped to `P31/P279* Q2074737` it
is 8,205, which is what round fifteen counted.

Measured end to end in the browser: Sorbas opens with
`al086reg@dipalme.org` — on the provincial council's mail service, with
Sorbas's own INE number 04086 in the local part, which is the pattern round
fifteen noted and is itself a confirmation of the match.

**Every row that got in this way says so.** The record carries `j: "name"`,
and both places the page draws a register record change their wording for
it: the note at the top says the match was on the official name inside the
province rather than on a reference number, and a line under the address
says it is what the national directory publishes for the council of this
name in this province. A reader checking an address can see what ties it to
the place.

### The ledger, one row per round

`tools/completeness.py --record <N>` keeps it in `tools/rounds.json`.

| Round | Date | Registers | Records in the shards | Municipal website | email | telephone | street |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 22 | 2026-11-17 | 2 | 8,995 | 54% | 25% | 20% | 2% |
| 23 | 2026-11-17 | 3 | 15,886 | 54% | 25% | 20% | 2% |

It starts at 22 and not at 1 on purpose. The figures rounds four to
twenty-one report are a record of work whose output did not survive, so
there is nothing to put in those rows that could be checked; §0b is the
account of that. The four percentage columns are Wikidata alone and move
only when somebody bulk-imports a register into it, which is why they are
flat here — **the shard count is what a round adds**, and the last column
of any use is the one that changed.

---

## 0b. Round twenty-two: the register layer, rebuilt and actually deployed

**8,995 municipal records are on the live page.** Italy 7,889 and Quebec
1,106, from the two registers' own files, joined to Wikidata on codes both
sides publish, sharded into `muni/` and fetched per level by the page.

This round exists because the layer was gone. Rounds four to twenty-one
describe 57,448 records across eight registers; the repo had no `muni/`
directory, the page had no reference to one, and `muni/index.json` 404ed on
the live site. So the figures in those sections were a record of work whose
output no longer existed anywhere. Everything below was written again from
the endpoints and join keys this file records, which is the one thing those
rounds left that was worth more than the data.

### What shipped, and what each number means

| | Italy | Quebec |
| --- | ---: | ---: |
| In the register | 7,891 | 1,281 |
| Joined on a published code | 7,890 | 1,249 |
| Register publishes no contact | 0 | 143 |
| No live Wikidata item on the code | 0 | 32 |
| Refused as ambiguous | 4 codes, 1 row | 0 |
| **Shipped** | **7,889** | **1,106** |

Both figures land exactly on what round five and round nineteen reported,
which is the strongest evidence available that the joins are the same ones.

Italy: `c` a certified address for all 7,889, `a` a street address for all
7,889, `u` a website for 7,875, `e` an ordinary email for 5,463. IPA
publishes no telephone number, so Italy has none. Quebec: `o` a postal
address for 1,106, `p` a switchboard for 1,105, `cn` councillors for 1,104,
`m` a mayor for 1,103, `e` an email for 1,096, `u` a website for 1,082.

Quebec's 143 are every one of the register's unorganized territories and
Indian reserves: it publishes no address, telephone number or email for any
of them, because an unorganized territory has no council and a reserve is
governed by a band council the ministry does not keep. Nothing was filtered
by hand — they fall out on the contact test.

**One field more than the earlier rounds took.** The Quebec register names
the director general, the clerk, the treasurer and the heads of police,
fire, public works, planning, permits and communications, by name, for
1,103 municipalities. Those are in `of` as `[title, name]`. A reader asking
who to write to about a building permit is better served by the name of
whoever holds that job than by a switchboard, and leaving published fields
out is an editorial decision this build does not make.

### Two faults, both found by running it

**A code that is nearly a code, taken nationally.** The Quebec register
keys each row by the ministry's five-digit number; Wikidata holds the
seven-digit Statistics Canada code, whose last five digits are usually
those same five. Taking the last five of *every* Canadian code put 843 of
them in collision — the code is two digits of province, two of census
division and three of subdivision, so the last five repeat across provinces
— and the ambiguity rule correctly refused all of them, which cost a fifth
of the province. Quebec is province 24. Scoping the key to codes beginning
`24` took it from 909 records to 1,106, with nothing refused. **The lesson
is the general one in §9: a code is only unique inside the scope its own
structure gives it.**

**An arriving record wiped the page the reader had open.** `loadMuni`
repaints the panel when a record lands, so the place's own line can carry
it. On Sherbrooke the register arrived a second after the government page
was opened and replaced it with the opening question. `render` sets
`jrn-on` on the panel body and the two bespoke pages clear it, so that
class is the test for whether a repaint would destroy a page the reader
asked for. Check it by opening a Quebec municipality's own office
immediately and watching whether it survives.

### Where the records are drawn

**The place's own line** in the trail row already carried the jurisdiction's
email and telephone from Wikidata. The register wins on a field it carries
and is silent on one it does not: an absent field in a register is not a
statement that there is no email, so Wikidata's value stands where the
register has nothing.

**A page of its own**, `openGov(i)`, reached from a link on that same line
reading "Sherbrooke's own office — the mayor, 14 councillors, an address to
post to". Website, every email the register holds, the certified address
with a line saying what it refuses, telephone, postal and street address,
the mayor, the council, and the other posts. The names fold behind a
`<details>` above eight, because the median council in these registers is
six and Montréal's is sixty-four.

**Not on Who to Contact and not inside a method's open row.** §1 measured
that screen as having no vertical slack, and a method's row would draw the
same block once per method — the fault round four fixed for the level rows.

### Adding the next register

Four steps, and nothing in `how_to_reach_them.html` changes:

1. Write a builder returning `{QID: {u,e,p,o,a,c,m,cn,of}}` and add it to
   `COUNTRIES` in `tools/build_muni.py`.
2. Join on a code both sides publish. If there is none, the four conditions
   in the round-fifteen section are the only exception and the record
   carries `j`.
3. Give it a gate: a published field the join never touches, with a floor
   that raises rather than ships. Italy's is the official name against the
   Italian label at 99.78% against a 95% floor; Quebec's is the French label
   at 99.36% against 97%.
4. Run it. `tools/check_muni_build.py` refuses a build where any country
   falls under 50 records or below 80% of its last build, and
   `.github/workflows/muni-refresh.yml` runs the whole thing on the 1st of
   the month and commits what changed.

The order to work in, by what each would add that Wikidata does not already
serve live: Spain is done in §0a, so next is **Brazil 5,568** street addresses and 3,007 switchboards (IBGE code → CNPJ
through SICONFI, then the Receita mirror), **the Netherlands 341**,
**Norway 354**, **Finland 230**. France is last, not first: its register is
the largest but Wikidata already carries an email for 95% of French
communes and a telephone for 96%, so the round would add almost nothing.
All five endpoints answered when probed this round.

---

## 0c. The round of twelve fixes to what a reader sees

Nothing about the data changed in this round. What changed is what the
page does when a marker is clicked, what the camera does while the panel
is being answered, and what an office's entry actually tells a reader.

**A marker opens a box on the map, not the panel.** It used to replace
the panel outright, so finding out what a marker was cost the reader the
screen they were reading. `openMarkerPopup` draws the body's name, the
one line under it and a few sentences on what it does, with a button at
the foot that is now the only thing that moves the panel. It is a plain
element over the canvas rather than a MapLibre popup, because it has a
button in it and because it has to survive the camera move a click
starts — it is re-anchored on every frame of a move (`placeMarkerPopup`
on `map.on('move')`) rather than torn down.

With it went the walk. `walkTo` used to light the step, then the kind,
then the office, about a second and a half with two other screens on the
way, and in the real sequence its generation guard sometimes fired on a
walk nobody had interrupted and the office page never drew at all. The
popup says what the office is, which was the whole job of the walk, so
`showOffice` renders once. `WALK`, `walkWait` and `walkGlow` are gone;
`walkHalo` stays.

**Nothing in the panel moves the camera.** Answering a question, opening
a kind, closing one — each reframed, so working down the panel left the
ground sliding underneath it. `frameKinds` and `frameIdsSoon` are
removed rather than left unused: a framing helper lying about is what a
later edit reaches for. The view is set once per search and after that
only the reader moves it.

**The opening frame is the knot of contacts, not a box round all of
them.** The percentile cut was not tight enough: one recorded office in
a field two hundred miles away still had to be inside the frame, so the
place the reader asked about came out a speck in the corner. `fitToPins`
now clusters the markers with the same `clusterPins` the bubbles use,
drops a cluster holding one lone marker, drops a cluster further than
`NEAR_DEG` (2.6°) from the searched place, and unions what is left with
the place's own outline. Nothing is hidden — those markers are still
drawn, they just get no vote on the opening view. Measured: Vienna opens
at zoom 9.94 on 16.38/48.21 with 304 markers loaded.

That frame can be computed before a single office has resolved — in this
sandbox the first marker landed a tenth of a second after it. So
`finishSearchZoom` records that case in `ZOOM_LATE` and `loadChainPins`
reframes **once** when the chain is in. Once: this is what the four
per-level zoom-outs were removed for.

**A click in a magnifying bubble moves the main map to it.** A bubble is
a window onto ground the main map is nowhere near — the country bubble
shows the capital while the map sits over the town — so opening an
office from one left the reader reading about something they could not
see. `bubOpenPin` eases the main map to the marker, zoom in only, then
opens it. Only from a bubble: a marker on the main map is already in
view and centring it would shift the ground under the pointer.

**One subtitle, not two.** Every office carried the record's own line
and the classifier's line stacked under each other — "Federal ministry
of Brazil" over "Runs the department that writes the detailed rules" —
which read as the page saying the same thing twice in two voices.
`mergeSub` is the only place either field is drawn, so the lists, the
office page, the hover card and the marker popup cannot drift apart. It
drops the classifier's half where the title defeated it ("Role not
identified"), drops it where the record's line already carries the same
claim, and uses whichever half exists where only one does.

**What a body actually does, in bulk.** "Austrian federal ministry"
names a category, and a reader deciding whether to spend an afternoon
writing to it learns nothing from a category. There is no register of
office remits and composing one here would be inventing it, so two
existing sources are read and both are attributed on the page:

1. The office's own encyclopaedia entry. The office queries now select
   `?enwiki`, so no lookup is needed to find the article, and the API
   returns the opening paragraph for **twenty articles in one request**,
   which is what makes it affordable — `wantEntTexts` queues and
   `runEntTexts` batches. `Api-User-Agent` is not optional: without it
   the second request back was `429 You are making too many requests`.
   Three attempts, `Retry-After` honoured, and a refused batch goes back
   on the queue twice rather than being treated as an empty answer —
   §8's fault, which here showed as a popup saying "looking up what this
   body does" for ever. `entPlain` drops the language gloss and the
   phonetics ("(German: …, pronounced [nat͡si̯oˈnaːlˌʁaːt])") and
   `entTrim` cuts at a sentence end inside 620 characters.
2. Where there is no article, the body's own recorded statements, each
   quoted in order: class, what it is part of, the jurisdiction it
   covers, its subject, the year, its seat, who holds the post. One
   query, on the click, and drawn only where the record says at least
   three things. Measured on a Vienna court with no article: "The record
   classes it as court. Its authority is recorded as covering Vienna.
   Set up in 1987."

Coverage is about a quarter of offices at national and regional level
and almost none below the county. The text is drawn in the marker popup
and on the office's own page, and **not** in the office lists: §1
measured the row spacing there as having no slack left.

**Twenty-six more terms are underlined.** Those descriptions are written
by people who already know the vocabulary — a chamber comes back as "the
upper house of the bicameral parliament", which defines one unknown term
with two more. `GLOSSARY` is 153 entries now: bicameral, unicameral,
upper and lower house, plenary, the three readings, assent, promulgate,
gazette, primary and secondary legislation, statutory instrument,
unitary, federation, devolved, subsidiarity, portfolio, cabinet-level,
judicial review, ultra vires, injunction, precedent, remedy and the rest.
No definition in it leans on another one.

**Four wordings.** The level question no longer says a rule "binds" a
place — it applies there, and a rule from the government above applies
everywhere inside it. The Information family reads "Put facts in front of
the people who decide". The search beside a recorded address reads on
from it — "Or, if that doesn't work, find its site" — instead of
colliding with it as "www.parlament.gv.atFind its current site". And an
email address is printed without its scheme: `bareMail` and `bareTel`
strip it in `mailOf`/`telOf`, at the one place both fields are read, and
every use adds back what it needs. Do not strip at a use site — there
are six of them.

---

### Also in this round: the query layer stops lying

`sparql()` threw on the first refusal, and every caller caught it, wrote a
line to the console and carried on — so a refused query produced a short
list that read as a complete one. That is the fault behind every report of
"the list is missing things": Austin came back with 104 offices on one run
and 4 on the next, from the same click. It now tries three times, waits as
long as the service asks for in `Retry-After`, gives up at once on a 4xx
that is not 429 (that is the query's own fault and a retry fails the same
way), and on final failure sets `QFAIL` and puts one line under the trail
saying the lists are short and why.

Checked both ways, and worth repeating after any change here: intercept
`**/sparql*` and answer 429 with `Retry-After: 1` — expect three attempts,
`QFAIL` above zero and the notice on screen (measured: 3 attempts, 7.2
seconds, notice present); answer 400 and expect one attempt and no retry
(measured: 1). Left alone, the notice stays empty.

Not QLever, though it would sidestep the outage entirely: these queries
lean on `SERVICE wikibase:label`, which QLever does not implement, so
moving the page to it means rewriting every query to carry its own labels.
The two tools in `tools/` already prefer QLever and ask their own
label-free queries, which is why a census that WDQS refuses outright now
takes ten seconds.

---

## 0d. Read this before editing

`how_to_reach_them.html` **is the source.** An older note said it was assembled
from parts (`n1.html`, `offices.js`, `routes.json`, `nassemble2.py`…). Those
parts are gone and no copy survives; they lived in a working directory that no
longer exists. Edit the file directly. Everything is in it, in the order the
parts were concatenated: markup and CSS, then `ROUTES`, the office
classification, the queries, the map, the drill-down, the panel, startup, UI,
pins. The section banners are in capitals.

After any edit, check the page still parses before pushing:

```
node -e "const h=require('fs').readFileSync('how_to_reach_them.html','utf8');
  const m=[...h.matchAll(/<script>\n([\s\S]*?)\n<\/script>/g)];
  new Function(m[m.length-1][1]); console.log('JS OK')"
```

That catches a broken edit but not a broken layout, and almost everything that
has gone wrong here was invisible to it. For anything visual, serve the folder
and drive it with Playwright — the map needs a real browser, and `file://`
fails because the boundary file cannot be fetched over that scheme.

**The recurring failure in this file is a silent `catch`.** Three separate bugs
— the camera never moving, the diagram boxes being dead, every explanatory note
going nowhere — all presented as "the data is broken" and all were an error
being swallowed. If you add a `try`, make the `catch` do something visible.

---

## 1. What you see, and in what order

**The map opens on a search box, not on the world.** It used to draw all 48,263
lowest-level jurisdictions at once and leave the reader to find their own.
Every session began with four megabytes and then a hunt, and the municipal
layer under it took one to four minutes.

`placeSearch()` queries **Nominatim**, OpenStreetMap's own geocoder — open,
CORS-enabled, no key — with `polygon_geojson=1&extratags=1&featureType=settlement`.
One request, about a second, returns candidates with their boundary polygon
**and** their Wikidata id. `enterPlace()` then:

1. finds which unit of the world file contains the point (point-in-polygon),
2. builds the chain above it with `fromWorld(host, {noMuniScan:true})`,
3. pushes the searched place on top as the deepest level,
4. resolves markers for **every** level with `loadChainPins()`,
5. frames the markers with `fitToPins()`.

So the municipality arrives in about a second and **no Overpass call happens on
this path at all**. Overpass is still used by `loadMunicipalities()`, which runs
when someone drills down by clicking instead of searching (§2).

`world_lowest.topojson` still loads at boot — the point-in-polygon test needs
it — but is not drawn. `browseAll()` draws it for anyone who wants the old
view, and the "Search for a place" button at bottom-left reopens the search.

Nominatim's usage policy asks for at most one request a second and no bulk
querying. A person typing a place name does not approach that. **Do not add
type-ahead that fires per keystroke.**

### What the markers mean

Every marker is an office in the diagram, and clicking it opens that office's
page. The colour is the level of government it belongs to, from the level the
reader stands in outward: municipality warm, district green, region blue,
country indigo, anything below the municipality stone. `LEVELSETS` holds one
set per basemap so they stay legible on a photograph, a painting and a night
earth alike. The key is the row at top right.

### What `fitToPins` frames, and why not everything

Not all the markers. The United States has federal offices thousands of
kilometres from any one town, and framing those put a small town at zoom 1.6 —
the whole globe, which answers nothing. The frame is built from the levels
**between the municipality and the region**: the offices that govern this place
and sit near it. The country's offices stay on the map, further out, and the
breadcrumb goes there. Even within one region a stray record can sit far away,
so the middle 90% of what is left decides the box and outliers fall outside it.

### The panel

The panel is **half the window** and holds a branching walkthrough, not a
diagram. The reader is asked what they want to do, then what subject it is
about, and lands on a destination with two screens: **Who to contact** and
**How to Reach Them**. The place name at the top carries the jurisdiction's
**official site** as a visible link beside it; the breadcrumb, the marker
count and the loading note sit under it.

**No tabs, and no paging.** The destination used to be a tab row — Who to
Contact / How to Reach Them / Where next — which put three unlike things at
one level and let a reader open the methods before knowing whose methods they
were. The path runs one way and back:

    Who to Contact  every kind of office, in the order a law passes through them
      → a kind      what it is, where it sits among the others, the offices of it here
        → an office How to Reach Them

`LEAFKIND` holds the kind whose page is open, `SEL` the office. "Where next"
is gone; the `next` arrays in `LEAVES` are no longer read.

**The trail runs to the end of the path, not to the subject.** `trail()`
used to stop at the last `PATH` step, so the two screens past it were off
the account of how the reader got there: a page for a county's board of
supervisors said nothing about having come through Chambers. The
kind is appended from `LEAFKIND` (or `SEL.kind`) and the office from `SEL`,
the kind's crumb going back to its page and the office's being inert.

**And it is the only way back.** A kind's page and an office's page each
carried a `.lpback` button under the trail, which did one of the things the
trail directly above it already did. Both are gone. For that to work
`treeGo` and `resetTree` clear `SEL`: an office page is drawn from `SEL`
before anything else in `render`, so stepping back to a question with `SEL`
still set redrew the office, and nothing showed it while the back buttons
were there because they cleared `SEL` on the way out. The building page
(`openLocal`) keeps a back button for the one case where there is no trail
to use, which is a marker opened before the walkthrough has started.

**The office page is the ways in and nothing else.** The Wikidata class
("legislature") and a link to the Wikidata record were the last line on it,
under the methods; neither is a way of reaching anybody. The row is now the
site, the address and the number. `o.desc` on the title line goes through
`capFirst`, because Wikidata writes its descriptions in lower case and
"department of the state government of California" reads as a broken
sentence under a title. Only the first letter is touched.

**The chain of levels under the title names them and does not open them.**
`paintTrail` drew every level above the searched one as an `<a>` calling
`jumpTo`, which opened that jurisdiction's own page — the county's offices
under the county's name — and restarted the walkthrough against a place
nobody had searched for. One place is searched and the levels above come
with it, so the chain says where the place sits and nothing more. `jumpTo`
and `goUp` are still in the file and nothing in the panel calls them.

**Terms of art are underlined.** `GLOSSARY` holds about forty, `glossy()`
wraps the first use of each in a block and `#gltip` shows the definition. It
is one pass over one combined expression on purpose: replacing term by term
let a later term match inside the markup an earlier one had just inserted.
Pass plain text to `glossy()`, never HTML — it escapes what it is given.

**The sequence copy is in `LAWSEQ`**, four fields per kind: the stage phrase,
the one-liner for the Who to Contact row, and `rel`, which says what hands to
this body and what it hands on to. `rel` exists because the list read as a
contradiction without it — Chambers "holds the vote" and then Head of
Government "signs it to make it law" leaves a reader unsure which one makes a
law. It takes both, in that order, and `rel` says so on every kind's page.

**Nothing in the panel is paged, and no screen is meant to scroll.** Both were
tried and both hid the list from the reader: a pager says no more about how
much is left unseen than a scrollbar does. Every kind of office and every
method is on its section's screen at once, each collapsed to one line, and
opening a row shows the detail. One row is open at a time (`toggleRoute`).

That only works because the rows are tight, so **treat the spacing as
load-bearing**. Measured on the "show me everything" destination, the worst
case at twelve kinds of office:

| | content | panel at 1080px | over |
| --- | --- | --- | --- |
| two-line rows, count on its own line | 1239px | 863px | 376px |
| one-line rows, count on its own line | 964px | 863px | 101px |
| one-line rows, count on the title line | 863px | 863px | **0** |

The subject question, fourteen options, went the same way: 226px over until
the office count moved onto the title line, then 0. If you add a line to a row
or to a block above one of these lists, re-measure — there is no slack left.
It fits from 1080px of window height up; at 900px the worst case is 53px over.

**The map holds still until something is chosen.** Hovering an answer used
to frame what choosing it would show, so the camera moved as the pointer
crossed a list of six options: six moves on a question nobody had answered.
`bindTree` no longer frames on hover. The click paths still do - `enterLeaf`,
`openKind` and `walkTo` all call `frameKinds`. The hover card on an office
chip stays, because it says what the office is without moving anything.

**The destination's own paragraph and the office's are gone.** `pageWho`
printed `L.lead` between the heading and Some Context, which put two blocks
of prose in front of the list the page exists for, and the second said the
same kind of thing in general terms. An office's page printed `o.how`
between its name and How to Reach Them, which described the kind of office
rather than that one: the same words under every office of that kind, which
is what the kind's own page is for. Both fields are still in the data and
neither is printed on those screens. `o.how` is still on the hover card, and
`o.what`, being one line, still sits under the office's name.

**The scope question comes first**, before the subject: how far the rule has
to reach decides which government makes it, and that changes who every later
answer is about. It is worded "How far does the rule have to reach?" rather
than "which level of government" — to most readers *government* means the
national one, and the question then sounds like a trick. It was removed once
and put back; `LEAFLVL` null means every level, which is the "All of them at
once" answer.

**The map is about making a law, and only that.** Complaint routes to
regulators, equality bodies, data-protection authorities and the like are out
of scope: they would need per-country eligibility for every jurisdiction on
Earth. The destinations that look like complaints — `enforce`, `oversight`,
`courts`, `company` — stay, because each is a way a law gets made or
enforced, but they are not labelled as a separate kind of route and the
opening question is one flat list.

**Who to contact is ordered by the lawmaking sequence**, not alphabetically
and not by count. `LAWSEQ` holds the order and the phrase beside each kind
that says where in the sequence it sits ("introduces it", "signs it, or
refuses to"). An ordered list whose order is not stated reads as an arbitrary
one.

**The hurdles are in a box of their own, off the panel.** They were a
section at the foot of a page, then a block at the foot of each method's
open row, and both were wrong in the same way. A hurdle is not a property of
a method: the passage about offices counting contact by position applies to
the email, the call, the letter, the petition and the written submission, so
inside the rows it was printed five times over, and at the foot of a page it
was nine long passages under one heading that nobody reached.

`#hurd` is a button and a drop-down, fixed under the control row and set
against the left edge of the panel. `placeHurdles` reads the panel's rect,
because the reader can drag and resize it, and keeps the box clear of the
bubble column on the other side. It appears once a place has been searched
(`STACK.length`) and not before. `drawHurdles` is called from `render`, so
what it holds follows what the reader has narrowed to: `hurdlesInScope`
takes the methods that reach the open office, or the open kind, or the open
destination, and everything when nothing is chosen yet. The order is the
order `HURDLES` declares them in, so the box does not reshuffle itself as
the reader moves.

`hurdleBlock` is still in the file and nothing calls it. `KIND_HURDLES` is
still there and still unread.

---

## 2. Municipalities

The boundary files stop at the county in most of the world and at ADM3 units
that are not municipalities in much of the rest, so the level where a mayor and
a council sit has no polygon in `cgaz-boundaries`.

**The search path solves this by name** (§1): one place, one Nominatim request,
polygon and Wikidata id included.

**The click path uses Overpass.** When a boundary file 404s,
`loadMunicipalities()` asks for every `admin_level=8` relation in the open
unit's bounding box and draws them as polygons. This is the slow path and it is
why the search exists.

**Outlines only. There are no municipality points.** A second, faster pass
(`loadSettlements`/`qSettle`) used to draw Wikidata settlements as rings while
the polygons loaded. It is gone, with `SUBS`, `setSubs`, `enterSettlement` and
the `sub-dot`, `sub-label` and `sub-hit` layers. Keeping both meant one town
could be a ring **and** a polygon at once, each with its own click handler and
its own panel. Do not re-add a ring pass as a "fast path" without solving that.

### Why this was written off as impossible, and was not

OSM was previously recorded as unreachable. That was wrong. `overpass-api.de`
returns a bare nginx **406 Not Acceptable** to a request that sends no
client-identifying header, which reads exactly like a block. A browser always
sends one, so this had been working from the page all along.

### A relation is not a polygon

Overpass returns a relation as an unordered bag of way fragments, any of which
may need reversing to join the next. `osmRings` joins them end to end;
`osmPolygon` puts each inner ring inside the outer ring containing it.
Endpoints are compared **exactly**, not within a tolerance: Overpass echoes a
shared node's coordinates verbatim in every way that uses it, so exact
comparison is correct and a tolerance would weld together ways that genuinely
do not touch.

### Measured

| Unit | Relations | Stitched | With `wikidata` | Raw | Server time |
| --- | --- | --- | --- | --- | --- |
| A large US county | 150 | 150 | 122 | 2.7 MB | 88–102 s |
| Vaucluse, FR | 391 | 391 | **391** | 8.9 MB | 240 s |
| Hérault, FR | 559 | 559 | **559** | 13.4 MB | 214 s |
| Nakuru, KE | 81 | 81 | **0** | 6.7 MB | 82 s |
| Gifu/Nagoya, JP | 16 | 16 | 16 | 0.9 MB | 88 s |
| A US city (level 9) | 7 | 7 | 0 | 83 KB | fast |

Three things follow. **French communes are fully linked to Wikidata** — all 950
across two départements — so France gets municipal offices without a single
name guess. **Kenya's wards carry no `wikidata` tag at all**, so they fall back
to name matching and resolve poorly; that is a gap in OSM, not in the code, and
counting those tags is the first thing to do when extending to a new country.
**The sub-municipal level works where OSM has it**: one US city tested returns seven
council districts at `admin_level=9`, all seven stitch, and its city hall
falls inside exactly one of them — District 5 — which also shows the districts
partition the city without overlapping. They carry no Wikidata ids, so they
draw and are clickable but resolve no offices of their own.

### Rules that are load-bearing

- **The fetch timeout must outlast the response.** It was 90 s against measured
  times of 88 s, 214 s and 240 s, so every request died just before it answered
  and municipalities never appeared. It is 300 s now, server-side cap 240 s.
  The reader is told the wait is one to four minutes, because an empty map with
  no explanation reads as a broken one.
- **Never `await` this on the click path.** `loadMunicipalities` is fired
  without `await` and guards itself with `MUNI_GEN`, a counter each call
  captures and re-checks before painting — without it a slow county repaints
  itself over whatever the reader has since opened.
- **A bounding box wider than 6° is skipped.** Every `admin_level=8` relation
  in a country-sized box is about 35,000 communes for France; it times out at
  the server and would not decode here either.
- **Stepping inside a municipality asks for `admin_level` 9 or 10**, not 8.
  Asking for 8 again returns that same city, drawn as its own subdivision.
- **Only the shallowest level returned is drawn.** Paris returns 21
  arrondissements at 9 and 200 quartiers at 10 in one response, and the
  quartiers nest inside the arrondissements; drawing both stacks two sets of
  polygons in one layer and every click lands on two units at once.
- **Names come back in the local script.** Japan returns 港区, 守山区 with no
  `name:en` on most. The loader reads `name:en` first and falls back to `name`.
  Do not reverse that order.
- **The public endpoints are unreliable, and differently from each other.**
  During this work `overpass-api.de` and `overpass.kumi.systems` each returned
  504s and refused connections minutes apart, and
  `overpass.private.coffee` carried nearly everything that completed. That is
  why `OVERPASS` is a list tried in order, and why total failure is not an
  error state.

### Why the default view is not municipal polygons everywhere

Payload, not the 6° guard. Hérault is 1.6° wide and still 13.4 MB. Stitching is
free — 20 ms for 559 relations — so the cost is download plus the two to four
minutes Overpass spends computing. Anything over about 5 MB will not fit in
`localStorage`, so `cset` fails silently and those units re-query every time.
The fix for that is tiles, not a better query (§10).

---

## 3. Where the data comes from

### `lawlinks.json` - official sources, per country

Drawn from the executive map's own checked set of official URLs
(`WelcomeToYourGalaxy/executive-map`, the `trackerData` in its
`index.html`), cut to what this map is about and rebuilt as a flat file:
1,314 links across 198 countries, with sub-national sets for 40 of them.

What was kept: where the people who hold office are listed
(`officials:directory`), where agencies and regulators are listed
(`agencies:directory`, `agencies:regulators`), where rules and laws are
published (`directives:gazette`, `directives:orders`), and the portals for
three methods already on this page - `directives:regulations` for the
comment and rulemaking routes, `foia:rti` and `foia:commissioner` for the
freedom-of-information route, and `access:register` for the lobbying route.
Official voice only, and nothing marked defunct or dormant.

What was left out, deliberately: everything in that set about holding power
to account after the fact - auditors, anti-corruption bodies, company
registries, police and prison data, integrity and appointments records, and
watchdog newsrooms. That is the executive map's subject. This one is about
making a law, and a list that mixed the two would be a different map's
index pasted into this one.

**Matching is exact and nothing else.** The country comes off the ISO3 code
already on `STACK`; a sub-national set is used only where the file holds
that unit under the name `STACK` gives it. There is no fuzzy matching and
there should not be: a near match files one country's register under
another's name, which is worse than showing nothing. Coverage is therefore
honest and uneven - 51 US states have a set, most countries have none below
the national level, and nothing in the file is municipal.

The links appear in two places. `lawLinksForRoute` puts the portal inside
the matching method's open row ("Where this is done in ..."), and
`lawLinksPlace` puts the directories and gazettes in a folded block on Who
to Contact. `loadLawLinks` fetches the file on the first search, not at
boot.

**Offices: Wikidata Query Service**, live, CORS-enabled, no key.

1. `qCore` — the jurisdiction's own website/email/phone, its legislature
   (P194), head of government (P1313), head of state (P1906). Under a second.
2. `qJuris` — everything with `applies to jurisdiction` (P1001). About a
   second, capped at 600 rows. **A sample, not a census**: the US has 13,508
   such records, so this query alone was missing Congress.
3. `qPositions` / `qBodies` — offices and public bodies, walking the class
   tree. Slow (20–30 s for the US, 1–3 s for most) but this is what makes the
   branches correct. Cached a week.
4. `qByCountry` — agencies linked by `country` (P17), which is how
   govdirectory.org models them. For Kenya that is 185 against P1001's 112, and
   the two sets barely overlap. Country level only.

`loadChainPins()` uses **only 1 and 2** for the levels that are not open: it is
placing markers, not drawing branches, and the slow queries are not worth it.

**Marker coordinates: `qCoordsFor(ids)`**, which asks for P625 (falling back to
headquarters P159 → P625) for *exactly* the office ids the classifier already
produced, in batches of 180.

**Places:** Nominatim (§1). **Boundaries:** `world_lowest.topojson`, plus
`cgaz-boundaries` per country per level when drilling. **Municipal polygons:**
Nominatim on the search path, Overpass on the click path.

**Expect HTTP 429 from Wikidata while testing.** Running the same query in a
loop gets you rate-limited, and because these loaders swallow their errors the
symptom is an empty result that looks exactly like a code bug. One test run
here reported 0 pins and 81 offices; the next, with no code change, reported 42
and 150. Re-run before investigating.

**Not usable:** the CIA world-leaders page and phonebookoftheworld.com serve
without CORS headers. govdirectory.org is reachable but is itself built on
Wikidata.

---

## 4. The worldwide boundary file

`cgaz-boundaries` is 1.65 GB across 789 files. `world_lowest.topojson` is the
deepest level each country has — ADM2 where it exists, ADM1 otherwise —
simplified and quantised: 201 countries, 48,263 features, 34.4 MB raw GeoJSON →
17.9 MB TopoJSON → **4.1 MB gzipped**, decoding in about 200 ms.

Build scripts (`build_world.py`, `topo.py`) are **not in this repo**. To
reproduce, clone `cgaz-boundaries` and:

```
pip install --break-system-packages shapely topojson
python3 -I build_world.py 0.01     # tolerance in degrees, ~1 km
python3 -I topo.py 20000           # quantisation
```

Slivers below the tolerance squared are dropped. Check the gzipped size before
committing anything that tries to add a deeper level.

---

## 5. The Atlas plate calibration

**A real bug with an empirical fix — do not "tidy" these numbers.**

The Culprits basemap module places the painted Atlas plate as if it covered a
full Web Mercator world, ±85.0511°. It does not: the painting stops short of
Antarctica, so painted land sat visibly south of true geography.

Measured by rendering plate-only and a filled country layer in pure red at the
same view, building a land mask from each, and searching for the (dx, dy) that
maximises overlap, at four latitudes. dx was 0 everywhere; dy varied with
latitude, meaning a scale error rather than a shift:

```
PLATE.top    =  85.37670536
PLATE.bottom = -81.20886926
```

Residual 3–8 px in a 1351 px world. Search `PLATE` in the file.

Two false leads: comparing the atlas basemap against the satellite basemap
gives zero offset at any zoom, because above zoom 3 the satellite imagery is
blended into the atlas and you are comparing an image to itself. And
colour-thresholding a painting to find its coastline returns peaks at noise
level.

---

## 6. How an office gets classified

No global register of office powers exists, so the map reads the title and the
Wikidata class, in order of precedence:

- `isTenure()` — drops periods of time: "presidency of Barack Obama".
- `RX_DOC_CLS` — drops laws, rulings, elections. **Tested on the label as well
  as the class**, because Wikidata often returns no class and "2022 Kenyan
  general election" would otherwise read as an elections office.
- `RX_SYMBOL` — drops flags, currencies, borders, list articles.
- `RX_DIPLO` — foreign missions. It used to catch only embassies and
  ambassadors, which missed how a sub-national government abroad is modelled:
  Kenya was listing "delegate of the Government of the Generalitat of Catalonia
  in Meridional and Eastern Africa" among its own legislators, because that
  office carries Kenya as its `applies to jurisdiction`. A mission accredited
  **to** a place is not an office **of** it. It now also catches delegation,
  delegate of the government, permanent representative, permanent mission,
  mission to the, representation of the, trade office, consul and generalitat.
  For Kenya this took the office list from 158 to 150 and the markers from 101
  to 42.
- `B[]` — fourteen patterns, **ordered narrowest first**. Presiding officers
  before chambers, police before agencies, law officers before departments.
  Reordering this array changes results.

`classifyRows(core, items)` does the work; `buckets()` is a thin wrapper that
passes the open jurisdiction. `loadChainPins` calls `classifyRows` directly for
levels that are not open.

Each kind maps to `KIND_ROUTES` and `KIND_HURDLES`; those ids must match
`ROUTES` ids and `HURDLES` keys. Agencies are grouped by `themeOf()` into
twelve themes by keyword.

**`B[]` is also what the hover cards say.** `KINDINFO` is built from the same
array at startup, so a box's `what` and `how` are the same text the office
entry under it uses. There is no second copy to keep in step.

**`officeLabel()` is the single place a title's shape is decided.** Wikidata
stores titles in no consistent case — "member of the National Assembly" next to
"President of Kenya" — and some arrive with doubled spaces, wrapping quotes or
a trailing comma. It fixes capitalisation, spacing and punctuation and
**nothing else**. It does not reword a title: the words are the office's real
name, and a tidier invented one would be a fabrication.

---

## 7. The diagram

Mermaid, `flowchart TB`, drawn top to bottom.

**Clicks are bound in `bindCards()`, not by Mermaid.** Mermaid's
`click … call` directive does not work in this page and fails silently: nodes
come out marked `clickable` with a pointer cursor, `bindFunctions` runs and
does not throw, and no handler ever fires — so every box was dead and the
office pages behind them unreachable. The same chart source clicks correctly
rendered on its own, so the cause is something about four charts rendered into
four containers rebuilt on each re-render. `bindCards` binds against whatever
nodes are in the DOM at that moment and is already called after every render.
**If you restore the Mermaid directive, keep this too — it is the one that
works.**

**One chart per branch, stacked.** All four in a single chart puts sixteen
columns side by side and runs past 2,000 px. `branchDiagram(b, br)` builds one;
`render()` calls it four times. `NODE` is cleared once per render in `render()`,
not in the builder, because the four charts share one key space.

**Two shapes carry the one distinction that matters** — what a click does. A
rounded box (`classDef off`) is an office and opens its own page. A square box
(`classDef grp`) is a branch, a kind or a "the other N" control, and only folds
or expands. The `.shapekey` row says so in words. A third shape would break the
rule.

- Offices stack in a **column** under their kind: the first joined by an arrow,
  the rest by invisible links (`~~~`). Without that the chart went 3,031 px
  wide for a single test country.
- `useMaxWidth:true` scales each chart to the panel, with a 55% floor below
  which it scrolls instead, because past that labels stop being readable.
- `CAP = 12` offices per kind, then a "the other N" node. The US returns over
  13,000 records and drawing them all locks the page. Test with the US.
- Branch boxes carry no count. The kinds beneath them already say how many,
  including "none", and a bare number against "Judicial" read as a score.
- `mmText` cuts at a word boundary with an ellipsis. Cutting at exactly 46
  split words in half — "Deputy Speaker of the National Assembly of Ken".
- **Hover cards are not Mermaid's tooltips.** `bindCards()` recovers the node
  key from the rendered element id with `/(?:^|-)(n\d+)(?:-|$)/`, because
  Mermaid prefixes and suffixes what you give it. **If a Mermaid upgrade
  changes that id format, the cards and the clicks both go silently dead.**

---

## 8. Rankings, not success rates

Per-route percentages were removed. Each route shows an ordinal band:

| Band | From |
| --- | --- |
| Works more often than most | base rate ≥ 40%, or effect ≥ 10 pt |
| Works some of the time | base rate 15–39%, or effect 3–9.9 pt |
| Rarely works on its own | below those |
| Not measured | no figure in the data |

A base success rate and a percentage-point effect are different quantities, so
each is banded against its own kind. The thresholds are the ones the bar
colours always used, so nothing was invented to produce the ranking — the
numbers are still in `ROUTES`, just not displayed. **Routes are sorted by band,
best first**, so the order of the list is itself the answer to which to try.
Unmeasured routes are marked unmeasured rather than ranked last: no measurement
is not a low score, and ten routes have no denominator because nobody has
counted attempts.

The routes are drawn as **rows**, each with the ranking as a pill on its face
and its cost at the right, so they can be compared without opening any; one
opens at a time (`toggleRoute`). `routeTile` draws them both on a
destination's How to Reach Them screen and on an office's own page, so the two
are the same markup and cannot drift apart.

Two things still contain percentages, deliberately, because they are evidence
about obstacles rather than success-rate readouts: the `rt.fail` line on five
routes, and the **Hurdles** section. They are `rt.fail` in `ROUTES` and the
`p` arrays in `HURDLES`.

**One set of section names, not thirty-four.** Every route wrote its own
heading for the same two questions, so opening three rows in a row gave
"What a call produces", "What happens to your message" and "What it
produces" for one of them, and "How it ranks" against "Why no one has
measured how often this works" for the other. Both are one question asked of
every method and both now have one name: **How often it works** (the band, or
"Not measured" and why) and **What it produces, and what limits it**.
The hurdles that used to sit at the foot of the row are out of it
altogether, into a box of their own: see 1. `rt.failt` and `HURDLES[].t`
are still in the data and neither is read. If you give a route a heading
of its own again, check it against the others in the same open row
first: that is how the collisions got there.

---

## 9. Traps

- **A silent `catch` hid every one of the worst bugs here.** See §0.
- **The camera would not move on the first click.** `shiftForBox` holds a
  persistent right-hand padding on the camera while the panel is open, and
  `fitTo` was adding its own on top — double-counting a panel that covers most
  of the window. Worse, `fitTo` fires 60 ms after `openModal`, inside
  shiftForBox's own 600 ms `easeTo`, and `fitBounds` into a running camera
  animation with that padding throws `Cannot read properties of undefined
  (reading 'center')`. That is the first click any reader makes. The markers
  were drawn correctly, on the far side of the globe. `shiftForBox` now applies
  padding instantly; `fitTo` calls `map.stop()`, keeps padding even, and falls
  through `fitBounds` → smaller padding → `easeTo` → `jumpTo`. Something has to
  move the camera.
- **`fitTo`'s zoom cap follows the size of what it fits.** A flat cap of 9 left
  a town as a speck.
- **`resolveUnitIn`'s ranking was wrong in both directions.** It originally
  returned the exact name match LAST — the comparator's terms were reversed —
  and since `SUFFIXES` tries "<name> City", California resolved to California
  City, a town of 14,000 in Kern County, and every office above the county came
  from there. Simply reversing it is also wrong: the boundary files name some
  counties by the bare name of their county seat, whose exact match is the city. The level is now
  passed in (`WANT_REGION`, `WANT_DISTRICT`) and a unit of the right kind beats
  one of the wrong kind whatever its name; only then does an exact match break
  the tie. **Check a state and a county named after its seat after touching this —
  they fail in opposite directions.**
- **Markers used to come from `qCoords`, which is not a list of offices.** It
  asks for everything with `applies to jurisdiction` = this place that has a
  coordinate, so one large county returned 573 markers: Ergomotion Inc.,
  Penthouse World Broadcasting LLC, Venturi Astrolab Inc., the McMartin
  preschool trial, the San Diego Humane Society. Companies regulated there and
  events that happened there. Markers now come from the ids the classifier
  produced. `qCoords` is left in the file, unused.
- **A municipality with no `wikidata` tag is not name-matched.** Thousands of
  towns share a name; the matcher returned whichever Wikidata ranked first, so
  a small town could open another country's offices under its own name. Units
  with no id are drawn and named from OSM and say they have no record.
- **`queryRenderedFeatures` is unreliable under globe projection.** It returns
  zero for features that are plainly drawn. Anything needing to know what is
  under a point uses `CTRY_FEATURES` and `inGeom`. Do not reintroduce it.
- **`noteBelow()` wrote to an element that did not exist.** `#admnote` was
  referenced but in none of the markup, so every explanation it was meant to
  put under the map had been going nowhere. If you add another `$('#id')`
  write, check the id is in the document.
- **A blind find-and-replace over the source will hit object keys.** A pass
  replacing the word "docket" renamed a key in the hurdles data.
- **`LIMIT` without `ORDER BY` returns a non-deterministic sample.** This is
  why the branch lists need the targeted queries, not just `qJuris`.
- **Marker size is a real trap.** Radii that looked right in code (2.2–4.6 px)
  drew 101 markers for Kenya that could not be found on a painted basemap.
  Markers are drawn images now: `pinImage()` draws a pin on a canvas and
  `addPinImages()` registers one per basemap per level colour (25) at startup,
  because MapLibre cannot tint a raster icon per feature. Each pin carries the
  image name it wants in `img`, which `setPins()` rewrites.
- **`loadPins` ran none of the office filters** and put foreign high
  commissions among Kenya's own offices. Its replacement works from the
  classifier's own ids, which cannot drift. If you add a filter to the office
  list, nothing else needs to change.

---

## 10. Unfinished

- **Coordinates are the weakest layer.** Roughly a third of offices can be
  placed. See §11 — the user's own `executive-map` repo holds 145,547 town
  halls and 256,548 government offices with coordinates, addresses, phone
  numbers and websites, and that is the obvious fix.
- **Wikidata is thin at municipal level.** A town of about 11,000 people resolved
  to zero offices; the panel shows the city website and four empty branches.
  That is the real state of the data, not a bug, and §11 is the way out.
- **Below the municipality** works only where OSM has levels 9/10, and those
  carry no Wikidata ids, so they draw but resolve no offices. Matching them to
  council seats in Wikidata is the next step if that level matters.
- **A municipality-level default view** needs vector tiles rather than a live
  query. Roughly four rounds of work, and the hard part is the source data, not
  the tiling: extract `admin_level=8` worldwide from an OSM planet file (~80 GB
  PBF, or Geofabrik extracts — not Overpass, which would take days at that
  scale); fill the gaps where 8 is not the municipal tier, the US especially;
  tile with `tippecanoe`, carrying the `wikidata` tag through as a property;
  host it. **Hosting is the real constraint** — expect 2–6 GB against GitHub
  Pages' 1 GB soft limit and 100 MB per file. The cheapest real step is US
  Census generalized places (`cb_2023_us_place_500k.zip`, 22.8 MB zipped,
  reachable and confirmed), which solves one country at full speed.
- **Marker palettes** are five colours per basemap in `LEVELSETS`. Hell and
  Standard were matched by eye, not measured.
- **The "Unsorted" group** still catches titles the classifier cannot place —
  about nine for Kenya, more for the US. Each is a candidate pattern for `B[]`.
- **Overpass local-office lookup** was removed because it "could not be
  tested"; that reason is gone (§2), so it is straightforward to pick up.

---

## 11. Local contacts — `contacts/`

Wikidata is thin at municipal level: it records no offices at all for many
small cities (pop. ~11,000), so searching your own place could open a panel with four
empty branches and nothing on the map. The building where the council actually
sits is not in Wikidata, but it is in OpenStreetMap.

`contacts/` holds **670,845 records in 3,623 cells of 2°**, 63 MB in all, the
largest file 632 KB — cut from the `executive-map` repo by
`build/cells.py`-style bucketing. `contacts/index.json` lists the cells that
exist and names the fields. A municipality fits in one or two cells, so opening
a place fetches one or two small files rather than anything global: the cell is
a coarse filter and the polygon is the real one.

| Kind | Code | Records |
| --- | --- | --- |
| Government office | `g` | 256,547 |
| Town hall | `t` | 145,547 |
| Police | `p` | 132,265 |
| Fire station | `f` | 122,065 |
| Prison | `r` | 11,842 |
| Diplomatic post | `d` | 2,280 |
| Ministry or department | `m` | 299 |

Nothing is dropped by kind; each record is tagged and the panel says which it
is. Fields are `lat, lon, name, kind, website, phone, email, address, operator`,
trailing empties trimmed.

**These do not enter the branch diagram, deliberately.** A town hall is where a
council meets, not a seat in it. They answer "where do I go and what do I ring",
which is the part Wikidata cannot answer at this level. They sit at the
municipality's own level, are coloured with it, and open their own panel
(`openLocal`), which says plainly that it is a building rather than an office
with a vote.

Measured: Washington D.C. returns **504 local contacts, 169 with a telephone
number and 225 with a website**. A small town tested returns three — city hall, police,
fire — with no contact details on any of them, which is what OSM holds.

To rebuild after `executive-map` changes, re-run the bucketing with the field
map in §11 of this file; it is the only place the index layout is written down.

---

## 12. Other data already in this GitHub account

Measured, not guessed. These are the user's own repos and need no research.

**`executive-map` — now in use (§11).** Flat JSON arrays of
`[lat, lon, name, website, operator, address, ?, phone, email, hours]`:

| File | Records |
| --- | --- |
| `execmap_local_govoffice.json` | 256,548 |
| `execmap_local_townhall.json` | 145,547 |
| `execmap_local_police.json` | 132,265 |
| `execmap_local_firestation.json` | 122,065 |
| `execmap_local_prison.json` | 11,842 |
| `execmap_local_diplomatic.json` | 2,280 |
| `execmap_local_ministry.json` | 299 |

All seven files are now cut into `contacts/` (§11).

**`central_bank_independence.html` — a smaller, careful set.** Figures below are
as of that map's round 77, 18 November 2026. Its `NET.nodes` array holds 1,726
nodes across 186 countries, 1,720 with coordinates and 1,397 of those marked
exact: 450 banks, 316 firms, 174 people, 162 government bodies, 158 companies,
122 agencies, 72 courts, 43 foundations, 39 state bodies, 35 state printing
works, 28 international bodies. Useful as a coordinate fallback for
named institutions. **Caveat:** the nodes carry no Wikidata ids, so joining
them to this map's offices means matching on name, which risks placing an
office somewhere it is not. Given the no-fabrication standard, any such join
should be exact-name-plus-country and should mark the coordinate as derived.

**`become-a-gov-official`** holds per-country, per-level office names and
electoral-commission URLs (`NAT`, `_KE_STD`, and friends). It describes how to
*stand* for office rather than how to contact one, so it is the right source if
this map ever adds the electoral route to each office — not for contact data.

**`cgaz-boundaries`** is already in use (§4).

---

## 13. Known, and not this page's to fix

`welcometoyourgalaxy.github.io/culprits/glyphs/Open Sans Regular,Arial Unicode
MS Regular/0-255.pbf` **404s on every load.** It is requested by the shared
Culprits basemap module, not by anything in this file, and the labels this map
draws use EB Garamond, so nothing visible is missing. The fix belongs in the
`culprits` repo: add the glyph range, or point that style's `glyphs` URL at a
font that is there.

---

## 14. The camera, and two things that were tried and removed

**Two camera moves per search, in a fixed order.** `fitToNational` is called
from `enterPlace` as soon as the chain is built, and frames the country with
the levels of government drawn on it and their offices pinned, which answers
where this place sits and who is above it. `armSearchZoom` then holds a
second move until the bubbles are up: `buildBubbles` fires `finishSearchZoom`
when the last instance is made, and a 9-second timer is the fallback for a
place with too few levels to draw any bubbles and for a source that errors
and never goes idle. The second move frames the place that was searched for.
Doing that one first, which is what the page used to do, showed a town at
street scale with the offices that govern it off the edge of the screen and
nothing on it to say what they were.

What matters is that these are two moves and not four. Four separate things
used to move the camera on this path and the result looked like a fault:

| Where | What it did |
| --- | --- |
| `drawAdm` | framed the parent unit — a zoom into the county |
| `loadLocalContacts` | framed the buildings — a zoom into the town, seconds later |
| `loadChainPins` | framed again at the end — a second animation |
| `fitToNational` | framed the whole country geometry — see below |

The first three are gone or conditioned. The fourth was the worst: a country
is a MultiPolygon and the United States carries Alaska, Hawaii and the Pacific
territories in the same feature, so a bounding box round all of it is 358
degrees wide and the camera landed in the Pacific. `mainlandBounds` takes the
largest ring by area and unions in every other ring whose centre is within 20
degrees of it. Measured: US 358° → 57.7°, France 117.6° → 14.4°, New Zealand
355.3° → 12.6° with both islands kept, Chile 43° → 12° without Easter Island.
Twenty degrees is the number that keeps the North Island, Sicily, Hokkaido and
Great Britain with their neighbours and still drops Alaska. **If you change
it, re-check New Zealand and the United States — they fail in opposite
directions.**

**The country can go missing from the chain.** Its shape and its Wikidata id
are found separately, and the id fails far more often; `fromWorld` used to
push the country onto `STACK` only when the id resolved, so a slow query left
the chain starting at the state and the camera framing the state. It now goes
on with whichever of the two arrived. The shape lookup is also guarded: an
unresolved numeric code compared as the string `"undefined"` and returned
whichever country had no code, so a search in Arizona came back with
Somaliland at the head of the chain.

**The control row sits above the panel** (`z-index:120`). The Shown menu is a
child of that row and a child cannot escape its parent's stacking context, so
the menu's own 210 was being compared against its siblings inside a row at 60
and the panel at 100 covered it. The row ends at 52px and the panel starts at
62px, so there is nothing lost by raising it. `fitHeader` tells the title
block how much width the row has left it, because the two are anchored to
opposite corners and neither knows the other's size.

### The magnifying bubbles

One bubble per level of government, down the left. **They are real maps** —
a `CulpritsBasemaps.create` instance each, on the same basemap as the main
map, with a circle layer of that level's markers on top, and the markers are
clickable. An earlier attempt drew a schematic (the boundary as a path, the
offices as dots on a blank disc) and was rejected: too small to separate one
marker from another, and it looked like decoration rather than a way to reach
anything.

**The bubbles are navigable, and they are dragged.** A click on open ground
goes 1.4 zoom levels deeper, a double-click comes back out, and a click on a
marker opens that office instead. The single click is held 240ms first,
because a double-click fires a click before it and the view would jump in
before it jumped out. `dragPan` is the one handler `freeze` leaves on — it
takes a map of what to keep — because a magnifier that cannot be moved shows
whatever it was pointed at and nothing beside it. The wheel stays off: the
bubbles sit over the map and a scroll in one would zoom the map underneath
as well. A drag ends in a mouseup, and both click handlers were firing at
the end of one, so each is guarded by a `dragging` flag set between
`dragstart` and `dragend` plus 90ms.

**Leaving a bubble puts it back.** Whatever the reader zoomed or dragged to,
`onReset` refits the circle to its group on `mouseleave` (`resetBubble` for a
level, `expReset` for an expanded group). Without it a column of five
bubbles became five views nobody had chosen, each at a different scale from
the level it is captioned with.

**Marker names are drawn beside them**, with MapLibre's own collision
handling — a label that would overlap one already placed is dropped, and
appears as the reader zooms in, which is what the zooming is for. The font is
`EBGaramond-Regular`: it is what this map's glyph host actually serves, and
asking for Open Sans returns a 404 and the labels silently do not draw.

**The camera leaves room for the column.** `shiftForBox` sets left padding
equal to the bubble width plus 44 whenever the column is up, so the place the
reader searched for sits between the bubbles and the panel rather than
underneath the bubbles describing it.

**Hovering one opens a second bubble beside it** — a bubble in the expanded
row as much as one in the column, since `showDeepFor` takes the bubble
rather than its index — centred on whatever the pointer is over and two and
a half zoom levels further in (to 18, past the
main map's ceiling of 16, since the level bubble now starts near it). Both
bubbles carry the aiming mark under the pointer; without it there is no
telling where in a circle of ground at its own scale the pointer sits, which is what makes five
offices in one downtown block separable. There is one deep-bubble instance,
reused across all of them.

**The overseas problem.** A level's offices are not always in one place: a
country's are mostly in its capital but some sit abroad, and a bubble framing
all of them is two specks with an ocean between. `clusterPins` groups a
level's markers by proximity (single-link, 0.6°), the bubble frames the
largest group, and a stepper under it reads "Group 1 of 3". Nothing is
dropped and no bubble is mostly water.

**The stepper is a chip on a line of its own.** It was 8.8px uppercase grey
run together with the office count, and a reader looking at five bubbles did
not see that any of them held more than one view. What it says is that part
of a level is not on screen, so it is `.bgrp` — bordered, backed and on its
own line, `#bubg<i>` beside `#bubs<i>` rather than inside it.

**And the groups can be laid out at once.** Stepping through them says where
each is and not how they differ. `expandGroups(i)` builds a row of them in
the room to the right of the column, `collapseGroups` tears it down, and
`expFits(n)` decides whether the button is offered at all: at most
`EXP_CAP` (4) groups, and only if each still gets `EXP_MIN` (104px) in the
room `expRoom()` finds between the column and the panel. Each is another
whole basemap instance, so they are built one at a time behind
`whenMapQuiet`, carry a sequence number like the level bubbles, and are
removed on collapse, on a repaint and on a resize. Below that size or above
that count there is no button and the stepper is the only way through.

The row leaves out the group the level bubble is already showing, so five
groups is four circles beside it rather than five, one of which was a copy
of what it sits next to; `EXP_CAP` counts the groups and `expFits` sizes for
one fewer. Six and 92px are what let a level with five groups have the
button at all - at four and 104px only a level with up to four had one, and
on a 1680px window that was the country and nothing else. Stepping while the
row is open rebuilds it, since which group is left out has changed.

**The deep bubble goes to whichever side has room.** It opened to the right
of whatever was hovered, which for the last circle in an expanded row is
underneath the panel, because the row runs up to the panel's edge.
`showDeepFor` now measures: right of the circle unless that crosses the
panel's left edge or the window, then left of it, and pinned inside the
nearer edge if neither side fits.

**The column is sized for the caption it actually has.** `bubSize` takes the
caption height, `BUB_LBL_G` (86) where any level has the group chip and
`BUB_LBL` (60) where none does, and `buildBubbles` clusters up front to find
out which. Sized for the short caption, the bottom bubble's chip ran off the
foot of the window. The bottom reserve is 14px rather than 78 now that the
zoom buttons sit beside the column rather than under it.

**About opens in the same column as the hurdles.** It was over the panel it
explains. `placeHurdles` sets both boxes from `sideSlot()`, and About drops
below the hurdles button when that button is up, since both otherwise want
the same 62px. Opening either closes the other.

**The captions are centred on their circles and change colour with the
basemap.** They hung to the right on a 200px block, which was the fix for an
earlier version that ran off the left of the window; they are now
`var(--bd) + 32px` wide with a `-16px` margin, which centres them on the
circle and lands the left edge 2px inside the window. The text cannot be one
colour: the grey that reads on a night earth disappears on the Atlas plate.
`bubTone()` puts `lightbase` on `#bubbles` and `#bubexp` from `baseIsLight`,
and is called from `paintBubbles` and `pickBase`.

**The zoom buttons move with the column.** They were fixed at the bottom
left, which at four or five levels is on top of the country bubble.
`buildBubbles` sets `--zx` to the column's width plus clearance and
`destroyBubbles` puts it back to 18px; `#zoomctl` reads it.

**Sizes are computed, not fixed.** `bubSize` divides the usable height by the
number of levels, clamped to 112–170px, so a fifth bubble does not push the
last one off the bottom. `BUB_LBL` is the space held under each circle for
its caption and went from 52 to 60 when the caption grew the group chip —
a chip is 24px and at 52 it reached within a pixel of the next circle down.
Measured at 1050px with four levels: circles at 74, 298, 522 and 746, the
last caption ending at 966, the zoom buttons from 968.

**They are built one at a time, after the main map.** Each bubble is a whole
basemap instance — its own WebGL context, vector tiles, relief, plate and
glyphs — and `setPins` runs every time the stack of jurisdictions grows. A
place arrives one level at a time, so the bubble set changed four or five
times per search and each change tore down every instance and built a new
one: twenty maps for one town, all queueing for tiles ahead of the map the
reader is waiting for. The main map had begun loading slowly or not at all.
`schedBubbles` holds the repaint until the stack stops changing (380ms),
`whenMapQuiet` waits for the main map's `idle` before the first instance
(with a 4.5s fallback, because a source that errors never fires it), and
each instance waits for the one before it to go idle. They draw at
`pixelRatio: 1`. A build carries a sequence number so a newer one orphans
whatever is still arriving. The deep bubble is made on the first hover, not
during the load.

**The ring is in the deep bubble, and the level bubbles carry the orb
alone.** A ring around an orb in a 156px circle draws two circles for one
office and says the same thing twice; in the deep bubble it is wanted,
because that is the circle a click is aimed in and there the ring says which
of five offices in one block the click would take. So `bubAddPins` takes
`host` (the circle the aiming mark is drawn in) and `hl`, and only the deep
bubble is given either. `hl` adds two layers filtered to the hovered id:
`bpins-hl`, a circle under the orbs, and `bpins-hc`, the same orb drawn over
the top at a larger size, so what brightens is the icon itself rather than
something beside it. `setHov` sets the filter on those and on `bpins-hlab`,
which forces the hovered marker's name on over the labels MapLibre dropped
around it.

**A click where markers overlap zooms.** Rather than guessing which of five
offices in one block was meant, a click with more than one feature under the
pointer eases in 1.6 zoom levels; once they are apart a click is a choice.
Markers recorded at the same coordinate never separate, so there the
best-ranked one opens instead of zooming for ever.

**A bubble click does not move the panel.** `openPin` used to call
`openJuris` for a marker from a level above the open one, which threw the
searched municipality away and restarted the walkthrough against the county
or the state. There is nothing to choose between levels any more — a place
is searched once and the levels above come with it — so the panel stays and
the office opens on its own page.

**The markers are the map's markers.** Same orb images, by the main map's own
ids (`orb-<basemap>-<level>-<state>`), registered per instance because images
belong to an instance; `bubAddImages` adds only the basemap in use, and
`pickBase` adds the new one, on the expanded row as well as the column.
`bubPick` ranks the features under the pointer the way the main map does —
law-reachable office, other office, building.

Two traps. A MapLibre instance created inside a `display:none` container
measures 0×0 and draws nothing, and resizing it later does not recover the
tiles it never requested — the deep bubble is laid out from the start and
hidden with opacity. And `pickBase` has to call `set` on every bubble, or they
keep the basemap they were born with.

**Adding the international level.** Nothing in the bubble code names a level:
they are built from whatever is on `STACK` that has markers, so an
international entry with its offices gets a bubble on the same terms, and the
clustering is what makes it readable (the UN in New York, the WHO in Geneva
and the ICC in The Hague are three groups, not one view of the Atlantic).
Give that entry `levelName: 'International'` and it is captioned by that
rather than by position — **and set `levelName` on the other entries too if
you insert it at the top of the stack**, because the fallback caption is
`LEVELN` indexed from the country at 0, and prepending shifts every other
level's name by one.

### Tried and removed

**A hierarchy diagram on the map.** Four branches with every office type under
them, bottom left, lit in step with the panel. Removed as not worth the space.
What it was for — telling a reader that Members, Committees and Chambers are
one branch and the Head of Government another — is now the `howGovWorks()`
writeup at the top of Who to Contact, which says it in three paragraphs and
folds away.

Both are in the history if they are wanted back: see the commit that added
them and the one after it.

---

## 15. What distinguishes one office from another

The classifier works from a title and a Wikidata class, which is enough to
say what *kind* of office something is and nothing at all about which one it
is: a county's children-and-families commission and its board of supervisors came out with
the same paragraph under both. There is no way to write that difference
without inventing it.

The queries now select **`?itemDescription`** — the label service already
produces it wherever `?item` is bound, so it costs nothing — and each office
carries `desc`. It appears under the office's name in the list, and on the
office's own page it sits on the title line as `.nmd` rather than in a block
of its own. It was a block, set off with a rule, which gave a line like
a one-line description naming the commission's county, state and
country the weight of a section and pushed the methods under it off the
screen. It is often absent, and is shown only when
present. `CACHE_V` went to `htrt3` because the cached answers predate the
column.

The long description of a *kind* of office stays on the kind's page, where it
is said once, rather than being repeated verbatim under every office of that
kind.

**Back controls are the same shape everywhere**: a `.lpback` link at the top
left of the panel body, reading "‹ Who to Contact" from a kind's page and
"‹ Chambers" from an office's. The old `#mback` button in the panel header is
no longer shown.
