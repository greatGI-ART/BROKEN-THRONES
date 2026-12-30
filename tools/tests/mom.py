from sgsim import *
AUTO="window._a=setInterval(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'){const t=$('cdT').textContent;if(__c[__c.length-1]!==t)__c.push(t);const L=[...document.querySelectorAll('#cdF button')];const q=L.find(b=>/Decide|later/i.test(b.textContent)===false);(q||L[0]).click();}if(SCN)SCN.next();},15);"
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);got={};first={}
    N=24
    for k in range(N):
        pg.evaluate("window._a&&clearInterval(_a);window.__c=[];cStart(true);0");pg.wait_for_timeout(700)
        r=pg.evaluate("(async()=>{"+AUTO+"const out={};const add0=kbAdd;for(let t=2;t<=10;t++){CS.turn=t;const b=new Set(Object.keys(CS.sev||{}));await Promise.race([storyEv(),new Promise(r=>setTimeout(r,2500))]);for(const i of Object.keys(CS.sev||{}))if(!b.has(i))out[i]=t;CS.kb=[];}clearInterval(_a);return out;})()")
        for i,t in r.items():got.setdefault(i,[]).append(t)
    for i,L in sorted(got.items(),key=lambda q:sum(q[1])/len(q[1])):print(i,'%d of %d games'%(len(L),N),'turns %d to %d, average %.1f'%(min(L),max(L),sum(L)/len(L)))
    # Osric already beaten: no letter. Later, in part two: no letter
    print('osric beaten:',pg.evaluate("(()=>{CS.turn=4;CS.bros.osric='captured';const e=SEV.find(e=>e.id==='mother');const a=e.when();CS.bros.osric='free';CS.part=2;const b=e.when();CS.part=1;return [a,b,e.when()]})()"),errs[:3]);b.close()
