import json,glob,re,sys
def enc(v):
    v = ~(v<<1) if v<0 else (v<<1)
    o=''
    while v>=0x20:
        o+=chr((0x20|(v&0x1f))+63); v>>=5
    return o+chr(v+63)
def ring(r):
    out=[];px=py=0
    for x,y in r:
        ix=round(x*100); iy=round(y*100)
        if out and ix==px and iy==py: continue
        out.append(enc(ix-px)+enc(iy-py)); px,py=ix,iy
    return ''.join(out)
snaps=[];npts=0
def yr(f):
    m=re.search(r'world_(bc)?(\d+)',f); y=int(m.group(2)); return -y if m.group(1) else y
for f in sorted(glob.glob('snaps/world_*.json'),key=yr):
    d=json.load(open(f)); feats=[]
    for x in d['features']:
        g=x['geometry']
        if not g: continue
        polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        P=[[ring(r) for r in p if len(r)>=4] for p in polys]
        P=[p for p in P if p]
        npts+=sum(len(r) for p in polys for r in p)
        pr=x['properties']; n=pr['NAME']; s=pr.get('SUBJECTO') or ''
        feats.append([n, '' if s==n else s, P])
    snaps.append([yr(f),feats])
json.dump(snaps,open('snaps.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(snaps),npts,[s[0] for s in snaps])
