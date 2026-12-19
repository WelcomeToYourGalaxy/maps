"""Build the data payload for the prison-industry map from Worth Rises' published data.json.
Every record is kept. Dots are spread evenly inside each company's headquarters state or country,
because the database records headquarters only to state (U.S.) or country (elsewhere)."""
import json, math, random, re, sys
from shapely.geometry import shape, Point, box
from shapely.ops import unary_union
from shapely.prepared import prep


WR, GEO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
R = json.load(open(WR + '/records.json'))
ADDR = json.load(open('/home/claude/addr/addresses.json'))
ADDR = {k: v for k, v in ADDR.items() if 'x' in v}
B = json.load(open('/tmp/b.geojson'))

# --- US states from us-atlas (TopoJSON) ---
def topo_to_geo(path, obj):
    t = json.load(open(path))
    sc, tr = t['transform']['scale'], t['transform']['translate']
    arcs = []
    for a in t['arcs']:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy
            pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(pts)
    def ring(ix):
        out = []
        for i in ix:
            seg = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(seg if not out else seg[1:])
        return out
    feats = []
    for g in t['objects'][obj]['geometries']:
        if g['type'] == 'Polygon':
            geom = {'type': 'Polygon', 'coordinates': [ring(r) for r in g['arcs']]}
        else:
            geom = {'type': 'MultiPolygon', 'coordinates': [[ring(r) for r in p] for p in g['arcs']]}
        feats.append({'type': 'Feature', 'properties': {'name': g['properties']['name']}, 'geometry': geom})
    return feats

STATES = topo_to_geo(GEO + '/package/states-10m.json', 'states')
SHAPE = {f['properties']['name']: shape(f['geometry']).buffer(0) for f in STATES}
CNAME = {f['properties']['name']: f['properties']['iso3'] for f in B['features']}
CSHAPE = {}
for f in B['features']:
    CSHAPE[f['properties']['iso3']] = shape(f['geometry']).buffer(0)

FIX = {'UK': 'United Kingdom', 'Washington, D.C.': 'District of Columbia', 'ON': 'Canada', 'BC': 'Canada', 'Vancouver, Canada': 'Canada',
       'New Zeland': 'New Zealand', 'MY': 'Malaysia', 'UAE': 'United Arab Emirates', 'Bavaria': 'Germany', 'Beijing': 'China',
       'England': 'United Kingdom', 'Czech Republic': 'Czechia', 'Hong Kong': 'Hong Kong S.A.R.'}

def region_of(r):
    s = r['state']
    if not s: return None
    s = FIX.get(s, s)
    return s

# --- even spread inside a shape: jittered hex grid, spacing found by bisection ---
def spread(geom, n, seed):
    if n == 0: return []
    rnd = random.Random(seed)
    lat0 = geom.centroid.y
    k = math.cos(math.radians(lat0))
    minx, miny, maxx, maxy = geom.bounds
    pg = prep(geom)
    def grid(s):
        pts = []
        dy = s * math.sqrt(3) / 2
        row = 0
        y = miny + dy / 2
        while y < maxy:
            off = (s / 2 if row % 2 else 0) / k
            x = minx + off + s / (2 * k)
            while x < maxx:
                if pg.contains(Point(x, y)): pts.append((x, y))
                x += s / k
            y += dy; row += 1
        return pts
    area_s = math.sqrt(geom.area * k / max(n, 1))
    lo, hi = area_s * 0.15, area_s * 3
    best = None
    for _ in range(40):
        mid = (lo + hi) / 2
        g = grid(mid)
        if len(g) >= n:
            best = (mid, g); lo = mid
        else:
            hi = mid
    if best is None:
        c = geom.representative_point(); return [(c.x, c.y)] * n
    s, g = best
    # thin evenly to exactly n
    if len(g) > n:
        step = len(g) / n
        g = [g[int(i * step)] for i in range(n)]
    out = []
    for (x, y) in g:
        for _ in range(6):
            jx = x + (rnd.random() - .5) * s * .45 / k
            jy = y + (rnd.random() - .5) * s * .45
            if pg.contains(Point(jx, jy)): x, y = jx, jy; break
        out.append((round(x, 4), round(y, 4)))
    rnd.shuffle(out)
    return out

# Canada and other very large countries: keep dots in the populated south, not the Arctic
CLIP = {'CAN': box(-130, 42, -52, 54), 'CHN': box(97, 20, 125, 42), 'AUS': box(113, -39, 154, -26)}

groups = {}
for r in R:
    if r['id'] in ADDR: continue
    groups.setdefault(region_of(r), []).append(r)

POS = {}
REG = {}  # region name -> {kind, key, n}
for rid, a in ADDR.items():
    POS[rid] = (round(a['x'], 5), round(a['y'], 5))
