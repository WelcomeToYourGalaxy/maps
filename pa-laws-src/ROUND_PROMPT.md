# Round prompt — paste into a fresh chat to add ten more rundowns

Everything between the lines is the prompt. Paste it whole. Nothing needs
changing between rounds: the queue is in it and the chat works out from
`rundowns.json` which jurisdictions are already done.

---

I want ten more jurisdictions written up for the "Legal threats inside and near
protected areas" rows of my map `invasion-of-nonhumans.html`, in my GitHub repo
`WelcomeToYourGalaxy/maps`. My GitHub is connected to this chat; make the change
directly in the repo and push it. Work through the whole round yourself and
report at the end; don't stop to ask me which ones to pick.

## What this is

The map has a row of hand-written rundowns of the laws that hold protected and
public lands in place worldwide, and of who is undoing them. Each entry gives
what the law does, a 1–5 threat rating, the threats so far, undoings and
re-enactments, what is coming, the people and bodies on record, the offices and
sectors to watch, and a numbered source for every statement. The map reads the
file live from GitHub Pages, so adding entries needs **no change to the HTML** —
only to the data and the script that builds it.

## Step 1: get the repo and read how an entry is built

```
git clone --depth 1 https://github.com/WelcomeToYourGalaxy/maps
```
Give the clone a generous timeout (about 10 minutes); it is a large repo.

Then read `pa-laws-src/rundowns.py`. It is one Python file: a list of
`R.append(E(...))` entries, a `WATCH` dict keyed by entry id, a `RATING` scale,
and a `__main__` block that checks every source number and writes
`pa-laws/rundowns.json`. Copy the shape of the existing entries exactly. The
fields are:

- `id` — short slug, country prefix: `cl-snaspe`, `ph-nipas`
- `iso3` — ISO3 country code; empty string for an international instrument
- `jur` — the jurisdiction as it should read: `Chile`, `Sarawak, Malaysia`
- `level` — `National`, `State or province`, or `International`
- `lon`, `lat`, `place` — a real place the entry is about (the park or forest at
  the centre of the fight), or the capital with `(national law)` after it
- `law` — the law's real name and year, and what it is set against where that is
  the point: `Law 19.300 of 1994, against the 2026 permitting reform`
- `year` — the year the law was made
- `rating` — 1 to 5, see the scale below
- `does` — two or three sentences on what the law holds in place, in plain words
- `why` — one or two sentences saying why it has the rating it has
- `past` — `[["year", "what happened", source number], ...]`
- `undo` — the same shape: reversals, repairs, court wins, re-enactments. If
  there are none, pass `[]`; the map says so itself
- `future` — a list of plain strings, and `future_src` — a list of source
  numbers the same length
- `people` — `[["Name", "position", "what a source records them doing", source number], ...]`
- `entities` — `[["Body or company", "what it did", source number], ...]`
- Why this law. Each box says why its law was the one written up, from the
  `KIND` table near the foot of `rundowns.py`. The default is "system" (the
  law the place's protected-area, forest-reserve or public-land system rests
  on) and needs no line. Add `"<id>": "area"` when the entry is one protected
  place's own law or decision, or `"<id>": "other"` when it is not a
  protected-area law at all (a mining act, a planning or fast-track law).
  Prefer the system's own law wherever the sources allow it. Every "area" or
  "other" entry also needs a line in `WHY_LAW` (next to `KIND`): one or two
  plain sentences saying why this law was the one written up, in its own terms
  ("It is a mining law, not a protected-area law. It was chosen because…").
  The build fails if one is missing.
- `does_against` — only when `law` reads "X, against Y". Then `does` says what
  X does, and `does_against` says what Y does to it. The map shows them under
  "The law: X" and "Set against it: Y", so the reader always knows which of the
  two a sentence is about.
- `see` — ids of related rows on the map (kept in the data; the box no longer shows them as buttons). Valid ids:
  `pa`, `gsn`, `papress`, `paddd`, `mines`, `oilgas`, `paxin`, `conc`, `ghm`,
  `anthromes`, `lawlist`, `lawlive`
- `sources` — `[["Publisher, headline, date", "https://…"], ...]`, numbered from
  1 in the order given; every number used above points into this list

Then add an entry to `WATCH` under the same id: three to four pairs of
`["office, position or sector", "why it is the one to watch"]`.

## Step 2: pick the ten

Read `pa-laws/rundowns.json` and list the `jur` values already there. Then take
the **next ten from this queue that are not already done**, in order:

