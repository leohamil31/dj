import json
from PIL import Image
K=1241/595.0
items=json.load(open('items4c.json'))
rows=[(183,672),(672,1172),(1172,1672)]
for it in items:
    if it['title'].startswith('Tampa'):continue
    ty=it['top']*K
    r=min(rows,key=lambda r:0 if r[0]-40<=ty<r[1]-40 else 1e9)
    if not(r[0]-40<=ty<r[1]-40):print('?',it['title']);continue
    x0,x1=(621,1241) if it['left']<290 else (0,620)
    Image.open(f"h4-{it['page']:02d}.png").convert('RGB').crop((x0+2,r[0]+2,x1-2,r[1]-2)).save(f"grid/{it['key']}.jpg",quality=92)
