from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':667,'height':320});pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    for f in ('game.139.html','game.html'):
        pg.goto('http://localhost:8765/'+f);pg.wait_for_timeout(1800);pg.mouse.click(5,5);S="[$('stitle').textContent,MUS.el&&MUS.el.src.split('/').pop()]"
        pg.evaluate("MUS.unlocked=true;$('title').style.display='none';playScenes(INTRO,()=>{window.D1=1;setTimeout(storyWin,600);});0");pg.wait_for_timeout(1800);a=pg.evaluate(S)
        pg.evaluate("(async()=>{while(!window.D1){SCN&&SCN.next();await new Promise(r=>setTimeout(r,60));}})();0");pg.wait_for_timeout(4500);print(f,a,'->',pg.evaluate(S))
    print(errs);b.close()
