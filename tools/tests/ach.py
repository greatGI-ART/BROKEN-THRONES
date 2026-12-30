from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':667,'height':320});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    G="[Object.keys(achGet().u).join(' '),JSON.stringify(achSum())]"
    # an old finished campaign plus a running one from build 135
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1500);pg.evaluate("localStorage.clear();0")
    pg.reload();pg.wait_for_timeout(2000);pg.screenshot(path='/tmp/a0.png')
    pg.evaluate("localStorage.setItem('tbt_guide','1');cStart(true);0");pg.wait_for_timeout(2500);pg.mouse.click(300,150);pg.evaluate("$('scene').style.display='none';$('title').style.display='none';$('camp').style.display='block';0");pg.wait_for_timeout(1500);pg.evaluate("$('cdlg').style.display='none';0")
    print('fresh',pg.evaluate(G))
    pg.evaluate("CS.war={k:900,c:20,l:50,lc:0,x:0,w:1,d:0};cSave();0");print('one win',pg.evaluate(G),pg.evaluate("ACHQ.join()"));pg.wait_for_timeout(1700);print(pg.evaluate("[$('achB').className,$('achB2').textContent]"));pg.screenshot(path='/tmp/a1.png')
    pg.wait_for_timeout(5500);print('gone',pg.evaluate("$('achB').className+'|'+getComputedStyle($('achB')).visibility"))
    pg.evaluate("cSave();cSave();0");print('no double',pg.evaluate(G),pg.evaluate("ACHQ.length"))
    old=pg.evaluate("rawSave()");pg.evaluate("CS.war.k=1100;cSave();0");print('1100',pg.evaluate(G));pg.evaluate("o=>{CS=JSON.parse(o);CS.war.k=950;cSave();}",old);print('older save reloaded',pg.evaluate(G))
    pg.evaluate("cNew();CS.war={k:500,c:0,l:0,lc:0,x:0,w:2,d:0};cSave();0");print('second campaign adds',pg.evaluate(G))
    pg.evaluate("achBattle(true,100,250,5);CS.p2={high:1,war:{},wed:1};CS.dread=100;CS.fate={bran:'pardon'};achCheck();0");print(pg.evaluate("ACHQ.join()"));pg.wait_for_timeout(6500);print(pg.evaluate("$('achB2').textContent"))
    pg.evaluate("$('camp').style.display='none';$('title').style.display='flex';0");pg.wait_for_timeout(5500);print('on top',pg.evaluate("(()=>{const r=$('bAch').getBoundingClientRect(),e=document.elementFromPoint(r.x+20,r.y+10);return [e.id,e.textContent.slice(0,40),$('cdlg').style.display]})()"));pg.evaluate("$('cdlg').style.display='none';0");pg.click('#bAch');pg.wait_for_timeout(500);pg.screenshot(path='/tmp/a2.png');pg.evaluate("$('achG').scrollTop=9999;0");pg.wait_for_timeout(200);pg.screenshot(path='/tmp/a3.png');print('back',pg.evaluate("[tbtBack(),$('ach').style.display]"))
    print(errs,pg.evaluate("localStorage.getItem('tbt_errs')"));b.close()
from PIL import Image
W=Image.new('RGB',(1340,646))
for i in range(4):W.paste(Image.open(f'/tmp/a{i}.png'),((i%2)*672,(i//2)*324))
W.save('/tmp/a.png')
