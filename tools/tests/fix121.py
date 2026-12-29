s=open('/home/claude/game.120.html',encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
i=s.index("function sprTeam(side,team){");j=s.index("// allied and enemy-allied soldiers fight in their own",i)
s=s[:i]+"""function sprTeam(side,team){team=TEAMC[team]?team:(side?'terfein':'caelan');SIDE[side].team=team;for(const t in SPRT)if(t!==team&&t!==(SIDE[1-side]&&SIDE[1-side].team))sprDrop(t);
 // a coloured sheet is made only when a soldier who wears it is really in the battle: all of them together fill a phone's memory
 for(const cat of ['inf','atk','die','cav'])for(const k in SPRB[cat])if(!SPR[cat][k]){const o={};for(const sd of [0,1])Object.defineProperty(o,sd,{enumerable:true,get(){return sprG(sd,cat,k);}});SPR[cat][k]=o;}}
function sprG(side,cat,k){const im=SPRB[cat][k];if(!im||k.startsWith('o_'))return im;const t=SIDE[side].team,T=SPRT[t]=SPRT[t]||{},id=cat+k;return T[id]||(T[id]=sprTint(im,TEAMC[t]));}
function cvFree(c){try{if(c&&c.getContext){c.width=1;c.height=1;}}catch(e){}}
function sprDrop(t){for(const q in SPRT[t])cvFree(SPRT[t][q]);delete SPRT[t];}
// put the last battle's soldiers away
function sprFree(){for(const t in SPRT)sprDrop(t);for(const b in SPRA)for(const q in SPRA[b])cvFree(SPRA[b][q]);SPRA={};}
// put the campaign map's big pictures away while a battle is fought. They are drawn again when the map comes back
function campFree(){try{cvFree(CIMG);CIMG=null;for(const q in FIGS)cvFree(FIGS[q].c);FIGS={};while(SCORD.length>1){const k=SCORD.shift();if(SCIMG[k]&&!k.startsWith('tex:')){try{SCIMG[k].src='';}catch(e){}delete SCIMG[k];}}}catch(e){errLog('free: '+e);}}
"""+s[j:]
R("function sprWarm(){SPRA={};for(const u of units)if(banOf(u)){","function sprWarm(){for(const u of units){")
R("SPR.ok=!!(SPR.dead[0]&&SPR.dead[1]&&Object.values(SPR.inf).every(a=>a[0]&&a[1])&&Object.values(SPR.cav).every(a=>a[0]&&a[1]));","SPR.ok=!!(SPR.dead[0]&&SPR.dead[1]&&Object.values(SPRB.inf).every(a=>a&&a.width)&&Object.values(SPRB.cav).every(a=>a&&a.width));")
R("window.launchBattle=o=>{STORY=false;","window.launchBattle=o=>{campFree();sprFree();try{localStorage.setItem('tbt_run',(o.siege?'siege '+o.city:'field')+', '+(o.A.length+o.B.length)+' units');}catch(e){}STORY=false;")
R("function campBattleDone(win){if(!CB)return;","function campBattleDone(win){if(!CB)return;try{localStorage.removeItem('tbt_run');}catch(e){}setTimeout(sprFree,50);")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
s=open('/home/claude/game.html',encoding='utf-8').read()
R("const LOWMEM=(navigator.deviceMemory||4)<=2,","""// if the phone closed the game in the middle of a battle, write it down. After the second time the map uses smaller pictures
const LOWMEM=(()=>{let n=0;try{const r=localStorage.getItem('tbt_run');n=+(localStorage.getItem('tbt_low')||0);if(r){localStorage.removeItem('tbt_run');localStorage.setItem('tbt_low',++n);window._shut=r;}}catch(e){}return (navigator.deviceMemory||4)<=2||n>=2;})(),""")
R("localStorage.setItem(ERRK,JSON.stringify(a.slice(-15)));}catch(e){}}","localStorage.setItem(ERRK,JSON.stringify(a.slice(-15)));}catch(e){}}\nif(window._shut)errLog('closed during a battle: '+window._shut);")
import re
m=re.search(r"(function toTitle\(\)\{|toTitle=\(\)=>\{)",s);assert m and s.count(m.group(1))==1
s=s.replace(m.group(1),m.group(1)+"try{localStorage.removeItem('tbt_run');}catch(e){}")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
