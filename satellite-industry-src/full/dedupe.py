# one organisation found in several lists under slightly different names becomes one entry. Reads ents.json, writes ents2.json. Pairs checked by hand.
import json
import sys; sys.path.insert(0, '..')
from wd import norm
E=json.load(open('ents.json')); B=json.load(open('base.json'))['R']; NG=len(B); DROP={'ARSAT-1','GPC Foreign Contractor Consolidated Reporting','Yes'}
k=NG; byk={}
for e in E['new']:
    if e['n'] in DROP: continue
    e['k2']=k; byk[k]=e; k+=1
PAIRS='''2169>1343 2223>2085 2228>730 2260>405 2280>781 2341>834 2366>515 2394>376 2397>950 2403>1021 2406>1936 2410>598 2430>1585 2439>305 2460>600 2545>511 2563>607 2929>607 2564>2177 2613>1687 2629>1460 2638>1325 2650>1339 2665>1517 2679>1011 2684>1441 2714>161 2733>1599 2888>74 2896>699 2899>518 2909>509 2913>1589 2916>1008 2918>2798 2924>2707 2932>2631 2936>220 2959>1030 2984>2866 3008>2622 3014>2368 3017>2481 3037>2815 3046>2370 3052>587 3062>2858 3079>2831 3086>2720 3172>2278 3235>3234 3331>3126 4008>2175 4098>4096 4150>2181 2429>839 2485>1560 2691>1765 2889>25 2897>124 2905>111 2906>516 2910>596 2926>227 2928>754 2933>612 2934>71 2939>528 2461>119 2746>123 3060>1334 3088>748 2945>606 2940>1738 2305>997 2912>93 2920>1957 2384>399 3446>1266 3548>683 3422>300 3432>2311'''
gone=set(); log=[]
for p in PAIRS.split():
    a,b=map(int,p.split('>')); e=byk[a]
    t=E['add'].setdefault(B[b]['n'],dict(roles=[],s=[])) if b<NG else byk[b]; log.append((a,e['n'],B[b]['n'] if b<NG else t['n']))
    for f in('roles','s','keys'): t[f]=list(dict.fromkeys(t.get(f,[])+e.get(f,[])))
    if e.get('psec'): t['psec']=list(dict.fromkeys(t.get('psec',[])+e['psec']))
    have={norm(x[0]) for x in t.get('pl',[])}; t['pl']=t.get('pl',[])+[x for x in e.get('pl',[]) if norm(x[0]) not in have]
    if not t['pl']: t.pop('pl')
    for f in('d','u','q','wp','ev','prod','inv','ftype','op','cl','off','uid'):
        if e.get(f) and not t.get(f) and not(b<NG and f in('d','u','q','wp') and B[b].get(f)): t[f]=e[f]
    if e.get('ct'): t['ct']=(t.get('ct') or 0)+e['ct']; t['useg']=[x+y for x,y in zip(t.get('useg') or [0,0],e.get('useg') or [0,0])]
    if e.get('big'): t['big']=1
    t['al']=list(dict.fromkeys(t.get('al',[])+[e['n']]+e.get('al',[]))); gone.add(a)
E['new']=[e for e in E['new'] if e.get('k2') not in gone]
json.dump(E,open('ents2.json','w'),ensure_ascii=False); print(len(PAIRS.split()),len(gone)); print(*log,sep='\n')
