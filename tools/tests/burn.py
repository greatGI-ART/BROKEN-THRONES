from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate("p2Go(true);0");pg.wait_for_timeout(4500)
    print(pg.evaluate("""(()=>{p2Scene=async()=>{};const base=JSON.stringify(CS);const r=[];const go=(n,f)=>{CS=JSON.parse(base);CS.armies=CS.armies.filter(z=>z.prov!=='yovard'&&z.prov!=='frostmark');f();p2Landing();cSave();const O=CS.armies.filter(z=>z.o==='ormana'&&!PROV[PI[z.prov]].isl).map(z=>z.prov);r.push([n,'landed '+O,'yovard held by '+CS.prov.yovard,'burned '+isSk('yovard'),'on top of an army '+O.some(q=>CS.armies.some(z=>z.prov===q&&z.o!=='ormana'))]);};
     go('Yova army at the named shore',()=>{CS.p2.landAt='yovard';mkArmy('yova','yovard','Host',[['Spearmen'],['Archers']]);});
     go('my army there',()=>{CS.p2.landAt='yovard';CS.prov.yovard='caelan';mkArmy('caelan','yovard','Host',[['Spearmen']]);});
     go('nobody there',()=>{CS.p2.landAt='yovard';});
     go('army beaten later',()=>{CS.p2.landAt='yovard';mkArmy('yova','yovard','Host',[['Spearmen']]);});CS.armies=CS.armies.filter(z=>z.prov!=='yovard');CS.prov.yovard='ormana';cSave();r.push(['then taken','burned '+isSk('yovard')]);
     return r.map(x=>x.join(' | ')).join('\\n');})()"""));print(errs[:3]);b.close()
