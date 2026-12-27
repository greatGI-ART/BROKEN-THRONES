from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate("window.run=(T,f)=>{const e=time+T;while(time<e&&!over){step(.05);if(f&&f())break;}return +(time-e+T).toFixed(1);};window.put=(u,x,y,f)=>{u.x=x;u.y=y;u.onWall=false;u.path=[];u.order='idle';if(f!=null)u.face=f;for(const m of u.men)m.onWall=false;assignSlots(u);for(const m of u.men){m.x=m.sx;m.y=m.sy;m.gl=null;}u.cx=x;u.cy=y;};0")
    # arrows
    print(pg.evaluate("0"))
    for (lab,where,gap) in (('men on the wall','wall',0),('men in the street','street',0),('street, wall broken','street',1),('open field','field',0)):
        start(pg,'aurenhall',['Swordsmen',"General's guard"],['Archers','Archers','Archers'],True,0)
        print('outside archers at',lab,pg.evaluate("""(([w,gap])=>{aiAssault=()=>{};const g=SG.rings[0].gates[0],t=units.find(u=>u.type==='Swordsmen');const S=SG.secs.filter(s=>s.ring===0&&s.nx<-.9).sort((a,b)=>Math.abs(Math.abs(a.s-g.s)-35)-Math.abs(Math.abs(b.s-g.s)-35))[0];
          if(w==='wall'){DEPLOY=true;deployWall(t,S.cx,S.cy);DEPLOY=false;}else if(w==='street')put(t,S.cx+12,S.cy,Math.PI);else put(t,S.cx-10,S.cy,Math.PI);
          if(gap)breach(S);units.filter(u=>u.side===1).forEach((u,i)=>put(u,S.cx-40,S.cy+(i-1)*12,0));let h=0;const oh=hurt;hurt=(d,n)=>{if(d.u===t)h++;};const am=()=>units.reduce((q,u)=>q+(u.side?u.ammo:0),0),a0=0;units.forEach(u=>{if(u.side){u.hidT=0;}});run(200,()=>{t.path=[];for(const m of t.men){m.hp=12;}units.forEach(u=>{if(u.side)u.ammo=99;});return false;});hurt=oh;return 'hits '+h;})(%s)"""%json.dumps([where,gap])))
    # broken men
    for lab,js in (('way clear',"0"),('keep fallen',"units.filter(u=>u.side).slice(0,2).forEach((u,i)=>put(u,SG.sq.x,SG.sq.y+i*4-2,0));for(const g of SG.gates)if(g.ring)gateFall0(g)"),('cut off',"units.filter(u=>u.side).slice(0,2).forEach((u,i)=>put(u,(SG.gates[1].cx+t.x)/2+i*4,SG.gates[1].cy,0))")):
        for c in ('aurenhall','varda','maskhold'):
            if c=='varda' and lab=='cut off':continue
            start(pg,c,['Swordsmen',"General's guard",'Spearmen'],['Spearmen','Swordsmen','Pikemen'],True,0)
            print(lab,c,pg.evaluate("""(()=>{aiAssault=()=>{};window.gateFall0=g=>{g.hp=0;cellsOf(g,5,i=>{if(T[i]===9)T[i]=11;});SG.tg=null;};const t=units.find(u=>u.type==='Swordsmen'&&!u.side),g=SG.rings[0].gates[0],q={x:g.cx-g.nx*16,y:g.cy-g.ny*16,u:t};freeSpot(q,1);put(t,q.x,q.y);const G=units.find(u=>u.general);%s;t.lost=t.n0;t.men.forEach((m,i)=>{});step(.05);const f0=t.flo;const tm=run(260,()=>t.gone);return 'rout '+t.rout+' escaping '+t.flo+' got away '+t.men.filter(m=>m.esc).length+' in keep '+t.men.filter(m=>m.alive&&!m.esc&&dist(m.x,m.y,SG.sq.x,SG.sq.y)<22).length+' of '+t.men.length+' t '+tm;})()"""%js))
    print(errs);b.close()
