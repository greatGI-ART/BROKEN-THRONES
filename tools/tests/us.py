from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':667,'height':320});pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1500)
    pg.evaluate("$('title').style.display='none';cNew();CS.p2={war:{},gone:{},bn:{}};playScenes(seerEnd(),()=>{});0")
    for i in range(9):
        pg.wait_for_timeout(1800);t=pg.evaluate("SCN?document.getElementById('sbox').innerText:''")
        print(i,t[:300].replace('\n',' / '))
        if 'bribed' in t:pg.wait_for_timeout(9000);pg.screenshot(path='/tmp/us.png');break
        pg.evaluate("SCN&&SCN.next();0")
    print(errs);b.close()
