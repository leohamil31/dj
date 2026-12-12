import json,re,unicodedata,os
from PIL import Image
import gen_ess as G
OUT='/home/claude/dj2/assets/img/';slug=lambda s:re.sub(r'[^a-z0-9]+','_',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()).strip('_')
P=[];IMG={}
def addp(id,name,cat,desc,tag='',marca='djmorch',img=None,vopts=None,off=False):
    if any(p['id']==id for p in P):id=id+'_2'
    P.append(dict(id=id,name=name,cat=cat,desc=desc,tag=tag,marca=marca,vopts=vopts,off=off));
    if img:IMG[id]=img
def photo(src,key):
    dst=OUT+'c_'+key+'.webp'
    if not os.path.exists(dst):
        im=Image.open(src).convert('RGB');im.thumbnail((900,900),Image.LANCZOS);im.save(dst,'WEBP',quality=82,method=6)
    return 'assets/img/c_'+key+'.webp'
ESS_DESC='Essência versátil e lipossolúvel para sabonetes artesanais, velas, perfumes, body splash e aromatizadores, respeitando as indicações de uso de cada aplicação.'
# ---------- essências ----------
txt3=open('3.pdf.txt').read()
dj=[];
for line in txt3.split('AROMAS DJ MORCH')[1].split('ESSÊNCIAS VOLLMENS')[0].splitlines():
    for part in re.split(r'\s{3,}',line.strip()):
        part=part.strip()
        if not part or 'versáteis' in part or 'histór' in part or 'respeitando' in part or 'de sabonetes' in part or 'Porque' in part:continue
        dj.append(part)
# junta "Águas de verão" + "(indisponível)"
fix=[]
for p in dj:
    if p=='(indisponível)' and fix:fix[-1]+=' (indisponível)'
    else:fix.append(p)
dj=fix
dj=[('Águas de verão (indisponível)' if x=='Águas de verão' else 'Cascas e folhas' if x=='Cascas e folhas (indisponível)' else x) for x in dj]
voll=['Lavanda Inglesa','Chá Branco','Vanilla','Figo Arabesco','Néroli e Frangipani','Flower Citric Orange','Cereja e Avelã','Alecrim com Bambu','Alecrim Rich','Lavender and Musk Candle','Limoncello Ice Cream','Sunset Tropical','Wood and Leaves']
gex=['Alecrim','Bamboo','Cascas e Folhas','Chá Branco','Citrus Veil','Figo Negro','Flor de Figo','Gengibre e Sândalo','Orchid Noir','Peony Flower','Pitanga Negra','Rosa Mosqueta','Sândalo e Especiarias','Sândalo e Patchouli','Sea Salt','Vanilla e Amêndoas','Vanila Lu']
perf=re.findall(r'^(.+?) - (Inspiração Olfativa .+)$',open('1.pdf.txt').read(),re.M)
perf=[(a.strip(),b.strip()) for a,b in perf]
prem={'Laya','Prohibited','Ariana','Lady Miss'}
leaf=[(a,b) for a,b in perf if a in('Mamãe e Bebê','Love Spell','Glamour','Giovana Baby')]
gperf=[(a,b) for a,b in perf if a not in prem and (a,b) not in leaf]
def ess(name,st,marca,desc,tag='',off=False,id=None):
    k=id or 'es_'+slug(st+' '+name)
    if not id:
        dst=OUT+k+'.webp'
        if not os.path.exists(dst):G.square(G.bottle(name,st),640).save(dst,'WEBP',quality=84,method=6)
        img='assets/img/'+k+'.webp'
    else:img=None
    addp(k,'Essência '+name+(' 100ml' if marca in('ginger',) and st=='gingerperf' else ''),'essencias',desc,tag,marca,img,off=off)
# premium Ginger (fotos reais)
pdesc={a:b for a,b in perf}
for nm,id in [('Laya','e_laya'),('Ariana','e_ariana'),('Prohibited','e_prohibited'),('Lady Miss','e_ladymiss')]:
    addp(id,'Essência '+nm+' 100ml','essencias',pdesc[nm]+'. Linha Premium Ginger: mais concentrada e intensa — use 1% na receita no lugar dos 3% habituais.','Lançamento','ginger')
for a,b in gperf:
    sid={'Girl Blush':'e_girlblush','Wild':'e_wild','Lina':'e_lina'}.get(a)
    if sid:addp(sid,'Essência '+a+' 100ml','essencias',b+'. Linha de perfumaria exclusiva Ginger para perfume, body splash e aromatizadores.','Lançamento','ginger')
    else:ess(a,'gingerperf','ginger',b+'. Linha de perfumaria exclusiva Ginger para perfume, body splash e aromatizadores.','Novo')
