from sgsim import *
CHK="""()=>{const R=[];for(const p of PROV)if(!p.isl||ormSeen())for(const i of [0,1]){const q=campSpot(p,i),k=PI[p.id],P=[[0,0],[-38,0],[36,0],[-24,10],[24,10],[0,14],[-20,-10],[20,-10]].filter(([a,b])=>PIX[((q[1]+b*AS)|0)*CW+((q[0]+a*AS)|0)]!==k).length;if(P>1)R.push(p.id+i+':'+P);}return R;}"""
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':760,'height':350},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2000);pg.evaluate("localStorage.clear();localStorage.setItem('tbt_guide','1');cStart(true);0");pg.wait_for_timeout(7000)
    pg.evaluate("$('title').style.display='none';$('cdlg').style.display='none';0");pg.wait_for_timeout(900);pg.evaluate("advHide();0");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/v1.png')
    print('county off:',pg.evaluate(CHK));pg.evaluate("cFit0();0");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/v2.png')
    print(pg.evaluate("CS.armies.map(a=>a.name+' '+a.prov+' '+armyMen(a)).join('; ')"))
    pg.evaluate("""CS.cty=0;CS.part=2;CS.bros={osric:'captured',bran:'dead',varen:'dead'};CS.armies=CS.armies.filter(a=>a.o==='caelan');CS.prov={};provSet('1');PROV.forEach(q=>CS.prov[q.id]='caelan');p2Ext();cMigrate();CS.p2=CS.p2||{};cBuild();cRender();
     mkArmy('caelan','silverpass','A',[['Spearmen'],['Archers'],['Heavy cavalry'],['Swordsmen']]);mkArmy('caelan','stonegate','B',[['Spearmen'],['Archers'],['Heavy cavalry'],['Swordsmen']]);mkArmy('caelan','southvale','B',[['Spearmen'],['Archers'],['Heavy cavalry'],['Swordsmen'],['Spearmen'],['Archers']]);mkArmy('caelan','southvale','B',[['Spearmen'],['Archers'],['Heavy cavalry'],['Swordsmen'],['Spearmen'],['Archers']]);CS.prov.silverpass='caelan';cFit();0""");pg.wait_for_timeout(1200);pg.screenshot(path='/tmp/v3.png');print('full off:',pg.evaluate(CHK))
    pg.evaluate("{CV.s=1.3;CV.ox=380-200*CV.s;CV.oy=200-540*CV.s;cClamp();}0");pg.wait_for_timeout(600);pg.screenshot(path='/tmp/v4.png');print(errs,pg.evaluate("localStorage.getItem('tbt_errs')"));b.close()
from PIL import Image
W=Image.new('RGB',(3050,1410))
for i in range(4):W.paste(Image.open(f'/tmp/v{i+1}.png'),((i%2)*1530,(i//2)*710))
W.save('/tmp/v.png')
