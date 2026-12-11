import sys,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
G='/usr/share/fonts/truetype/google-fonts/'
def F(n,s):
    f=ImageFont.truetype(G+n,s)
    return f
def label(name,sub,ml,accent,out,W=1100,H=660):
    # papel creme com fibra
    rng=np.random.default_rng(abs(hash(name))%2**32)
    base=np.ones((H,W,3))*np.array([246,240,226])
    noise=rng.normal(0,1,(H,W));noise=np.array(Image.fromarray(((noise*20)+128).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)))/255-.5
    base+=noise[...,None]*10
    im=Image.fromarray(base.clip(0,255).astype('uint8'));d=ImageDraw.Draw(im)
    cx=W//2;gold=(168,124,42)
    d.rectangle([28,28,W-29,H-29],outline=gold,width=3)
    d.rectangle([40,40,W-41,H-41],outline=(200,170,110),width=1)
    # selo mandala (raios em arco) como no rótulo real
    for i in range(25):
        a=math.pi*(i/24)
        x1=cx+math.cos(a)*48;y1=150-math.sin(a)*48;x2=cx+math.cos(a)*72;y2=150-math.sin(a)*72
        d.line([x1,y1,x2,y2],fill=(70,58,46),width=3)
    d.arc([cx-46,102,cx+46,198],180,360,fill=(70,58,46),width=4)
    d.arc([cx-78,72,cx+78,228],180,360,fill=(70,58,46),width=3)
    fs=F('Poppins-Medium.ttf',30) if True else None
    def ctext(y,t,f,fill,sp=0):
        if sp:
            w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1);x=cx-w/2
            for c in t: d.text((x,y),c,font=f,fill=fill);x+=d.textlength(c,font=f)+sp
        else:
            w=d.textlength(t,font=f);d.text((cx-w/2,y),t,font=f,fill=fill)
    ctext(172,'DJ MORCH',F('Poppins-Bold.ttf',34),(60,48,36),sp=10)
    d.line([cx-150,232,cx+150,232],fill=gold,width=3)
    s=150 if len(name)<7 else (118 if len(name)<10 else 100)
    f=ImageFont.truetype(G+'Lora-Variable.ttf',s);
    try:f.set_variation_by_axes([700])
    except Exception:pass
    ctext(250 if s>=118 else 262,name,f,(30,24,18))
    ctext(452,sub,F('Poppins-Medium.ttf',30),(96,80,62),sp=5)
    d.rectangle([cx-170,510,cx+170,516],fill=accent)
    ctext(540,ml,F('Poppins-Bold.ttf',36),(150,110,40),sp=3)
    im.save(out)
E=[('Laya','ESSÊNCIA OLEOSA PREMIUM','100 ml',(94,47,147)),('Ariana','ESSÊNCIA OLEOSA PREMIUM','100 ml',(163,58,116)),('Prohibited','ESSÊNCIA OLEOSA PREMIUM','100 ml',(31,76,143)),('Lady Miss','ESSÊNCIA OLEOSA PREMIUM','100 ml',(184,52,99)),('Girl Blush','ESSÊNCIA EXCLUSIVA GINGER','100 ml',(194,74,44)),('Wild','ESSÊNCIA EXCLUSIVA GINGER','100 ml',(36,70,92)),('Lina','ESSÊNCIA EXCLUSIVA GINGER','100 ml',(168,116,30)),('Rosa Mosqueta','EXTRATO GLICÓLICO','100 ml',(184,50,90))]
for n,s,m,a in E:
    k=n.lower().replace(' ','')
    label(n,s,m,a,f'lab_{k}.png')
print('ok')
