from sgsim import *
from PIL import Image
S=[(760,336),(712,320),(640,300),(1280,600)]
JS=open('fit.py').read().split('JS="""')[1].split('"""')[0].replace('\\\\n','\\n')
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);im=[]
    for w,h in S:
        pg=b.new_page(viewport={'width':w,'height':h});pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2000);pg.evaluate("cStart(true);0");pg.wait_for_timeout(3000)
        pg.evaluate("['scene','cdlg','title'].forEach(i=>$(i).style.display='none');CSEL=CS.armies.find(z=>z.o==='caelan').id;CS.silver=12450;CS.grain=8820;CS.dread=45;cPanel();cRender();0");pg.wait_for_timeout(700)
        print(w,pg.evaluate("[$('ctop').style.zoom,$('ctop').scrollWidth-$('ctop').clientWidth]"),pg.evaluate(JS));pg.screenshot(path='/tmp/m.png');im.append(Image.open('/tmp/m.png').convert('RGB'))
        if w==712:
            pg.evaluate("cDlg('Long','x<br>'.repeat(30),[['Close','no']]);0");pg.wait_for_timeout(700);pg.screenshot(path='/tmp/m.png');im.append(Image.open('/tmp/m.png').convert('RGB'));print(pg.evaluate("$('cdMore').style.display")," end:",pg.evaluate("(()=>{const w=$('cdlg').firstElementChild;w.scrollTop=9999;fitScreen();return $('cdMore').style.display})()"))
        pg.close()
    H=sum(i.height for i in im);o=Image.new('RGB',(1280,H));y=0
    for i in im:o.paste(i,(0,y));y+=i.height
    o.save('/tmp/c.png');print(errs);b.close()
