from sgsim import *
import sys
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);n=0
    for tag,js,k in (('holm',"caelanDies('battle')",1),('alone',"CS.part=2;p2Begin();CS.p2.holmR=5;caelanDies('battle')",1),('lands',"caelanDies('lands')",1),('ormana',"p2Begin();0",3)):
        pg=b.new_page(viewport={'width':667,'height':320});pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1500);pg.evaluate("localStorage.setItem('tbt_guide','1');cStart(true);0");pg.wait_for_timeout(2200);pg.evaluate("$('scene').style.display='none';$('title').style.display='none';0")
        if tag=='ormana':
            pg.evaluate("p2Begin();0");pg.wait_for_timeout(1200);pg.evaluate("$('scene').style.display='none';$('cdlg').style.display='none';CS.p2.orm=1;CS.p2.ormT=5;CS.turn=60;CS.armies.push({id:900,o:'ormana',prov:'calder',name:'x',u:[U('Swordsmen')]});ormMain=()=>[1];p2Turn();0")
        else:pg.evaluate(js+";0")
        for i in range(k):
            pg.wait_for_timeout(9000);pg.evaluate("$('cdlg').style.display='none';0");pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/cd{n}.png');print(tag,i,pg.evaluate("[$('stitle').textContent,$('scene').style.display,CS.done]"));n+=1
            if i+1<k:pg.evaluate("SCN.next();0")
        pg.close()
    print(errs);b.close()
from PIL import Image
W=Image.new('RGB',(1340,970))
for i in range(6):W.paste(Image.open(f'/tmp/cd{i}.png'),((i%2)*672,(i//2)*324))
W.save('/tmp/cd.png')
