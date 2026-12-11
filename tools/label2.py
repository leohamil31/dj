import math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
G='/usr/share/fonts/truetype/google-fonts/'
F=lambda n,s:ImageFont.truetype(G+n,s)
W,H=1100,660
IM=[None]
def ctext(d,cx,y,t,f,fill,sp=0):
    w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1);x=cx-w/2
    for c in t: d.text((x,y),c,font=f,fill=fill);x+=d.textlength(c,font=f)+sp
def logo(d,cx,y,s=1,col=None,gold=None):
    L=Image.open('/tmp/logo_d.png').convert('RGBA');h=int(84*s);L=L.resize((int(L.width*h/L.height),h),Image.LANCZOS);IM[0].alpha_composite(L,(int(cx-L.width/2),int(y)));return

    # marca "j DMORCH" simplificada
    f=F('Poppins-Bold.ttf',int(40*s));t='MORCH';w=d.textlength('D'+t,font=f)
    x=cx-w/2+8*s
    d.text((x,y),'D',font=f,fill=col);d.text((x+d.textlength('D',font=f)-2,y),t,font=f,fill=col)
    d.arc([x-26*s,y+8*s,x+6*s,y+56*s],40,190,fill=gold,width=int(6*s))
    d.ellipse([x-6*s,y-2*s,x+2*s,y+6*s],fill=gold)
    ctext(d,x+30*s,y-12*s,'GRUPO',F('Poppins-Medium.ttf',int(11*s)),col,sp=2)
def premium(name,c1,c2,acc,out):
    y=np.linspace(0,1,H)[:,None,None];x=np.linspace(0,1,W)[None,:,None]
    a=np.array(c1,float);b=np.array(c2,float)
    t=np.clip(.55*y+.25*np.abs(x-.5)*2,0,1)
    im=Image.fromarray((a*(1-t)+b*t).astype('uint8')).convert('RGBA');IM[0]=im;d=ImageDraw.Draw(im)
    # ondas suaves como no rótulo real
    for k in range(3):
        pts=[(i,H*.78+k*26+18*math.sin(i/W*math.pi*2+k)) for i in range(0,W+20,20)]
        d.line(pts,fill=tuple(int(v*1.04) if v<245 else 255 for v in c2),width=10)
    cx=W//2;logo(d,cx,30,1.1)
    f=F('Poppins-Bold.ttf' ,128 if len(name)<7 else (104 if len(name)<10 else 92))
    ctext(d,cx,140 if len(name)<10 else 150,name.upper(),f,(30,26,30),sp=2)
    ctext(d,cx,300,'ESSÊNCIA AROMÁTICA',F('Poppins-Medium.ttf',40),(50,44,48),sp=2)
    pf=F('Poppins-Bold.ttf',30);pw=d.textlength('PREMIUM',font=pf)+80
    d.rounded_rectangle([cx-pw/2,372,cx+pw/2,424],radius=26,fill=acc);ctext(d,cx,380,'PREMIUM',pf,(50,40,30),sp=3)
    ctext(d,cx,456,'INSPIRAÇÃO OLFATIVA · LINHA PREMIUM',F('Poppins-Medium.ttf',22),(60,52,56),sp=1)
    mf=F('Poppins-Bold.ttf',32);mw=d.textlength('100ML',font=mf)+70
    d.rounded_rectangle([cx-mw/2,508,cx+mw/2,562],radius=27,outline=(30,26,30),width=4);ctext(d,cx,516,'100ML',mf,(30,26,30),sp=2)
    im.convert('RGB').save(out)
def classic(name,sub,out):
    rng=np.random.default_rng(len(name));im=Image.fromarray((np.ones((H,W,3))*[250,249,246]+rng.normal(0,1.5,(H,W,1))).clip(0,255).astype('uint8')).convert('RGBA');IM[0]=im;d=ImageDraw.Draw(im)
    gold=(232,170,30);cx=W//2
    for y0 in (22,H-50): d.rectangle([0,y0,W,y0+26],fill=gold)
    # mandala meia-lua
    for r,n in ((90,30),(66,22),(42,14)):
        d.arc([cx-r,146-r,cx+r,146+r],180,360,fill=(30,26,24),width=4)
        for i in range(n+1):
            a=math.pi*i/n;d.line([cx+math.cos(a)*(r-20),146-math.sin(a)*(r-20),cx+math.cos(a)*r,146-math.sin(a)*r],fill=(30,26,24),width=3)
    logo(d,cx,168,.95)
    d.rectangle([cx-230,252,cx+230,258],fill=gold)
    ctext(d,cx,272,name.upper(),F('Poppins-Medium.ttf',104 if len(name)<8 else 86),(30,26,24),sp=4)
    d.rectangle([cx-230,410,cx+230,416],fill=gold)
    ctext(d,cx,440,sub,F('Poppins-Medium.ttf',30),(70,62,56),sp=1)
    ctext(d,cx,500,'100ml',F('Poppins-Medium.ttf',44),(30,26,24))
    im.convert('RGB').save(out)
premium('Laya',(252,222,190),(244,180,120),(246,206,160),'lab_laya.png')
premium('Ariana',(228,214,246),(186,160,228),(214,196,240),'lab_ariana.png')
premium('Prohibited',(206,228,250),(128,180,236),(176,212,246),'lab_prohibited.png')
premium('Lady Miss',(250,220,220),(236,172,180),(244,204,206),'lab_ladymiss.png')
classic('Girl Blush','Essência exclusiva Ginger','lab_girlblush.png')
classic('Wild','Essência exclusiva Ginger','lab_wild.png')
classic('Lina','Essência exclusiva Ginger','lab_lina.png')
print('ok')
