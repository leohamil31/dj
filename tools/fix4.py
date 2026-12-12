import json,re
from PIL import Image
K=1241/595.0
x=open('x4/c4.xml').read()
imgs={}
for num,body in re.findall(r'<page number="(\d+)"[^>]*>(.*?)</page>',x,re.S):
    L=[]
    for t,l,w,h,src in re.findall(r'<image top="(-?\d+)" left="(-?\d+)" width="(-?\d+)" height="(-?\d+)" src="([^"]+)"',body):
        t,l,w,h=map(int,(t,l,w,h));x0,x1=sorted((l,l+w));y0,y1=sorted((t,t+h))
        x0,y0=max(0,x0),max(0,y0);x1,y1=min(595,x1),min(842,y1)
        if (x1-x0)*(y1-y0)<2000 or (x1-x0)>560 and (y1-y0)>700:continue
        L.append((x0,y0,x1,y1))
    imgs[int(num)]=L
items=json.load(open('items4c.json'))
bad=['tampa_spray_rosca_18','tampa_spray_rosca_28','tampa_spray_pet_rosca_24','cilindro_120ml','redondo_preto_fosco_200ml','square_250ml','square_fosco_250ml','cubo_preto_fosco_250ml','texas_degrade_branco_250ml','tampa_spray_pet_15','tampa_spray_14','pavio_bege','pavio_vermelho','olivem_300','pet_120ml','pet_1_litro','parafina_em_barra','pavio_cinza','pet_240ml','pet_200ml','pet_310ml']
for it in items:
    if it['key'] not in bad:continue
    t=it['top'];side_left=it['left']>=290
    best=None
    for r in imgs[it['page']]:
        x0,y0,x1,y1=r;cx=(x0+x1)/2
        if it['title'].startswith('Tampa'):
            ok=abs(x0-it['left'])<60 and y0>t and y0<t+60
        else:
            ok=(cx<300)==side_left and y0-40<t<y1+10 and (y1-y0)>80
        if ok:
            a=(x1-x0)*(y1-y0)
            if not best or a>best[0]:best=(a,r)
    print(it['key'],best)
    if best:
        x0,y0,x1,y1=best[1];im=Image.open(f"h4-{it['page']:02d}.png").crop((int(x0*K),int(y0*K),int(x1*K),int(y1*K)))
        im.convert('RGB').save(f"crops/{it['key']}.jpg",quality=92)
