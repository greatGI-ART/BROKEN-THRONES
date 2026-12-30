from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':760,'height':360});pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    V="['bGal','bEndW','bCont'].map(i=>$(i).style.display===''?i:'').join(' ')"
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2000);print('new player:',pg.evaluate(V))
    for kind in ('wedV','wed','plain'):
        pg.goto('http://localhost:8765/old.html');pg.wait_for_timeout(1500);pg.evaluate("localStorage.clear();0");pg.reload();pg.wait_for_timeout(1800);pg.evaluate("cStart(true);0");pg.wait_for_timeout(1800);pg.evaluate("p2Begin();0")
        pg.evaluate("k=>{if(k==='wed')CS.p2.wed=1;if(k==='wedV')CS.p2.wedV=1;CS.honour=20;CS.p2.orm=2;CS.done=2;cSave();localStorage.setItem('tbt_legacy','OLD');}",kind);s0=pg.evaluate("rawSave()")
        pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2600)
        print('\n==',kind,pg.evaluate(V),'| save same',s0==pg.evaluate("rawSave()"),pg.evaluate("[localStorage.getItem('tbt_legacy'),REPLAY,COLLECT,CS,$('title').style.display,$('scene').style.display]"),'KB',pg.evaluate("localStorage.getItem('tbt_seen').length>>10"),errs,pg.evaluate("localStorage.getItem('tbt_errs')"));print(' '.join(pg.evaluate("Object.keys(seenGet())")))
        if kind=='wedV':
            pg.screenshot(path='/tmp/w0.png');pg.click('#bGal');pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/w1.png');print(pg.evaluate("$('galN').textContent+' page '+$('galI').textContent"))
            i=pg.evaluate("galKeys().indexOf('betroth_y')");pg.evaluate("i=>{GALP=i/6|0;galDraw();}",i);pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/w2.png')
            pg.evaluate("i=>$('galG').children[i%6].click()",i);pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/w3.png');print('playing',pg.evaluate("$('stitle').textContent"));
            for _ in range(4):
                if pg.evaluate("!!SCN"):pg.evaluate("SCN.next();0");pg.wait_for_timeout(200)
            print('back in list',pg.evaluate("[$('gal').style.display,$('scene').style.display]"))
            for _ in range(12):pg.evaluate("$('galB').click();0");pg.wait_for_timeout(120)
            pg.wait_for_timeout(900);print('end',pg.evaluate("$('galI').textContent+' pictures held '+Object.keys(SCIMG).filter(k=>!k.startsWith('tex')).length"));pg.click('#galX')
    print(errs);b.close()
