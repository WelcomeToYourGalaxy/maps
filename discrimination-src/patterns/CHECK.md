# Fact-check brief for pattern layers

You are checking "pattern layers" for a public map of hate violence. You did not write them. The owner's rule: never publish anything a source does not support. Read /home/claude/work/patterns/BRIEF.md first for the format and the three levels (confirmed, one source's claim, unproven).

For each pattern in your file:
1. Open every URL in `timeline[].source_url`, `places[].source_url` and `confirmed_by[].url` (WebFetch). Note any that will not open; remove an item whose only source will not open and that no other opened source supports.
2. Check every figure, name, date and claim in `summary`, each country's `note`, each `links[].label` and `years`, each place's `note`, and each timeline `event` against what the sources say. Correct numbers and dates; reword overstated claims to what the source supports; delete claims no opened source supports.
3. Make sure nothing that is only one source's word appears as fact in `summary`, `note`, `links`, `places` or `timeline`. Move it to `claims_per_author` worded as "[Author] says ...", with `status` saying what records confirm or contradict.
4. Check people are named only if convicted, charged, designated or public figures; acquittals and denials are stated where relevant.
5. No manifesto or extremist material is linked or quoted.
6. Check quotations are word for word, under 15 words, at most one per source.
7. Check `a` and `b` are [longitude, latitude] on the named cities (or country centres when the city is null), and places' lat/lon fall on the named place.
8. Check the `hook` is true and not exaggerated.
9. If a whole pattern cannot be supported, set `"remove": true` with the reason in `"check_note"`.

Add `"check_note"` to every pattern: a few plain sentences on what you changed. Keep the same JSON shape. Plain, short English. Do not use the words "brief", "I", or "sources opened" in any text field. Use at most 10 web searches; rely on WebFetch of the cited URLs. Write the corrected object `{"patterns": [...]}` to the output path you are given, early and as you go.
