import re,sys
sys.argv=['x'];import importlib.util
spec=importlib.util.spec_from_file_location('b','bottles.py');src=open('bottles.py').read()
src=src.split("out={}")[0]  # only defs + lists
ns={};exec(src,ns)
E=ns['E'];A=ns['A'];bottle=ns['bottle']
out={}
for n,l,c,a in E: out[n]=bottle(n,l,c,amber=True,sub='ESSÊNCIA OLEOSA PREMIUM',ml='100 ml',acc=a)
for n,l,c,a in A: out[n]=bottle(n,l,c,amber=True,sub='ESSÊNCIA OLEOSA',acc=a)
out['Lady Miss']=bottle('Lady Miss','#D46C93','#F6F0E2',amber=True,sub='ESSÊNCIA OLEOSA PREMIUM',ml='100 ml')
out['Girl Blush']=bottle('Girl Blush','#C9472F','#F6F0E2',amber=True,sub='ESSÊNCIA OLEOSA')
for n,s in out.items():
    s=s.replace('<rect width="460" height="460" fill="url(#bg)"/>','').replace('<rect y="330" width="460" height="130" fill="url(#floor)"/>','')
    s=re.sub(r'<g filter="url\(#b8\)" opacity="\.55">.*?</g>','',s,flags=re.S)
    s=re.sub(r'<g mask="url\(#rm\)" opacity="\.55">.*?</g></g>','',s,flags=re.S)
    s=re.sub(r'<ellipse cx="300" cy="414"[^>]*/>','',s)
    s=s.replace('viewBox="46 70 368 368"','viewBox="120 80 220 340"').replace('width="920" height="920"','width="660" height="1020"')
    open('t/'+n.lower().replace(' ','')+'.svg','w').write(s)
print(list(out))
