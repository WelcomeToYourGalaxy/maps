"""Applies mvaudit/source_fixes.py to extra.json and places.json as they stand (round eighty-three)."""
import json,sys
sys.path.insert(0,'mvaudit')
import source_fixes as F
E=json.load(open('extra.json'))
def setyears(r,a,b): r[2]=a; r[3]=b
n1=F.fix_battles(E['battles'],setyears=setyears)
WY={w['n']:(w['y0'],w['y1']) for w in E['wars'] if w.get('y0') is not None and w.get('y1') is not None}
n3=F.fix_battles_bce(E['battles'],WY,setyears=setyears)
json.dump(E,open('extra.json','w'),ensure_ascii=False,separators=(',',':'))
P=json.load(open('places.json'))
n2=F.fix_record_ends(P['rec'])
json.dump(P,open('places.json','w'),ensure_ascii=False,separators=(',',':'))
print('battle years fixed',n1,'| battles moved before the Common Era',n3,'| record end years dropped',n2)