for n in gex:ess(n,'ginger','ginger','Essência exclusiva Ginger. '+ESS_DESC)
for n in voll:ess(n,'vollmens','vollmens',('Os clássicos Vollmens. ' if voll.index(n)<7 else 'Lançamento exclusivo Vollmens. ')+ESS_DESC,'' if voll.index(n)<7 else 'Novo')
for a,b in leaf:ess(a,'leaf','leaf',b+'. '+ESS_DESC)
for n in dj:
    off='indispon' in n;nm=n.replace(' (indisponível)','').strip()
    ess(nm,'djmorch','djmorch','Aromas DJ Morch — porque todo aroma carrega uma história. '+ESS_DESC,'Indisponível' if off else '',off=off)
# ---------- catálogo 4 ----------
it4=json.load(open('items4c.json'))
def cat4(o):
    s=o['sec'];p=o['page']
    if 'Vidros' in s:return 'vidros'
    if s.startswith('Tampas'):return 'tampas'
    if 'Vela' in s and 'Frascos' in s:return 'fvelas'
    if 'Formas' in s:return 'formas'
    if 'Varetas' in s:return 'varetas'
    if 'Difusores' in s:return 'difusores'
    if 'Base para Sabonete' in s:return 'basesab'
    if 'Utens' in s:return 'utensilios'
    if p==26:return 'liquidos'
    if 'Body' in s:return 'bodysplash'
    if p in(28,29):return 'ceras'
    if 'Aditivos' in s:return 'aditivos'
    if 'Manteigas' in s:return 'manteigas'
    if 'Pavios' in s:return 'pavios'
    if 'PET' in s or p>=39:return 'pet'
    return 'outros'
best={'Square Preto Brilhoso 250ml','Cera de Coco T02','Base Glicerinada Transparente'}
for o in it4:
    c=cat4(o);t=o['title'].strip()
    name=('Frasco '+t) if c=='vidros' or (c=='pet' and not t.startswith('Frasco')) else t
    d=(o['desc']+' '+o.get('avail','')).strip();d=re.sub(r'\s+',' ',d).replace('Disponível nas cores:','').replace('Cores disponíveis','').strip()
    vo=None
    if c=='vidros':vo=['luxo','sab'] if re.search(r'^(Estrela|Texas (Transparente|Fosco|Preto Fosco)|Abaulado (Transparente|Preto)|Jolie)',t) else ['luxo','sab','spray']
    if c=='pet':
        av=o.get('avail','')
        m=[k for k,w in (('lacre','lacre'),('gatilho','gatilho'),('sab','saboneteira'),('spray','spray'),('flip','flip')) if w in av]
        vo=m or None
    if c=='tampas':d='Tampa para frascos: '+t.split(' rosca')[0].lower().replace('tampa ','')+', '+('rosca '+t.split('rosca ')[1] if 'rosca' in t else '')+'. Vedação segura e acabamento profissional para aromatizadores, saboneteiras e cosméticos artesanais.'
    key=slug(name);addp(key,name,c,d,'Mais vendido' if t in best else '','djmorch',photo('final/'+o['key']+'.jpg',key),vo)
gi=json.load(open('gridItems.json'))
for n,k,t in gi:
    if k.startswith('extrato'):
        if t=='Rosa Mosqueta':addp('e_rosa','Extrato Glicólico Rosa Mosqueta','extratos','Fortalece os cabelos, hidrata e nutre a pele, com ação regeneradora. Ideal para sabonetes, cremes e cosméticos artesanais.','','djmorch');continue
        addp(k,'Extrato Glicólico '+t,'extratos','Extrato glicólico concentrado e fácil de incorporar, com propriedades naturais para cremes, loções, sabonetes líquidos e produtos artesanais.','','djmorch',photo('final/'+k+'.jpg',k))
    else:
        cv='corvela' if 'vela' in k else 'corsab'
        addp(k,('Corante para Vela ' if cv=='corvela' else 'Corante para Sabonete ')+t,cv,('Cores vivas e uniformes para velas personalizadas, decorativas e aromáticas, com acabamento profissional.' if cv=='corvela' else 'Cores vivas e uniformes para sabonetes artesanais, fáceis de dosar e misturar, com excelente resistência.'),'','djmorch',photo('final/'+k+'.jpg',k))
# ---------- catálogo 2 ----------
for o in json.load(open('items2.json')):
    t=o['title'];s=o['sec']
    if s=='Copos':name='Copo '+t;c='copos'
    elif s=='Tampas':name=t if t.startswith('Fecho') else 'Tampa para Copo '+t;c='copos'
    else:name=t;c='potes'
    d=o['desc']+(' Tamanhos: '+o['sizes']+'.' if o['sizes'] and s!='Tampas' or (s=='Tampas' and 'ml' in o['sizes']) else '')
    addp(slug(name),name,c,d,'','djmorch',photo('final/'+o['key']+'.jpg',o['key']))
# kit body splash (post)
addp('body','Kit Body Splash para Iniciante','bodysplash','Kit completo para começar a produzir seu body splash: base, frascos com válvula spray e tudo o que você precisa para personalizar.','Lançamento','djmorch')
json.dump(dict(P=P,IMG=IMG),open('products.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(len(P),Counter(p['cat'] for p in P),Counter(p['marca'] for p in P))
