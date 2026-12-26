import json
from playwright.sync_api import sync_playwright
E=[]
def newpg(b,part2=True):
    pg=b.new_page(viewport={'width':960,'height':540},device_scale_factor=2);pg.on('pageerror',lambda e:E.append(str(e)[:200]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500)
    pg.evaluate("for(const i of ['cdlg','title','scene'])$(i).style.display='none';window.tipOnce=()=>{};0")
    if part2:pg.evaluate("p2Begin();cBuild();CS.p2.obey=true;$('cdlg').style.display='none';$('scene').style.display='none';0");pg.wait_for_timeout(500)
    pg.evaluate("$('cdlg').style.display='none';$('scene').style.display='none';cShow();0");pg.wait_for_timeout(2500)
    return pg
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    A=["General's guard",'Spearmen','Spearmen','Spearmen','Swordsmen','Swordsmen','Pikemen','Axemen','Spearmen','Swordsmen','Archers','Archers','Crossbowmen','Heavy cavalry','Heavy cavalry','Light cavalry']
    GO="paused=false;if(DEPLOY)endDeploy();typeof advHide==='function'&&advHide();0"
    pg=newpg(b);pg.evaluate("$('camp').style.display='none';0")
    pg.evaluate("""(o=>{started=false;const u=l=>l.map(t=>U(t));const A=u(o.A),B=u(o.A);CB={mine:{u:A},foe:{u:B},pid:'kingsfield',done:()=>{}};launchBattle({land:'arden_fields',map:'arden_fields',siege:false,A,B,enemy:'Trevelle',winter:false,wx:'clear'});})(%s);0"""%json.dumps({'A':A}));pg.wait_for_timeout(3000);pg.evaluate(GO)
    print(pg.evaluate("""(()=>{for(const side of [0,1]){const d=side?1:-1,X=200,Y=150,us=units.filter(u=>u.side==side),I=us.filter(u=>['Spearmen','Swordsmen','Pikemen','Axemen'].includes(u.type)),R=us.filter(u=>['Archers','Crossbowmen'].includes(u.type)),C=us.filter(u=>/cavalry/.test(u.type)),G=us.filter(u=>u.general);
      const put=(u,x,y)=>{const dx=x-u.cx,dy=y-u.cy;for(const m of u.men){m.x+=dx;m.y+=dy;if(m.tx!=null){m.tx+=dx;m.ty+=dy;}}u.x+=dx;u.y+=dy;u.cx=x;u.cy=y;};
      I.forEach((u,i)=>put(u,X+d*15,Y+(i-(I.length-1)/2)*8.5));R.forEach((u,i)=>put(u,X+d*27,Y+(i-1)*13));C.forEach((u,i)=>put(u,X+d*17,Y+(i%2?1:-1)*(43+(i>>1)*8)));G.forEach(u=>put(u,X+d*36,Y));}
      for(const side of [0,1]){const F=units.filter(u=>u.side!=side);for(const u of units.filter(u=>u.side==side&&!u.general)){const n=F.slice().sort((a,b)=>Math.hypot(a.cx-u.cx,a.cy-u.cy)-Math.hypot(b.cx-u.cx,b.cy-u.cy))[0];order(u,n.cx,n.cy,'attack',n);}}
      return units.length})()"""))
    for i in range(1,11):
        pg.evaluate("typeof advHide==='function'&&advHide();for(const u of units)if('sel' in u)u.sel=false;cam.x=200;cam.y=148;cam.z=%s;clampCam();0"%('6.5' if i%2 else '9.5'));pg.wait_for_timeout(350);pg.screenshot(path='shots4/h%02d.png'%i);pg.wait_for_timeout(1400)
    b.close()
print(E)
