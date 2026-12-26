from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':844,'height':390});pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]))
  for part in(1,2):
    pg.goto('http://localhost:8765/old.html');pg.wait_for_timeout(2500)
    pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500)
    if part==2:pg.evaluate("p2Begin();0")
    pg.evaluate("CS.silver=4321;cSave();0")
    a=pg.evaluate("[CS.turn,CS.silver,CS.armies.map(a=>a.o+a.prov+a.u.length).join(),JSON.stringify(CS.prov)].join('|')")
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);pg.evaluate("cStart(false);0");pg.wait_for_timeout(3500)
    n=pg.evaluate("[CS.turn,CS.silver,CS.armies.map(a=>a.o+a.prov+a.u.length).join(),JSON.stringify(CS.prov)].join('|')");print('part',part,'save same',a==n)
  # tap the army, then a neighbour: it must march
  pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);pg.evaluate("cStart(true);0");pg.wait_for_timeout(3000)
  pg.evaluate("$('cdlg').style.display='none';$('scene').style.display='none';$('title').style.display='none';$('camp').style.display='block';CBUSY=false;advHide();const q=CS.armies.find(z=>z.o==='caelan');CV.s=1.3;CV.ox=400-q._x*1.3;CV.oy=110-q._y*1.3;CSEL=null;window.mv=null;const o=cMove;cMove=(a,t)=>{mv=t;};0")
  pg.wait_for_timeout(300)
  P=pg.evaluate("(()=>{const q=CS.armies.find(z=>z.o==='caelan'),k=PROV[PI.northwatch],v=CS.armies.find(z=>z.o==='varen'),f=(x,y)=>[CV.ox+x*CV.s,CV.oy+y*CV.s];return [f(q._x,q._y-12),f(k.x,k.y),f(v._x,v._y-12)]})()")
  pg.mouse.click(*P[0]);pg.wait_for_timeout(300);s=pg.evaluate("CSEL&&CS.armies.find(z=>z.id===CSEL).o");pg.mouse.click(*P[1]);pg.wait_for_timeout(300);print('tap selects',s,'then marches to',pg.evaluate("mv"));pg.evaluate("mv=null;0");pg.mouse.click(*P[2]);pg.wait_for_timeout(300);print('tap Varen army ->',pg.evaluate('mv'),P)
  pg.evaluate("(CS.sacked=CS.sacked||{}).calder=CS.turn+3;CV.s=2.4;CV.ox=420-PROV[0].x*2.4;CV.oy=200-PROV[0].y*2.4;0") if False else pg.evaluate("CS.sacked=CS.sacked||{};CS.sacked.kingsfield=CS.turn+3;CV.s=2.2;CV.ox=420-480*2.2;CV.oy=210-405*2.2;CSEL=null;cPanel();0");pg.wait_for_timeout(700);pg.screenshot(path='/tmp/a4.png')
  # march animation & second army beside
  r=pg.evaluate("(async()=>{const a=CS.armies.find(z=>z.o==='caelan');const t=performance.now();await cWalk(a,'kingsfield');return a.prov+' '+(performance.now()-t|0)+'ms'})()");print(r)
  print('ERR',er);b.close()
