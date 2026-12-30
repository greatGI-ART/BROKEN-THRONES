from sgsim import *
AUTO="window._a=setInterval(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'){const t=$('cdT').textContent,L=[...document.querySelectorAll('#cdF button')];(L[t==='Bran’s wife'?wife:t==='Bran’s sons'?son:0]||L[0]).click();}if(SCN)SCN.next();},25);"
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs)
    for nm,die,wife,son in (('visit, swear, keep',5,0,0),('visit, swear, kill',5,0,1),('visit, refuse, spare',5,1,0),('Bran dead on turn 1',1,0,0),('Bran dead on turn 1, kill',1,0,1),('Bran last to fall, part two',9,1,0)):
        pg.evaluate("window._a&&clearInterval(_a);cStart(true);0");pg.wait_for_timeout(900)
        print(nm,pg.evaluate("(async([die,wife,son])=>{"+AUTO+"""const seen={};const fall=()=>{PROV.forEach(q=>{if(CS.prov[q.id]==='bran')CS.prov[q.id]='caelan'});CS.armies=CS.armies.filter(a=>a.o!=='bran');cCheckBros();CS.fallQ=[];};if(die===1)fall();
          for(let t=2;t<=die+3;t++){CS.turn=t;if(t===die){fall();if(die===9)CS.part=2,p2Ext&&p2Ext();}const b=new Set(Object.keys(CS.sev||{}));await Promise.race([storyEv(),new Promise(r=>setTimeout(r,3500))]);for(const i of Object.keys(CS.sev||{}))if(!b.has(i))seen[i]=t;}clearInterval(_a);const q={};['widowbran','mother','isoldesons','isoldelate'].forEach(k=>{if(seen[k])q[k]=seen[k]});return [JSON.stringify(q),CS.branSons,CS.twoF||0,chronicleLines().filter(x=>/sons/.test(x))];})""",[die,wife,son]))
    print(errs[:3]);b.close()
