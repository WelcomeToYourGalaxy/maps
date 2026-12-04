"""Round eighty-three: repairs to what the sources give, kept here so a rebuild of extra.json or places.json carries them.
build_extra.py and build_places.py call these at the end of their build; fix_now.py applies them to the files as they stand.

BATTLE_YEARS: eight battles whose own title carries a year far from the year the source dates them to. Five put a battle
hundreds or thousands of years out (the Pig War of 1859 in 2016, the siege of Chittorgarh of 1303 in 2018, the Grozny raid of
2004 in 2023, the battle of Kyiv of 1918 in 1923, the actions at the Bluff of 1916 in the year 2), and three take the last year
of a siege for its only year. The title is the more reliable of the two, so the years follow it.

RECORD_END_BEFORE_START: a record whose end year falls before its start cannot be drawn at all, because no year satisfies both,
so these seventeen forts, bases, squadrons and regiments were invisible. In fourteen the disbanding date belongs to an earlier
unit of the same name (the XVIII Airborne Corps raised in 1951 carries the 1945 disbanding of the corps of the Second World
War). The end year is dropped and the record runs from its start, which is the reading the lineage supports.
Note for the three structures: Burrough Hill is an Iron Age fort, so its 500 and 400 are almost certainly BCE in the source.
Only the ordering is repaired here; the era is left as the source gives it."""

BATTLE_YEARS = {
 "Actions of the Bluff, 1916": (1916, 1916),
 # round eighty-four: both are actions of the Battle of the Somme and were dated to the day of the month, 13 and 27
 "Hawthorn Ridge Redoubt": (1916, 1916),
 "Capture of Stuff Redoubt": (1916, 1916),
 "Battle of Thessalonica (995)": (995, 995),
 "Siege of Thessalonica (1422–1430)": (1422, 1430),
 "Siege of Stralsund (1711–1715)": (1711, 1715),
 "Battle of Kiev (1918)": (1918, 1918),
 "Pig War (1859)": (1859, 1859),
 "Siege of Chittorgarh (1303)": (1303, 1303),
 "2004 Grozny raid": (2004, 2004),
}

BCE_TITLE = __import__("re").compile(r"\((\d{1,4})(?:\s*[–-]\s*(\d{1,4}))?\s*BC\)")

def fix_battles_bce(rows, wars, name=lambda r: r[4], years=lambda r: (r[2], r[3]), setyears=None):
    """Round eighty-four. Some battles before the Common Era are stored with positive years, so the Second Punic War turns up in
    the 200s CE and Alexander's sieges in the 300s. Two signs catch them, and nothing else is touched:
      - the battle's own title gives its year as BC, as in "Siege of Rhodes (305-304 BC)";
      - every war the battle is listed under ended before year 1, and negating the battle's year puts it inside that war.
    wars: {war name: (y0, y1)}. Returns how many were changed."""
    n = 0
    for r in rows:
        y0, y1 = years(r)
        if y0 is None or y0 <= 0: continue
        m = BCE_TITLE.search(name(r))
        if m:
            a = -int(m.group(1)); b = -int(m.group(2)) if m.group(2) else a
            setyears(r, a, b); n += 1; continue
        ws = [w for w in (r[5] or "").split(";") if w.strip()]
        ws = [wars[w.strip()] for w in ws if w.strip() in wars]
        if ws and all(w[1] < 0 for w in ws) and any(w[0] - 3 <= -y0 <= w[1] + 3 for w in ws):
            setyears(r, -y0, -(y1 if y1 is not None else y0)); n += 1
    return n

def fix_battles(rows, name=lambda r: r[4], setyears=None):
    """rows: the list of battles; setyears(row, y0, y1) writes the years. Returns how many were changed."""
    n = 0
    for r in rows:
        y = BATTLE_YEARS.get(name(r))
        if y: setyears(r, y[0], y[1]); n += 1
    return n

def fix_record_ends(rec):
    """rec: the list of records [cat, lng, lat, y0, y1, name, line, link]. Drops an end year that falls before the start."""
    n = 0
    for r in rec:
        if r[3] is not None and r[4] is not None and r[4] < r[3]:
            r[6] = (r[6] + "; the source's end year of %d falls before its start, so it is left open here" % r[4]).lstrip("; ")
            r[4] = None; n += 1
    return n
