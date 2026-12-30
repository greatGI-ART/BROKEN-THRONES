import os
from PIL import Image,ImageStat
D='/home/claude/grade/orig/';A='/home/claude/broken-thrones/www/art/'
def go(src,key,g):
    im=Image.open(D+src).convert('RGB');w,h=im.size;t=16/9
    if w/h>t:c=int(h*t);im=im.crop(((w-c)//2,0,(w-c)//2+c,h))
    else:c=int(w/t);im=im.crop((0,(h-c)//2,w,(h-c)//2+c))
    im=im.resize((1024,576),Image.LANCZOS).point([int(255*(i/255)**g+.5) for i in range(256)]*3);im.save(A+key+'.webp',quality=84,method=6);print(key,round(ImageStat.Stat(im.convert('L')).mean[0]),os.path.getsize(A+key+'.webp')//1024,'KB')
go('The Crossed Spears at Dusk.png','caelanfallen',.92);go('Chained Captives Beneath Black Sails.png','taken',.88);go('The Iron Mask Over Broken Ormana.png','ormwins',.86)
for f in os.listdir(D):
    if f=='Caelan in the rain.png':go(f,'caelanrain',.9)
