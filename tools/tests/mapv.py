from sgsim import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1200,'height':560},device_scale_factor=1.5);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500);pg.evaluate("p2Begin();p2Imgs();$('cdlg').style.display='none';$('scene').style.display='none';$('title').style.display='none';CS.armies=CS.armies.filter(a=>!['osric','bran','varen'].includes(a.o));for(const [k,e] of Object.entries(ELITE)){const a=CS.armies.find(z=>z.o===k&&z.u.some(x=>x.t===\"General's guard\"));a.u.push(U(e),U(e));}const a=mkArmy('ormana','northwatch','Ormana host',ORM_ARMY);cBuild();cRender();0")
    pg.wait_for_timeout(1000)
    for n,(pr,z) in dict(terfein=('hollin',2.4),odei=('varda',2.4),west=('aldmoor',2.4),yova=('yovard',2.4),vaskar=('farwood',2.4),ormana=('northwatch',2.4)).items():
        pg.evaluate("(([q,z])=>{const P=PROV[PI[q]];CV.s=z;CV.ox=innerWidth/2-P.x*z;CV.oy=innerHeight/2-(P.y+22)*z;cClamp();$('cdlg').style.display='none';$('adv').style.display='none';})(%s);0"%json.dumps([pr,z]));pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/mv_%s.png'%n)
    print(errs);b.close()
ims=[Image.open('/tmp/mv_%s.png'%n).convert('RGB') for n in('terfein','odei','west','yova','vaskar','ormana')]
o=Image.new('RGB',(1800,1500));
for i,m in enumerate(ims):c=m.crop((450,170,1350,670));o.paste(c,(i%2*900,i//2*500))
o.save('/tmp/mv.jpg',quality=90)
