from PIL import Image,ImageStat
import os
U='/mnt/user-data/uploads/Downloads/';A='/home/claude/broken-thrones/www/art/'
def go(src,key,g=.96):
    im=Image.open(U+src).convert('RGB');w,h=im.size;t=16/9
    if w/h>t:c=int(h*t);im=im.crop(((w-c)//2,0,(w-c)//2+c,h))
    else:c=int(w/t);im=im.crop((0,(h-c)//2,w,(h-c)//2+c))
    im=im.resize((1024,576),Image.LANCZOS).point([int(255*(i/255)**g+.5) for i in range(256)]*3);im.save(A+key+'.webp',quality=84,method=6);print(key,(w,h),round(ImageStat.Stat(im.convert('L')).mean[0]),os.path.getsize(A+key+'.webp')//1024,'KB')
go('Weathered Knight at the Joust.png','spear');go('Armored Knight’s Muddy Jousting Charge.png','lance');go('A Knight’s Final Farewell.png','fall');go('Three Kings Beneath Stormy Banners.png','crowns');go('Defiant King Beneath Stormy Banners.png','pl_c_take');go('Defiant King Beneath Stormy Banners.png','pl_c_defiant');go('Gemini_Generated_Image_9d9647a411f92bc0.jpeg','caelanrain',.9)
s=open('game.142.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("cam:[.5,.45,1.02,.6,.35,1.22],t:'The last joust',x:'The final day. The crowd roars as King Halvard himself rides into the lists, against a knight in plain armour whose name no herald calls. The lances come down. The stranger’s lance is not blunted.',bg:'dirt',tint:'rgba(0,0,0,.1)'},","cam:[.5,.45,1.02,.5,.34,1.2],t:'The last joust',x:'The final day. The crowd roars as King Halvard himself rides into the lists in his old armour. Across the field waits a knight whose name no herald calls.',bg:'dirt',tint:'rgba(0,0,0,.05)'},\n {img:'lance',run:'spear',fx:['dust'],cam:[.5,.45,1.0,.48,.4,1.34],t:'The stranger',x:'He wears plain armour and carries no sign. The lances come down. The stranger’s lance is not blunted.',bg:'dirt',tint:'rgba(0,0,0,.05)'},")
R("{img:'spear',fx:['dust'],cam:[.5,.5,1.12,.5,.45,1.02],t:'Those who came for your father'","{img:'lance',fx:['dust'],cam:[.5,.5,1.12,.5,.45,1.02],t:'Those who came for your father'")
R('"spear":"art/spear.webp"','"spear":"art/spear.webp","lance":"art/lance.webp"')
for k,o in (('pl_c_defiant',75),('pl_c_take',75),('crowns',87),('fall',87),('caelanrain',137)):R('"%s":%d'%(k,o),'"%s":143'%k)
R('"spear":87','"spear":143,"lance":143')
open('game.html','w',encoding='utf-8').write(s)
R("{img:'fall',fx:['dust'],cam:[.5,.5,1.04,.48,.52,1.2]","{img:'fall',fx:['dust'],cam:[.5,.62,1.26,.47,.62,1.34]")
open('game.html','w',encoding='utf-8').write(s)
