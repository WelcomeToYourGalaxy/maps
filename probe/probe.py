import sys,os,json; sys.path.insert(0,'legislative-bodies-src/tools')
import house_boxes as H
R={}; old=H.read
def rd(s,done=None):
    x=old(s,done)
    if done: R[H.box(s).get('name','')[:80]+str(len(R))]=done
    return x
H.read=rd
H.main('probe'); json.dump(R,open('probe/worked.json','w'),ensure_ascii=False,indent=0)
