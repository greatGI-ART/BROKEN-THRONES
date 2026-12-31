from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':760,'height':350});pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2000);pg.evaluate("localStorage.clear();localStorage.setItem('tbt_guide','1');cStart(true);0");pg.wait_for_timeout(4000)
    # a save made in the middle of the new war loads again on 12 counties
    print('reload',pg.evaluate("(()=>{cSave();const s=rawSave();provSet('2');CS=JSON.parse(s);cMigrate();cBuild();return [PROV.length,CS.armies.length,cty()]})()"))
    # the war ends: scenes answered, then the whole map
    pg.evaluate("window.SC=[];playScenes=(l,r)=>{l.forEach(q=>SC.push(q.t));setTimeout(r,0);};cDlg=async(t,x,b)=>{SC.push('['+t+']');const q=b.find(z=>z[2]==='pri')||b[0];return q[1];};CS.armies=CS.armies.filter(a=>a.o==='caelan');const L=[U('Militia'),U('Archers')];placeMen('oxmoor',L);CS.prov.oxmoor='caelan';CS.sacked={redford:CS.turn+3};CS.armies[0].u.push(Object.assign(U('Pikemen'),{lent:'trevelle'}));CS.bros={osric:'captured',bran:'dead',varen:'dead'};cCheckEnd();0")
    pg.wait_for_timeout(5000);pg.screenshot(path='/tmp/e1.png');pg.wait_for_timeout(5500);pg.screenshot(path='/tmp/e2.png')
    print(pg.evaluate("[PROV.length,CS.part,CS.cty,JSON.stringify(CS.sacked),CS.armies.filter(a=>a.o==='caelan').map(a=>a.prov+':'+a.u.map(x=>x.t)).join(' ; '),SC.join(' > ')]"))
    for i in range(3):pg.evaluate("cEndTurn()");pg.wait_for_timeout(1500)
    print('turn',pg.evaluate("CS.turn"))
    # a save from build 138 in the old five-region war
    pg.evaluate("provSet('1');cNew=cNew;0");old=pg.evaluate("(()=>{cNew();CS.cty=0;delete CS.cty;delete CS.lords;provSet('1');CS.prov={};PROV.forEach(p=>CS.prov[p.id]=p.o);CS.armies=CS.armies.filter(a=>!a.ld&&!a.u.some(x=>x.ld));const s=JSON.stringify(CS);provSet('2');CS=JSON.parse(s);cMigrate();cBuild();cShow();return [PROV.length,cty(),CS.armies.length]})()")
    print('old save',old);pg.evaluate("cEndTurn()");pg.wait_for_timeout(1500);print('turn',pg.evaluate("CS.turn"),errs,pg.evaluate("localStorage.getItem('tbt_errs')"));b.close()
from PIL import Image
W=Image.new('RGB',(1525,350));W.paste(Image.open('/tmp/e1.png'),(0,0));W.paste(Image.open('/tmp/e2.png'),(765,0));W.save('/tmp/e.png')
