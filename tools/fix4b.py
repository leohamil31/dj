import json,cv2,numpy as np
K=1241/595.0
items={o['key']:o for o in json.load(open('items4c.json'))}
ks=['cilindro_120ml','redondo_preto_fosco_200ml','square_250ml','square_fosco_250ml','cubo_preto_fosco_250ml','texas_degrade_branco_250ml','tampa_spray_rosca_28','tampa_spray_pet_rosca_24','parafina_em_barra','olivem_300','pavio_cinza','pavio_bege','pavio_vermelho','pet_120ml','pet_240ml','pet_200ml','pet_310ml','pet_1_litro']
for k in ks:
    it=items[k];a=cv2.imread(f"h4-{it['page']:02d}.png");H,W=a.shape[:2]
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)
    var=cv2.blur(g*g,(9,9))-cv2.blur(g,(9,9))**2
    notwhite=(a.min(axis=2)<225)
    m=((var>6)|notwhite).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((25,25),np.uint8))
    t=int(it['top']*K);l=int(it['left']*K)
    if it['title'].startswith('Tampa'):
        tx,ty=l+int(70*K),t+int(70*K)
    else:
        tx=int(W*.75) if it['left']<290 else int(W*.25);ty=t+int(50*K)
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    # componente sob o ponto-alvo; se fundiu com vizinhos, limita à metade e à faixa
    c=lab[ty,tx];x,y,w,h,_=st[c]
    if not it['title'].startswith('Tampa'):
        hx0,hx1=(W//2-20,W) if it['left']<290 else (0,W//2+20)
        x0,x1=max(x,hx0),min(x+w,hx1)
        # faixa vertical: linhas onde a componente ocupa >60% da largura da metade
        sub=(lab[:,x0:x1]==c).mean(1);rows=np.flatnonzero(sub>.6)
        # trecho contínuo que contém ty
        r0=r1=ty
        while r0>0 and sub[r0-1]>.6:r0-=1
        while r1<H-1 and sub[r1+1]>.6:r1+=1
        y,h=r0,r1-r0;x,w=x0,x1-x0
    print(k,(x,y,w,h))
    cv2.imwrite(f'crops/{k}.jpg',a[y:y+h,x:x+w],[cv2.IMWRITE_JPEG_QUALITY,92])
