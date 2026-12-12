import cv2,numpy as np
from PIL import Image
S=4
src=cv2.imread('/mnt/user-data/uploads/b78ce6ca-image.jpg')[600:1000,30:720]
m=cv2.imread('/tmp/s/mask.png',0)
cs=[95.5,257.5,419.0,582.5];c0=cs[0];BOT=383;R=13
# perfil do lado externo da Laya, em subpixel (borda pelo gradiente do branco)
d=(255-src.min(axis=2)).astype(np.float32)
hw=np.zeros(400,np.float32)
for y in range(400):
    row=d[y,:int(c0)]
    xs=np.flatnonzero(row>16)
    if len(xs)==0: continue
    x=xs.min()
    # subpixel: interpola onde cruza 50% da intensidade da borda
    a=row[max(x-1,0)];b=row[x];t=(16-a)/(b-a+1e-3) if b>a else 0
    hw[y]=c0-(x-1+np.clip(t,0,1))
top=int(np.flatnonzero(hw>0)[0])
body=float(np.median(hw[200:340]))
for y in range(BOT-R,BOT+1):hw[y]=body-R+np.sqrt(max(0,R*R-(y-(BOT-R))**2))
hw[BOT+1:]=0
# suaviza o perfil por trechos (tampa, gargalo, ombro, corpo) sem apagar os degraus
from scipy.ndimage import median_filter,gaussian_filter1d
hs=median_filter(hw,5);hs=gaussian_filter1d(hs,1.0)
step=np.abs(np.diff(hw,prepend=hw[0]))>3
hs[step]=hw[step];hs[top:top+2]=hw[top:top+2]
hs[200:BOT-R]=np.clip(gaussian_filter1d(hw,3)[200:BOT-R],body-1,body+1)
np.save('/home/claude/work/hw.npy',hs);print('top',top,'body',body)
def cut(c,name):
    x0=int(c-body-4);x1=int(c+body+5);y0=top-2;y1=BOT+3
    crop=src[y0:y1,x0:x1]
    crop=cv2.fastNlMeansDenoisingColored(crop,None,4,4,5,15)
    big=cv2.resize(crop,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    bl=cv2.GaussianBlur(big,(0,0),2.2);big=cv2.addWeighted(big,1.55,bl,-.55,0)
    H,W=big.shape[:2];yy=(np.arange(H)+.5)/S+y0-.5;xx=(np.arange(W)+.5)/S+x0
    hwy=np.interp(yy,np.arange(400),hs)
    a=np.clip(hwy[:,None]-np.abs(xx[None,:]-c)+.5/S*0+.25,0,1)  # AA horizontal em escala original
    a=np.clip((hwy[:,None]-np.abs(xx[None,:]-c))*S+.5,0,1)
    # AA do topo da tampa
    ty=np.clip((yy-(top-.5))*S,0,1);a*=ty[:,None]
    # descontamina borda: puxa cor 6px para dentro
    dist=cv2.distanceTransform((a>0).astype(np.uint8),cv2.DIST_L2,5)
    inner=(dist>7).astype(np.uint8)
    _,lab=cv2.distanceTransformWithLabels(1-inner,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    iy,ix=np.nonzero(inner);lut=np.zeros((lab.max()+1,2),int);lut[lab[iy,ix]]=np.stack([iy,ix],1)
    ny,nx=lut[lab][...,0],lut[lab][...,1]
    band=(dist<=7)&(a>0)
    fixed=big.copy();fixed[band]=big[ny[band],nx[band]]
    w=np.clip((7-dist)/7,0,1)[...,None]*band[...,None]
    out=(big*(1-w*.85)+fixed*(w*.85)).astype(np.uint8)
    rgba=np.dstack([cv2.cvtColor(out,cv2.COLOR_BGR2RGB),(a*255).astype(np.uint8)])
    Image.fromarray(rgba,'RGBA').save(f'/home/claude/work/c_{name}.png');return rgba
for c,n in zip(cs,['laya','ariana','prohibited','ladymiss']):cut(c,n)
b=Image.open('/home/claude/work/c_ariana.png');bg=Image.new('RGBA',b.size,(74,28,26,255));bg.alpha_composite(b);bg.crop((0,0,b.width,700)).save('/tmp/s/zc.png')
