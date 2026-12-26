from playwright.sync_api import sync_playwright
T={'off':"PAYON=false;CS.p2.obey=false",'none yet':"0",'struck (real)':"CS.p2.dl=CS.turn;cEndTurn()",'conq 1':"CS.p2.myC=1",'conq 2':"CS.p2.myC=2",'deadline':"out=CS.p2.dl-CS.p2.t0;document.title='D'+out",'year 3':"CS.p2.obey=true;CS.p2.obT=CS.turn-3",'year 4':"CS.p2.obey=true;CS.p2.obT=CS.turn-4"}
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  for n,js in T.items():
    E=[];pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=1.5);pg.on('pageerror',lambda e:E.append(str(e)[:200]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1500);pg.evaluate("localStorage.removeItem('tbt_full');cStart(true);0");pg.wait_for_timeout(1800)
    pg.evaluate("for(const i of ['cdlg','scene','title'])$(i).style.display='none';CS.fate={osric:'execute'};p2Begin();cBuild();cSave();$('camp').style.display='block';CBUSY=false;PAYON=true;window.playScenes=(L,d)=>setTimeout(d,20);0")
    pg.evaluate(js+";0")
    seen=[]
    for i in range(50):
      pg.wait_for_timeout(200)
      if pg.evaluate("$('cdlg').style.display==='flex'"):
        t=pg.evaluate("$('cdT').textContent")
        if t not in seen:seen.append(t)
        if pg.evaluate("PAYUP"):break
        pg.evaluate("[...document.querySelectorAll('#cdF button')].pop().click()")
    up=pg.evaluate("PAYUP");print(pg.title()[:4],n,'| lock:',up,seen,E)
    if up and n.startswith('struck'):
      pg.wait_for_timeout(500);pg.screenshot(path='/tmp/lock.png')
      c=lambda t:(pg.wait_for_timeout(500),pg.evaluate("t=>[...document.querySelectorAll('#cdF button')].find(b=>b.textContent===t).click()",t),pg.wait_for_timeout(500))
      c('Unlock the rest');print(' failed pay still locked',pg.evaluate("PAYUP"),pg.evaluate("$('cdB').textContent.slice(-60)"))
      c('Main menu');print(' menu',pg.evaluate("$('title').style.display"));tn=pg.evaluate("CS.turn")
      pg.evaluate("cStart(false);0");pg.wait_for_timeout(4500);print(' reopened, locked again',pg.evaluate("PAYUP"),pg.evaluate("CS.turn")==tn)
      if pg.evaluate("PAYUP"):
        pg.evaluate("window.TBTPAY={price:'x',buy:()=>Promise.resolve(true)};0")
        c('Main menu');pg.evaluate("cStart(false);0");pg.wait_for_timeout(4500);c('Unlock the rest');pg.wait_for_timeout(2500);print(' paid: owned',pg.evaluate("payOwned()"),'locked',pg.evaluate("PAYUP"),'turn same',pg.evaluate("CS.turn")==tn)
    pg.close()
  b.close()
