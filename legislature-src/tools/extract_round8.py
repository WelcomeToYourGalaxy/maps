"""Round 8 inputs. Usage: python3 -I extract_round8.py <vdem.RData> <factbook.json folder> <data folder>
Writes vdem_2025_round8.csv (two more V-Dem variables for 2025) and factbook_intorg.json
(for each Factbook country file: name, the number of international organisations listed, whether the IPU is among them)."""
import sys, json, glob, os, re, pyreadr
rd, fb, out = sys.argv[1:4]
df = list(pyreadr.read_r(rd).values())[0]
want = ['v2cltrnslw_ord', 'v2dlengage_ord']
print([c for c in want if c not in df.columns])
d = df[df.year == 2025][['country_name', 'country_text_id', 'year'] + want]
d.to_csv(os.path.join(out, 'vdem_2025_round8.csv'), index=False)
for c in want: print(c, d[c].value_counts().sort_index().to_dict())
res = {}
for f in sorted(glob.glob(os.path.join(fb, '*', '*.json'))):
    j = json.load(open(f, encoding='utf8')); g = j.get('Government') or {}
    t = (g.get('International organization participation') or {}).get('text')
    nm = ((g.get('Country name') or {}).get('conventional short form') or {}).get('text', '')
    if not t: continue
    items = [re.sub(r'\s*\(.*?\)', '', x).strip() for x in re.split(r',\s*(?![^()]*\))', re.sub(r'<[^>]+>', '', t))]
    full = [x.strip() for x in re.split(r',\s*(?![^()]*\))', re.sub(r'<[^>]+>', '', t))]
    ipu = next((x for x in full if x.startswith('IPU')), '')
    res['/'.join(f.split(os.sep)[-2:])] = [nm, len([x for x in items if x]), ipu]
json.dump(res, open(os.path.join(out, 'factbook_intorg.json'), 'w'), ensure_ascii=False)
print(len(res), sum(1 for v in res.values() if v[2]), sorted((v[0] for v in res.values() if not v[2]))[:80])
