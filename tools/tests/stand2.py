# order units at men behind the walls the way a tap does, and list those that just stand there
import sys,json
from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs)
    for c in ['aurenhall','hollin','yovard','calder','farwood','maskhold','varda']:
        pg.evaluate("""(c=>{started=false;['scene','cdlg','camp','end'].forEach(i=>$(i).style.display='none');const A=['Swordsmen','Axemen','Spearmen','Pikemen','Swordsmen','Axemen','Spearmen','Foot knights'].map(t=>U(t)),B=['Spearmen','Swordsmen','Spearmen','Crossbowmen','Swordsmen'].map(t=>U(t));CB={mine:{u:A},foe:{u:B},done:()=>{}};launchBattle({land:'arden_fields',siege:true,city:c,A,B,enemy:'Bran',winter:false,wx:'clear'});})('%s');0"""%c);pg.wait_for_timeout(2300)
        r=pg.evaluate("""(()=>{paused=true;if(DEPLOY)endDeploy();window.__to=[];if(!window.__tt){window.__tt=toast;toast=m=>{__to.push(m);};}const out=[],W=new Map();const t0=performance.now();
          for(let i=0;i<30*60*9&&!over&&performance.now()-t0<16000;i++){
            if(i%300===0){const F=units.filter(u=>u.side&&!u.gone&&!u.rout);for(const u of units){if(u.side||u.gone||u.rout||u.cls==='siege')continue;const w=W.get(u);const busy=u.alive.some(m=>m.fight)||!!u.ladder;
               if(w&&!busy&&dist(w.x,w.y,u.cx,u.cy)<1.5){w.n++;if(w.n===4)out.push(u.type+' x'+u.alive.length+' @'+(u.cx|0)+','+(u.cy|0)+' z'+zone(u.cx,u.cy)+' '+u.order+' ladder '+(u.ladder?JSON.stringify({p:u.ladder.P&&u.ladder.P.map(Math.round),st:u.ladder.st}):'no')+' path '+u.path.length+(u.path.short?' short':'')+' tgt '+(u.tgt?u.tgt.type+' @'+(u.tgt.cx|0)+','+(u.tgt.cy|0)+' z'+zone(u.tgt.cx,u.tgt.cy)+(u.tgt.onWall?' wall':''):'-')+' min '+(time/60).toFixed(1)+' said: '+(w.said||''));}else W.set(u,{x:u.cx,y:u.cy,n:0});
               if(F.length&&(!u.tgt||u.tgt.gone||u.tgt.rout||i%900===0)&&!busy&&(u.order!=='attack'||i%900===0)){const e=F.slice().sort((a,b)=>dist(a.cx,a.cy,u.cx,u.cy)-dist(b.cx,b.cy,u.cx,u.cy))[0];__to.length=0;order(u,e.cx,e.cy,'attack',e);const q=W.get(u);if(q)q.said=__to.join('/');}}}
            step(1/30);}
          return [(time/60).toFixed(1),over,out,units.filter(u=>!u.gone&&!u.rout&&u.cls!=='siege').map(u=>(u.side?'E ':'me ')+u.type+' x'+u.alive.length+' @'+(u.cx|0)+','+(u.cy|0)+' z'+zone(u.cx,u.cy)+' '+u.order+(u.onWall?' WALL'+u.wr:u.men.some(m=>m.alive&&m.onWall)?' part up '+u.men.filter(m=>m.alive&&m.onWall).length:'')+(u.ladder?' L'+u.ladder.state+u.ladder.k:'')+' path'+u.path.length+' fight'+u.fightN).join(' | ')];})()""")
        print(c,r[0],r[1],r[3]);[print('    ',q) for q in r[2][:7]];sys.stdout.flush()
    print(errs[:3]);b.close()
