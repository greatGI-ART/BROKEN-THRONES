import sys
from sgsim import *
N=int(sys.argv[1])
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs)
    pg.evaluate("(()=>{started=false;CB={mine:{u:[U('Archers')]},foe:{u:[U('Archers')]},done:()=>{}};launchBattle({land:'arden_fields',map:'odei_open',siege:false,A:CB.mine.u,B:CB.foe.u,enemy:'Bran',winter:false,wx:'clear'});})();0");pg.wait_for_timeout(1500)
    pg.evaluate("paused=true;if(DEPLOY)endDeploy();ai=()=>{};T.fill(0);EL.fill(0);window.requestAnimationFrame=()=>0;0")
    for t in sys.argv[2:]:
      for sw in (0,1):
       for first in (0,1):
        q=pg.evaluate("""(([t,sw,first,N])=>{const w=[0,0,0];let la=0,lb=0,t0=performance.now(),n=0,info=null;NQ=null;NBQ=null;
         for(let r=0;r<N&&performance.now()-t0<24000;r++){units=[];men=[];proj=[];time=0;genDead=[false,false];over=false;
          const mk=s=>mkUnit(s,t,(s?!sw:sw)?205:150,150,(s?!sw:sw)?Math.PI:0);let A,B;if(first){B=mk(1);A=mk(0);}else{A=mk(0);B=mk(1);}
          if(!info)info=[A.mor,B.mor,A.atk,B.atk,A.def,B.def,A.rng,B.rng,A.n0,B.n0];
          for(let k=0;k<3000&&!A.rout&&!B.rout&&!A.gone&&!B.gone;k++)step(.05);la+=A.alive.length;lb+=B.alive.length;n++;w[A.rout||A.gone?(B.rout||B.gone?2:1):B.rout||B.gone?0:2]++;}return [n,w,la/n,lb/n,info];})(%s)"""%str([t,sw,first,N]).replace("'",'"'))
        print(t,'swapped sides' if sw else 'normal','enemy made first' if first else 'mine made first','n',q[0],'mine/enemy/none',q[1],[round(x,2) for x in q[2:4]],q[4],flush=True)
    print(errs[:2]);b.close()
