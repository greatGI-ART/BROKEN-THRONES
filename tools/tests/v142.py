from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':760,'height':350},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2000);pg.evaluate("localStorage.clear();localStorage.setItem('tbt_guide','1');cStart(true);0");pg.wait_for_timeout(6500)
    pg.evaluate("$('title').style.display='none';$('cdlg').style.display='none';0");pg.wait_for_timeout(900);pg.evaluate("advHide();0");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/v1.png')
    pg.evaluate("{CV.s=1.35;CV.ox=380-470*CV.s;CV.oy=210-470*CV.s;cClamp();}0");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/v2.png')
    pg.evaluate("playScenes=(l,r)=>setTimeout(r,0);cDlg=async(t,x,b)=>(b.find(z=>z[2]==='pri')||b[0])[1];CS.armies=CS.armies.filter(a=>a.o==='caelan');CS.bros={osric:'captured',bran:'dead',varen:'dead'};cCheckEnd();0");pg.wait_for_timeout(12000)
    pg.evaluate("{$('achB').style.display='none';CV.s=.95;CV.ox=380-330*CV.s;CV.oy=200-430*CV.s;cClamp();}0");pg.wait_for_timeout(600);pg.evaluate("advHide();0");pg.screenshot(path='/tmp/v3.png')
    pg.evaluate("{CV.ox=380-800*CV.s;CV.oy=200-560*CV.s;cClamp();}0");pg.wait_for_timeout(600);pg.screenshot(path='/tmp/v4.png')
    print(pg.evaluate("(()=>{const t=performance.now();for(let i=0;i<40;i++)cDraw(i);return Math.round((performance.now()-t)/40*10)/10+' ms a frame'})()"),errs,pg.evaluate("localStorage.getItem('tbt_errs')"));b.close()
from PIL import Image
W=Image.new('RGB',(3050,1410))
for i in range(4):W.paste(Image.open(f'/tmp/v{i+1}.png'),((i%2)*1530,(i//2)*710))
W.save('/tmp/v.png')
