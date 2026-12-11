import subprocess,numpy as np,json
from PIL import Image,ImageFilter
E=['laya','ariana','prohibited','ladymiss','girlblush','wild','lina']
d=json.load(open('/home/claude/dj2/assets/images/imagens.json'))
def bg(n):
    y,x=np.mgrid[0:n,0:n];cx,cy=n*.5,n*.4;dd=np.clip(np.sqrt((x-cx)**2+(y-cy)**2)/(n*.78),0,1)[...,None]
    c0=np.array([255,252,246]);c1=np.array([242,234,220]);c2=np.array([222,210,190])
    return Image.fromarray(np.where(dd<.6,c0+(c1-c0)*(dd/.6),c1+(c2-c1)*((dd-.6)/.4)).astype('uint8')).convert('RGBA')
for k in E:
    im=Image.open(f'lab_{k}.png').convert('RGB');open(f'lab_{k}.rgb','wb').write(im.tobytes())
    subprocess.run(['./rt',f'lab_{k}.rgb','1100','660',f'r_{k}.rgba','880','1360'],check=True)
    r=Image.frombytes('RGBA',(880,1360),open(f'r_{k}.rgba','rb').read())
    cut=r.resize((440,680),Image.LANCZOS);cut.save(f'/home/claude/dj2/assets/img/b_{k}.webp','WEBP',quality=90,method=6)
    # versão quadrada com fundo de estúdio
    sq=bg(1440);b=r.resize((int(880*1.16),int(1360*1.16)),Image.LANCZOS);sq.alpha_composite(b,((1440-b.width)//2,1440-b.height+40))
    sq.convert('RGB').resize((720,720),Image.LANCZOS).save(f'/home/claude/dj2/assets/img/e_{k}.webp','WEBP',quality=88,method=6)
    print(k,flush=True)
