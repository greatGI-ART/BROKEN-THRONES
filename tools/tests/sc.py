from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=1)
  pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2000)
  pg.evaluate("for(const i of ['cdlg','title'])$(i).style.display='none';p2Begin();window.tipOnce=()=>{};CS.p2.obey=true;0")
  for i,js in enumerate(["seerEnd().slice(1,2)","seerEnd().slice(3)","[{img:'ethrann',fx:['spray','mist'],cam:[.5,.55,1.0,.5,.5,1.15],t:'Black sails',x:'Out of the morning mist come the black-sailed ships of Ormana.',bg:'sand',tint:'rgba(0,0,0,.55)'}]"]):
    pg.evaluate("playScenes("+js+",()=>{});0");pg.wait_for_timeout(3500);pg.evaluate("$('cdlg').style.display='none';0");pg.screenshot(path='/tmp/s%d.png'%i);pg.evaluate("SCN&&SCN.next&&SCN.next();0");pg.wait_for_timeout(800)
  b.close()
