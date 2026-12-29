from playwright.sync_api import sync_playwright
import sys
H="['scene','cdlg','title'].forEach(i=>$(i).style.display='none');0"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':800,'height':360});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500);pg.evaluate("p2Go(true);0");pg.wait_for_timeout(5000);pg.evaluate(H)
    pg.evaluate("""(()=>{let A=CS.armies.find(z=>z.o==='caelan');A.u=["General's guard",'Swordsmen','Spearmen','Archers','Crossbowmen','Heavy cavalry','Axemen','Axemen','Pikemen','Swordsmen'].map(t=>U(t));A.prov='blackharbor';CS.p2.orm=1;CS.p2.parley=1;const B=mkArmy('caelan','blackharbor','B2',[['Swordsmen'],['Axemen'],['Spearmen'],['Swordsmen'],['Archers']]);
      const F=mkArmy('ormana','maskhold','Maskhold guard',MASKHOLD);cBattle(A,F,'maskhold',false,true,[B]);})();0""")
    for i in range(20):
        pg.wait_for_timeout(500);pg.evaluate("(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'&&!CB){const q=d.querySelector('#cdF button');if(q)q.click();}})();0")
        if pg.evaluate("!!CB&&started&&units.length>0"):break
    print(pg.evaluate("[WX.k,WINTER,cam.z]"))
    pg.evaluate("""if(DEPLOY)endDeploy();advHide();WX.k='clear';SG.gates.forEach(g=>g.hp=0);paused=true;
      window.go=(s,x,y)=>{units.filter(u=>!u.side&&!u.gone&&!u.rout&&u.cls!=='siege').forEach((u,i)=>{if(s)order(u,x,y+((i%5)-2)*6,'move');});for(let i=0;i<30*s;i++)step(1/30);};0""")
    for n,(s,x,y) in enumerate([(70,300,150),(60,318,75),(60,352,150),(60,359,150)]):
        pg.evaluate("([s,x,y])=>{go(s,x,y);const L=units.filter(u=>!u.side&&!u.gone&&!u.rout&&u.cls!=='siege');if(!L.length)return;const u=L.sort((a,b)=>b.alive.length-a.alive.length)[0];sel=new Set([u]);cam.x=u.cx;cam.y=u.cy;cam.z=14;clampCam();refreshUI();}",[s,x,y])
        pg.wait_for_timeout(700);pg.screenshot(path='/tmp/n%d.png'%n)
        print(n,pg.evaluate("[time|0,over]"),pg.evaluate("units.filter(u=>!u.side&&!u.gone&&u.cls!=='siege').map(u=>{const d=u.alive.map(m=>dist(m.x,m.y,u.cx,u.cy)).sort((a,b)=>a-b);return u.type.slice(0,6)+(u.rout?'!':'')+' n'+u.alive.length+' med'+(d[d.length>>1]|0)+' max'+(d[d.length-1]|0)+' z'+zone(u.cx,u.cy)+' w'+(wallRing(u.cx,u.cy))}).join(' | ')"),errs[:2])
    b.close()
