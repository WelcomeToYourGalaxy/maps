# Upkeep prompt — keeps the threat rundowns current without being asked

Optional. Nothing runs this on a schedule: the weekly automatic update
(`auto_update.py`) needs no one. These are the steps for re-reading rundowns
by hand, or paste everything between the lines into a chat. It replaces the round-by-round prompt now that
every place has a rundown. `ROUND_PROMPT.md` still holds the entry format and
the writing rules; read it first and follow it for every sentence written here.

---

Do one upkeep run on the "Threat rundowns" row of my map
`invasion-of-nonhumans.html`, in my GitHub repo `WelcomeToYourGalaxy/maps`.
Nobody is watching this run: work through it, push to `main`, and leave the
report in the repo. Don't stop to ask.

## 1. Get set

```
git clone --depth 1 https://github.com/WelcomeToYourGalaxy/maps
python3 -I pa-laws-src/upkeep_queue.py pa-laws 10
```

Read `pa-laws-src/ROUND_PROMPT.md` (fields, rating scale, the rules on sources,
names and plain writing) and `pa-laws/flags.json` (what the monthly job found:
new laws on each country's list, and recent press).

## 2. Re-read ten rundowns

Take the ten entries the script prints, in that order, whether it marks them
DUE or next. For each one:

- Search for what has happened since its `checked` date: the pending bill,
  case, order or project named under "What is coming", the flagged laws and
  press, and anything new about that law. Search in the country's language too.
- Each "What is coming" item whose moment has passed: find what happened and
  move it to `past` (it went ahead) or `undo` (it was stopped or reversed),
  with the source. If no source says, leave the item and list it in the report
  as not confirmed.
- Add new threats, reversals, people and bodies in the same form. Re-rate if
  the record now reads differently, and rewrite `why` to match.
- Check the entry's existing links. Replace a dead one with a source that says
  the same thing; if there is none, remove the sentence it carried.
- Then set that id's date in `pa-laws-src/checked.json` to today, also when
  nothing needed changing. That date is what the map shows as "last checked".

## 3. Add up to three new rundowns

Only where there is a reason on record:

- a law in a flagged entry's `new_laws` that reaches protected or public land
  and is not written up;
- a law, bill or decree that this run's reading shows is now where the fight
  is in a place whose existing rundown is about a different law;
- a place still without a rundown.

A place has at most four rundowns. If a fifth is warranted, it replaces the
one with the lowest rating and oldest news, which is retired (rule 4c).
Give each new id today's date in `checked.json`.

## 4. Retire what is finished

A rundown leaves the map only under one of these, and only with a source:

a. Its law has been repealed, replaced, struck down or has expired, the entry
   has said so for at least 12 months, and the replacement (if any) has its
   own rundown. Until then keep it and rate it 5: a law just undone is the
   news.
b. It is an "area" or "other" entry about one dispute, a final decision is
   recorded in it, and nothing new has been found for 24 months.
c. It is displaced under the four-per-place limit in step 3.

To retire, add the id to `pa-laws-src/retired.json`:
`{"<id>": {"on": "YYYY-MM-DD", "why": "one plain sentence", "source": "https://…"}}`.
Leave the entry itself in `rundowns.py`; the build moves it from the map's
file to `pa-laws/rundowns-archive.json`. Never delete an entry, and never
retire one because it is old or unflagged: an entry that has not been
re-read is labelled by the map with its date, not removed.

## 5. Build, check, push

```
python3 pa-laws-src/rundowns.py pa-laws/rundowns.json
python3 -I pa-laws-src/upkeep_queue.py pa-laws 10
```

Check every new or replaced URL as `ROUND_PROMPT.md` says. Then append the
report to `pa-laws/upkeep-log.md`, newest first: the date; each entry re-read
and what changed (or "no change"); rating changes with old and new value;
entries added; entries retired and why; what could not be confirmed.

```
git add pa-laws-src pa-laws
git commit -m "Protected-land rundowns: upkeep run YYYY-MM-DD (N re-read, A added, R retired)"
git fetch --depth=20 origin main && git rebase origin/main
git -c push.negotiate=true push origin HEAD:main
```

If the push is refused, say so at the top of the final message with the
commit left ready, so the work is not lost.

---
