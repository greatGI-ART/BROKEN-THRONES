# the new way-finding must give the very same answers as the old one
from sgsim import *
import re
old=open('/home/claude/game.128.html',encoding='utf-8').read();a=old.index("function routeSiege(ax,ay,bx,by){");b=old.index("\n// a tap on the rubble",a)
OLD=old[a:b].replace("function routeSiege","window.__old=function")
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);tot=0
    for c in ['aurenhall','hollin','yovard','calder','farwood','maskhold','varda','aldmoor','holt']:
        pg.evaluate("""(c=>{started=false;['scene','cdlg','camp','end'].forEach(i=>$(i).style.display='none');const mk=()=>['Swordsmen','Archers'].map(t=>U(t));CB={mine:{u:[]},foe:{u:[]},done:()=>{}};launchBattle({land:'arden_fields',siege:true,city:c,A:mk(),B:mk(),enemy:'Bran',winter:false,wx:'clear'});})('%s');0"""%c);pg.wait_for_timeout(1500);pg.evaluate("paused=true;0")
        print(c,pg.evaluate("(src=>{(0,eval)(src);let bad=0,n=0,to=0,tn=0;for(let g=0;g<3;g++){if(g===1){SG.gates[0].hp=0;if(typeof gateDown==='function')try{gateDown(SG.gates[0])}catch(e){}SG.tg={};}for(let i=0;i<260;i++){RSIDE=Math.random()<.5?1:0;const st=Math.random()<.4&&n?window.__ls:[Math.random()*MW,Math.random()*MH];window.__ls=st;const q=[st[0],st[1],Math.random()*(MW+20)-10,Math.random()*(MH+20)-10];let t=performance.now();const A=__old(...q);to+=performance.now()-t;t=performance.now();const B=routeSiege(...q);tn+=performance.now()-t;n++;if(JSON.stringify(A)!==JSON.stringify(B)||!!A.short!==!!B.short)bad++;}}return n+' ways, different '+bad+', old '+(to/n).toFixed(2)+' ms, new '+(tn/n).toFixed(2)+' ms';})",OLD),flush=True)
    print(errs[:3]);b.close()
