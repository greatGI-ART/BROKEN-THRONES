from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':760,'height':360});pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1800)
    pg.evaluate("localStorage.setItem('tbt_seen',JSON.stringify({wedding:[{t:'A royal betrothal',x:'a',img:'betrothal'},{t:'The wedding',x:'b',img:'te_wedding'}]}));0");pg.reload();pg.wait_for_timeout(1800);print('moved',pg.evaluate("Object.keys(seenGet()).map(k=>k+':'+SEEN[k].map(z=>z.t)).join(' | ')"))
    pg.evaluate("playScenes([marenScene('')],()=>{});0");pg.wait_for_timeout(2200);print(pg.evaluate("[picOf({img:'betrothal',t:'A royal betrothal',x:'q'}),picOf({img:'te_wedding',t:'The wedding',x:'q'}),SCIMG.betrothal&&SCIMG.betrothal.naturalWidth]"),errs);pg.screenshot(path='/tmp/w0.png');b.close()
