from sgsim import *
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':760,'height':350});pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    # an old save from build 140, made half way
    import shutil;shutil.copy('game.140.html','srv/g140.html')
    pg.goto('http://localhost:8765/g140.html');pg.wait_for_timeout(1500);pg.evaluate("localStorage.clear();localStorage.setItem('tbt_guide','1');cNew();CS.turn=6;CS.prov.oxmoor='caelan';CS.armies=CS.armies.filter(a=>a.prov!=='oxmoor');cSave();0")
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1500);pg.evaluate("cStart(false);0");pg.wait_for_timeout(3500)
    print('old save:',pg.evaluate("CS.turn+' | '+CS.armies.map(a=>a.name+'@'+a.prov+(a.hm?'*':'')+(a.ld?'LD':'')).join('; ')"))
    # two in a region: the third is refused, a small one may merge, a spawned one moves next door
    print('room:',pg.evaluate("""(()=>{cNew();cMigrate();cBuild();const F=n=>Array.from({length:n},()=>['Spearmen']);const a=mkArmy('caelan','calder','X',F(6));mkArmy('caelan','ashby','Y',F(8));mkArmy('caelan','ashby','Z',F(9));const s=mkArmy('caelan','calder','S',F(1));const r=[roomFor(a,'ashby'),roomFor(s,'ashby')];cSave();return [r,CS.armies.filter(z=>z.o==='caelan').map(z=>z.name+'@'+z.prov)];})()"""))
    # the war ends
    pg.evaluate("window.SC=[];playScenes=(l,r)=>{l.forEach(q=>SC.push(q.t));setTimeout(r,0);};cDlg=async(t,x,b)=>{SC.push('['+t+']');const q=b.find(z=>z[2]==='pri')||b[0];return q[1];};CS.armies=CS.armies.filter(a=>a.o==='caelan');CS.bros={osric:'captured',bran:'dead',varen:'dead'};cCheckEnd();0");pg.wait_for_timeout(9000)
    for i in range(4):pg.evaluate("cEndTurn()");pg.wait_for_timeout(1300)
    print('end:',pg.evaluate("[PROV.length,CS.part,CS.cty,CS.turn,CS.armies.reduce((m,a)=>(m[a.prov]=(m[a.prov]||0)+1,m),{})]"),errs,pg.evaluate("localStorage.getItem('tbt_errs')"));b.close()
