from sgsim import *
import sys
PAIRS=[('Pikemen','Heavy cavalry'),('Spearmen','Heavy cavalry'),('Pikemen','Light cavalry'),('Pikemen','Spearmen'),('Pikemen','Swordsmen'),('Spearmen','Swordsmen'),('Pikemen','Axemen'),('Pikemen','Archers'),('Spearmen','Archers'),
 ('Huskarls','Foot knights'),('Huskarls','Swordsmen'),('Highland Guard','Mounted knights'),('Highland Guard','Foot knights'),("Khan's Riders",'Horse archers'),("Khan's Riders",'Heavy cavalry'),("Khan's Riders",'Mounted knights'),('Deepwood Rangers','Archers'),('Deepwood Rangers','Swordsmen'),('Bear Warriors','Foot knights'),('Bear Warriors','Swordsmen'),('Bear Warriors','Huskarls'),('Bear Warriors','Archers')]
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs)
    for a,c in PAIRS:
        w=0;la=[];lb=[]
        for k in range(8):
            pg.evaluate("""(([a,c])=>{started=false;ENDS=null;const A=[U(a)],B=[U(c)];CB={mine:{u:A},foe:{u:B},done:()=>{}};MODE='field';window._r=launchBattle({land:'arden_fields',map:'odei_open',siege:false,A,B,enemy:'Bran',winter:false,wx:'clear'});})(%s);0"""%json.dumps([a,c]));pg.wait_for_timeout(700)
            r=pg.evaluate("""(sw=>{paused=true;if(DEPLOY)endDeploy();ai=()=>{};const A=units.find(u=>!u.side),B=units.find(u=>u.side);const put=(u,x,f)=>{u.x=x;u.y=150;u.face=f;assignSlots(u);for(const m of u.men){m.x=m.sx;m.y=m.sy;}u.cx=x;u.cy=150;};put(A,195,0);put(B,255,Math.PI);const rg=u=>u.rng>0;let n=0;time=0;while(time<240&&!A.rout&&!B.rout&&!A.gone&&!B.gone){if(n++%20===0){if(!(A.wpn==='pike'&&!rg(B)&&dist(A.cx,A.cy,B.cx,B.cy)>14))if(A.order!=='attack')order(A,B.cx,B.cy,'attack',B);if(B.order!=='attack')order(B,A.cx,A.cy,'attack',A);}step(.05);}return [A.alive.length/A.n0,B.alive.length/B.n0,(B.rout||B.gone)&&!(A.rout||A.gone)?1:0,time|0];})(0)""")
            w+=r[2];la.append(r[0]);lb.append(r[1])
        print('%-18s v %-16s wins %d/8  left %.0f%% v %.0f%%'%(a,c,w,sum(la)/8*100,sum(lb)/8*100),flush=True)
    print(errs);b.close()
