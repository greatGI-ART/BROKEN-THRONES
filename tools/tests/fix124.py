s=open('/home/claude/game.123.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R('  <button id="bStory" class="tbtn main">','  <button id="bEndW" class="tbtn" style="display:none">Watch the ending again</button>\n  <button id="bStory" class="tbtn main">')
# the finished campaign is kept beside the save, so its ending can be played again. Nothing is written while it plays
R("function rawSave(){","""let REPLAY=false;
function endKeep(){let s=null;try{s=localStorage.getItem('tbt_end');}catch(e){}if(REPLAY)return s;try{const r=rawSave(),o=r&&r.indexOf('"done":2')>=0?JSON.parse(r):null;if(o&&o.done===2&&o.part===2&&o.p2&&r!==s){s=r;localStorage.setItem('tbt_end',r);}}catch(e){}return s;}
async function endWatch(){const s=endKeep();if(!s||REPLAY)return;const keep=CS,L=['tbt_legacy','tbt_chron'].map(k=>[k,localStorage.getItem(k)]);REPLAY=true;try{CS=JSON.parse(s);p2Ext();$('title').style.display='none';await p2End();}catch(e){errLog('ending: '+(e&&e.stack||e));$('scene').style.display='none';cExit();}
 REPLAY=false;CS=keep;try{L.forEach(([k,v])=>v==null?localStorage.removeItem(k):localStorage.setItem(k,v));}catch(e){}refreshTitle();}
function rawSave(){""")
R("function cSave(){try{capArmies();","function cSave(){if(REPLAY)return;try{capArmies();")
R("function legacySave(){try{","function legacySave(){if(REPLAY)return;try{")
R("P.orm=2;CS.done=2;cSave();$('camp')","P.orm=2;CS.done=2;cSave();endKeep();$('camp')")
R("window.refreshTitle=()=>{","$('bEndW').onclick=()=>{buzz();endWatch();};\n window.refreshTitle=()=>{$('bEndW').style.display=endKeep()?'':'none';")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
