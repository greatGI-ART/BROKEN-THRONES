import sys,json
from sgsim import *
N=int(sys.argv[1])
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs)
    pg.evaluate("(()=>{started=false;CB={mine:{u:[U('Archers')]},foe:{u:[U('Archers')]},done:()=>{}};launchBattle({land:'arden_fields',map:'odei_open',siege:false,A:CB.mine.u,B:CB.foe.u,enemy:'Bran',winter:false,wx:'clear'});})();0");pg.wait_for_timeout(1500)
    pg.evaluate("paused=true;if(DEPLOY)endDeploy();ai=()=>{};T.fill(0);EL.fill(0);window.requestAnimationFrame=()=>0;0")
    for t,f,g,dm in json.loads(sys.argv[2]):
        q=pg.evaluate("""(([t,f,g,d,N])=>{const sv=UT.Archers[9];UT.Archers[9]=g;const w=[0,0,0];let la=0,lb=0,t0=performance.now(),n=0,hit=0;NQ=null;NBQ=null;TRT=[null,null];
         for(let r=0;r<N&&performance.now()-t0<20000;r++){units=[];men=[];proj=[];time=0;genDead=[false,false];over=false;const A=mkUnit(0,t,120,150,0),B=mkUnit(1,f,120+d,150,Math.PI);order(B,A.cx,A.cy,'attack',A);let fa=0;const b0=B.ammo;
          for(let k=0;k<4000&&!A.rout&&!B.rout&&!A.gone&&!B.gone;k++){step(.05);if(!fa&&B.ammo<b0){fa=1;hit+=B.lost;}if(B.order==='idle')order(B,A.cx,A.cy,'attack',A);}la+=A.alive.length;lb+=B.alive.length;n++;w[A.rout||A.gone?1:B.rout||B.gone?0:2]++;}UT.Archers[9]=sv;return [n,w,la/n,lb/n,hit/n];})(%s)"""%json.dumps([t,f,g,dm,N]))
        print('mine',t,'v',f,'archer range',g*10,'n',q[0],'mine/enemy',q[1],'enemy lost before first shot',round(q[4],1),flush=True)
    print(errs[:2]);b.close()
