from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':760,'height':350},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2000);pg.evaluate("localStorage.clear();localStorage.setItem('tbt_guide','1');cStart(true);0");pg.wait_for_timeout(6500)
    pg.evaluate("$('title').style.display='none';$('cdlg').style.display='none';0");pg.wait_for_timeout(900);pg.evaluate("advHide();0");pg.screenshot(path='/tmp/x1.png')
    print(pg.evaluate("PROV.map(p=>p.id+capOf(p.id)).join(' ')"))
    pg.evaluate("""CS.cty=0;CS.part=2;CS.bros={osric:'captured',bran:'dead',varen:'dead'};CS.armies=[];CS.prov={};provSet('1');PROV.forEach(q=>CS.prov[q.id]='caelan');CS.p2={war:{},reveal:0};p2Ext();cMigrate();cBuild();cRender();const F=n=>['Spearmen','Archers','Heavy cavalry','Swordsmen','Spearmen','Archers'].slice(0,n).map(t=>[t]);
     for(let i=0;i<4;i++)mkArmy('caelan','aurenhall','A'+i,F(6));for(let i=0;i<3;i++)mkArmy('caelan','kingsfield','K'+i,F(6));for(let i=0;i<5;i++)mkArmy('caelan','calder','C'+i,F(6));cSave();cFit();CV.s=1.25;CV.ox=380-470*CV.s;CV.oy=200-430*CV.s;cClamp();0""")
    print(pg.evaluate("PROV.map(p=>p.id+capOf(p.id)).join(' ')"));print(pg.evaluate("CS.armies.map(a=>a.name+'@'+a.prov).join(' ')+' | '+['aurenhall','kingsfield'].map(q=>roomFor({u:Array(9).fill({}),prov:'x'},q))"))
    pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/x2.png');print(errs,pg.evaluate("localStorage.getItem('tbt_errs')"));b.close()
from PIL import Image
W=Image.new('RGB',(1520,1410))
for i in (1,2):W.paste(Image.open(f'/tmp/x{i}.png'),(0,(i-1)*710))
W.save('/home/claude/Armies per region.png')
