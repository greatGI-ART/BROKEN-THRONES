from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2000)
    print(pg.evaluate("""(async()=>{if(!SEV.added64){SEV.push(...SEV64,...KBM);SEV.added64=1;}const ids=SEV.map(e=>e.id);window._a=setInterval(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none')document.querySelector('#cdF button').click();if(SCN)SCN.next();},25);
     // a war saved in the middle of the old story: sworn to, waiting, and with the picture already in the Cutscenes list
     CS.isolde=1;CS.vw=1;CS.varenSons='spared';CS.branSons='spared';CS.sev={widowbran:1,varenwoman:1};CS.kb=[{id:'isoldesons',due:9}];CS.bros.bran='dead';CS.bros.varen='dead';SEEN={dl_widow:[{t:'x',x:'y',img:'dl_widow'}]};CS.turn=6;
     await Promise.race([storyEv(),new Promise(r=>setTimeout(r,3000))]);await new Promise(r=>setTimeout(r,600));clearInterval(_a);galOpen();await new Promise(r=>setTimeout(r,800));
     return [ids.filter(i=>/isolde|varenw|varens|varenl|widowbran/.test(i)),Object.keys(CS.sev),CS.kb.map(q=>q.id),chronicleLines().filter(x=>/sons/.test(x)),$('galN').textContent];})()"""),errs);b.close()
