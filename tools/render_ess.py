import sys,json,os,subprocess,re
sys.path.insert(0,'/home/claude/cat')
import numpy as np
from PIL import Image
import gen_ess as G
d=json.load(open('/home/claude/cat/products.json'))
todo=[p for p in d['P'] if p['id'].startswith('es_')]
print(len(todo))
for p in todo:
    st=next(s for s in ('gingerperf','djmorch','ginger','vollmens','leaf') if p['id'].startswith('es_'+s+'_'))
    name=re.sub(r'^Essência ','',p['name']).replace(' 100ml','')
    lab=(G.label(name,st)*255).clip(0,255).astype('uint8');h,w=lab.shape[:2]
    open('/tmp/ess.rgb','wb').write(lab.tobytes())
    subprocess.run(['./rt','/tmp/ess.rgb',str(w),str(h),'/tmp/ess.rgba','600','928','8.78','1.25','3.6','.95','.95','2.3','.8'],check=True,
        env={**os.environ,'CAPW':'1','NOFLOOR':'1','PROFILE':'prof.txt','LY0':'.8','LA':'1.36'})
    r=Image.frombytes('RGBA',(600,928),open('/tmp/ess.rgba','rb').read())
    c=r.crop(r.getchannel('A').point(lambda a:255 if a>4 else 0).getbbox())
    G.square(c,640).save('../assets/img/'+p['id']+'.webp','WEBP',quality=84,method=6)
print('ok')
