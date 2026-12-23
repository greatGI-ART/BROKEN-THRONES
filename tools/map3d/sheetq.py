exec(open('/home/claude/m3d/troop.py').read())
from PIL import Image,ImageOps
k=sys.argv[1];o=mk(k);w,h,ort,cz=SZ[k];setup(o,w,h,32,ort,cz);A=Image.new('RGBA',(w*12,h*2));B=Image.new('L',(w*12,h*2));P=[]
for r in(0,1):
    for i in range(12):
        poset(o,i/12*2*pi,r);P.append(both(o,'/tmp/q_'+k));A.paste(ImageOps.mirror(Image.open('/tmp/q_%s.png'%k)),(i*w,r*h));B.paste(ImageOps.mirror(Image.open('/tmp/q_%s_m.png'%k).convert('L')),(i*w,r*h))
g=wcv(bpy.context.scene,bpy.context.scene.camera,Vector((0,0,0)))
A.save('sq/%s.png'%k);B.save('sq/%s_m.png'%k);d='/home/claude/srv/m3/';A.save(d+'q_%s.webp'%k,quality=88,method=5);B.save(d+'q_%s_m.webp'%k,quality=80,method=5)
json.dump(dict(w=w,h=h,ax=round(1-g.x,4),ay=round(1-g.y,4),s=P if P[0] else 0),open('sq/%s.json'%k,'w'));print(k,os.path.getsize(d+'q_%s.webp'%k)//1024,os.path.getsize(d+'q_%s_m.webp'%k)//1024)
