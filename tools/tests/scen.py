from sgsim import *
import sys
C=['aurenhall','aldmoor','yovard','hollin','varda','farwood','maskhold']
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate("window.run=(T,f)=>{const e=time+T;while(time<e&&!over){step(.05);if(f&&f())break;}return +(time-e+T).toFixed(1);};window.aiAssault=()=>{};0")
    for c in C:
        # sally and return, foot and horse, enemy far away and passive
        start(pg,c,["General's guard",'Swordsmen','Heavy cavalry','Archers'],['Spearmen'],True,0)
        r=pg.evaluate("""(()=>{aiAssault=()=>{};const g=SG.rings[0].gates[0],o=[];units.filter(u=>u.side===1).forEach(u=>{u.x=8;for(const m of u.men)m.x=8;});
         for(const u of units.filter(u=>u.side===0)){order(u,g.cx+g.nx*30,g.cy+g.ny*30,'move');}
         const inn=u=>u.alive.filter(m=>zone(m.x,m.y)>0||m.onWall).length;const t=run(120,()=>units.every(u=>u.side||inn(u)===0));o.push('all out '+t+' left in '+units.filter(u=>!u.side).map(u=>inn(u)));
         for(const u of units.filter(u=>u.side===0))order(u,SG.sq.x,SG.sq.y,'move');const t2=run(200,()=>units.every(u=>u.side||u.alive.every(m=>dist(m.x,m.y,SG.sq.x,SG.sq.y)<30)));o.push('home '+t2+' far '+units.filter(u=>!u.side).map(u=>u.alive.filter(m=>dist(m.x,m.y,SG.sq.x,SG.sq.y)>=30).length));return o.join(' | ');})()""")
        print(c,'SALLY',r)
        # breach every section of the outer wall, a unit walks through
        start(pg,c,["General's guard"],['Spearmen','Swordsmen'],True,0)
        r=pg.evaluate("""(()=>{aiAssault=()=>{};const o=[];const S=SG.secs.filter(s=>s.ring===0);const U=units.filter(u=>u.side===1&&u.cls==='inf');let mx=0,bad=0;for(let i=0;i<S.length;i++){const s=S[i];breach(s);let q=0;for(const u of U){q++;const X=s.cx+s.nx*(14+q*6),Y=s.cy+s.ny*(14+q*6);u.x=X;u.y=Y;u.face=Math.atan2(-s.ny,-s.nx);u.path=[];u.order='idle';assignSlots(u);for(const m of u.men){m.x=m.sx;m.y=m.sy;m.vx=m.vy=0;m.tp=null;}}
          if([X0(U[0]),X0(U[1])].some(v=>v))continue;units.forEach(u=>{if(!u.side){u.men.forEach(m=>{m.hp=1e9;});}});
          for(const u of U)order(u,s.cx-s.nx*15,s.cy-s.ny*15,'move');const t=run(60,()=>U.every(u=>u.alive.every(m=>zone(m.x,m.y)>0)));if(t>=60)bad++;mx=Math.max(mx,t);o.push(t);
          s.broken=false;s.hp=100;cellsOf(s,s.len/2,i=>{if(T[i]===11)T[i]=8;});SG.tg=null;}return 'max '+mx+' failed '+bad+' of '+o.length+' avg '+(o.reduce((a,b)=>a+b,0)/o.length).toFixed(1);function X0(u){return u.men.some(m=>m.x<2||m.y<2||m.x>MW-2||m.y>MH-2||blockedSiege(null,m.x,m.y));}})()""")
        print(c,'BREACH',r)
        # enemy climbs; a unit of swordsmen on the wall is ordered at him while he climbs
        start(pg,c,["General's guard",'Swordsmen','Spearmen'],['Swordsmen','Spearmen'],True,0)
        r=pg.evaluate("""(()=>{aiAssault=()=>{};const g=SG.rings[0].gates[0],e=units.find(u=>u.side===1&&u.type==='Swordsmen'),m0=units.find(u=>u.side===0&&u.type==='Swordsmen'),m1=units.find(u=>u.side===0&&u.type==='Spearmen');
          DEPLOY=true;const a=ringAt(SG.rings[0],g.s+34);deployWall(m0,a.x,a.y);DEPLOY=false;const w=ringAt(SG.rings[0],g.s+16);e.x=w.x+w.e.nx*30;e.y=w.y+w.e.ny*30;assignSlots(e);e.men.forEach(m=>{m.x=m.sx;m.y=m.sy;});step(.05);order(e,w.x,w.y,'move');
          let sent=0,off=0,mxf=0,fell=0;sel=new Set([m0,m1]);const t=run(150,()=>{if(!sent&&e.men.some(m=>m.onWall)){sent=1;attackOrder(e);}for(const m of m0.men)if(m.alive&&!m.onWall)off++;mxf=Math.max(mxf,men.filter(m=>m.alive&&m.fight).length);return e.rout||e.gone||m0.rout;});
          return 'sent '+sent+' off the wall '+off+' most fighting '+mxf+' t '+t+' left '+m0.alive.length+' '+m1.alive.length+'(up '+m1.alive.filter(m=>m.onWall).length+') v '+e.alive.length+' order '+m0.order;})()""")
        print(c,'WALLFIGHT',r);sys.stdout.flush()
    print(errs);b.close()
