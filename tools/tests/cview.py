from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':760,'height':350},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2000);pg.evaluate("localStorage.clear();localStorage.setItem('tbt_guide','1');cStart(true);0");pg.wait_for_timeout(7000)
    pg.evaluate("$('title').style.display='none';$('cdlg').style.display='none';0");pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/m1.png')
    print(pg.evaluate("[MIMG.ok,Object.keys(MIMG.town).length,PROV.length,CV.s]"))
    pg.evaluate("advHide();CSEL=CS.armies[0].id;cPanel();0");pg.wait_for_timeout(700);pg.screenshot(path='/tmp/m2.png')
    pg.evaluate("(async()=>{window.R=await cMove(CS.armies[0],'oxmoor');})();0");pg.wait_for_timeout(900);pg.screenshot(path='/tmp/m3.png');print(pg.evaluate("$('cdT').textContent+' | '+$('cdB').textContent+' | '+[...$('cdF').children].map(q=>q.textContent).join(' / ')"))
    pg.evaluate("[...$('cdF').children].find(q=>/rider/.test(q.textContent)).click();0");pg.wait_for_timeout(700);pg.screenshot(path='/tmp/m4.png')
    pg.evaluate("[...$('cdF').children].find(q=>/silver/.test(q.textContent)).click();0");pg.wait_for_timeout(700);print(pg.evaluate("$('cdT').textContent+' | '+$('cdB').textContent"));pg.screenshot(path='/tmp/m5.png')
    pg.evaluate("[...$('cdF').children][0].click();0");pg.wait_for_timeout(900);pg.evaluate("advHide();0");pg.screenshot(path='/tmp/m6.png');print(pg.evaluate("CS.armies.filter(a=>a.o==='caelan').map(a=>a.name+' '+a.prov+' '+armyMen(a)).join('; ')+' silver '+CS.silver"),errs,pg.evaluate("localStorage.getItem('tbt_errs')"));b.close()
from PIL import Image
W=Image.new('RGB',(1530,2130))
for i in range(6):W.paste(Image.open(f'/tmp/m{i+1}.png').resize((760,350)) if 0 else Image.open(f'/tmp/m{i+1}.png').resize((760,350)),((i%2)*765,(i//2)*355))
W.crop((0,0,1530,1065)).save('/tmp/mv.png')
