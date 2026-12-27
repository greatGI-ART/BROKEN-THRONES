from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs)
    for wx in ('clear','rain'):
        pg.evaluate("""(wx=>{started=false;const A=[U('Archers')],B=[U('Swordsmen')];CB={mine:{u:A},foe:{u:B},done:()=>{}};launchBattle({land:'arden_fields',map:'odei_open',siege:false,A,B,enemy:'Bran',winter:false,wx});})('%s');0"""%wx);pg.wait_for_timeout(800)
        print(wx,pg.evaluate("""(()=>{paused=true;if(DEPLOY)endDeploy();ai=()=>{};const A=units.find(u=>!u.side),B=units.find(u=>u.side);const put=(u,x,f)=>{u.x=x;u.y=150;u.face=f;assignSlots(u);for(const m of u.men){m.x=m.sx;m.y=m.sy;}u.cx=x;u.cy=150;};put(A,195,0);put(B,240,Math.PI);let h=0;const oh=hurt;hurt=()=>{h++;};for(let i=0;i<12000;i++){A.ammo=30;step(.05);}hurt=oh;return 'arrow hits in 10 minutes '+h+', range '+A.rng+', walk '+A.walk.toFixed(2);})()"""))
    print(errs);b.close()
