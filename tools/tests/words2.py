from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':760,'height':360});pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1800);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500);pg.evaluate("document.querySelectorAll('.ov').forEach(e=>e.style.display='none');$('scene').style.display='none';0")
    LT="Your men at Thornwood have eaten the last of their bread, and Ormana holds every road around the city, my king."
    B="(id=>{const r=$(id).getBoundingClientRect();return id+' '+[r.left,r.top,r.right,r.bottom].map(Math.round)+' scroll '+($(id).scrollHeight-$(id).clientHeight)})"
    pg.evaluate("toast('%s');0"%LT);pg.wait_for_timeout(500);print(pg.evaluate(B+"('toast')"));pg.screenshot(path='/tmp/w0.png')
    pg.evaluate("cDlg('A letter from Maren','%s',[['Accept her offer','a','pri'],['Refuse and send the messenger home','b'],['Later','later']]);0"%((LT+' ')*5));pg.wait_for_timeout(700);print(pg.evaluate("(()=>{const w=$('cdlg').firstElementChild,r=w.getBoundingClientRect();return [r.width|0,r.height|0,w.scrollHeight-w.clientHeight]})()"));pg.screenshot(path='/tmp/w1.png')
    pg.evaluate("$('cdlg').style.display='none';CB={mine:{u:[]},foe:{u:[]},done:()=>{}};$('camp').style.display='none';launchBattle({land:'arden_fields',map:'odei_open',siege:false,A:[U('Spearmen')],B:[U('Spearmen')],enemy:'Bran',winter:false,wx:'clear'});0");pg.wait_for_timeout(900)
    pg.evaluate("if(DEPLOY)endDeploy();ADV='full';advSay('%s',{});0"%((LT+' ')*3));pg.wait_for_timeout(500);print(pg.evaluate(B+"('adv')"),pg.evaluate(B+"('advt')"));pg.screenshot(path='/tmp/w2.png');print(errs)
    b.close()
