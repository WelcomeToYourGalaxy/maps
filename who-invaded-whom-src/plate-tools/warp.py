# Bends the painted atlas plate so its coasts sit on the true coasts (Natural Earth 50m): a smooth warp first, then a narrow repaint for what is left.
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
src=Image.open('src/plate_orig.webp').convert('RGBA'); a=np.array(src); H,W=a.shape[:2]
true=cv2.imread('pl/true.png',0)>127
P=60; wrap=lambda x: np.concatenate([x[:,-P:],x,x[:,:P]],axis=1)
A=wrap(a).astype(np.float32); T=wrap(true)
def seaof(A):
    R,G,B=A[...,0],A[...,1],A[...,2]
    return ndi.binary_opening((B>R+10)&(B>G-10)&((R+G+B)/3<150),iterations=1)
def sd(m): return np.clip(ndi.distance_transform_edt(m)-ndi.distance_transform_edt(~m),-24,24)
land=~seaof(A)
# drop painted things at sea (ships, monsters, compass) from the mask: land far from any true land
land&=ndi.distance_transform_edt(~T)<30
f0=((sd(T)+24)/48*255).astype(np.uint8); f1=((sd(land)+24)/48*255).astype(np.uint8)
flow=cv2.calcOpticalFlowFarneback(f0,f1,None,0.5,5,41,8,7,1.5,0)
near=(ndi.distance_transform_edt(~(ndi.binary_dilation(T)^ndi.binary_erosion(T)))<40).astype(np.float32)
flow*=cv2.GaussianBlur(near,(0,0),10)[...,None]
flow=cv2.GaussianBlur(flow,(0,0),6); flow[:216+0]*=0; flow[216:260]*=np.linspace(0,1,44)[:,None,None]
print('shift px: mean',float(np.abs(flow).mean()),'max',float(np.abs(flow).max()))
yy,xx=np.mgrid[0:A.shape[0],0:A.shape[1]].astype(np.float32)
Wp=cv2.remap(A,xx+flow[...,0],yy+flow[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
# residue: a narrow repaint either side of the true coast
BAND=5; sea=seaof(Wp); lnd=~sea
coast=ndi.binary_dilation(T)^ndi.binary_erosion(T); band=ndi.distance_transform_edt(~coast)<=BAND
out=Wp.copy()
for good,fix in (((T&lnd),(band&T&sea)),(((~T)&sea),(band&(~T)&lnd))):
    dd,idx=ndi.distance_transform_edt(~good,return_indices=True); fix=fix&(dd<=10); out[fix]=Wp[idx[0][fix],idx[1][fix]]
    print('repainted',int(fix.sum()))
out=cv2.GaussianBlur(out,(0,0),0.6)*0.5+out*0.5
out=out[:,P:-P]; out[...,3]=a[...,3]
keep=np.zeros((H,W),bool); keep[:216]=True; keep[990:1120,20:205]=True
res=np.where(keep[...,None],a,np.clip(out,0,255)).astype(np.uint8)
Image.fromarray(res,'RGBA').save('src/plate.webp','WEBP',quality=90,method=6)
edge=cv2.Canny((true*255).astype(np.uint8),50,150)
for name,(x0,y0,x1,y1) in {'alaska':(0,150,330,480),'easia':(1250,330,1600,700),'sea':(1150,560,1500,900),'europe':(700,250,1050,600)}.items():
    c=res[y0:y1,x0:x1,:3]; o=a[y0:y1,x0:x1,:3]; e=c.copy(); e[edge[y0:y1,x0:x1]>0]=(200,30,60)
    Image.fromarray(np.concatenate([o,c,e],axis=1)).resize(((x1-x0)*6,(y1-y0)*2),Image.LANCZOS).save('pl/s_'+name+'.png')
Image.fromarray(res[...,:3]).resize((1200,1076)).save('pl/whole.png')
