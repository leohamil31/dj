import subprocess,os,sys
from PIL import Image
W,H=int(sys.argv[2]),int(sys.argv[3])
for k in sys.argv[1].split(','):
    im=Image.open(f'l3_{k}.png').convert('RGB');open(f'l3_{k}.rgb','wb').write(im.tobytes())
    subprocess.run(['./rt',f'l3_{k}.rgb',str(im.width),str(im.height),f'/tmp/r3_{k}.rgba',str(W),str(H),'8.78','1.25','3.6','.95','.95','2.3','.8'],check=True,
        env={**os.environ,'CAPW':'1','NOFLOOR':'1','PROFILE':'prof.txt','LY0':'.8','LA':'1.36'})
    Image.frombytes('RGBA',(W,H),open(f'/tmp/r3_{k}.rgba','rb').read()).save(f'/tmp/s/r3_{k}.png')
