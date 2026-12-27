from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs)
    for c in LAND:
      for d in (True,False):
        for m in (True,False):
          start(pg,c,["General's guard",'Swordsmen'] if d else ['Swordsmen'],['Swordsmen'] if d else ["General's guard",'Swordsmen'],d,0)
          print(c,'defend' if d else 'attack','men above gate' if m else 'nobody above',pg.evaluate("""((m)=>{aiAssault=()=>{};aiSiege=()=>{};const g=SG.gates[0],D=units.find(u=>u.side===SG.def&&u.cls==='inf'),A=units.find(u=>u.side!==SG.def&&u.wpn==='sword');units.forEach(u=>{if(u.side===SG.def&&u!==D){u.gone=true;u.men.forEach(q=>q.alive=false);}});DEPLOY=true;const w=ringAt(SG.rings[0],g.s+(m?0:60));deployWall(D,w.x,w.y);DEPLOY=false;
            A.x=g.cx+g.nx*7;A.y=g.cy+g.ny*7;A.path=[];A.order='idle';assignSlots(A);A.men.forEach(q=>{q.x=q.sx;q.y=q.sy;q.hp=500;});let n=0,h=0,fx=0;SG.towers.forEach(t=>t.hp=0);const hp=()=>A.men.reduce((s,q)=>s+q.hp,0);let last=hp();const e=time+60;while(time<e){A.mor=99;step(.05);if(g.oilFx>1.15&&!fx){n++;fx=1;}if(g.oilFx<=0)fx=0;}return 'pours '+n+' damage '+(last-hp());})(%s)"""%('true' if m else 'false')))
    print(errs);b.close()
