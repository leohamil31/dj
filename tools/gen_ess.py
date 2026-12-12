import numpy as np,math,cv2,json,re,unicodedata,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
G='/usr/share/fonts/truetype/google-fonts/'
base=Image.open('/home/claude/work/c_laya.png');A=np.asarray(base).astype(np.float32);H,W=A.shape[:2]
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
    return w
def fit(d,t,fn,maxw,start,w=None,sp=3):
    s=start
    while s>40:
        f=font(fn,s,w);tw=sum(d.textlength(ch,font=f) for ch in t)+sp*(len(t)-1)
        if tw<=maxw:return f,s
        s-=4
    return font(fn,s,w),s
def wrap(name):
    if len(name)<=11:return [name]
    ws=name.split();best=None
    for i in range(1,len(ws)):
        a,b=' '.join(ws[:i]),' '.join(ws[i:]);m=max(len(a),len(b))
        if not best or m<best[0]:best=(m,[a,b])
    return best[1] if best else [name]
STY={
 'djmorch':dict(bg=(248,243,234),band=(92,36,32),acc=(201,149,42),ink=(58,21,19),line='AROMAS DJ MORCH',serif=True),
 'ginger':dict(bg=(251,250,247),band=(226,166,32),acc=(226,166,32),ink=(26,22,20),line='EXCLUSIVA GINGER',serif=True,mandala=True),
 'gingerperf':dict(bg=(251,250,247),band=(226,166,32),acc=(226,166,32),ink=(26,22,20),line='PERFUMARIA · GINGER',serif=True,mandala=True),
 'vollmens':dict(bg=(236,226,208),band=(70,60,48),acc=(150,120,80),ink=(40,34,28),line='VOLLMENS',serif=False),
 'leaf':dict(bg=(232,242,226),band=(76,120,72),acc=(120,168,104),ink=(32,58,34),line='LEAF',serif=False),
}
def label(name,st):
    S=STY[st];LW,LH=int(math.pi*r),Y1-Y0;cx=LW/2;maxw=560
    rng=np.random.default_rng(len(name))
    im=Image.fromarray((np.ones((LH,LW,3))*S['bg']+rng.normal(0,1.2,(LH,LW,1))).clip(0,255).astype('uint8')).convert('RGBA');d=ImageDraw.Draw(im)
    for y0 in (26,LH-56):d.rectangle([0,y0,LW,y0+30],fill=S['band'])
    if S.get('mandala'):
        my=150
        for rr,n in ((92,32),(68,24),(44,16)):
            d.arc([cx-rr,my-rr,cx+rr,my+rr],180,360,fill=(28,24,22),width=4)
            for i in range(n+1):
                t=math.pi*i/n;d.line([cx+math.cos(t)*(rr-20),my-math.sin(t)*(rr-20),cx+math.cos(t)*rr,my-math.sin(t)*rr],fill=(28,24,22),width=3)
        L=logo.resize((int(logo.width*70/logo.height),70),Image.LANCZOS);im.alpha_composite(L,(int(cx-L.width/2),my+6));ytop=250
    elif st in ('vollmens','leaf'):
        ctext(d,cx,120,S['line'],font('Poppins-Bold.ttf',64),S['band'],sp=14);ytop=250
    else:
        L=logo.resize((int(logo.width*84/logo.height),84),Image.LANCZOS);im.alpha_composite(L,(int(cx-L.width/2),90))
        ctext(d,cx,196,S['line'],font('Poppins-Medium.ttf',24),S['acc'],sp=6);ytop=250
    d.rectangle([cx-250,ytop,cx+250,ytop+6],fill=S['acc'])
    lines=wrap(name.upper());fn='Lora-Variable.ttf' if S['serif'] else 'Poppins-Bold.ttf'
    start=112 if len(lines)==1 else 78
    f,s=min((fit(d,l,fn,maxw,start,700 if S['serif'] else None) for l in lines),key=lambda x:x[1])
    y=ytop+22+(0 if len(lines)==2 else 6)
    for l in lines:ctext(d,cx,y,l,f,S['ink'],sp=3);y+=int(s*1.12)
    y=max(y+14,ytop+150);d.rectangle([cx-250,y,cx+250,y+6],fill=S['acc'])
    ctext(d,cx,y+26,'ESSÊNCIA AROMÁTICA',font('Poppins-Medium.ttf',30),S['ink'],sp=4)
    if S.get('mandala'):ctext(d,cx,y+72,S['line'].title().replace('Ginger','Ginger'),font('Lora-Italic-Variable.ttf',28),(90,78,64))
    ctext(d,cx,LH-140,'100ml',font('Poppins-Medium.ttf',44),S['ink'],sp=1)
    return np.asarray(im.convert('RGB')).astype(np.float32)/255
