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
    pg=newpg(b)
    hide="$('cdlg').style.display='none';$('scene').style.display='none';typeof advHide==='function'&&advHide();0"
    pg.evaluate(hide);pg.wait_for_timeout(800);pg.screenshot(path='shots2/map.png')
    pg.evaluate("CV.fit=false;const q=CS.armies.find(a=>a.o==='caelan'),r=PROV[PI[q.prov]];CV.s*=2.4;CV.ox=innerWidth/2-r.x*CV.s;CV.oy=innerHeight/2-r.y*CV.s;CSEL=q.id;cPanel();0");pg.wait_for_timeout(1500);pg.evaluate(hide);pg.screenshot(path='shots2/map2.png')
    pg.evaluate("CV.fit=true;cFit();CS.bros.osric='free';kbDecide({id:'mother',due:99});0")
    for k in range(3):pg.wait_for_timeout(2500);pg.screenshot(path='shots2/kb%d.png'%k);pg.mouse.click(480,120)
    pg.evaluate(hide)
    for n,sc in (('black',"{img:'blacksails',fx:['mist'],cam:[.5,.5,1.0,.5,.5,1.1],t:'Black sails',x:'Out of the morning mist come the black-sailed ships of Ormana.',bg:'sand',tint:'rgba(0,0,0,.2)'}"),('wed',"{img:'wed_yrsa',cam:[.5,.5,1.0,.5,.5,1.06],t:'The wedding',x:'The bishop keeps looking at the knife on her belt.',bg:'sand'}"),('kneel',"{img:'onebanner',cam:[.5,.5,1.0,.5,.5,1.06],t:'High King of Ethrann',x:'One by one, the kings of Ethrann kneel.',bg:'sand'}"),('letter',"{img:'letter',cam:[.5,.5,1.0,.5,.5,1.06],t:'A letter from Trevelle',x:'You are king of Arden now. The letters have already started.',bg:'sand'}")):
        pg.evaluate("sceneHere(["+sc+"]);0");pg.wait_for_timeout(3500);pg.screenshot(path='shots2/%s.png'%n);pg.evaluate("SCN&&SCN.next();0");pg.wait_for_timeout(900)
    pg.close()
    A=["General's guard",'Spearmen','Spearmen','Spearmen','Swordsmen','Swordsmen','Archers','Archers','Heavy cavalry','Heavy cavalry','Pikemen','Axemen']
    GO="paused=false;if(DEPLOY)endDeploy();typeof advHide==='function'&&advHide();0"
    pg=newpg(b);pg.evaluate("$('camp').style.display='none';0")
    pg.evaluate("""(o=>{started=false;const u=l=>l.map(t=>U(t));const A=u(o.A),B=u(o.A);CB={mine:{u:A},foe:{u:B},pid:'kingsfield',done:()=>{}};launchBattle({land:'arden_fields',map:'arden_fields',siege:false,A,B,enemy:'Trevelle',winter:false,wx:'clear'});})(%s);0"""%json.dumps({'A':A}));pg.wait_for_timeout(3000);pg.evaluate(GO);pg.wait_for_timeout(1000)
    print(pg.evaluate("[cam.x,cam.y,cam.z,MW,MH]"))
    pg.evaluate("{const F=units.filter(u=>u.side==1);for(const u of units.filter(u=>u.side==0&&!u.general)){const n=F.slice().sort((a,b)=>Math.hypot(a.cx-u.cx,a.cy-u.cy)-Math.hypot(b.cx-u.cx,b.cy-u.cy))[0];order(u,n.cx,n.cy,'attack',n);}}0")
    for i in range(1,9):
        pg.wait_for_timeout(8000);pg.evaluate("{typeof advHide==='function'&&advHide();const f=units.filter(u=>!u.gone&&u.fightN>0);if(f.length){cam.x=f.reduce((a,u)=>a+u.cx,0)/f.length;cam.y=f.reduce((a,u)=>a+u.cy,0)/f.length;cam.z=9;clampCam();}}0");pg.wait_for_timeout(500);pg.screenshot(path='shots2/f%d.png'%i)
    pg.close()
    pg=newpg(b);pg.evaluate("$('camp').style.display='none';0")
    pg.evaluate("""(o=>{started=false;const u=l=>l.map(t=>U(t));const A=u(o.A),B=u(o.B);CB={mine:{u:A},foe:{u:B},pid:'aurenhall',done:()=>{}};launchBattle({land:'arden_fields',city:'aurenhall',phase:0,map:'arden_fields',siege:true,defend:true,A,B,enemy:'Trevelle',winter:false,wx:'clear'});})(%s);0"""%json.dumps({'A':["General's guard",'Archers','Archers','Crossbowmen','Spearmen','Swordsmen','Swordsmen','Spearmen','Axemen'],'B':A+['Catapult','Swordsmen','Swordsmen','Spearmen']}));pg.wait_for_timeout(3000);pg.evaluate(GO)
    for i in range(1,13):
        pg.wait_for_timeout(9000);pg.evaluate("typeof advHide==='function'&&advHide();{const w=units.filter(u=>u.side==0&&u.onWall)[0]||units[0];cam.x=w.cx-4;cam.z=7;clampCam();}0");pg.wait_for_timeout(400);pg.screenshot(path='shots2/g%02d.png'%i)
    b.close()
print(E)
