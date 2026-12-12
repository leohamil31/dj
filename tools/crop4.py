import json,numpy as np,re,unicodedata
from PIL import Image
items=json.load(open('items4.json'));K=1241/595.0
def slug(s):return re.sub(r'[^a-z0-9]+','_',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()).strip('_')
cache={}
def page(n):
    if n not in cache:cache[n]=np.asarray(Image.open(f'h4-{n:02d}.png').convert('RGB')).astype(np.int16)
    return cache[n]
def photomask(a):
    r,g,b=a[...,0],a[...,1],a[...,2]
    bright=(r>238)&(g>232)&(b>220)
    return ~bright
res=[]
for it in items:
    a=page(it['page']);H,W=a.shape[:2]
    t=int(it['top']*K);l=int(it['left']*K)
    if it['title'].startswith('Tampa'):
        x0,x1=l-10,l+int(160*K);y0,y1=t+int(22*K),t+int(150*K)
    else:
        if it['left']<290: x0,x1=W//2-60,W
        else: x0,x1=0,W//2+60
        y0,y1=max(0,t-int(110*K)),min(H,t+int(230*K))
    sub=photomask(a[y0:y1,x0:x1])
    rows=np.flatnonzero(sub.mean(1)>.55);cols=np.flatnonzero(sub.mean(0)>.55)
    if len(rows)<20 or len(cols)<20: print('FAIL',it['title']);continue
    # maior trecho contínuo de linhas
    def run(v):
        best=(0,0);s=v[0];p=v[0]
        for x in list(v[1:])+[10**9]:
            if x!=p+1:
                if p-s>best[1]-best[0]:best=(s,p)
                s=x
            p=x
        return best
    ra=run(rows);ca=run(cols)
    box=(x0+ca[0],y0+ra[0],x0+ca[1],y0+ra[1])
    im=Image.fromarray(a.astype('uint8')).crop(box)
    key=slug(it['title']+(' '+it['desc'] if it['title'].startswith('Tampa') or 'Varetas de Fibra' in it['title'] else ''))[:40]
    if it['title'].startswith('Tampa') or 'Varetas de Fibra' in it['title']: it['title']=it['title']+' '+it['desc'].split(' As ')[0]
    im.save(f'crops/{key}.jpg',quality=92);it['key']=key;it['box']=[int(v) for v in box];res.append(it)
json.dump(res,open('items4c.json','w'),ensure_ascii=False,indent=0)
print(len(res))
