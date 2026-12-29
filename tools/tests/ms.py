from playwright.sync_api import sync_playwright
import json,sys
H="['scene','cdlg','title'].forEach(i=>$(i).style.display='none');0"
LOW=len(sys.argv)>1
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':800,'height':360},device_scale_factor=3);pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500)
    if LOW:pg.evaluate("LOWMEM=true;0")
    pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500);pg.evaluate("p2Go(true);0");pg.wait_for_timeout(5000);pg.evaluate(H)
    pg.evaluate("""(()=>{let A=CS.armies.find(z=>z.o==='caelan');A.u=["General's guard",'Swordsmen','Spearmen','Archers','Crossbowmen','Heavy cavalry','Axemen','Axemen','Pikemen','Catapult'].map(t=>U(t));A.prov='blackharbor';CS.p2.orm=1;
      const F=mkArmy('ormana','maskhold','Maskhold guard',MASKHOLD);cBattle(A,F,'maskhold',false,true,[]);})();0""")
    for i in range(16):
        pg.wait_for_timeout(500);pg.evaluate("(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'&&!CB){const q=d.querySelector('#cdF button');if(q)q.click();}})();0")
        if pg.evaluate("!!CB&&started&&units.length>0"):break
    pg.wait_for_timeout(1500);print(pg.evaluate("[MODE,units.length,cam.z,LOWMEM,DEPLOY,cv.width]"),errs)
    def shot(n,js):
        pg.evaluate("if(DEPLOY)endDeploy();advHide();"+js+";clampCam();0");pg.wait_for_timeout(1200);pg.screenshot(path='/tmp/m%s.png'%n);print(n,pg.evaluate("[cam.x|0,cam.y|0,cam.z]"),errs[:3])
    shot('0',"0")
    shot('1',"sel=new Set(units.filter(u=>!u.side).slice(0,3));refreshUI();cam.x=units[1].cx;cam.y=units[1].cy;cam.z=22")
    shot('2',"units.filter(u=>!u.side).forEach((u,i)=>{const X=300,Y=110+i*8;u.men.forEach(m=>{m.x+=X-u.cx;m.y+=Y-u.cy});u.tx=X;u.ty=Y;u.cx=X;u.cy=Y;u.path=null;u.bx=u.by=null});paused=true;cam.x=300;cam.y=140;cam.z=20")
    shot('3',"cam.z=9")
    b.close()
