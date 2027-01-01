import json,re,sys
D=json.load(open('us.json'))
def secs(t):
    a=re.search(r'PRISON AND DETENTION CENTER CONDITIONS',t,re.I); 
    out={}
    def grab(s,e):
        m=re.search(s,t,re.I); 
        if not m: return ''
        r=t[m.end():]; n=re.search(e,r,re.I); return r[:n.start()] if n else r[:9000]
    out['tort']=grab(r'\nC\. TORTURE AND OTHER',r'\n\s*PRISON AND DETENTION CENTER')
    out['prison']=grab(r'\n\s*PRISON AND DETENTION CENTER CONDITIONS',r'\nD\. ARBITRARY ARREST')
    out['arrest']=grab(r'\nD\. ARBITRARY ARREST',r'\nE\. DENIAL OF FAIR')
    out['trial']=grab(r'\nE\. DENIAL OF FAIR',r'\nF\. ')
    return out
S={k:secs(v['t']) for k,v in D.items()}
json.dump(S,open('sec.json','w'))
if __name__=='__main__':
    for q in ('tort','prison','arrest','trial'):
        L=[len(v[q].split()) for v in S.values()]; print(q,sum(L),sum(1 for x in L if x==0),[k for k,v in S.items() if not v[q]][:12])
    c=[k for k,v in S.items() if re.search(r'no (significant|credible)? ?reports? (regarding|of|about|concerning)[^.]{0,80}(prison|detention)[^.]*\.',v['prison'][:900],re.I)]; print(len(c),c)
    print(S['Ghana']['prison'][:3000]); print('-----'); print(S['Ghana']['trial'][:1800])
