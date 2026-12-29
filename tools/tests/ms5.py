from playwright.sync_api import sync_playwright
H="['scene','cdlg','title'].forEach(i=>$(i).style.display='none');0"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':800,'height':360});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500);pg.evaluate("p2Go(true);0");pg.wait_for_timeout(5000);pg.evaluate(H)
    pg.evaluate("const O=drawMan;drawMan=m=>{if(m.u.wpn==='cat')throw new Error('test');O(m)};0")
    pg.evaluate("window.__bad={};window.__n=0;const R0=render;render=function(){__n++;R0()};0")
    T=pg.evaluate("Object.keys(UT).filter(t=>!/ram|Catapult/i.test(t))")
    for rnd in range(1):
      my=T[rnd*7%len(T):][:10];rest=[t for t in T if t not in my]
      pg.evaluate("""([my,rest,rnd])=>{let A=CS.armies.find(z=>z.o==='caelan');A.u=my.map(t=>U(t));A.prov='blackharbor';CS.p2.orm=1;CS.p2.parley=1;CS.turn=44;
        const B=mkArmy('caelan','blackharbor','B',rest.slice(0,10).map(t=>[t]));B.u.forEach((x,i)=>{if(i<5)x.bn=['yova','odei','terfein','trevelle','vaskar'][i]});
        const F=mkArmy('ormana','maskhold','Maskhold guard',MASKHOLD);cBattle(A,F,'maskhold',false,true,[B]);}""",[my,rest,rnd])
      for i in range(20):
        pg.wait_for_timeout(500);pg.evaluate("(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'&&!CB){const q=d.querySelector('#cdF button');if(q)q.click();}})();0")
        if pg.evaluate("!!CB&&started&&units.length>0"):break
      pg.evaluate("if(DEPLOY)endDeploy();advHide();0")
      # for each of my units: zoom in on it, count what the drawing calls put down for its men
      r=pg.evaluate("""async()=>{const out=[];for(const u of units.filter(u=>!u.side)){sel=new Set([u]);cam.x=u.cx;cam.y=u.cy;cam.z=16;clampCam();const k=kitOf(u);const c=u.cls==='cav'?'cav':'inf';const sh=u.cls==='siege'?{width:9}:sprU(u,c,SPRB[c][k]?k:(c==='cav'?'light':'spear'));await new Promise(r=>setTimeout(r,60));
         const sx=(u.cx-cam.x)*cam.z+VW/2,sy=(u.cy-cam.y)*cam.z+VH/2;if(!sh||sh.width<=1||u.bx===-999||!isFinite(sx))out.push([u.type,k,u.ban||'',sh&&sh.width,u.bx,sx|0,sy|0,u.cy|0]);}return [WX.k,WINTER,units.filter(u=>!u.side).length,out]}""")
      print(rnd,r,pg.evaluate("[__n,localStorage.getItem('tbt_errs')]"),errs[:3])
      pg.screenshot(path='/tmp/q%d.png'%rnd)
      pg.evaluate("units.filter(u=>u.side).forEach(u=>{u.men.forEach(m=>m.alive=false);u.rout=true;u.gone=true;});0")
      for i in range(12):
        pg.wait_for_timeout(500);pg.evaluate("(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'){const q=d.querySelector('#cdF button');if(q)q.click();}})();0")
      pg.evaluate(H)
    b.close()
