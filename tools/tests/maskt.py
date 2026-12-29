from sgsim import *
SH="CS.armies.filter(z=>z.o==='ormana').map(z=>z.name+'@'+z.prov+(z.u.some(x=>x.t===\"General's guard\")?' [IRON MASK]':'')).join(', ')"
AN="const T=setInterval(()=>{const d=$('cdlg');if(getComputedStyle(d).display!=='none'){(window.__t=window.__t||[]).push(d.innerText.slice(0,330));const q=d.querySelector('#cdF button');if(q)q.click();}},60);"
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate("p2Go(true);0");pg.wait_for_timeout(4500);pg.evaluate("playScenes=(L,r)=>{(window.__s=window.__s||[]).push(...L.map(x=>x.t));r&&r();};sceneHere=async L=>{(window.__s=window.__s||[]).push(...L.map(x=>x.t));};p2Scene=sceneHere;"+AN+"0")
    pg.evaluate("p2Landing();0");pg.wait_for_timeout(1500);print('1 landing:',pg.evaluate(SH))
    fn=pg.evaluate("(()=>{const m=[...String(document.documentElement.innerHTML).matchAll(/async function (\\w+)\\(\\)\\{[^\\n]*\\n(?:(?!async function)[^\\n]*\\n)*? \\/\\/ Ormana lands/g)];return m.map(x=>x[1])})()");print('turn fn',fn)
    f=fn[-1]
    def turn(pre):
        pg.evaluate("window.__t=[];window.__s=[];"+pre+";CS.turn++;%s();0"%f);pg.wait_for_timeout(1800);print('  now:',pg.evaluate(SH),'| said:',pg.evaluate("__t.filter(x=>/Iron Mask|sails|free/.test(x)).slice(0,2)"))
    print('2 host beaten by others, next wave');turn("CS.armies=CS.armies.filter(z=>z.name!==MASKN);CS.p2.waveT=CS.turn")
    print('3 all waves spent, he was lost again');turn("CS.armies=CS.armies.filter(z=>z.o!=='ormana'||z.prov==='maskhold');PROV.forEach(q=>{if(!q.isl&&CS.prov[q.id]==='ormana')CS.prov[q.id]='caelan'});CS.p2.wave=3;CS.p2.mainClear=CS.turn;CS.turn+=40")
    print('  not a defeat:',pg.evaluate("[!CS.done,ormStatus()]"))
    print('4 parley with him:',pg.evaluate("(async()=>{window.__s=[];const f=CS.armies.find(z=>z.name===MASKN),m=mkArmy('caelan','calder','Me',Array.from({length:10},()=>['Heavy cavalry']));await Promise.race([cBattle(m,f,f.prov,true,true,[]),new Promise(r=>setTimeout(r,2500))]);return [CS.p2.parley,__s.slice(0,4)]})()"))
    print('5 Maskhold garrison no scene:',pg.evaluate("(async()=>{CS.p2.parley=0;window.__s=[];const f=CS.armies.find(z=>z.name==='Maskhold guard');const m=mkArmy('caelan','blackharbor','Me2',Array.from({length:10},()=>['Heavy cavalry']));await Promise.race([cBattle(m,f,f.prov,true,true,[]),new Promise(r=>setTimeout(r,2500))]);return [CS.p2.parley,__s]})()"))
    print('6 after he is met, he does not return');turn("CS.p2.parley=1;CS.armies=CS.armies.filter(z=>z.o!=='ormana'||z.prov==='maskhold');PROV.forEach(q=>{if(!q.isl&&CS.prov[q.id]==='ormana')CS.prov[q.id]='caelan'});CS.p2.mainClear=0")
    print(errs[:3]);b.close()
