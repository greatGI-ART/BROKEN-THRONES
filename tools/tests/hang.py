# time every step and every frame in real battles; look for freezes
import sys,json
from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs)
    for city,sg in (('field',0),('field',0),('aurenhall',1),('maskhold',1),('varda',1),('holt',1)):
      for d in ((0,) if not sg else (0,1)):
        try:
            pg.evaluate("""(([c,sg,d])=>{started=false;['scene','cdlg','camp'].forEach(i=>$(i).style.display='none');const T=['Archers','Horse archers','Crossbowmen','Spearmen','Swordsmen','Pikemen','Archers','Heavy cavalry','Light cavalry','Archers'];const A=T.map(t=>U(t)),B=T.map(t=>U(t));CB={mine:{u:A},foe:{u:B},done:()=>{}};launchBattle(sg?{land:'arden_fields',siege:true,defend:!!d,city:c,A,B,enemy:'Bran',winter:false,wx:'clear'}:{land:'arden_fields',map:'odei_open',siege:false,A,B,enemy:'Bran',winter:false,wx:'clear'});})(%s);0"""%json.dumps([city,sg,d]));pg.wait_for_timeout(3500)
            r=pg.evaluate("""(()=>{paused=true;if(DEPLOY)endDeploy();const o=[];units.forEach(u=>{if(!u.side&&u.rng>0){u.sk=true;}});let mx=0,sum=0,n=0,slow=0,pm=0;const t0=performance.now();
             for(let i=0;i<9000&&!over&&performance.now()-t0<28000;i++){if(i%150===0){const M=units.filter(u=>!u.side&&!u.gone&&!u.rout),E=units.filter(u=>u.side&&!u.gone&&!u.rout);for(const u of M)if(Math.random()<.5&&E.length){const e=E[Math.random()*E.length|0];if(Math.random()<.6)order(u,e.cx,e.cy,'attack',e);else order(u,20+Math.random()*(MW-40),20+Math.random()*(MH-40),'move');}}
              const a=performance.now();step(.033);const q=performance.now()-a;mx=Math.max(mx,q);sum+=q;n++;if(q>30)slow++;pm=Math.max(pm,proj.length);}
             let rn=0;for(let i=0;i<20;i++){const a=performance.now();render();rn+=performance.now()-a;}
             return {steps:n,over,avg:+(sum/n).toFixed(2),worst:Math.round(mx),over30ms:slow,arrows:pm,parts:(typeof PARTS!=='undefined'?PARTS.length:0),render:+(rn/20).toFixed(1)};})()""")
            print(city,'defend' if d else '',r,flush=True)
        except Exception as e:print(city,d,'!!',str(e)[:300],flush=True)
    print(errs[:4]);b.close()
