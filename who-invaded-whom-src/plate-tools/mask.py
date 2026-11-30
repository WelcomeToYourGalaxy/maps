import json, numpy as np, cv2, math, sys
from PIL import Image
W,H=1600,1435; TOP=85.05112877980659; BOT=-80.55
def my(lat): return (1-math.log(math.tan(math.pi/4+lat*math.pi/360))/math.pi)/2
t,b=my(TOP),my(BOT)
def px(lng,lat): return ((lng+180)/360*W, (my(max(min(lat,85),-85.0))-t)/(b-t)*H)
def unring(s):
    out=[];i=0;x=0;y=0
    def rd():
        nonlocal i
        r=0;sh=0
        while True:
            bb=ord(s[i])-63;i+=1;r|=(bb&31)<<sh;sh+=5
            if bb<32:break
        return ~(r>>1) if r&1 else r>>1
    while i<len(s):
        x+=rd();y+=rd();out.append((x/100,y/100))
    return out
S=4
d=json.load(open('src/places.json'))
m=np.zeros((H*S,W*S),np.uint8)
for c in d['countries']:
    for pg in c['poly']:
        for k,r in enumerate(pg):
            pts=np.array([[px(x,y)[0]*S,px(x,y)[1]*S] for x,y in unring(r)],np.float32).round().astype(np.int32)
            cv2.fillPoly(m,[pts],255 if k==0 else 0)
m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)
cv2.imwrite('pl/true.png',m)
im=np.array(Image.open('src/plate.webp').convert('RGB'))
edge=cv2.Canny(m,50,150)
ov=im.copy(); ov[edge>0]=(200,30,60)
Image.fromarray(ov).save('pl/overlay.png')
for name,(x0,y0,x1,y1) in {'alaska':(0,150,330,480),'easia':(1250,330,1600,700),'sea':(1150,560,1500,900),'europe':(700,250,1050,600)}.items():
    Image.fromarray(ov[y0:y1,x0:x1]).resize(((x1-x0)*3,(y1-y0)*3),Image.LANCZOS).save('pl/o_'+name+'.png')
