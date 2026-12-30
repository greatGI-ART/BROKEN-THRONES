from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':800,'height':360});pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1800);pg.evaluate("localStorage.setItem('tbt_guide','1');cStart(true);0");pg.wait_for_timeout(2500);pg.evaluate("$('scene').style.display='none';$('title').style.display='none';kbAdd(kbEv('kb_veterans'));kbDecide(kbList()[0]);0");pg.wait_for_timeout(1300);pg.evaluate("$('cdlg').style.display='none';0");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/w0.png');pg.wait_for_timeout(3000);pg.screenshot(path='/tmp/w1.png')
    for _ in range(3):
        if pg.evaluate("!!SCN"):pg.evaluate("SCN.next();0");pg.wait_for_timeout(300)
    print(pg.evaluate("[$('cdT').textContent,SCIMG.veterans&&SCIMG.veterans.naturalWidth,Object.keys(seenGet()).includes('veterans')]"),errs);b.close()
