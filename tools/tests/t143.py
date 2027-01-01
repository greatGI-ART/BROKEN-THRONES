from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':760,'height':350},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500)
    print(pg.evaluate("""(()=>{const A=(typeof INTRO!=='undefined'?INTRO:INTROS);return A.map(q=>q.t+':'+sceneKey(q)+':'+runId(q));})()"""))
    print(pg.evaluate("[sceneKey({t:'Those who came for your father',img:'lance',x:''}),Object.keys(INTROIMG).length]"))
    i=pg.evaluate("INTRO.findIndex(q=>q.t==='The last joust')")
    for k in range(3):
        pg.evaluate("playScenes([INTRO[%d]],()=>{});0"%(i+k));pg.wait_for_timeout(3800);pg.screenshot(path='/tmp/j%d.png'%k)
    print(errs,pg.evaluate("localStorage.getItem('tbt_errs')"));b.close()
W=Image.new('RGB',(3*765,355))
for k in range(3):W.paste(Image.open('/tmp/j%d.png'%k).resize((760,350)),(k*765,0))
W.save('/tmp/j.png')
