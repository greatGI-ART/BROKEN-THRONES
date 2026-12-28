from sgsim import *
SH="CS.armies.map(z=>z.o[0]+':'+z.name+'@'+z.prov+' '+z.u.length).join(', ')"
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate("p2Go(true);0");pg.wait_for_timeout(4500)
    print(pg.evaluate("""(()=>{CS.p2.bn={odei:'trust'};CS.armies=CS.armies.filter(z=>z.o!=='odei');const own=['calder','kingsfield','horsemarch'];CS.armies=CS.armies.filter(z=>z.o!=='caelan');
     own.forEach((q,i)=>{const a=mkArmy('caelan',q,'Banner '+i,Array.from({length:i<2?10:9},()=>['Spearmen']));a.u.forEach(x=>x.bn='odei');});const n0=armyAll();function armyAll(){return CS.armies.reduce((s,a)=>s+a.u.length,0);}
     recGo('odei');const A="""+SH+""",n1=armyAll();return [n0,n1,A];})()"""))
    pg.evaluate("(async()=>{const M=natArmies('odei').flatMap(a=>a.u.filter(x=>x.rec));await recBack('odei',M,false);})();0");pg.wait_for_timeout(500)
    print('back:',pg.evaluate(SH));pg.evaluate("$('cdlg').style.display='none';0")
    # a save already broken like the player's
    print('old save:',pg.evaluate("(()=>{const a=CS.armies.find(z=>z.o==='caelan');a.u=Array.from({length:29},()=>U('Archers'));const t=CS.armies.find(z=>z.o==='trevelle');t.u=[...Array.from({length:21},()=>U('Spearmen')),U(\"General's guard\")];localStorage.setItem('tbt_save',JSON.stringify(CS));cStart(false);return 1})()"));pg.wait_for_timeout(2500)
    print(pg.evaluate(SH),'| save max',pg.evaluate("Math.max(...JSON.parse(localStorage.getItem('tbt_save')).armies.map(a=>a.u.length))"),'| guard kept',pg.evaluate("CS.armies.filter(z=>z.o==='trevelle').some(z=>z.u[0]&&z.u[0].t===\"General's guard\")"));print(errs[:3]);b.close()
