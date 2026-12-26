import sys,re
sys.path.insert(0,'/home/claude/grade')
from grade import grade
import numpy as np
from PIL import Image,ImageOps
k,n=sys.argv[1],sys.argv[2]
im=Image.open('/mnt/user-data/uploads/Downloads/Gemini_Generated_Image (%s).jpeg'%n).convert('RGB');print(im.size)
im=ImageOps.fit(im,(1024,576),Image.LANCZOS);im.save('/home/claude/grade/orig/%s.png'%k)
g=Image.fromarray(grade(np.array(im)));g.save('/home/claude/broken-thrones/www/art/%s.webp'%k,quality=84,method=6);g.save('/tmp/one.jpg')
p='/home/claude/game.html';s=open(p,encoding='utf-8').read()
i=s.index('const SCALIAS={');j=s.index('}',i)
s=s[:i]+re.sub(r"(?<=[{,])%s:'[^']*',?"%k,'',s[i:j])+s[j:]
if '"%s":"art/'%k not in s: s=s.replace('const INTROIMG={','const INTROIMG={"%s":"art/%s.webp",'%(k,k),1)
i=s.index('const ARTB={');j=s.index('}',i);a=s[i:j]
a=re.sub(r'"%s":\d+'%k,'"%s":103'%k,a) if '"%s":'%k in a else a.replace('{','{"%s":103,'%k,1)
s=s[:i]+a+s[j:];open(p,'w',encoding='utf-8').write(s)
