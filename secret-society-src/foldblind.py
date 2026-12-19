#!/usr/bin/env python3
"""Fold a round's blind checks into data/coverage.json, BEFORE its records are merged.

    python3 foldblind.py /path/to/blind.json [more...]          dry run: print what it would add
    python3 foldblind.py --write /path/to/blind.json [more...]  write coverage.json

Each blind file is one list object (or an array of them) in coverage.json's own
benchmark shape, written by a research agent from the list and the map alone,
before any research on that list's cases. This script:

  - checks every `case` title against the live cases.json (a title that is not
    an exact held `n` is dropped from the item and reported, so a typo cannot
    count as a hit);
  - computes `first.on` from the items that are held, not out and not oos;
  - refuses a list whose name is already a benchmark.

Run it while cases.json still stands as it did when the agents checked, which is
what `first.map` records. Gap records are linked afterwards by setting `case` and
the note "not on the map at first check; added in round NN".
"""
import json, os, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
D = lambda n: os.path.join(HERE, 'data', n)


def main(argv):
    write = '--write' in argv
    paths = [a for a in argv if a != '--write']
    cases = json.load(open(D('cases.json'), encoding='utf-8'))
    live = {c['n'] for c in cases if c.get('n')}
    cov = json.load(open(D('coverage.json'), encoding='utf-8'))
    have = {b['name'] for b in cov['benchmarks']}
    today = datetime.date.today().isoformat()
    added = []
    for p in paths:
        raw = json.load(open(p, encoding='utf-8'))
        for b in (raw if isinstance(raw, list) else [raw]):
            if b['name'] in have:
                print('SKIP already a benchmark:', b['name']); continue
            on = q = 0
            for it in b['items']:
                if it.get('case') and it['case'] not in live:
                    print('  not a held title, dropped: %r  (%s)' % (it['case'], it.get('label')))
                    it.pop('case')
                    it.setdefault('note', 'not on the map at first check')
                if it.get('oos') or it.get('out'):
                    continue
                q += 1
                if it.get('case'):
                    on += 1
                elif not it.get('note'):
                    it['note'] = 'not on the map at first check'
            b['first'] = {'on': on, 'asof': today, 'map': len(cases),
                          'how': 'checked against the map as it stood, before anything was added'}
            b.setdefault('kind', 'case'); b.setdefault('rooted', 'other')
            print('%-70s items %3d  qualifying %3d  held %3d' % (b['name'][:70], len(b['items']), q, on))
            added.append(b)
    if write and added:
        cov['benchmarks'].extend(added)
        json.dump(cov, open(D('coverage.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('wrote', len(added), 'lists to coverage.json')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
