"""Gazetteer helpers for re-placing Watched Ground records.
Data (downloaded, not stored in the repo): GeoNames US.txt, cities500.txt, admin2Codes.txt, countryInfo.txt;
US Census 2024 Gazetteer places, county subdivisions, counties."""
import re, math, unicodedata, collections

import os
G = os.environ.get('GEO_DIR', 'geo/')
STATES = {'AL':'Alabama','AK':'Alaska','AZ':'Arizona','AR':'Arkansas','CA':'California','CO':'Colorado','CT':'Connecticut','DE':'Delaware','DC':'District of Columbia','FL':'Florida','GA':'Georgia','HI':'Hawaii','ID':'Idaho','IL':'Illinois','IN':'Indiana','IA':'Iowa','KS':'Kansas','KY':'Kentucky','LA':'Louisiana','ME':'Maine','MD':'Maryland','MA':'Massachusetts','MI':'Michigan','MN':'Minnesota','MS':'Mississippi','MO':'Missouri','MT':'Montana','NE':'Nebraska','NV':'Nevada','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NY':'New York','NC':'North Carolina','ND':'North Dakota','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island','SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VT':'Vermont','VA':'Virginia','WA':'Washington','WV':'West Virginia','WI':'Wisconsin','WY':'Wyoming','PR':'Puerto Rico','GU':'Guam','VI':'Virgin Islands','AS':'American Samoa','MP':'Northern Mariana Islands'}
NAME2ST = {v.lower(): k for k, v in STATES.items()}
NAME2ST.update({'washington d.c.': 'DC', 'washington, d.c.': 'DC', 'd.c.': 'DC', 'us virgin islands': 'VI', 'u.s. virgin islands': 'VI'})

def km(a, b, c, d):
    p = math.pi / 180
    x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(min(1, math.sqrt(x)))

def strip_acc(s):
    return ''.join(ch for ch in unicodedata.normalize('NFKD', s) if not unicodedata.combining(ch))

LSAD = r'(city and borough|consolidated government|unified government|metro government|metropolitan government|urban county|charter township|township|city|town|village|borough|cdp|municipality|plantation|comunidad|zona urbana|municipio)'
def norm(s):
    s = strip_acc(s or '').lower()
    s = re.sub(r'<!\[cdata\[|\]\]>', '', s)
    s = re.sub(r'\(balance\)|\(.*?\)', ' ', s)
    s = s.replace('&', ' and ')
    s = re.sub(r"[’'`]", '', s)
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    s = re.sub(r'\b(saint|st)\b', 'st', s)
    s = re.sub(r'\b(fort|ft)\b', 'ft', s)
    s = re.sub(r'\b(mount|mt)\b', 'mt', s)
    s = re.sub(r'\b(sainte|ste)\b', 'ste', s)
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'^(city|town|village|township|borough|municipality|county) of (the )?', '', s)
    for _ in range(2):
        s = re.sub(r'\s+(of\s+)?' + LSAD + r'$', '', s).strip()
    return s

def norm_county(s):
    s = norm(s)
    s = re.sub(r'\s+(county|parish|borough|census area|city and borough|municipality|municipio)$', '', s)
    return s

