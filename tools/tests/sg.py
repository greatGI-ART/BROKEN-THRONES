import sys,base64,io,json
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',22)
LAND=dict(aurenhall='arden_fields',aldmoor='trevelle_ridge',yovard='yova_fen',hollin='terfein_stream',varda='odei_kurgans',farwood='yova_wood',maskhold='ormana_beach')
EN=dict(aurenhall='Osric',aldmoor='Trevelle',yovard='Yova',hollin='Terfein',varda='Odei',farwood='Vaskar',maskhold='Ormana')
SHOT="""(()=>{const c=document.createElement('canvas'),z=3.4;c.width=230*z;c.height=300*z;const o=ctx;ctx=c.getContext('2d');ctx.setTransform(z,0,0,z,-220*z,0);const cz=cam.z;cam.z=z;for(const t of TILES)ctx.drawImage(t.c,t.x0/R,t.y0/R,t.w/R,t.h/R);drawSiegeUnder();for(const m of men)if(m.alive&&!m.esc){ctx.fillStyle=m.u.side?SIDE[1].col:'#e01018';ctx.strokeStyle='#000';ctx.lineWidth=.25;ctx.beginPath();ctx.arc(m.x,m.y,.9,0,7);ctx.fill();ctx.stroke();}drawSiegeOver();cam.z=cz;ctx=o;return c.toDataURL('image/jpeg',.88).split(',')[1]})()"""
def shot(pg,n,lab=''):
    im=Image.open(io.BytesIO(base64.b64decode(pg.evaluate(SHOT)))).convert('RGB')
    if lab:
        d=ImageDraw.Draw(im);d.rectangle((0,0,d.textlength(lab,font=F)+24,34),fill=(20,14,8));d.text((12,4),lab,font=F,fill=(255,225,150))
    im.save(n);return im
def boot(p,errs):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1100,'height':560});pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500);pg.evaluate("p2Begin();$('cdlg').style.display='none';$('scene').style.display='none';$('title').style.display='none';$('camp').style.display='none';window.TL=[];const ot=toast;toast=t=>{TL.push((time|0)+': '+t);ot(t);};window.ENDS=null;const oe=endGame;endGame=(w,m)=>{ENDS=[w,m||''];};0")
    return b,pg
def start(pg,city,A,B,defend=False,phase=0):
    pg.evaluate("""(o=>{started=false;ENDS=null;TL.length=0;const u=l=>l.map(t=>U(t));const A=u(o.A),B=u(o.B);CB={mine:{u:A},foe:{u:B},pid:o.city,done:()=>{}};launchBattle({land:o.land,city:o.city,phase:o.phase,map:o.land,siege:true,defend:o.d,A,B,enemy:o.en,winter:false,wx:'clear'});})(%s);0"""%json.dumps(dict(city=city,A=A,B=B,d=defend,phase=phase,land=LAND[city],en=EN[city])));pg.wait_for_timeout(2500);pg.evaluate("paused=true;if(DEPLOY)endDeploy();0")
