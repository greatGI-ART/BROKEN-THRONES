from playwright.sync_api import sync_playwright
import json
H="['scene','cdlg','title'].forEach(i=>$(i).style.display='none');0"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':800,'height':360});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);print('low',pg.evaluate("LOWMEM"));pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500);pg.evaluate("p2Go(true);0");pg.wait_for_timeout(5000);pg.evaluate(H);pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/k0.png')
    for rnd in range(2):
      pg.evaluate("""(rnd=>{let A=CS.armies.find(z=>z.o==='caelan');A.u=["General's guard",'Swordsmen','Spearmen','Archers','Crossbowmen','Heavy cavalry','Light cavalry','Axemen','Pikemen','Horse archers'].map(t=>U(t));A.prov='calder';CS.armies=CS.armies.filter(z=>z===A||z.prov!=='calder');const B=mkArmy('caelan','calder','Banner',[['Spearmen'],['Archers'],['Swordsmen'],['Horse archers']]);B.u.forEach((x,i)=>x.bn=(i&1)?'odei':'yova');
        CS.p2.war.yova=1;const F=mkArmy(rnd?'ormana':'yova','fenreach','F',[['Spearmen'],['Archers'],['Swordsmen'],['Heavy cavalry'],['Light cavalry']]);window.__F=F.id;cBattle(A,F,'fenreach',false,true,[B]);})(%d);0"""%rnd)
      for i in range(12):
        pg.wait_for_timeout(500)
        pg.evaluate("(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'&&!CB){const q=d.querySelector('#cdF button');if(q)q.click();}})();0")
        if pg.evaluate("!!CB&&started&&units.length>0"):break
      pg.wait_for_timeout(1500);pg.evaluate("if(DEPLOY)endDeploy();cam.x=units.find(u=>u.ban).cx;cam.y=units.find(u=>u.ban).cy;cam.z=26;advHide();clampCam();0");pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/k%d.png'%(rnd*3+1))
      print('run mark',pg.evaluate("localStorage.getItem('tbt_run')"))
      print(pg.evaluate("(()=>{let mx=0;for(const cat of ['inf','atk','die','cav'])for(const k in SPR[cat])for(const s of [0,1]){}return Object.keys(SPRT).map(t=>t+':'+Object.keys(SPRT[t]).length).join()+' ban '+Object.keys(SPRA)})()"))
      pg.evaluate("units.filter(u=>u.side).forEach(u=>{const e=units.find(q=>!q.side);u.men.slice(0,4).forEach(m=>{m.alive&&kill(m)});});0");pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/k%d.png'%(rnd*3+2))
      pg.evaluate("units.filter(u=>u.side).forEach(u=>{u.men.slice(2).forEach(m=>m.alive=false);u.rout=true;u.gone=true;});0")
      for i in range(14):
        pg.wait_for_timeout(600);pg.evaluate("(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'){const q=d.querySelector('#cdF button');if(q)q.click();}})();0")
      pg.evaluate(H);pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/k%d.png'%(rnd*3+3));print('after: mark',pg.evaluate("localStorage.getItem('tbt_run')"),'CB',pg.evaluate("CB"),'redraw ms',pg.evaluate("(()=>{const a=performance.now();campFree();cRender();return Math.round(performance.now()-a)})()"),errs[:3])
    pg.evaluate("localStorage.setItem('tbt_run','field, 20 units');0");pg.reload();pg.wait_for_timeout(1500);print('log',pg.evaluate("localStorage.getItem('tbt_errs')"),pg.evaluate("LOWMEM"));pg.evaluate("localStorage.setItem('tbt_run','x');0");pg.reload();pg.wait_for_timeout(1500);print('low now',pg.evaluate("LOWMEM"),errs[:3]);b.close()