for reg, rs in sorted(groups.items(), key=lambda x: str(x[0])):
    rs.sort(key=lambda r: r['id'])
    if reg is None:
        # headquarters not recorded: a labelled block in the Atlantic
        n = len(rs); cols = 9
        for i, r in enumerate(rs):
            POS[r['id']] = (round(-63 + (i % cols) * 0.9, 3), round(31.5 - (i // cols) * 0.8, 3))
        REG['Not recorded'] = {'k': 'none', 'n': n}
        continue
    if reg in SHAPE:
        geom = SHAPE[reg]; kind = 'state'
    elif reg in CNAME:
        iso = CNAME[reg]; geom = CSHAPE[iso]; kind = 'country'
        if iso in CLIP: geom = geom.intersection(CLIP[iso])
        if iso == 'FRA': geom = geom.intersection(box(-5, 41, 10, 52))
        if iso == 'NLD': geom = geom.intersection(box(3, 50, 8, 54))
        if iso == 'NZL': geom = geom.intersection(box(165, -48, 179, -34))
        if iso == 'CHL': geom = geom.intersection(box(-76, -40, -66, -30))
    else:
        raise SystemExit('no shape for ' + reg)
    if geom.geom_type == 'MultiPolygon':
        # spread across the parts, weighted by area, but keep tiny islands out
        parts = sorted(geom.geoms, key=lambda g: -g.area)
        big = [p for p in parts if p.area > parts[0].area * 0.04] or parts[:1]
        geom = unary_union(big)
    pts = spread(geom, len(rs), hash(reg) & 0xffff)
    for r, p in zip(rs, pts):
        POS[r['id']] = p
    REG[reg] = {'k': kind, 'iso': CNAME.get(reg), 'n': len(rs)}
for r in R:
    reg = region_of(r)
    if r['id'] in ADDR and reg and reg not in REG:
        REG[reg] = {'k': 'state' if reg in SHAPE else 'country', 'iso': CNAME.get(reg), 'n': 0}
for reg in REG: REG[reg]['n'] = sum(1 for r in R if (region_of(r) or 'Not recorded') == reg)

# --- compact records ---
SECTORS = ['Equipment', 'Architecture & Construction', 'Data & Information Systems', 'Programs & Labor', 'Healthcare',
           'Food & Commissary', 'Investors', 'Personnel', 'Operations & Management', 'Transportation',
           'Community Corrections', 'Telecom', 'Financial Services', 'Other']
TIERS = ['Tier 1a (Publicly Traded - Targeted Exposure)', 'Tier 1b (Publicly Traded - Other Exposure)',
         'Tier 2 (Investment Firm-Owned)', 'Tier 3 (Large Privately-Owned)', 'Tier 4 (Small Privately-Owned)']
SUBS = sorted({s for r in R for s in (r['subsectors'] or [])})
IDX = {r['id']: i for i, r in enumerate(R)}
NAME_IDX = {}
for i, r in enumerate(R):
    NAME_IDX.setdefault(r['name'].strip().lower(), i)

def num(s):
    if s in (None, ''): return None
    s = re.sub(r'[^0-9.\-]', '', str(s))
    try: return float(s)
    except ValueError: return None

def refs(ids, names):
    ids = ids or []; names = names or []
    out = []
    for j, nm in enumerate(names):
        rid = ids[j] if j < len(ids) else None
        out.append([IDX.get(rid, -1), nm])
    # ids without a name
    for rid in ids[len(names):]:
        if rid in IDX: out.append([IDX[rid], R[IDX[rid]]['name']])
    return out

def src(v):
    if not v: return ''
    v = str(v).strip()
    m = re.match(r'^See (.+)$', v)
    if m and m.group(1).strip().lower() in NAME_IDX:
        return {'see': NAME_IDX[m.group(1).strip().lower()], 't': v}
    return v

recs = []
for r in R:
    lng, lat = POS[r['id']]
    reg = region_of(r)
    recs.append({
        'i': r['id'], 'n': r['name'].strip(), 'x': lng, 'y': lat,
        'r': reg or '', 'hq': (r['state'] or '').strip(), 'sec': [SECTORS.index(s) for s in (r['sector'] or [])],
        'sub': [SUBS.index(s) for s in (r['subsectors'] or [])],
        'h': r['harm'] or 0, 'hs': [r['salience'], r['responsibility'], r['responsiveness']] if r['salience'] else None,
        'dv': 1 if r['divest'] else 0, 'lb': 1 if r['labor'] else 0, 'dt': 1 if r['detention'] else 0,
        'ac': 1 if r['active'] else 0, 't': TIERS.index(r['exposure']),
        'fy': r['founded'] or '', 'aq': r['acquired'] or '', 'em': num(r['employees']),
        'rv': num(r['revenues']), 'ry': r['fiscalYear'] or '', 'ro': 1 if r['revenueOnly'] else 0,
        'ex': r['executive'] or '', 'ps': r['political'], 'no': r['notes'] or '', 'w': r['website'] or '',
        'tk': r['ticker'] or '',
        'pa': refs(r['parentRec'], r['parent']), 'ch': refs(r['childRec'], r['childNames']),
        'iv': refs(r['investorRec'], r['investorNames']), 'ow': r['owner'] or '',
        'ad': (lambda a: [a['a'] or '', (a.get('city') or '').title() if (a.get('city') or '').isupper() else a.get('city') or '', a['st'], a['zip'], a['src'], a.get('url') or a.get('note') or '', a['prec']] if a else None)(ADDR.get(r['id'])),
        'sc': src(r['corrections']), 'sd': src(r['detentionSource']), 'sl': src(r['laborSource']),
        'sf': src(r['financials']), 'so': src(r['otherSource']),
    })
# drop empty keys to save space
for d in recs:
    for k in list(d):
        if d[k] in ('', None, [], 0) and k not in ('x', 'y', 'h', 't', 'ac', 'sec'): del d[k]

usgeo = {'type': 'FeatureCollection', 'features': [
    {'type': 'Feature', 'properties': {'name': f['properties']['name']},
     'geometry': json.loads(json.dumps(shape(f['geometry']).simplify(0.01).__geo_interface__, default=list))}
    for f in STATES]}

def rnd(o):
    if isinstance(o, float): return round(o, 3)
    if isinstance(o, (list, tuple)): return [rnd(x) for x in o]
    if isinstance(o, dict): return {k: rnd(v) for k, v in o.items()}
    return o

json.dump({'R': recs, 'SECT': SECTORS, 'SUBS': SUBS, 'TIERS': TIERS, 'REG': REG, 'US': rnd(usgeo)},
          open(OUT, 'w'), separators=(',', ':'))
print(len(recs), 'records;', len(REG), 'regions')