class Gaz:
    def __init__(self):
        self.towns = collections.defaultdict(list)   # (st, normname) -> [ (rank, lat, lon, pop, county_fips, label) ]
        self.seat = {}                                 # (st, cfips) -> (lat, lon, name)
        self.cap = {}                                  # st -> (lat, lon, name)
        self.county = {}                               # (st, normcounty) -> cfips
        self.cname = {}                                # (st,cfips) -> name
        self.biggest = {}                              # (st,cfips) -> (pop, lat, lon, name)
        self.inst = collections.defaultdict(list)      # (st, normname) -> universities/schools
        for line in open(G + 'admin2Codes.txt', encoding='utf8'):
            k, n, a, _ = line.rstrip('\n').split('\t')
            if not k.startswith('US.'): continue
            _, st, cf = k.split('.')
            self.county[(st, norm_county(a))] = cf; self.county[(st, norm_county(n))] = cf; self.cname[(st, cf)] = a
        for line in (l for f in ('US', 'PR', 'VI', 'GU', 'AS', 'MP') for l in open(G + f + '.txt', encoding='utf8')):
            p = line.rstrip('\n').split('\t')
            fcl, fc, st, cf = p[6], p[7], p[10], p[11]
            if p[8] != 'US': st, cf = p[8], p[10]
            lat, lon = float(p[4]), float(p[5]); pop = int(p[14] or 0)
            if fcl == 'P' and fc not in ('PPLH', 'PPLQ', 'PPLW', 'PPLCH'):
                rank = {'PPLC': 0, 'PPLA': 1, 'PPLA2': 2, 'PPLA3': 3, 'PPLX': 6}.get(fc, 4)
                names = {norm(p[1]), norm(p[2])}
                for nm in names:
                    if nm: self.towns[(st, nm)].append(('gn', rank, lat, lon, pop, cf, p[1]))
                if fc == 'PPLA2' and (st, cf) not in self.seat: self.seat[(st, cf)] = (lat, lon, p[1])
                if fc in ('PPLA', 'PPLC') and st not in self.cap and fc == 'PPLA': self.cap[st] = (lat, lon, p[1])
                b = self.biggest.get((st, cf))
                if b is None or pop > b[0]: self.biggest[(st, cf)] = (pop, lat, lon, p[1])
            elif fcl == 'S' and fc in ('UNIV', 'SCHC'):
                self.inst[(st, norm(p[1]))].append((lat, lon, p[1]))
        self.cap['DC'] = (38.89511, -77.03637, 'Washington')
        # Census places: incorporated (A) and CDPs (S)
        for i, line in enumerate(open(G + '2024_Gaz_place_national.txt', encoding='utf8')):
            if i == 0: continue
            p = [x.strip() for x in line.split('\t')]
            st, name, fs = p[0], p[3], p[5]
            lat, lon = float(p[10]), float(p[11])
            self.towns[(st, norm(name))].append(('cp', 5 if fs == 'A' else 6, lat, lon, 0, '', name))
        for i, line in enumerate(open(G + '2024_Gaz_cousubs_national.txt', encoding='utf8')):
            if i == 0: continue
            p = [x.strip() for x in line.split('\t')]
            st, geoid, name = p[0], p[1], p[3]
            if re.search(r'\b(CCD|UT|census subarea|unorganized|precinct|district|barrio|county subdivisions not defined)\b', name, re.I): continue
            lat, lon = float(p[9]), float(p[10])
            self.towns[(st, norm(name))].append(('cs', 7, lat, lon, 0, geoid[2:5], name))
        self.cinter = {}
        for i, line in enumerate(open(G + '2024_Gaz_counties_national.txt', encoding='utf8')):
            if i == 0: continue
            p = [x.strip() for x in line.split('\t')]
            self.cinter[(p[0], p[1][2:])] = (float(p[8]), float(p[9]))

    def county_fips(self, st, name):
        return self.county.get((st, norm_county(name)))

    def county_seat(self, st, cf):
        if (st, cf) in self.seat: return self.seat[(st, cf)] + ('seat',)
        b = self.biggest.get((st, cf))
        if b: return (b[1], b[2], b[3], 'largest')
        return None

    def town(self, st, name, cf=None, near=None):
        """Best point for a town name in a state. cf restricts to a county where the source names one."""
        c = self.towns.get((st, norm(name)), [])
        if not c: return None
        if cf:
            seat = self.county_seat(st, cf); ci = self.cinter.get((st, cf))
            ref = (seat[0], seat[1]) if seat else ci
            inside = [x for x in c if x[5] == cf or (x[0] == 'cp' and ref and km(x[2], x[3], ref[0], ref[1]) < 60)]
            if inside: c = inside
            elif ref:
                return None
        # group candidates that describe the same town (within 6 km) and pick the best cluster
        best = sorted(c, key=lambda x: (x[1], -x[4]))
        if near:
            # several different towns share the name: prefer the one nearest the old placement
            clusters = []
            for x in best:
                for cl in clusters:
                    if km(cl[0][2], cl[0][3], x[2], x[3]) < 8: cl.append(x); break
                else: clusters.append([x])
            if len(clusters) > 1:
                clusters.sort(key=lambda cl: km(cl[0][2], cl[0][3], near[0], near[1]))
                x = sorted(clusters[0], key=lambda x: (x[1], -x[4]))[0]
                return (x[2], x[3], x[6], x[0], len(clusters))
        x = best[0]
        return (x[2], x[3], x[6], x[0], 1)

    def fuzzy(self, st, name, cutoff=0.88):
        import difflib
        if not hasattr(self, '_bystate'):
            self._bystate = collections.defaultdict(list)
            for (s2, nm), v in self.towns.items():
                if any(x[0] in ('gn', 'cp') for x in v): self._bystate[s2].append(nm)
        n = norm(name)
        m = difflib.get_close_matches(n, self._bystate.get(st, []), n=2, cutoff=cutoff)
        if len(m) >= 1 and (len(m) == 1 or difflib.SequenceMatcher(None, n, m[0]).ratio() > difflib.SequenceMatcher(None, n, m[1]).ratio() + 0.04):
            return self.town(st, m[0]) + (m[0],)
        return None

    def institution(self, st, name):
        c = self.inst.get((st, norm(name)))
        return c[0] if c else None
