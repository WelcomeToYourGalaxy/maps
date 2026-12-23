import re
from geo_lib import *
def clean(s): return re.sub(r"<!\[CDATA\[|\]\]>", "", s or "").strip()
def parse_state(place, country):
    """Return state abbreviation from a place string."""
    p = clean(place)
    m = re.search(r',\s*([A-Z]{2})(\s+\d{5}(-\d{4})?)?\s*$', p)
    if m and m.group(1) in STATES: return m.group(1)
    if p.strip() in STATES: return p.strip()
    low = p.lower().strip()
    for nm, st in sorted(NAME2ST.items(), key=lambda x: -len(x[0])):
        if low == nm or low.endswith(', ' + nm) or low.endswith(' ' + nm): return st
    return None

