import math,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
G='/usr/share/fonts/truetype/google-fonts/'
F=lambda n,s:ImageFont.truetype(G+n,s)
W,H=1300,1000
LOGO=Image.open('/tmp/logo_d.png').convert('RGBA')
def ctext(d,cx,y,t,f,fill,sp=0):
    w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1);x=cx-w/2
    for c in t: d.text((x,y),c,font=f,fill=fill);x+=d.textlength(c,font=f)+sp
    return w
def fitfont(d,t,name,maxw,start,sp):
    s=start
    while s>30:
        f=F(name,s)
        if sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1)<=maxw:return f,s
        s-=3
    return F(name,s),s
def premium(name,c1,c2,acc,out):
    y=np.linspace(0,1,H)[:,None,None];x=np.linspace(0,1,W)[None,:,None]
    a=np.array(c1,float);b=np.array(c2,float)
    t=np.clip(.15+.75*y**1.3,0,1)+np.zeros((1,W,1))
    im=Image.fromarray((a*(1-t)+b*t).astype('uint8')).convert('RGBA');d=ImageDraw.Draw(im)
    # ondas suaves embaixo, como no rótulo real
    from PIL import ImageFilter
    ov=Image.new('L',(W,H),0);od=ImageDraw.Draw(ov)
    pts=[(i,H*.86+26*math.sin(i/W*math.pi*2.0+.6)) for i in range(0,W+20,8)]+[(W,H),(0,H)]
    od.polygon(pts,fill=60);ov=ov.filter(ImageFilter.GaussianBlur(6))
    im.paste((255,255,255,255),(0,0),ov)
    cx=W//2;cw=720
    L=LOGO.resize((int(LOGO.width*150/LOGO.height),150),Image.LANCZOS);im.alpha_composite(L,(int(cx-L.width/2),62))
    f,s=fitfont(d,name.upper(),'Poppins-Bold.ttf',cw,172,4)
    ctext(d,cx,236+(172-s)//2,name.upper(),f,(30,26,30),sp=4)
    ctext(d,cx,428,'ESSÊNCIA AROMÁTICA',F('Poppins-Medium.ttf',54),(48,42,46),sp=2)
    pf=F('Poppins-Bold.ttf',44);pw=d.textlength('PREMIUM',font=pf)+130
    d.rounded_rectangle([cx-pw/2,512,cx+pw/2,588],radius=38,fill=tuple(max(0,v-28) for v in acc));ctext(d,cx,523,'PREMIUM',pf,(48,38,30),sp=3)
    ctext(d,cx,618,'INSPIRAÇÃO OLFATIVA · LINHA PREMIUM',F('Poppins-Medium.ttf',30),(60,52,56),sp=1)
    mf=F('Poppins-Bold.ttf',44);mw=d.textlength('100ML',font=mf)+90
    d.rounded_rectangle([cx-mw/2,676,cx+mw/2,744],radius=34,outline=(30,26,30),width=5);ctext(d,cx,686,'100ML',mf,(30,26,30),sp=2)
    im.convert('RGB').save(out)
def classic(name,out):
    rng=np.random.default_rng(len(name))
    im=Image.fromarray((np.ones((H,W,3))*[250,249,246]+rng.normal(0,1.2,(H,W,1))).clip(0,255).astype('uint8')).convert('RGBA');d=ImageDraw.Draw(im)
    gold=(226,166,32);cx=W//2;cw=620
    for y0 in (40,H-80):d.rectangle([0,y0,W,y0+40],fill=gold)
    my=230
    for rr,n in ((112,32),(84,24),(56,16)):
        d.arc([cx-rr,my-rr,cx+rr,my+rr],180,360,fill=(28,24,22),width=5)
        for i in range(n+1):
            t=math.pi*i/n;d.line([cx+math.cos(t)*(rr-24),my-math.sin(t)*(rr-24),cx+math.cos(t)*rr,my-math.sin(t)*rr],fill=(28,24,22),width=4)
    L=LOGO.resize((int(LOGO.width*100/LOGO.height),100),Image.LANCZOS);im.alpha_composite(L,(int(cx-L.width/2),my+4))
    d.rectangle([cx-300,346,cx+300,354],fill=gold)
    f,s=fitfont(d,name.upper(),'Lora-Variable.ttf',cw,140,5)
    try:f.set_variation_by_axes([700])
    except Exception:pass
    ctext(d,cx,372+(140-s)//2,name.upper(),f,(26,22,20),sp=5)
    d.rectangle([cx-300,544,cx+300,552],fill=gold)
    ctext(d,cx,580,'ESSÊNCIA AROMÁTICA',F('Poppins-Medium.ttf',40),(60,52,46),sp=4)
    ctext(d,cx,640,'Perfumaria exclusiva · Ginger',F('Lora-Italic-Variable.ttf',36),(90,78,64))
    ctext(d,cx,730,'100ml',F('Poppins-Medium.ttf',54),(26,22,20),sp=1)
    im.convert('RGB').save(out)
if __name__=='__main__':
    premium('Laya',(252,214,182),(236,146,86),(246,206,160),'l3_laya.png')
    premium('Ariana',(230,216,248),(176,142,226),(214,196,240),'l3_ariana.png')
    premium('Prohibited',(208,228,252),(110,166,236),(176,212,246),'l3_prohibited.png')
    premium('Lady Miss',(250,212,214),(226,140,156),(244,204,206),'l3_ladymiss.png')
    for n in ('Girl Blush','Wild','Lina'):classic(n,'l3_'+n.lower().replace(' ','')+'.png')
