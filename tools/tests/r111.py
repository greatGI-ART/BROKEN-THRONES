from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);print('\n'.join(pg.evaluate("""(async()=>{const o=[];cBuild();$('camp').style.display='none';cRender=()=>{};cSave=()=>{};cPanel=()=>{};natQuarrel=async()=>{};let D=[];cDlg=async(t,h,b)=>{D.push(t+' | '+(b||[]).map(q=>q[1]).join(','));return (b||[]).some(q=>q[1]==='no')?'no':b[b.length-1][1];};sceneHere=async()=>{};p2Scene=async()=>{};
     CS.part=2;for(const k of NATIONS){CS.p2.war[k]=0;}CS.p2.war.odei=1;CS.p2.obey=true;CS.bs.odei=50000;
     for(const sg of [0,1]){const a=CS.armies.find(z=>z.o==='odei'&&z.prov==='varda');a.u.forEach(x=>x.n=1);a.u.length=Math.min(a.u.length,5);const n=a.u.length;const me=mkArmy('caelan',[...CADJ[PI.varda]].map(j=>PROV[j].id)[0],'Me'+sg,[['Swordsmen']]);CS.sg=sg?{varda:{a:me.id,h:0}}:{};await p2Turn();o.push((sg?'besieged':'free')+': units '+n+' > '+a.u.length+', first unit men 1 > '+a.u[0].n);CS.armies=CS.armies.filter(z=>z!==me);}
     CS.sg={};const m=mkArmy('caelan','aurenhall','Mine',[['Swordsmen']]);CS.prov.aurenhall='caelan';CSEL=m.id;D=[];await cRecruit();o.push(D[0]);const f=mkArmy('odei',PROV[[...CADJ[PI.aurenhall]][0]].id,'Odei host',[['Spearmen']]);CS.sg={aurenhall:{a:f.id,h:0}};D=[];await cRecruit();o.push(D[0]);return o;})()""")));
    print(errs);b.close()
