"""Patterns counted from the Hate Violence Map's own point layers.
Usage: python3 build_computed_patterns.py <discrimination_data folder> <bounds.json> <output json>
Writes {"patterns": [overlap, peaks]} in the pattern-layer format."""
import json, re, sys, collections
DD, BF, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
B = json.load(open(BF)); NAME = {f['properties']['iso3']: f['properties']['name'] for f in B['features']}
SHAPE = {f['properties']['iso3']: f['geometry'] for f in B['features']}
def polys(g): return [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
def pip(poly, x, y):
    inside = False
    for ring in poly:
        hit = False
        for i in range(len(ring)):
            x1, y1 = ring[i]; x2, y2 = ring[i - 1]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: hit = not hit
        if hit: inside = not inside
    return inside
BB = {}
for k, g in SHAPE.items():
    xs = [p[0] for P in polys(g) for r in P for p in r]; ys = [p[1] for P in polys(g) for r in P for p in r]
    BB[k] = (min(xs), min(ys), max(xs), max(ys))
def iso_at(lat, lon):
    for k, (x0, y0, x1, y1) in BB.items():
        if x0 <= lon <= x1 and y0 <= lat <= y1 and any(pip(P, lon, lat) for P in polys(SHAPE[k])): return k
def year(v):
    m = re.search(r'\b(1[0-9]{3}|20[0-9]{2})\b', str(v or '')); return int(m.group(1)) if m else None
LAY = {'xenowatch.json': 'Attacks on foreigners in South Africa', 'iom_missing_migrants.json': 'Migrants killed by violence', 'wd_nazi_euthanasia_sites.json': 'Nazi killings of disabled people',
       'wikidata_attacks.json': 'Hate crimes and attacks (Wikidata)', 'germany_right_wing_violence_2025.json': 'Right-wing violence in Germany', 'canada_hate_crime_cma.json': 'Hate crimes in Canadian cities',
       'fatal_encounters.json': 'Deaths in US police encounters', 'lynchings.json': 'US lynchings', 'wd_camps_and_ghettos.json': 'Camps and ghettos', 'wd_massacres_1933_1945.json': 'Massacres of 1933–1945',
       'wd_genocides.json': 'Genocides', 'xinjiang_camps.json': 'Xinjiang camps', 'wapo_police_shootings.json': 'US police shootings', 'wikidata_massacres_persecution.json': 'Massacres, pogroms and persecution',
       'wikidata_caste_violence.json': 'Caste violence', 'genocide_estimates_1900_2005.json': 'Estimated genocide 1900–2005', 'ucdp_ethnic_conflict_events.json': 'Battles in wars for discriminated ethnic groups'}
per = collections.defaultdict(lambda: collections.defaultdict(int)); dec = collections.defaultdict(lambda: collections.defaultdict(int)); gdec = collections.defaultdict(int)
for f, lab in LAY.items():
    D = json.load(open(DD + '/' + f))
    if f.startswith('ucdp'): recs = [{'lat': r[1], 'lon': r[2], 'date': r[3], 'country_iso3': r[11]} for r in D['rows']]
    elif 'rows' in D: recs = [dict(zip(D['columns'], r)) for r in D['rows']]
    else: recs = D['records']
    for r in recs:
        lat, lon, iso = r.get('lat'), r.get('lon'), r.get('country_iso3')
        if (not iso or iso not in SHAPE) and lat is not None: iso = iso_at(lat, lon)
        if not iso: continue
        per[iso][lab] += 1
        y = year(r.get('year') or r.get('date') or r.get('start'))
        if y and 1700 <= y <= 2026: d = y // 10 * 10; dec[iso][d] += 1; gdec[d] += 1
NL = len(LAY)
cs = []
for iso, m in per.items():
    n = len(m); role = '5 or more kinds' if n >= 5 else '3 or 4 kinds' if n >= 3 else '2 kinds' if n == 2 else '1 kind'
    cs.append({'iso3': iso, 'role': role, 'note': f"{n} of this map's {NL} point layers have records here. " + '; '.join(f'{k}: {v:,}' for k, v in sorted(m.items(), key=lambda x: -x[1])) + '.'})
cs.sort(key=lambda c: -len(per[c['iso3']]))
top = [NAME.get(c['iso3'], c['iso3']) for c in cs[:8]]
A = {'id': 'overlap', 'title': 'Where different kinds of hate violence pile up', 'hook': 'Which countries turn up in the most different kinds of hate violence on this map?', 'kind': 'wave',
     'summary': f"This pattern counts, for every country, how many of the map's {NL} point layers of hate violence have at least one record there: camps, massacres, genocides, lynchings, police killings, battles in wars for discriminated groups, attacks on migrants, hate crimes and the rest. Where many kinds overlap, several forms of violence against groups have been documented side by side. The countries with the most kinds are {', '.join(top)}. This counts what the map's sources record, not how much violence happened: countries whose police, courts, researchers and Wikidata editors record more show more.",
     'countries': cs, 'places': [], 'links': [], 'timeline': [], 'confirmed_by': [{'title': "Counted from this map's own point layers (each layer lists its source)", 'url': ''}], 'claims_per_author': [],
     'uncertain': ['Many countries record little or nothing, so a low count can mean missing records rather than less violence.', 'Several layers cover only one country (the United States, Germany, South Africa, Canada, India, China), which raises those countries.']}
def era(d): return 'before 1900' if d < 1900 else '1900 to 1945' if d < 1946 else '1946 to 1989' if d < 1990 else '1990 to now'
cs2 = []
for iso, m in dec.items():
    d = max(m, key=lambda k: m[k])
    cs2.append({'iso3': iso, 'role': 'peak ' + era(d), 'note': f"Most dated records fall in the {d}s. Dated records by decade: " + '; '.join(f'{k}s: {v:,}' for k, v in sorted(m.items())) + '.'})
eu = ['POL', 'DEU', 'FRA', 'ITA', 'NLD', 'BEL', 'CZE', 'HUN', 'UKR', 'BLR', 'LTU', 'LVA', 'AUT', 'GRC', 'SRB', 'HRV', 'ROU', 'GBR', 'ESP', 'NOR', 'DNK', 'SWE', 'RUS']
rl = {c['iso3']: c['role'] for c in cs2}
late = [NAME[i] for i in eu if rl.get(i) == 'peak 1990 to now']; war = sum(1 for i in eu if rl.get(i) == 'peak 1900 to 1945')
tl = [{'year': k, 'event': f"{v:,} dated records in the {k}s across the map's point layers.", 'source_url': ''} for k, v in sorted(gdec.items()) if v >= 20]
P = {'id': 'peaks', 'title': "When each country's recorded hate violence peaked", 'hook': 'Is hate violence rising, or are we just recording more of it?', 'kind': 'wave',
     'summary': f"For every country, this pattern finds the decade with the most dated records across the map's point layers, and colours the country by its era: before 1900, 1900 to 1945, 1946 to 1989, or 1990 to now. {war} of {len(eu)} European countries peak in 1900 to 1945, with the camps and massacres of the Second World War" + (f"; {', '.join(late)} peak after 1990" if late else '') + ". Most countries outside Europe peak after 1990. That later peak partly reflects real events and partly that recent violence is recorded far more completely, by police statistics, newspapers, researchers and the internet. Read it as a map of when violence was documented, not a measure of when it was worst.",
     'countries': cs2, 'places': [], 'links': [], 'timeline': tl, 'confirmed_by': [{'title': "Counted from this map's own point layers (each layer lists its source)", 'url': ''}], 'claims_per_author': [],
     'uncertain': ['Recording grows sharply after about 2000, so recent decades are overrepresented almost everywhere.', 'Undated records are left out.']}
json.dump({'patterns': [A, P]}, open(OUT, 'w'), ensure_ascii=False)
print(len(cs), len(cs2), top, late)
