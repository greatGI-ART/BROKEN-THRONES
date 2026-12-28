from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for auto in ('false','true'):
        errs=[];pg=b.new_page(viewport={'width':800,'height':360});pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2000);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500);pg.evaluate("p2Go(true);0");pg.wait_for_timeout(4500)
        hide="['cdlg','scene','title'].forEach(i=>$(i).style.display='none');0"
        pg.evaluate(hide)
        pg.evaluate("""(()=>{let A=CS.armies.find(z=>z.o==='caelan');A.u=[U("General's guard"),...Array.from({length:9},()=>U('Swordsmen'))];A.prov='calder';const B=mkArmy('caelan','calder','Second',Array.from({length:10},()=>['Archers'])),C=mkArmy('caelan','calder','Third',Array.from({length:9},()=>['Swordsmen']));
         CS.p2.war.yova=1;const F=mkArmy('yova','fenreach','Yova A',Array.from({length:10},()=>['Spearmen']));mkArmy('yova','brackwater','Yova B',Array.from({length:10},()=>['Archers']));window.mx=0;const o=cSaveStr;cSaveStr=function(){const s=o();mx=Math.max(mx,...JSON.parse(s).armies.map(z=>z.u.length));return s;};
         cBattle(A,F,'fenreach',%s,true,[B,C]);})();0"""%auto)
        big=pg.evaluate("CS.armies.map(z=>z.name+' '+z.u.length).filter(x=>/Cael|Second|Third|Yova/.test(x)).join(', ')")
        for i in range(14):
            pg.wait_for_timeout(700)
            pg.evaluate("(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'){const q=d.querySelector('#cdF button');if(q)q.click();}if(typeof CB!=='undefined'&&CB&&units.length&&!over){if(DEPLOY)endDeploy();units.filter(u=>u.side).forEach(u=>{u.men.slice(3).forEach(m=>m.alive=false);u.rout=true;u.gone=true;});cSave();}})();0")
        print('auto' if auto=='true' else 'fought','| during:',big,'| after:',pg.evaluate("CS.armies.map(z=>z.name+' '+z.u.length).filter(x=>/Cael|Second|Third|Yova/.test(x)).join(', ')"),'| biggest ever saved',pg.evaluate("mx"),'| battle over',pg.evaluate("CB===null&&BJ===null"),errs[:2]);pg.close()
    b.close()
