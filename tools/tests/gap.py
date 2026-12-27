from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate("window.run=(T,f)=>{const e=time+T;while(time<e&&!over){step(.05);if(f&&f())break;}return +(time-e+T).toFixed(1);};0")
    for c in ['aurenhall','aldmoor','yovard','hollin','varda','farwood','maskhold']:
      for how in ('beyond','on rubble x1','on rubble x3','from wall'):
        start(pg,c,["General's guard",'Swordsmen','Spearmen','Archers','Heavy cavalry'],['Spearmen'],True,0)
        r=pg.evaluate("""(how=>{aiAssault=()=>{};const g=SG.rings[0].gates[0];units.filter(u=>u.side===1).forEach(u=>{u.x=8;u.y=20;for(const m of u.men){m.x=8;m.y=20;}});
         const S=SG.secs.filter(s=>s.ring===0&&Math.hypot(s.cx-g.cx,s.cy-g.cy)>55&&Math.hypot(s.cx-g.cx,s.cy-g.cy)<110&&!s.a0&&!s.a1),s=S[0]||SG.secs.find(s=>s.ring===0&&Math.hypot(s.cx-g.cx,s.cy-g.cy)>40);
         breach(s);const U=units.filter(u=>!u.side&&!u.general);
         let thru={gap:0,gate:0};const last=new Map();const watch=()=>{for(const u of U)for(const m of u.alive){const z=zone(m.x,m.y),q=tAt(m.x,m.y);if(q===11||q===9){m._v=(q===9)?'gate':(Math.hypot(m.x-s.cx,m.y-s.cy)<s.len/2+4?'gap':'gate');}else if(m._v){thru[m._v]++;m._v=null;}}};
         const out=[s.cx+s.nx*24,s.cy+s.ny*24],inn=[s.cx-s.nx*22,s.cy-s.ny*22];
         for(const u of U)if(!u.onWall||how!=='from wall'){}
         if(how==='from wall'){DEPLOY=true;const w=ringAt(SG.rings[0],s.s+s.len/2+14);deployWall(U[0],w.x,w.y);DEPLOY=false;}
         // first stand near the gap inside
         for(const u of U)if(how!=='from wall'||u!==U[0])order(u,inn[0],inn[1],'move');run(110);
         thru.gap=thru.gate=0;
         let done=()=>U.every(u=>u.alive.every(m=>zone(m.x,m.y)===0&&!m.onWall));
         if(how==='on rubble x1'){sel=new Set([U[0]]);moveOrder(s.cx,s.cy);const t=run(60,()=>{watch();return false;});return 'on rubble: wall '+U[0].onWall+' lad '+!!U[0].ladder+' dist '+dist(U[0].cx,U[0].cy,s.cx,s.cy).toFixed(1);}
         if(how==='on rubble x3'){sel=new Set(U.slice(0,3));moveOrder(s.cx+s.tx*(s.len/2-.8),s.cy+s.ty*(s.len/2-.8));run(60);return U.slice(0,3).map(u=>u.type+' wall '+!!u.onWall+' lad '+!!u.ladder+' d '+dist(u.cx,u.cy,s.cx,s.cy).toFixed(0)).join(', ');}
         if(how==='from wall'){sel=new Set([U[0]]);moveOrder(out[0],out[1]);const t=run(90,()=>{watch();return U[0].alive.every(m=>zone(m.x,m.y)===0&&!m.onWall&&!m.gl);});return 'out '+t+' '+JSON.stringify(thru);}
         sel=new Set(U);moveOrder(out[0],out[1]);const t=run(120,()=>{watch();return done();});const a=JSON.stringify(thru);thru.gap=thru.gate=0;moveOrder(inn[0],inn[1]);const t2=run(120,()=>{watch();return U.every(u=>u.alive.every(m=>zone(m.x,m.y)>0));});return 'out '+t+' '+a+' in '+t2+' '+JSON.stringify(thru);})(%s)"""%json.dumps(how))
        print(c,'|',how,'|',r,flush=True)
    print(errs);b.close()
