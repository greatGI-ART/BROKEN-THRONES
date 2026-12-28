from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.set_viewport_size({'width':780,'height':360})
    for typ,foe,sk in (('Archers','Swordsmen',0),('Archers','Swordsmen',1),('Crossbowmen','Spearmen',0),('Crossbowmen','Spearmen',1),('Archers','Heavy cavalry',1),('Horse archers','Heavy cavalry',1)):
        R=[]
        for r in range(6):
            pg.evaluate("""(([a,f])=>{started=false;CB={mine:{u:[U(a),U('Spearmen')]},foe:{u:[U(f)]},done:()=>{}};launchBattle({land:'arden_fields',map:'odei_open',siege:false,A:CB.mine.u,B:CB.foe.u,enemy:'Bran',winter:false,wx:'clear'});})(%s);0"""%[typ,foe]);pg.wait_for_timeout(500)
            R.append(pg.evaluate("""(([sk,rep])=>{paused=true;if(DEPLOY)endDeploy();ai=()=>{};endGame=()=>{};const A=units.find(u=>!u.side&&u.rng>0),S=units.find(u=>!u.side&&!u.rng),B=units.find(u=>u.side);
             const put=(u,x,y,f)=>{u.x=x;u.y=y;u.face=f;assignSlots(u);for(const m of u.men){m.x=m.sx;m.y=m.sy;}u.cx=x;u.cy=y;};put(A,150,150,0);put(S,110,170,0);put(B,200,150,Math.PI);
             sel=new Set([A]);refreshUI();if(sk)$('bSkir').click();order(B,A.cx,A.cy,'attack',A);let t=0,x0=A.cx,tr=[];
             for(;t<120&&!A.rout&&!B.rout&&!A.gone&&!B.gone;t+=.05){step(.05);if(((t*20)|0)%%300===0)tr.push(Math.round(A.cx)+','+Math.round(A.cy));if(B.order==='idle')order(B,A.cx,A.cy,'attack',A);}
             return {t:Math.round(t),bow:A.alive.length,foe:B.alive.length,rout:A.rout?'bow':B.rout?'foe':'-',steps:A.skN||0,tr:tr.join(' ')};})([%d,%d])"""%(sk,r)))
            if r==0 and sk and typ=='Archers' and foe=='Swordsmen': pg.wait_for_timeout(300);pg.screenshot(path='/tmp/sk.png')
        print(typ,'v',foe,'fallback' if sk else 'stand',[(q['bow'],q['foe'],q['rout'],q['steps'],q['t']) for q in R]);print('   ',R[0]['tr'])
    pg.evaluate("window.CS&&0")
    print(errs[:3]);b.close()
