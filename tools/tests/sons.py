from sgsim import *
AUTO="window._a=setInterval(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'){const t=$('cdT').textContent;if(__c[__c.length-1]!==t)__c.push(t);const L=[...document.querySelectorAll('#cdF button')];const q=L.find(b=>/Decide|later/i.test(b.textContent)===false);(q||L[0]).click();}if(SCN)SCN.next();},15);"
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);W=[];S=[]
    for k in range(12):
        pg.evaluate("window._a&&clearInterval(_a);window.__c=[];cStart(true);0");pg.wait_for_timeout(700)
        r=pg.evaluate("(async()=>{"+AUTO+"""const seen={};for(let t=2;t<=12;t++){CS.turn=t;if(t===3){const A=CS.armies.find(z=>z.o==='caelan'),q=PROV.find(p=>CS.prov[p.id]==='bran'&&[...CADJ[PI[p.id]]].length);A.prov=PROV[[...CADJ[PI[q.id]]][0]].id;}if(t===9){CS.bros.bran='dead';CS.kb=[{id:'kb_mill',due:20},{id:'kb_salt',due:20}];}
          const b=new Set(Object.keys(CS.sev||{}));await Promise.race([storyEv(),new Promise(r=>setTimeout(r,2500))]);for(const i of Object.keys(CS.sev||{}))if(!b.has(i))seen[i]=t;}clearInterval(_a);return [seen.mother,seen.widowbran,!!CS.isolde,seen.isoldesons,CS.branSons];})()""");W.append(r)
    print('mother, isolde, sworn, sons, result');[print(x) for x in W];print(errs[:3]);b.close()
