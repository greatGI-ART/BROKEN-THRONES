import cv2,numpy as np,glob,os
from PIL import Image
A='/home/claude/broken-thrones/www/art/'
REF=['pl_m_bitter','pl_m_contempt','pl_m_cold','pl_m_chuckle','pl_m_unmask','pl_c_take','pl_c_defiant','te_ship','te_mask']
def load(k):return np.array(Image.open(A+k+'.webp').convert('RGB'))
def grade(rgb,TC=9.5,TL=34.):
    f=cv2.cvtColor((rgb/255.).astype(np.float32),cv2.COLOR_RGB2LAB);L,a,b=f[...,0],f[...,1],f[...,2]
    # light: deep blacks like the close-ups, bright pictures brought down, dark ones left alone
    lo=np.percentile(L,3);k=max(0.,lo-4.)
    L=np.clip((L-k)*(100/(100-k)),0,100)
    m=L.mean()
    if m>TL:
        want=TL+(m-TL)*.3
        g0,g1=1.,3.
        for _ in range(18):
            g=(g0+g1)/2
            if (100*(L/100)**g).mean()>want:g0=g
            else:g1=g
        L=100*(L/100)**g
    x=L/100;s=x*x*(3-2*x);L=100*(x*.82+s*.18)
    # colour: pull to one muted strength; orange and yellow lose most, blood red keeps some life
    c=np.hypot(a,b);hue=np.degrees(np.arctan2(b,a))%360
    red=np.exp(-((((hue-28+180)%360)-180)/16.)**2)
    s=min(1.,TC/max(c.mean(),1))
    k=s+(1-s)*.35*red
    k=k*(1-.25*np.clip((c*k-22)/30,0,1))
    a,b=a*k,b*k
    # shared warm grey undertone
    a=a+(3.4-a.mean())*.25;b=b+(8.-b.mean())*.35
    o=cv2.cvtColor(np.dstack([L,a,b]).astype(np.float32),cv2.COLOR_LAB2RGB);return (np.clip(o,0,1)*255+.5).astype(np.uint8)
