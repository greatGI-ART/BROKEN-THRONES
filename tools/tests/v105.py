from playwright.sync_api import sync_playwright
from PIL import Image
K=['wed_yrsa','onebanner','kingstatue','plea_odei','plea_terfein','plea_vaskar','saved','yrsa_door','betroth_y']
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);E=[];pg=b.new_page(viewport={'width':844,'height':390});pg.on('pageerror',lambda e:E.append(str(e)[:200]))
  pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1800);pg.evaluate("cStart(true);0");pg.wait_for_timeout(1500);pg.add_style_tag(content='#cdlg{display:none!important}')
  pg.evaluate("for(const i of ['cdlg','scene','title'])$(i).style.display='none';p2Begin();cBuild();0");pg.wait_for_timeout(800)
  pg.evaluate("$('scene').style.display='none';const D=cDlg;window.cDlg=()=>Promise.resolve('no');CS.p2.orm=1;CS.p2.bn={};for(const k of NATIONS)CS.p2.bn[k]='trust';window.F=0;bnAll().then(()=>F=1);0");pg.wait_for_timeout(5000);pg.screenshot(path='/tmp/h1.png')
  for i in range(8):
    if 'statue' in pg.evaluate("$('stitle').textContent"):break
    pg.mouse.click(420,150);pg.wait_for_timeout(500)
  pg.wait_for_timeout(7500);pg.screenshot(path='/tmp/h1.png');print(pg.evaluate("$('stitle').textContent"))
  for i in range(6):
    if 'built' in pg.evaluate("$('stitle').textContent"):break
    pg.mouse.click(420,150);pg.wait_for_timeout(400)
  pg.wait_for_timeout(5000);pg.screenshot(path='/tmp/h2.png')
  print(pg.evaluate("$('stitle').textContent"),E)
  print(pg.evaluate("K=>Promise.all(K.map(k=>new Promise(r=>{const i=new Image();i.onload=()=>r(k+' ok '+i.width+' alias:'+(SCALIAS[k]||'-'));i.onerror=()=>r(k+' FAIL');i.src=INTROIMG[k]})))",K));b.close()
a=Image.open('/tmp/h1.png');c=Image.new('RGB',(844,784));c.paste(a,(0,0));c.paste(Image.open('/tmp/h2.png'),(0,394));c.save('/tmp/h.png')
