from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.set_viewport_size({'width':800,'height':360})
    for fate,mom,pick,way in (('pardon','a',0,'holm'),('pardon',None,1,'coal'),('exile','a',2,'holm'),('pardon','b',3,'old'),('execute',None,0,'none')):
        pg.evaluate("window._a&&clearInterval(_a);cStart(true);0");pg.wait_for_timeout(700);pg.evaluate("$('scene').style.display='none';p2Begin();0")
        r=pg.evaluate("""async([fate,mom,pick,way])=>{window.__c=[];let shot=0;window._a=setInterval(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'){const t=$('cdT').textContent,L=[...document.querySelectorAll('#cdF button')];__c.push('['+t+' > '+L[t==='The fate of Osric'?pick:0].textContent+']');L[t==='The fate of Osric'?pick:0].click();}else if(SCN){const t=$('stitle').textContent+': '+$('stext').textContent;if(__c[__c.length-1]!==t)__c.push(t);SCN.next();}},40);
          CS.bros={osric:'captured',bran:'dead',varen:'dead'};CS.fate={osric:fate,bran:'died in battle',varen:'died in battle'};CS.sevC=mom?{mother:mom}:{};CS.honour=50;CS.hF=50;CS.dread=20;CS.dF=20;const P=CS.p2,race=q=>Promise.race([q,new Promise(r=>setTimeout(r,6000))]);
          await race(p2Check());const before=__c.length;
          if(way==='holm'){P.ormT=CS.turn+6;await race(holmRise());}if(way==='coal'){await race(p2Coalition());}if(way==='old'){P.holmR=1;P.osrT=0;}
          const reb=CS.armies.filter(a=>a.o==='osric').length;__c=[];if(reb){CS.armies=CS.armies.filter(a=>a.o!=='osric');PROV.forEach(q=>{if(CS.prov[q.id]==='osric')CS.prov[q.id]='caelan';});cCheckBros();}
          await race(p2Check());const one=__c.slice();__c=[];await race(p2Check());clearInterval(_a);return {way,fate,rebelled:reb,before,story:one.filter(x=>/Osric/.test(x)),again:__c.filter(x=>/Osric/.test(x)).length,now:CS.fate.osric+' '+CS.bros.osric,hon:hon(),dread:CS.dread,chron:chronicleLines().filter(x=>/Osric/.test(x))};}""",[fate,mom,pick,way]);print(r['way'],r['fate'],'rebelled',r['rebelled'],'| asked twice:',r['again'],'|',r['now'],r['hon'],r['dread'],r['chron']);[print('    ',x[:420]) for x in r['story']]
    print(errs[:3],pg.evaluate("localStorage.getItem('tbt_errs')"));b.close()