Lum=A[Y0:Y1,:,:3].mean(2)
s=np.percentile(Lum,75,axis=0);s=np.convolve(s,np.ones(9)/9,'same');s=s/np.percentile(s[int(c-60):int(c+60)],60);s=np.clip(s,0,1.08)
xs=np.arange(W);dx=np.clip((xs-c)/r,-1,1);th=np.arcsin(dx);cyl=.80+.20*np.sqrt(np.clip(np.cos(th),0,1))
gloss=.10*np.exp(-((th+.62)/.16)**2)+.05*np.exp(-((th-.75)/.12)**2)
def bottle(name,st):
    lab=label(name,st);LH,LW=lab.shape[:2]
    u=(.5+th/math.pi)*(LW-1);u0=np.floor(u).astype(int);u1=np.minimum(u0+1,LW-1);fu=(u-u0)[None,:,None]
    samp=lab[:,u0]*(1-fu)+lab[:,u1]*fu
    new=np.clip(samp*(s*cyl)[None,:,None]+gloss[None,:,None],0,1)*255
    new=cv2.GaussianBlur(new.astype(np.float32),(0,0),.9)+np.random.default_rng(3).normal(0,1.6,new.shape[:2]+(1,))
    out=A.copy();m=A[Y0:Y1,:,3:4]/255;out[Y0:Y1,:,:3]=new*m+A[Y0:Y1,:,:3]*(1-m)
    return Image.fromarray(out.clip(0,255).astype('uint8'),'RGBA')
_bg=None
def square(c,n=720):
    global _bg
    if _bg is None:
        y,x=np.mgrid[0:1440,0:1440];dd=np.clip(np.sqrt((x-720)**2+(y-576)**2)/(1440*.78),0,1)[...,None]
        c0=np.array([255,252,246]);c1=np.array([242,234,220]);c2=np.array([222,210,190])
        _bg=Image.fromarray(np.where(dd<.6,c0+(c1-c0)*(dd/.6),c1+(c2-c1)*((dd-.6)/.4)).astype('uint8')).convert('RGBA')
        sh=Image.new('L',(1440,1440),0);ImageDraw.Draw(sh).ellipse([720-275,1262,720+300,1318],fill=95);sh=sh.filter(ImageFilter.GaussianBlur(30))
        sh2=Image.new('L',(1440,1440),0);ImageDraw.Draw(sh2).ellipse([720-230,1282,720+230,1300],fill=150);sh2=sh2.filter(ImageFilter.GaussianBlur(8))
        _bg.paste((70,52,40,255),(0,0),sh);_bg.paste((50,36,28,255),(0,0),sh2)
    sq=_bg.copy();k=1100/c.height;b=c.resize((int(c.width*k),1100),Image.LANCZOS)
    sq.alpha_composite(b,((1440-b.width)//2,1292-b.height));return sq.convert('RGB').resize((n,n),Image.LANCZOS)
if __name__=='__main__':
    for nm,st in [('Absinto','djmorch'),('Lavender and Musk Candle','vollmens'),('Yum Marshmallow','gingerperf'),('Mamãe e Bebê','leaf'),('Sandalo e Especiarias','ginger')]:
        square(bottle(nm,st),360).save('/tmp/s/t_'+st+'.png')
    ims=[Image.open('/tmp/s/t_'+s+'.png') for s in ['djmorch','vollmens','gingerperf','leaf','ginger']]
    S=Image.new('RGB',(360*5,360));[S.paste(im,(i*360,0)) for i,im in enumerate(ims)];S.save('/tmp/s/ess.png')
