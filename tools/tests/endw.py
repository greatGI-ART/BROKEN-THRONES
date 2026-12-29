from sgsim import *
AUTO="setInterval(()=>{const c=$('credits');if(c){window.__m.push('CREDITS '+MUS.res);c.click();return;}const d=$('cdlg');if(getComputedStyle(d).display!=='none'){const q=d.querySelector('#cdF button');__m.push('CHOICE '+$('cdT').textContent);q&&q.click();return;}if($('scene').style.display==='block'&&SCN){const t=$('stitle').textContent+' '+MUS.res;if(__m[__m.length-1]!==t)__m.push(t);SCN.next();}},340);"
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':760,'height':360});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    V="[$('bEndW').style.display,$('bCont').style.display]"
    # a campaign finished on the old build (123), then the update
    for kind in ('plain','wed','wedV','peace'):
        pg.goto('http://localhost:8765/old.html');pg.wait_for_timeout(1500);pg.evaluate("localStorage.clear();0");pg.reload();pg.wait_for_timeout(1800);pg.evaluate("cStart(true);0");pg.wait_for_timeout(1800);pg.evaluate("p2Begin();0")
        pg.evaluate("k=>{if(k==='wed')CS.p2.wed=1;if(k==='wedV')CS.p2.wedV=1;CS.honour=k==='peace'?90:20;CS.dread=0;CS.p2.orm=2;CS.done=2;cSave();localStorage.setItem('tbt_legacy','OLD');}",kind)
        s0=pg.evaluate("localStorage.getItem('tbt_save')")
        pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2200);v=pg.evaluate(V)
        pg.screenshot(path='/tmp/w0.png');pg.evaluate("window.__m=[];MUS.unlocked=true;"+AUTO+"0");pg.click('#bEndW')
        for i in range(60):
            pg.wait_for_timeout(500)
            if pg.evaluate("$('title').style.display!=='none'&&!REPLAY"):break
        print('\n==',kind,'button',v,'back at title',pg.evaluate("$('title').style.display"),'save same',s0==pg.evaluate("localStorage.getItem('tbt_save')"),'legacy',pg.evaluate("localStorage.getItem('tbt_legacy')"),errs[:2],pg.evaluate("localStorage.getItem('tbt_errs')"));print(' | '.join(pg.evaluate("__m")))
    # then a new campaign: the ending stays, the new save is untouched by watching it
    pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500);pg.evaluate("CS.silver=777;cSave();cExit();0");print('after new game',pg.evaluate(V),pg.evaluate("JSON.parse(rawSave()).silver"));pg.evaluate("__m=[];endWatch();0");pg.wait_for_timeout(16000);print('new campaign kept',pg.evaluate("[JSON.parse(rawSave()).silver,CS.silver,REPLAY,$('title').style.display]"),pg.evaluate(V))
    pg.evaluate("localStorage.clear();0");pg.reload();pg.wait_for_timeout(1800);print('fresh player',pg.evaluate(V),errs)
    b.close()
