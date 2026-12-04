"""Applies mvaudit/source_fixes.py to extra.json and places.json as they stand (round eighty-three)."""
import json,sys
sys.path.insert(0,'mvaudit')
import source_fixes as F
E=json.load(open('extra.json'))
def setyears(r,a,b): r[2]=a; r[3]=b
n1=F.fix_battles(E['battles'],setyears=setyears)
json.dump(E,open('extra.json','w'),ensure_ascii=False,separators=(',',':'))
P=json.load(open('places.json'))
n2=F.fix_record_ends(P['rec'])
json.dump(P,open('places.json','w'),ensure_ascii=False,separators=(',',':'))
print('battle years fixed',n1,'| record end years dropped',n2)
