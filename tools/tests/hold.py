from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.set_viewport_size({'width':800,'height':360})
    for sg in (False,True):
        pg.evaluate("""(sg=>{started=false;const A=[U('Archers'),U('Crossbowmen'),U('Spearmen')],B=[U('Swordsmen'),U('Spearmen')];CB={mine:{u:A},foe:{u:B},done:()=>{}};launchBattle({land:'arden_fields',map:'odei_open',siege:false,A,B,enemy:'Bran',winter:false,wx:'clear'});})(%s);0"""%('true' if sg else 'false'));pg.wait_for_timeout(900)
        print(pg.evaluate("""(sg=>{paused=true;if(DEPLOY)endDeploy();ai=()=>{};const o=[],vis=()=>$('bFire').style.display+'/'+$('bFire').textContent;const ft=t=>units.find(u=>!u.side&&u.type===t),A=ft('Archers'),C=ft('Crossbowmen'),S=ft('Spearmen'),B=units.filter(u=>u.side);
         const put=(u,x,y,f)=>{u.x=x;u.y=y;u.face=f;assignSlots(u);for(const m of u.men){m.x=m.sx;m.y=m.sy;}u.cx=x;u.cy=y;};put(A,195,150,0);put(C,195,165,0);put(S,150,190,0);put(B[0],235,150,Math.PI);put(B[1],235,170,Math.PI);
         sel=new Set([S]);refreshUI();o.push('spears '+vis());sel=new Set([A,C]);refreshUI();o.push('bows '+vis());$('bFire').click();o.push('tapped '+vis());
         const run=t=>{for(let i=0;i<t*20;i++)step(.05);};run(20);o.push('held 20s: '+A.ammo+' '+C.ammo);order(A,B[1].cx,B[1].cy,'attack',B[1]);const h0=B[0].men.reduce((q,m)=>q+m.hp,0);let tg=new Set();const ov=volley;volley=(u,t)=>{tg.add(u.type+'>'+t.type);ov(u,t);};run(20);o.push('told to shoot spears: '+A.ammo+' '+C.ammo+' '+[...tg]);
         $('bHalt').click();const a1=A.ammo;run(10);o.push('halt: '+(a1-A.ammo));$('bFire').click();o.push(vis());run(10);o.push('free: '+A.ammo+' '+C.ammo);volley=ov;$('bFire').click();return o.join(' | ');})(%s)"""%('true' if sg else 'false')))
        if not sg: pg.wait_for_timeout(400);pg.screenshot(path='/tmp/hold.png')
    print(errs);b.close()
