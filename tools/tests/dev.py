from sgsim import *
from PIL import Image
S=[('small phone',640,360),('S21 with camera strip',760,360),('Pixel/S24',915,412),('long phone',960,400),('big phone',1000,450),('fold open',884,736),('small tablet',1024,600),('iPad-like',1024,768),('tablet',1280,800),('big tablet',1480,924),('fold closed',820,300)]
JS=open('fit.py').read().split('JS="""')[1].split('"""')[0].replace('\\\\n','\\n')
bad=lambda L:[x for x in L if 'CUT' in x or 'scrolls bot' in x or 'bStart' in x and 'UNDER' not in x]
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n,w,h in S:
        pg=b.new_page(viewport={'width':w,'height':h});pg.on('pageerror',lambda e:errs.append(n+' '+str(e)[:200]))
        pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1800);k=n.split('/')[0].replace(' ','_')
        out=[]
        def rep(t):
            pg.wait_for_timeout(600);r=bad(pg.evaluate(JS))
            if r: out.append((t,r))
            pg.screenshot(path='/tmp/d_%s_%s.jpg'%(k,t),type='jpeg',quality=70)
        pg.evaluate("['bCont','tUpd'].forEach(i=>$(i).style.display='');0");rep('title')
        pg.evaluate("$('bCustom').click();0");rep('custom');pg.evaluate("$('help').style.display='none';0")
        pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500);rep('story')
        pg.evaluate("document.querySelectorAll('.ov').forEach(e=>e.style.display='none');$('scene').style.display='none';CSEL=CS.armies.find(z=>z.o==='caelan').id;CS.silver=12450;CS.grain=8820;cPanel();$('cKB').textContent='King’s business (3)';cRender();0");rep('map')
        for t,f in (('treasury',"$('cTre').click()"),('dread',"$('cRaise').click()"),('menu',"$('cMenu').click()"),('recruit','cRecruit()')):
            pg.evaluate("$('cdlg').style.display='none';%s;0"%f);rep(t)
        pg.evaluate("""$('cdlg').style.display='none';(()=>{const T=['Archers','Crossbowmen','Spearmen','Swordsmen','Pikemen','Heavy cavalry','Axemen','Archers',"General's guard"];const A=T.map(t=>U(t)),B=[U('Swordsmen')];CB={mine:{u:A},foe:{u:B},done:()=>{}};$('camp').style.display='none';launchBattle({land:'arden_fields',map:'odei_open',siege:false,A,B,enemy:'Bran',winter:false,wx:'clear'});})();0""");pg.wait_for_timeout(900);rep('deploy')
        pg.evaluate("if(DEPLOY)endDeploy();paused=true;sel=new Set(units.filter(u=>!u.side&&u.rng>0));refreshUI();0");rep('battle')
        pg.evaluate("$('bHelp').click();0");rep('bmenu')
        print(n,w,h,out or 'all fit',flush=True);pg.close()
    print(errs[:5]);b.close()