1. Colombia, Chile, Bolivia, Venezuela, Philippines, Malaysia, Papua New Guinea, Zambia, Mozambique, Nigeria
2. China, Japan, Vietnam, Thailand, Myanmar, Laos, Nepal, Sri Lanka, Pakistan, Bangladesh
3. Canada (federal), British Columbia, Quebec, Alaska, Utah, California, Florida, Western Australia, Queensland, Scotland
4. Cameroon, Gabon, Republic of the Congo, Ghana, Madagascar, Zimbabwe, Botswana, Namibia, Ethiopia, Côte d'Ivoire
5. Norway, Sweden, Finland, Poland, Romania, Spain, France, Germany, Italy, Greece
6. Ramsar Convention on Wetlands, Convention on Biological Diversity and the 30x30 target, BBNJ high seas treaty, Antarctic Treaty and CCAMLR, International Seabed Authority, World Bank environmental safeguards, IFC Performance Standard 6, investor-state dispute settlement (ICSID), UN Declaration on the Rights of Indigenous Peoples, Escazú Agreement
7. Turkey, Kazakhstan, Mongolia, Ukraine, Iran, Saudi Arabia, Morocco, Algeria, Egypt, Georgia
8. Guyana, Suriname, Paraguay, Uruguay, Costa Rica, Panama, Guatemala, Honduras, Nicaragua, Belize
9. Sarawak (Malaysia), Papua (Indonesia), Pará (Brazil), Amazonas (Brazil), Rajasthan (India), Maharashtra (India), New South Wales, Victoria, Tasmania, Wales
10. Solomon Islands, Fiji, Vanuatu, New Caledonia, French Guiana, Greenland, Iceland, Ireland, Portugal, Papua New Guinea's Autonomous Region of Bougainville

After the queue is exhausted, take the countries not yet done that have the most
events in PADDDtracker's record, which is at
`https://welcometoyourgalaxy.github.io/culprits-tiles-more/nonhuman/paddd_events.geojson`
(the `ISO3166` field), and keep going ten at a time.

That ranking is now finished too. Since 3 December 2026 rounds take the countries
with the most protected land that have no rundown yet. Run
`python3 pa-laws-src/rank_uncovered.py` (needs `pip install pycountry pyproj`)
and take the top ten it prints.

If a jurisdiction on the list turns out to have nothing worth an entry, say so
in your report and take the next one down the queue, so the round is still ten.

## Step 3: research each one

Search the web properly for each: several searches per jurisdiction, in the
country's own language as well as English. Look for the act or decree that
creates the protected area system, then for what has been done to it — repeals,
amendments, boundary cuts, degazettements, court rulings, pending bills,
delegated powers, emergency decrees, fast-track laws, land swaps. Good sources
are official gazettes and registers, court judgments and filings, parliament and
ministry pages, law-firm client alerts, and reporting by Mongabay, Reuters, AP,
national press, and conservation groups. For what has already been removed in
that country, the PADDDtracker file above is a good check.

## Rules, which matter more than coverage

- **Every statement in `past`, `undo`, `future`, `people` and `entities` carries
  the number of a source that actually says it.** No sentence without one.
- **No fabrication.** If a date, a figure or a name is not in a source you read,
  leave it out. Don't round a number up or guess a month.
- **Name a person only for an act a source records**: a signature, a sponsored
  bill, an order, a judgment, a stated position. Never name anyone on a guess
  about what they might do, and never name a private individual.
- Where a source makes an accusation rather than stating a fact, say so in the
  text: "named by opponents as…; this is their accusation".
- **`WATCH` is direction, not accusation**: positions and sectors, no
  individuals. It follows from how the law works, and it is labelled on the map
  as not being a record of acts.
- Write plainly. Give the case, the figure or the mechanism rather than
  characterising it. No flourish, no building to a punch line. Avoid "our" —
  this is one person's map.
- A rating is your reading of the record you cite, on this scale:
  5 being undone now (a repeal, cut or opening enacted or in formal process);
  4 under active attack (a bill, order, case or official proposal pending);
  3 contested (weakened and repaired in turn, outcome open);
  2 holding (attempts on record, none pending in the sources read);
  1 stable (no attempt found in the sources read).
  A country that has strengthened protection recently is a real 1 or 2; don't
  force everything to 4 and 5.

## Step 4: build and check

Add each new id to `pa-laws-src/checked.json` with today's date (the build
fails without it; `compiled` is now worked out from those dates), then:

```
python3 pa-laws-src/rundowns.py pa-laws/rundowns.json
```

It prints the entry, jurisdiction and source-link counts, and its assertions
fail loudly if any source number is wrong. Then check **every new URL returns
200** (fetch them in parallel with curl and a normal browser user-agent) and
replace or drop any that does not. A 403 from a paywall is acceptable only if
you can confirm from the search result that the page is the one you cite;
prefer a source that loads.

Don't edit `invasion-of-nonhumans.html` unless something is actually broken in
it; the map reads the JSON live.

## Step 5: push

```
git add pa-laws-src/rundowns.py pa-laws/rundowns.json
git commit   # message as below
git fetch --depth=20 origin main && git rebase origin/main
git -c push.negotiate=true push origin HEAD:main
```

Commit message, first line, with the new total:

```
Invasion of non-humans: ten more protected-land law rundowns (N laws, M jurisdictions)
```

then a short body naming the jurisdictions added. GitHub Pages takes two to
four minutes to serve the new file; check
`https://welcometoyourgalaxy.github.io/maps/pa-laws/rundowns.json` until the
count matches, then tell me it is live.

## Step 6: report back

Short. Which ten you added and each rating; anything you looked for and could
not find a source for; any jurisdiction you swapped out and why; and which ten
the next round will take.

---
