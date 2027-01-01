import sys,re,base64,io,os,subprocess,math,random,json
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,'/home/claude')
W,H,FPS=1920,1080,30;D='/home/claude/tr/'
if not os.path.exists(D+'cinzel.ttf'):
    from fontTools.ttLib import TTFont
    s=open('/home/claude/game.html',encoding='utf-8').read()
    fs=re.findall(r"@font-face\{font-family:'Cinzel';src:url\(data:font/woff2;base64,([^)]+)\)[^}]*\}",s);t=TTFont(io.BytesIO(base64.b64decode(fs[-1])));t.flavor=None;t.save(D+'cinzel.ttf')
# scene: id, kind, seconds, caption, options
S=[('a1','art',2.9,'One king held Arden together.',dict(img='fire',z=(1.05,1.16),p=(.35,.5))),
 ('a2','art',4.0,'He died holding your hand.',dict(img='fall',z=(1.22,1.06),p=(.5,.45))),
 ('a3','art',4.0,'Your brothers took the crown.',dict(img='crowns',z=(1.04,1.16),p=(.5,.4))),
 ('a4','art',3.4,'You were left with one small army.',dict(img='calder',z=(1.16,1.04),p=(.35,.45))),
 ('g1','film',3.0,'March. Besiege. Make peace.',{}),
 ('g1b','film',3.2,'Or break it.',{}),
 ('g2','film',4.2,'Battles of up to 1,000 men.',{}),
 ('g2b','film',4.0,'Fought by you, in real time.',{}),
 ('a5','art',2.0,'',dict(img='fs_walls',z=(1.04,1.14),p=(.6,.45))),
 ('g3','film',4.0,'Storm the walls, or starve them out.',{}),
 ('g4','film',3.0,'',{}),
 ('b1','art',1.3,'Every choice',dict(img='letter',z=(1.08,1.14),p=(.5,.4))),
 ('b2','art',1.3,'Every choice',dict(img='wedding',z=(1.14,1.08),p=(.5,.4))),
 ('b3','art',1.5,'has a price.',dict(img='ev_revolt',z=(1.08,1.16),p=(.5,.5))),
 ('a6','art',3.0,'And across the sea,',dict(img='seerwarn',z=(1.05,1.16),p=(.62,.42))),
 ('a7','art',4.0,'an unknown evil waits.',dict(img='rising',z=(1.1,1.34),p=(.8,.4))),
 ('a9','art',2.3,'',dict(img='pl_c_take',z=(1.2,1.06),p=(.5,.4))),
 ('z','end',6.2,'',dict(img='title',z=(1.02,1.1),p=(.5,.45)))]
def font(n):return ImageFont.truetype(D+'cinzel.ttf',n)
def textlayer(lines):
    # lines: (text,size,centre y,colour,tracking); soft shadow behind
    a=Image.new('L',(W,H),0);rgb=Image.new('RGB',(W,H),(0,0,0))
    for t,n,y,c,tr in lines:
        f=font(n);w=sum(f.getlength(ch)+tr for ch in t)-tr;x=(W-w)/2;d=ImageDraw.Draw(a);e=ImageDraw.Draw(rgb)
        m=Image.new('L',(W,H),0);dm=ImageDraw.Draw(m)
        for ch in t:dm.text((x,y),ch,font=f,fill=255,anchor='lm');x+=f.getlength(ch)+tr
        rgb.paste(Image.new('RGB',(W,H),c),(0,0),m);a=Image.fromarray(np.maximum(np.asarray(a),np.asarray(m)))
    sh=np.asarray(a.filter(ImageFilter.GaussianBlur(14)),'f4')/255;sh=np.clip(sh*2.2,0,.85);A=np.asarray(a,'f4')/255;return np.asarray(rgb,'f4')[...,::-1],A[...,None],sh[...,None]
