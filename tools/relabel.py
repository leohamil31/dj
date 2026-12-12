import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
G='/usr/share/fonts/truetype/google-fonts/'
base=Image.open('c_laya.png');A=np.asarray(base).astype(np.float32);H,W=A.shape[:2]
c=(W-1)/2;r=78.633*4;Y0,Y1=613,1342
logo=Image.open('/tmp/logo_d.png').convert('RGBA')
def font(n,s,w=None):
    f=ImageFont.truetype(G+n,s)
    if w:
        try:f.set_variation_by_axes([w])
        except Exception:pass
    return f
def ctext(d,cx,y,t,f,fill,sp=0):
    w=sum(d.textlength(ch,font=f) for ch in t)+sp*(len(t)-1);x=cx-w/2
    for ch in t:d.text((x,y),ch,font=f,fill=fill);x+=d.textlength(ch,font=f)+sp
def label(name):
    LW,LH=int(math.pi*r),Y1-Y0
    rng=np.random.default_rng(7)
    im=Image.fromarray((np.ones((LH,LW,3))*[251,250,247]+rng.normal(0,1.2,(LH,LW,1))).clip(0,255).astype('uint8')).convert('RGBA');d=ImageDraw.Draw(im)
    gold=(226,166,32);cx=LW/2
    for y0 in (26,LH-26-30):d.rectangle([0,y0,LW,y0+30],fill=gold)
    my=150
    for rr,n in ((92,32),(68,24),(44,16)):
        d.arc([cx-rr,my-rr,cx+rr,my+rr],180,360,fill=(28,24,22),width=4)
        for i in range(n+1):
            t=math.pi*i/n;d.line([cx+math.cos(t)*(rr-20),my-math.sin(t)*(rr-20),cx+math.cos(t)*rr,my-math.sin(t)*rr],fill=(28,24,22),width=3)
    L=logo.resize((int(logo.width*70/logo.height),70),Image.LANCZOS);im.alpha_composite(L,(int(cx-L.width/2),my+6))
    d.rectangle([cx-250,248,cx+250,254],fill=gold)
    fs=118 if len(name)<6 else (100 if len(name)<9 else 76)
    ctext(d,cx,268,name.upper(),font('Lora-Variable.ttf',fs,700),(26,22,20),sp=5)
    d.rectangle([cx-250,268+fs+26,cx+250,268+fs+32],fill=gold)
    ctext(d,cx,268+fs+56,'ESSÊNCIA AROMÁTICA',font('Poppins-Medium.ttf',32),(60,52,46),sp=4)
    ctext(d,cx,268+fs+108,'Linha exclusiva · Ginger',font('Lora-Italic-Variable.ttf',30),(90,78,64))
    ctext(d,cx,LH-150,'100ml',font('Poppins-Medium.ttf',46),(26,22,20),sp=1)
    return np.asarray(im.convert('RGB')).astype(np.float32)/255
# sombreamento horizontal tirado do rótulo real
Lum=A[Y0:Y1,:,:3].mean(2)
s=np.percentile(Lum,75,axis=0);s=np.convolve(s,np.ones(9)/9,'same');s=s/np.percentile(s[int(c-60):int(c+60)],60);s=np.clip(s,0,1.08)
# brilho especular do vidro sobre o rótulo (o que é mais claro que o esperado)
for nm in ['girlblush','wild','lina']:
    lab=label({'girlblush':'Girl Blush','wild':'Wild','lina':'Lina'}[nm]);LH,LW=lab.shape[:2]
    out=A.copy()
    xs=np.arange(W);dx=np.clip((xs-c)/r,-1,1);u=(.5+np.arcsin(dx)/math.pi)*(LW-1)
    ui=np.clip(u,0,LW-1);u0=np.floor(ui).astype(int);u1=np.minimum(u0+1,LW-1);fu=(ui-u0)[None,:,None]
    samp=lab[:,u0]*(1-fu)+lab[:,u1]*fu
    # leve compressão vertical perto das bordas não é necessária (câmera na altura do rótulo)
    th=np.arcsin(dx);cyl=.80+.20*np.sqrt(np.clip(np.cos(th),0,1))
    gloss=.10*np.exp(-((th+.62)/.16)**2)+.05*np.exp(-((th-.75)/.12)**2)
    shade=(s*cyl)[None,:,None]
    new=np.clip(samp*shade+gloss[None,:,None],0,1)*255
    import cv2;new=cv2.GaussianBlur(new.astype(np.float32),(0,0),.9)+np.random.default_rng(3).normal(0,1.6,new.shape[:2]+(1,))
    rows=slice(Y0,Y1);m=(A[rows,:,3:4]/255)
    out[rows,:,:3]=new*m+A[rows,:,:3]*(1-m)
    # bordas do rótulo suaves (1px)
    Image.fromarray(out.clip(0,255).astype('uint8'),'RGBA').save(f'c_{nm}.png')
b=Image.open('c_wild.png');bg=Image.new('RGBA',b.size,(246,242,234,255));bg.alpha_composite(b);bg.resize((b.width//2,b.height//2),Image.LANCZOS).save('/tmp/s/zw.png')
