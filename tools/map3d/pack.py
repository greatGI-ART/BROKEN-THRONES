# one terrain picture, earth colours baked in, plus all figures, as data for the game file
from PIL import Image
import numpy as np,json,base64,io
D='/home/claude/m3d/'
rd=lambda f:np.asarray(Image.open(D+f).convert('RGBA')).astype(np.float32)
A=rd('terrain.png')[...,:3];B=rd('isle.png')[...,:3]
pix=np.frombuffer(open(D+'o_pix.bin','rb').read(),np.int8).reshape(925,1400);m=np.isin(pix,[30,31,32])
from PIL import ImageFilter
M=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(9)).resize((2800,1850),0)).astype(np.float32)[...,None]/255
C=A*(1-M)+B*M;r,G,b=C[...,0],C[...,1],C[...,2];cl=lambda x:np.clip(x,0,1)
l=.3*r+.6*G+.1*b;gn=cl((G-b-14)/46)*cl((G-r*.86+4)/20);wd=cl((104-l)/36);q=gn*(.84-.52*wd);L=l*(.80+.06*wd)
r=r+(L*1.17-r)*q;G=G+(L*.95-G)*q;b=b+(L*.66-b)*q;l=.3*r+.6*G+.1*b;S=1.12
k=lambda x:(lambda x:255*(x+.16*x*(1-x)*(2*x-.55)))(cl((l+(x-l)*S)/255))
O=np.stack([k(r),k(G)*1.01,k(b)],-1)
# only the land is ever shown: keep the sea flat so the file stays small
land=np.asarray(Image.fromarray(((pix!=-1)*255).astype('uint8')).filter(ImageFilter.MaxFilter(9)).resize((2800,1850),0))>0;O[~land]=(150,120,80)
im=Image.fromarray(np.clip(O,0,255).astype('uint8'));im.save(D+'land.png')
def enc(im,q):
    f=io.BytesIO();im.save(f,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
o={'land':enc(im,80),'fig':{}};SC=.84
for kd in('sword','spear','bow','knight','king','ram','cat'):
    I=json.load(open(D+'sq/%s.json'%kd));a=Image.open(D+'sq/%s.png'%kd);n=Image.open(D+'sq/%s_m.png'%kd);w,h=round(I['w']*SC),round(I['h']*SC)
    cols=1 if 0 else 12
    # premultiplied shrink, frame by frame so nothing bleeds
    X=Image.new('RGBA',(w*12,h*2));Y=Image.new('L',(w*12,h*2))
    for r0 in(0,1):
        for f in range(12):
            bx=(f*I['w'],r0*I['h'],(f+1)*I['w'],(r0+1)*I['h']);X.paste(a.crop(bx).convert('RGBa').resize((w,h),1).convert('RGBA'),(f*w,r0*h));Y.paste(n.crop(bx).resize((w,h),1),(f*w,r0*h))
    ppm=(250/3.45 if I['w']==250 else 190/2.5)*SC
    o['fig'][kd]=dict(w=w,h=h,ax=I['ax'],ay=I['ay'],p=round(ppm,3),s=I['s'],a=enc(X,84),m=enc(Y,75));print(kd,len(o['fig'][kd]['a'])//1024,len(o['fig'][kd]['m'])//1024)
t=json.dumps(o,separators=(',',':'));open(D+'mapart.json','w').write(t);print('land',len(o['land'])//1024,'all KB',len(t)//1024)
