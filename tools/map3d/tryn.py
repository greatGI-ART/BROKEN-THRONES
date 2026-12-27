exec(open('/home/claude/m3d/nat.py').read())
import time
from PIL import Image,ImageOps
name=sys.argv[1];t=time.time();o=mkn(name);w,h,ort,cz=szn(name);f=1.7;setup(o,int(w*f),int(h*f),14,ort,cz);S=Image.new('RGB',(int(w*f)*2,int(h*f)),(112,96,62));C=dict(t=(190,225,250),o=(245,200,90),v=(250,150,200),y=(110,215,140),r=(185,210,110),m=(60,58,70),a=(224,16,24))[name[0]]
for i,(ph,wk) in enumerate(((0,0),(1.0,1))):
    posen(o,ph,wk,name);both(o,'/tmp/n_%s%d'%(name,i));im=ImageOps.mirror(Image.open('/tmp/n_%s%d.png'%(name,i)));m=ImageOps.mirror(Image.open('/tmp/n_%s%d_m.png'%(name,i)))
    a=np.asarray(im).astype(float);mm=np.asarray(m.convert('L')).astype(float)[...,None]/255;c=np.array(C)/255;rgb=a[...,:3];L=rgb.mean(2,keepdims=True)/255;v=np.clip((L-.30)/.50,0,1.15);tc=np.clip(255*(c*(.22+.80*v)+.16*np.clip(v-.8,0,1)),0,255);rgb=rgb*(1-mm)+tc*mm;im=Image.fromarray(np.dstack([rgb,a[...,3]]).astype('uint8'),'RGBA');S.paste(im,(int(w*f)*i,0),im)
S.save('/tmp/N_%s.jpg'%name,quality=90);print(name,'secs',round(time.time()-t,1))
