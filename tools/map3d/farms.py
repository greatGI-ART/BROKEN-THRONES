# patchwork farmland painted on the flat open ground of the finished land picture (2800x1850)
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,random,json,math,re,io,base64
D='/home/claude/m3d/';W,H=1400,925;S=2
L=Image.open(D+'land97.png').convert('RGB');A=np.asarray(L).astype(float);rd=lambda n,t:np.frombuffer(open(D+'o_%s.bin'%n,'rb').read(),t).reshape(H,W)
pix=rd('pix',np.int8).astype(int);dep=rd('dep',np.uint8);sea=rd('sea',np.uint8);J=json.load(open(D+'o.json'))
g=open('/home/claude/game.html',encoding='utf-8').read();PR={m[0]:(m[2],int(m[3])) for m in re.findall(r"\{id:'([a-z]*)',n:'([^']*)',x:\d+,y:\d+,o:'([a-z]*)',s:\d+,g:(\d+)",g)}
lum=A@[.3,.6,.1];sm=np.asarray(Image.fromarray(lum.astype('uint8')).filter(ImageFilter.GaussianBlur(5))).astype(float)
rough=np.abs(lum-sm);rough=np.asarray(Image.fromarray(np.clip(rough*4,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(4))).astype(float)/4
snow=(A.min(2)>150)
R=random.Random(11);free=np.ones((H*S,W*S),bool);C=[(214,172,72),(226,190,98),(196,150,58),(134,140,62),(158,156,74),(122,84,52),(146,104,66)];WT=[5,4,3,3,2,2,2]
for p in J['prov']:
    Y,X=np.ogrid[0:H*S,0:W*S];rr=np.hypot(X-p['x']*S,(Y-(p['y']-4)*S)*1.2);free&=rr>(56 if p['w'] else 44)*S
col=A.copy();n_all={}
AA=3
def poly(P,sz):
    x0=int(min(q[0] for q in P))-3;y0=int(min(q[1] for q in P))-3;x1=int(max(q[0] for q in P))+4;y1=int(max(q[1] for q in P))+4
    m=Image.new('L',((x1-x0)*AA,(y1-y0)*AA));ImageDraw.Draw(m).polygon([((a-x0)*AA,(b-y0)*AA) for a,b in P],fill=255);return x0,y0,x1,y1,np.asarray(m.resize((x1-x0,y1-y0),1)).astype(float)/255
for n,s in enumerate(J['seeds']):
    if s['k']!='p':continue
    pid=J['prov'][s['i']]['id'];own,gr=PR[pid];ic=s['ic']
    want={'wheat':46,'hill':30,'grass':24,'tree':14,'mount':10,'snow':0}[ic];want=int(want*(.6+gr/140));
    if own in('caelan','osric','bran','varen'):want=max(want,30)
    got=0;t=0
    while got<want and t<6000:
        t+=1;a=R.uniform(0,2*math.pi);r=R.uniform(48,150 if t<3000 else 210);cx,cy=(s['x']+math.cos(a)*r)*S,(s['y']+math.sin(a)*r*.8)*S
        an=R.choice([.2,.4,-.2,-.45])+R.uniform(-.1,.1);nx,ny=R.randint(2,4),R.randint(1,3);pw,ph=R.uniform(20,30),R.uniform(17,25);ca,sa=math.cos(an),math.sin(an)
        for i in range(nx):
            jit=R.uniform(-4,4)
            for j in range(ny):
                if R.random()<.12:continue
                u0,v0=(i-nx/2)*pw,(j-ny/2)*ph+jit;P=[(cx+u*ca-v*sa,cy+(u*sa+v*ca)*.82) for u,v in((u0+1,v0+1),(u0+pw-1,v0+1),(u0+pw-1,v0+ph-1),(u0+1,v0+ph-1))]
                x0,y0,x1,y1,m=poly(P,0)
                if x0<4 or y0<4 or x1>W*S-4 or y1>H*S-4:continue
                in_=m>.3;yy,xx=np.nonzero(in_);yy=yy+y0;xx=xx+x0;my,mx=yy//S,xx//S
                if not free[yy,xx].all() or (pix[my,mx]!=n).any() or dep[my,mx].min()<9 or sea[my,mx].min()<9 or snow[yy,xx].any():continue
                if rough[yy,xx].mean()>(4.4 if ic in('tree','mount') else 5.5) or lum[yy,xx].mean()<78:continue
                c=np.array(R.choices(C,WT)[0],float);Yg,Xg=np.mgrid[y0:y1,x0:x1];d=(-(Xg-cx)*sa+(Yg-cy)*ca) if R.random()<.7 else ((Xg-cx)*ca+(Yg-cy)*sa);st=1+.11*np.sign(np.sin(d*2*math.pi/R.choice([4.2,5,6])))
                loc=(sm[y0:y1,x0:x1]/max(60,sm[yy,xx].mean()))[...,None];f=c*st[...,None]*np.clip(loc,.8,1.2)*(1+np.random.default_rng(got).normal(0,.03,st.shape))[...,None]
                e=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(3))).astype(float)/255;edge=np.clip(m-e,0,1)[...,None];f=f*(1-.38*edge)
                al=m[...,None]*.93;col[y0:y1,x0:x1]=col[y0:y1,x0:x1]*(1-al)+f*al;free[yy,xx]=False;got+=1
    n_all[pid]=got
print(n_all);im=Image.fromarray(np.clip(col,0,255).astype('uint8'));im.save(D+'land.png')
f=io.BytesIO();im.save(f,'WEBP',quality=80,method=6);b='data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
i=g.index('const MAPART={"land":"')+len('const MAPART={"land":"');j=g.index('"',i);print(len(b)//1024,'was',(j-i)//1024);open('/home/claude/game.html','w',encoding='utf-8').write(g[:i]+b+g[j:])
