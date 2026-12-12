import re,json,numpy as np
from PIL import Image
x=open('x4/c4.xml').read()
fs={m[0]:(int(m[1]),m[2]) for m in re.findall(r'<fontspec id="(\d+)" size="(\d+)" family="([^"]+)"',x)}
K=1241/595.0
out=[]
pages=re.findall(r'<page number="(\d+)"[^>]*>(.*?)</page>',x,re.S)
for num,body in pages:
    num=int(num)
    if num<3:continue
    T=[]
    for t in re.findall(r'<text top="(\d+)" left="(\d+)" width="(\d+)" height="(\d+)" font="(\d+)">(.*?)</text>',body):
        sz,fam=fs[t[4]];txt=re.sub('<[^>]+>','',t[5]).replace('&amp;','&').strip()
        T.append(dict(top=int(t[0]),left=int(t[1]),w=int(t[2]),sz=sz,fam=fam.split('+')[1],t=txt))
    sec=[t['t'] for t in T if t['sz']>=40]
    heads=[t for t in T if t['sz'] in (15,16,17,18) and 'Medium' in t['fam'] and not re.match(r'^\d+$',t['t'])]
    heads.sort(key=lambda t:(t['left']>300,t['top']))
    # junta títulos de 2 linhas
    merged=[]
    for h in heads:
        if merged and abs(merged[-1]['left']-h['left'])<15 and 0<h['top']-merged[-1]['last']<26:
            merged[-1]['t']+=' '+h['t'];merged[-1]['last']=h['top']
        else: merged.append(dict(h,last=h['top']))
    for h in merged:
        # descrição: textos pequenos na mesma coluna logo abaixo
        col=[t for t in T if abs(t['left']-h['left'])<40 and h['last']<t['top']<h['last']+200 and t['sz']<=12]
        col.sort(key=lambda t:t['top'])
        desc=[];avail=[]
        for t in col:
            if 'Confira' in t['t'] or 'estoque' in t['t'] or 'Cores' in t['t'] or 'Disponív' in t['t'] or 'cores' in t['t']:
                if 'Disponív' in t['t']:avail.append(t['t'])
                continue
            if t['sz']<=11: desc.append(t['t'])
        out.append(dict(page=num,sec=' '.join(sec),title=h['t'],top=h['top'],left=h['left'],desc=' '.join(desc),avail=' '.join(avail)))
json.dump(out,open('items4.json','w'),ensure_ascii=False,indent=0)
for o in out:print(o['page'],'|',o['sec'][:22],'|',o['title'],'|',o['desc'][:70],'|',o['avail'][:40])
print(len(out))
