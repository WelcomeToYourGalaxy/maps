# The story played on the Wars, Militaries and Weapons map

`wars_militaries_weapons.html` carries the story *Chain of Command*, which plays on the map when
**Play the story** (top of the left panel) is pressed. It explains how the world's armed forces are
organised from the top down: the rules written for all states, the alliances, the national governments
that command and pay, and the commands, bases and units that carry out their orders.

## Files

| File | What it is |
|---|---|
| `story_text.py` | All the text: parts, chapters, slides, organisations, glossary, the About page. Edit this to change the writing. |
| `story.js` | The player: chapter rail, slide box, bottom bar, chapter introductions, outlines, lines and marks on the map, reading aloud. |
| `story.css` | Its styles. |
| `build_story.py` | Checks every reference and folds the three files above into the page between the `STORY` markers. |
| `links.json` | Every link the story uses, written by the build, for checking. |

## After changing anything

    python3 wars-story-src/build_story.py

It can be run any number of times. It also adds two one-line hooks to the page's own script: clicks
on the globe go to the story first, and the wars timeline does not move the camera while the story plays.

## What a slide can put on the map

| Field | Effect |
|---|---|
| `add` | Picks out the listed countries (ISO codes) with a pale wash and an outline. |
| `pins` | Labelled points: `[lng, lat, "label"]`. |
| `arcs` | Dashed lines between two points. The build refuses a line that would cross the Pacific and split the flat map. |
| `pl` | Organisations to ring, by key. |
| `rows` | The map's own layers to switch on for the slide, by row id (for example `spend_usd`, `warheads`, `k_bases`). At most one country shading at a time. |

While the story plays, the map's own layers are switched off and the globe is laid flat; both are
put back when the story closes.

The flat world is drawn once, with the page's stars around it (`flatWorld` and `worldView` in story.js).

## How it is written

- Strictly from the top down: the world's rules, alliances, national governments, commands and bases, units.
  No chapter or slide explains the structure from the bottom up.
- News style: lead with the fact, name the source in the sentence, no staccato runs or closing maxims.
- One paragraph for each introduction and each slide. The build refuses a `<br>` in either.
- The map note (`m`) says only what the lists under it do not; it can be left empty.

## Sourcing

Every figure on a slide comes from a source linked at the foot of that slide. The About page of the
story lists the figures worked out from those sources, what is general knowledge, and what could not
be confirmed.