yy=np.linspace(0,1,H,dtype='f4')[:,None];xx=np.linspace(-1,1,W,dtype='f4')[None]
VIG=(1-.38*np.clip((xx**2*.8+((yy-.5)*2)**2*.7),0,1))[...,None];LOW=(1-.55*np.clip((yy-.62)/.38,0,1)**1.2)[...,None]*np.ones((1,W,1),'f4')
R=random.Random(4);EMB=[(R.random(),R.random(),R.uniform(.03,.09),R.uniform(1.2,3.2),R.random()*6) for _ in range(46)]
def embers(im,t):
    L=np.zeros((H//2,W//2,3),'f4')
    for x,y,v,r,ph in EMB:
        px=((x+math.sin(t*.7+ph)*.02)%1)*W/2;py=((y-v*t)%1)*H/2;k=.5+.5*math.sin(t*3+ph);cv2.circle(L,(int(px*8),int(py*8)),int(r*4),(40*k,120*k,255*k),-1,cv2.LINE_AA,3)
    return im+cv2.resize(cv2.GaussianBlur(L,(0,0),1.1),(W,H))*.75
def art(o,k,t):
    if 'A' not in o:
        a=cv2.imdecode(np.frombuffer(open(D+o['img']+'.png','rb').read(),'u1'),1) if os.path.exists(D+o['img']+'.png') else cv2.cvtColor(np.asarray(Image.open('/home/claude/broken-thrones/www/art/%s.webp'%o['img']).convert('RGB')),cv2.COLOR_RGB2BGR)
        a=cv2.resize(a,(2560,1440),interpolation=cv2.INTER_LANCZOS4);a=np.clip(cv2.addWeighted(a,1.5,cv2.GaussianBlur(a,(0,0),2.2),-.5,0),0,255).astype('u1');o['A']=a
    a=o['A'];z=(o['z'][0]+(o['z'][1]-o['z'][0])*k)*W/2560;px,py=o['p'];cx=min(max(px*2560,W/2/z),2560-W/2/z);cy=min(max(py*1440,H/2/z),1440-H/2/z)
    return cv2.warpAffine(a,np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]),(W,H),flags=cv2.INTER_LINEAR).astype('f4')
ease=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def compose(im,sid,kind,sec,cap,t,TL,emb=True):
    im=im*(VIG**.45 if kind=='film' else VIG)*((LOW**1.25 if kind=='film' else LOW) if cap or kind=='end' else 1)
    if emb:im=embers(im,t+len(sid)*3)
    if kind=='end':
        im*=1-.5*ease((t-.3)/1.4);layers=[(TL[0],ease((t-.5)/1.1)),(TL[1],ease((t-2.0)/.8)),(TL[2],ease((t-3.0)/.8))]
    elif cap:layers=[(TL,ease((t-.2)/.5)*ease((sec-.1-t)/.35) if sid not in('b1','b2') else (ease((t-.05)/.25) if sid=='b1' else 1))]
    else:layers=[]
    for (rgb,A,sh),q in layers:
        if q>0:im=im*(1-sh*q);im=im*(1-A*q)+rgb*A*q
    f=min(1,ease((t+.03)/(.9 if sid=='a1' else .22)),ease((sec-t)/(1.3 if sid=='z' else .2)));return np.clip(im*f,0,255).astype('u1')
def caps(kind,cap):
    if kind=='end':return [textlayer([('The Broken Thrones',132,430,(246,214,132),8)]),textlayer([('Strategy. Story. Made for your phone.',50,600,(243,230,196),3)]),textlayer([('Coming to Android',40,930,(214,196,150),6)])]
    return textlayer([(cap,72,930,(250,236,200),3)]) if cap else None
def enc(sid):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',D+sid+'.tmp.mp4'],stdin=subprocess.PIPE)
def done(sid,e):
    e.stdin.close();assert e.wait()==0;os.replace(D+sid+'.tmp.mp4',D+sid+'.mp4');print('done',sid,flush=True)
def drawn(only,still=None):
    for sid,kind,sec,cap,o in S:
        if kind=='film' or only and sid not in only:continue
        TL=caps(kind,cap);n=round(sec*FPS)
        if still is not None:cv2.imwrite(D+'s_%s.jpg'%sid,compose(art(o,still,still*sec),sid,kind,sec,cap,still*sec,TL));continue
        e=enc(sid)
        for i in range(n):e.stdin.write(compose(art(o,i/n,i/FPS),sid,kind,sec,cap,i/FPS,TL).tobytes())
        done(sid,e);o.pop('A',None)
