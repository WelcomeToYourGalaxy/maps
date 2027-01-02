import csv, collections, json, sys
import os
G=os.path.dirname(os.path.abspath(__file__))+'/gcat/'   # the catalogue's TSV files, downloaded by hand (see README.md); not kept in the repository
def rd(f):
    L=open(G+f,encoding='utf-8',errors='replace').read().split('\n')
    hdr=L[0].lstrip('#').split('\t')
    out=[]
    for l in L[1:]:
        if not l or l[0]=='#': continue
        p=[x.strip() for x in l.split('\t')]
        out.append(dict(zip(hdr,p)))
    return out
if __name__=='__main__':
    sat=rd('satcat.tsv'); aux=rd('auxcat.tsv'); ps=rd('psatcat.tsv'); org=rd('orgs.tsv'); cur=rd('currentcat.tsv'); act=rd('active.tsv')
    print(len(sat),len(aux),len(ps),len(org),len(cur),len(act))
    C=collections.Counter
    print('types',C(r['Type'][:1] for r in sat).most_common(8))
    print('ptypes',C(r['Type'] for r in sat if r['Type'][:1]=='P').most_common(25))
    print('status',C(r['Status'] for r in sat).most_common(30))
    print('cur Active',C(r['Active'] for r in cur).most_common(10))
    print('cur exp',C(r['ExpandedStatus'] for r in cur).most_common(25))
    print('org class',C(r['Class'] for r in org).most_common()); print('org type',C(r['Type'] for r in org).most_common(25))
    print('err',C(r['Error'] for r in org).most_common(8))
    print('pclass',C(r['Class'] for r in ps).most_common(12)); print('pcat',C(r['Category'].rstrip('*?') for r in ps).most_common(40))
    pj={r['JCAT'] for r in ps}
    print('payload P not in ps',sum(1 for r in sat if r['Type'][:1]=='P' and r['JCAT'] not in pj), 'ps not P', sum(1 for r in ps if r['JCAT'] not in {x['JCAT'] for x in sat if x['Type'][:1]=='P'}))
    print('owners multi',[r['Owner'] for r in sat if '/' in r['Owner']][:10])
    print(C(r['Owner'] for r in sat if r['Type'][:1]=='P').most_common(25))
    print(C(r['Manufacturer'] for r in sat if r['Type'][:1]=='P').most_common(25))
