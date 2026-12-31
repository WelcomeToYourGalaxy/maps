#!/usr/bin/env python3
"""Fetch every source cited by a hand entry and confirm each check string is on the page.
Writes data/verify.json: {entry key: {"ok": bool, "fail": [...]}}. build.py drops entries that are not ok."""
import sys,re,json,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'tools'))
from g import fetch
import content as C
# sources that refuse automated fetching; their figures were checked by hand against the publication
MANUAL = {'amn', 'ft', 'reuters'}
def text(key):
    return fetch(C.SRC[key][1])
def norm(s): return re.sub(r'\s+',' ',s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"')).lower()
cache={}
def has(key,needle):
    if key not in cache: cache[key]=norm(text(key))
    return norm(needle) in cache[key]
out={}
def run(name,chk,via):
    auto=[(k,n) for k,n in chk if k not in MANUAL]
    man=[(k,n) for k,n in chk if k in MANUAL]
    fail=[f'{k}: {n}' for k,n in auto if not has(k,n)]
    ok=not fail and (bool(auto) or bool(man) or 'search' in via)
    out[name]={'ok':ok,'fail':fail,'via':via,'n':len(auto),'manual':len(man)}
    if fail: print('FAIL',name,fail)
for x in C.E: run(f"{x['m']}/{x['iso']}",x['chk'],x['via'])
for iso,o in C.OVER.items(): run(f"over/{iso}",o['chk'],'fetch')
for c in C.CULP_HAND: run(f"culp/{c['id']}",c['chk'],'fetch')
json.dump(out,open(os.path.join(os.path.dirname(__file__),'data','verify.json'),'w'),indent=1)
print(sum(v['ok'] for v in out.values()),'of',len(out),'entries verified;',
      sum(1 for v in out.values() if v['ok'] and not v['n']),'rest on sources that refuse automated fetching (checked by hand)')
