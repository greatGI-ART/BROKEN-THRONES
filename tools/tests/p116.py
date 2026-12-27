from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.set_viewport_size({'width':800,'height':360})
    pg.evaluate("$('scene').style.display='none';$('camp').style.display='block';0")
    pg.evaluate("playScenes([{t:'A king’s choice',x:'Betray the friend who stood by you, or trust him and risk everything?',bg:'dirt',tint:'rgba(0,0,0,.7)'}],()=>{});0");pg.wait_for_timeout(3500);pg.screenshot(path='/tmp/p1.png')
    pg.evaluate("$('scene').style.display='none';p2Go(true);0");pg.wait_for_timeout(5000);print(pg.evaluate("$('advt').textContent"))
    print('due at start:',pg.evaluate("payDue()"));print('conq:',pg.evaluate("CS.p2.myC=2,payDue()"));pg.evaluate("payGate('conq');0");pg.wait_for_timeout(500);print(pg.evaluate("$('cdlg').innerText"));print(errs);b.close()
