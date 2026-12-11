import subprocess,sys,os
from PIL import Image
P0={'laya':'.55 1.25 .5','ariana':'.55 1.25 .5','prohibited':'.55 1.25 .5','ladymiss':'.55 1.25 .5','girlblush':'.6 1.0 1.6','wild':'.6 1.0 1.6','lina':'.6 1.0 1.6'}
P={k:(v,'1.1 2.4 .95' if v.startswith('.55') else '.8 1.6 2.6') for k,v in P0.items()}
P0={k:('1.7 3.8 1.45' if v.startswith('.55') else '1.1 2.0 3.4') for k,v in P0.items()}
W,H=int(sys.argv[2]),int(sys.argv[3]);ks=sys.argv[1].split(',')
for k in ks:
    im=Image.open(f'lab_{k}.png').convert('RGB');open(f'lab_{k}.rgb','wb').write(im.tobytes())
    sig=P0[k].split();thin=P[k][1].split()
    subprocess.run(['./rt',f'lab_{k}.rgb','1100','660',f'r_{k}.rgba',str(W),str(H),'8.75',*sig,*thin],check=True,env={**os.environ,'CAPW':'1','NOFLOOR':'1'})
    Image.frombytes('RGBA',(W,H),open(f'r_{k}.rgba','rb').read()).save(f'/tmp/s/r_{k}.png')