CSS="#camp>*:not(#cmap),#top,#dock,#selc,#toast,#tip,#adv,#achB,#cdlg,#scene,#title,#load{display:none!important}"
def films(only,still=False):
    from tr1 import boot2,FIELD,CHG;from sgsim import BOT;from sg import start;from playwright.sync_api import sync_playwright
    OPT={q[0]:q for q in S}
    with sync_playwright() as p:
        def page():
            er=[];b,pg=boot2(p,er);pg.add_style_tag(content=CSS);return b,pg,er
        def shoot(pg,sid,fr):
            _,kind,sec,cap,_=OPT[sid];TL=caps(kind,cap);n=round(sec*FPS);e=None if still else enc(sid)
            for i in range(n):
                fr(i,i/n)
                if still and i not in(n//2,):continue
                im=cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=92),'u1'),1).astype('f4');im=compose(im,sid,kind,sec,cap,i/FPS,TL,False)
                if still:cv2.imwrite(D+'s_%s.jpg'%sid,im)
                else:e.stdin.write(im.tobytes())
            if e:done(sid,e)
        if not only or 'g1' in only or 'g1b' in only:
            b,pg,er=page()
            CLK="window.FT=performance.now();performance.now=()=>FT;0"
            pg.evaluate("playScenes=(l,r)=>setTimeout(r,0);cDlg=async(t,x,b)=>(b.find(z=>z[2]==='pri')||b[0])[1];0")
            pg.evaluate(CLK+";{const a=CS.armies[0],q=campSpot(PROV[PI.kingsfield],1);a.mv=true;a.anim={x0:a._x,y0:a._y,x1:q[0],y1:q[1],t0:FT+300,dur:3600};}0")
            def f1(i,k):pg.evaluate("FT+=33.34;CV.s=%f;CV.ox=480-%f*CV.s;CV.oy=270-%f*CV.s;cDraw(FT/1000);0"%(2.0-.28*k,425+40*k,372+28*k))
            shoot(pg,'g1',f1);b.close()
            b,pg,er=page();pg.evaluate("playScenes=(l,r)=>setTimeout(r,0);cDlg=async(t,x,b)=>(b.find(z=>z[2]==='pri')||b[0])[1];CS.armies=CS.armies.filter(a=>a.o==='caelan');CS.bros={osric:'captured',bran:'dead',varen:'dead'};cCheckEnd();0");pg.wait_for_timeout(12000)
            pg.evaluate(CLK+";{const go=(o,p,t,w)=>{const a=mkArmy(o,p,o,w.map(x=>[x]));const s=campSpot(PROV[PI[p]],0),q=campSpot(PROV[PI[t]],1);a._x=s[0];a._y=s[1];a.anim={x0:s[0],y0:s[1],x1:q[0],y1:q[1],t0:FT,dur:4200};};const F=['Spearmen','Swordsmen','Archers','Heavy cavalry','Swordsmen','Heavy cavalry'];go('caelan','aurenhall','skarn',F);go('caelan','horsemarch','southvale',F);go('odei','eastbrook','aurenhall',['Heavy cavalry','Heavy cavalry','Spearmen','Spearmen']);go('vaskar','karrow','hollin',F);}0")
            def f2(i,k):pg.evaluate("FT+=33.34;CV.s=%f;CV.ox=480-%f*CV.s;CV.oy=270-%f*CV.s;cDraw(FT/1000);0"%(1.55-.62*ease(k),500+60*ease(k),560-90*ease(k)))
            shoot(pg,'g1b',f2);print(er);b.close()
        if not only or 'g2' in only:
            b,pg,er=page();pg.evaluate("$('camp').style.display='none';0")
            pg.evaluate("""started=false;{const T=['Spearmen','Swordsmen','Spearmen','Axemen','Pikemen','Swordsmen'],I=Array.from({length:26},(_,i)=>T[i%6]),X=[...I,'Archers','Archers','Archers','Archers','Archers','Archers','Heavy cavalry','Heavy cavalry','Heavy cavalry','Heavy cavalry','Heavy cavalry','Heavy cavalry','Light cavalry','Light cavalry'];const A=X.map(t=>U(t)),B=X.map(t=>U(t));CB={mine:{u:A},foe:{u:B},done:()=>{}};launchBattle({land:'arden_fields',map:'arden_fields',siege:false,A,B,enemy:'Osric',winter:false,wx:'clear'});}0""");pg.wait_for_timeout(3500)
            pg.evaluate("paused=true;let _s=11;Math.random=()=>{_s=(_s*16807)%2147483647;return _s/2147483647;};0")
            pg.evaluate("""if(DEPLOY)endDeploy();ai=()=>{};{const S=k=>units.filter(u=>u.side===k),foot=L=>L.filter(u=>u.cls==='inf'),cav=L=>L.filter(u=>u.cls==='cav'),mis=L=>L.filter(u=>u.cls==='mis'),A=S(0),B=S(1),X=225,Y=150;
             const put=(u,x,y)=>{const dx=x-u.cx,dy=y-u.cy;for(const m of u.alive){m.x+=dx;m.y+=dy;if(m.sx!=null){m.sx+=dx;m.sy+=dy;}}u.x+=dx;u.y+=dy;u.cx=x;u.cy=y;};
             for(const [L,d] of [[A,-1],[B,1]]){foot(L).forEach((u,i)=>put(u,X+d*(22+(i/13|0)*11),Y-66+(i%13)*11));mis(L).forEach((u,i)=>put(u,X+d*47,Y-45+i*18));cav(L).forEach((u,i)=>put(u,X+d*(34+(i>>2)*12),i%2?Y+86+(i>>1&1)*9:Y-84-(i>>1&1)*9));}
             const go=(u,f)=>order(u,f.cx,f.cy,'attack',f);for(const [L,M] of [[A,B],[B,A]]){foot(L).forEach((u,i)=>go(u,foot(M)[i<13?i:i-13]));mis(L).forEach((u,i)=>go(u,foot(M)[i*2+1]));cav(L).forEach((u,i)=>go(u,cav(M)[i]));}}0""")
            pg.evaluate("{let n=0;while(men.filter(m=>m.alive&&m.fight).length<4&&n++<900)step(.05);}0");print('t',pg.evaluate("[time,men.length,units.filter(u=>u.cls==='inf').length]"))
            def f3(i,k):pg.evaluate("step(.03);step(.03);cam.x=%f;cam.y=%f;cam.z=%f;render();0"%(225,150+6*k,4.6+1.0*ease(k)))
            shoot(pg,'g2',f3)
            def f3b(i,k):pg.evaluate("step(.03);step(.03);cam.x=%f;cam.y=%f;cam.z=%f;render();0"%(225,146-10*k,10+2.5*k))
            shoot(pg,'g2b',f3b);print(er);b.close()
        if not only or 'g3' in only or 'g4' in only:
            b,pg,er=page();pg.evaluate("window.TL=[];window.ENDS=null;p2Begin();$('camp').style.display='none';0");pg.evaluate(BOT)
            start(pg,'aurenhall',["General's guard"]+['Swordsmen','Spearmen','Axemen']*6+['Archers']*4+['Heavy cavalry','Catapult'],["General's guard",'Archers','Archers','Crossbowmen','Crossbowmen']+['Spearmen','Swordsmen']*4);pg.evaluate("$('camp').style.display='none';window.LADDERS=true;window.BT=0;0")
            pg.evaluate("simrun(66,true);0")
            def f4(i,k):pg.evaluate("step(.033);step(.033);if(time>BT){BT=time+1;bot();}cam.x=%f;cam.y=%f;cam.z=%f;render();0"%(228+14*ease(k),150,8.2+2.3*ease(k)))
            shoot(pg,'g3',f4);FO="(()=>{const F=men.filter(m=>m.alive&&!m.esc&&m.fight);if(!F.length)return null;let b=[];for(const m of F){const g=F.filter(q=>dist(q.x,q.y,m.x,m.y)<14);if(g.length>b.length)b=g;}return [b.reduce((q,m)=>q+m.x,0)/b.length,b.reduce((q,m)=>q+m.y,0)/b.length,b.length,time|0]})()"
            for T in range(80,260,4):
                pg.evaluate("simrun(%d,true);0"%T);q=pg.evaluate(FO)
                if q and q[2]>=14:break
            print('inner',q);C=[q[0],q[1]]
            def f5(i,k):pg.evaluate("step(.033);step(.033);if(time>BT){BT=time+1;bot();}cam.x=%f;cam.y=%f;cam.z=%f;render();0"%(C[0],C[1],11+3*k))
            shoot(pg,'g4',f5);print(er);b.close()
def join():
    open(D+'l.txt','w').write(''.join("file '%s.mp4'\n"%q[0] for q in S));tot=sum(round(q[2]*FPS) for q in S)/FPS
    subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',D+'l.txt','-ss','30','-t',str(tot),'-i','/home/claude/broken-thrones/www/music/k_finalbattle.mp3','-map','0:v','-map','1:a','-c:v','copy','-af','afade=t=in:d=0.8,loudnorm=I=-15:TP=-1.5:LRA=14,afade=t=out:st=%.2f:d=3'%(tot-3),'-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','/home/claude/The Broken Thrones trailer.mp4']);print('total',tot)
if __name__=='__main__':
    c=sys.argv[1];o=sys.argv[2:]
    if c=='still':drawn(o,.5);films(o,True)
    if c=='art':drawn(o)
    if c=='film':films(o)
    if c=='join':join()
