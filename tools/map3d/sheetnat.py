exec(open('/home/claude/m3d/nat.py').read())
from PIL import Image,ImageOps
k=sys.argv[1];o=mkn(k);w,h,ort,cz=szn(k);setup(o,w,h,28,ort,cz);A=Image.new('RGBA',(w*12,h*2));B=Image.new('L',(w*12,h*2))
for r in(0,1):
    for i in range(12):
        posen(o,i/12*2*pi,r,k);both(o,'/tmp/q_'+k);A.paste(ImageOps.mirror(Image.open('/tmp/q_%s.png'%k)),(i*w,r*h));B.paste(ImageOps.mirror(Image.open('/tmp/q_%s_m.png'%k).convert('L')),(i*w,r*h))
g=wcv(bpy.context.scene,bpy.context.scene.camera,Vector((0,0,0)))
A.save('sq/%s.png'%k);B.save('sq/%s_m.png'%k);json.dump(dict(w=w,h=h,ax=round(1-g.x,4),ay=round(1-g.y,4),s=0,ppm=h/ort),open('sq/%s.json'%k,'w'));print('DONE',k)
