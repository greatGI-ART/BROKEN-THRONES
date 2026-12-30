import re
s=open('/home/claude/game.126.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R('  <button id="bStory" class="tbtn main">','  <button id="bGal" class="tbtn" style="display:none">Cutscenes</button>\n  <button id="bStory" class="tbtn main">')
R('<div id="title" class="ov loading">','<div id="gal"><div id="galT"><b>Cutscenes</b><span id="galN"></span><button id="galX">Close</button></div><div id="galG"></div><div id="galP"><button id="galA">◀</button><span id="galI"></span><button id="galB">▶</button></div></div>\n<div id="title" class="ov loading">')
R("#stext{white-space:pre-line}","""#gal{position:fixed;top:0;right:0;bottom:0;left:0;z-index:30;display:none;flex-direction:column;box-sizing:border-box;padding:8px 14px;background:#12100c;color:var(--ckt)}
#galT,#galP{display:flex;align-items:center;gap:14px;flex:none}#galT b{font:600 19px Cinzel,Georgia,serif;color:#e9cf8c}#galT span{flex:1;font:15px 'EB Garamond',Georgia,serif;opacity:.85}#galP{justify-content:center;font:15px 'EB Garamond',Georgia,serif}
#gal button{min-width:56px;min-height:38px;padding:4px 14px;border:1px solid var(--ckg);border-radius:3px;background:linear-gradient(#3b352b,#1f1b15);color:var(--ckt);font:600 14px Cinzel,Georgia,serif}#gal button:disabled{opacity:.3}
#galG{flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));gap:8px;margin:8px 0}
.gc{position:relative;overflow:hidden;border:1px solid #7a6136;border-radius:3px;background:#1b1813}.gc canvas{position:absolute;width:100%;height:100%;object-fit:cover}.gc i{position:absolute;left:0;right:0;bottom:0;padding:14px 8px 5px;background:linear-gradient(transparent,rgba(0,0,0,.88));font:600 13px Cinzel,Georgia,serif;color:#f3e6c4;font-style:normal}
.gc.lk{border-color:#3a3325;display:flex;align-items:center;justify-content:center;color:#6d6146;font:600 14px Cinzel,Georgia,serif}
#stext{white-space:pre-line}""")
# what has been seen is kept apart from the saves, so it grows from one campaign to the next
R("function playScenes(list,done){try{","""const GALL='highking joust fire spear fall decree crowns holmtrain calder calderholds watched brotherswar lastbanner chains coronation feast seernight letter part2 thorne1 trevstrikes osricplot knife betroth_y wedding onebanner kingstatue holmdefects herald cameforfather truth seerwarn blacksails gather saved ormwins ironmask fs_walls fs_keep fs_end seatakes thornelast kingeth wed_yrsa te_knife te_slain te_spared te_assassin te_hunt yrsa_door te_ship x_people te_traitor te_mask theend'.split(' ');
let SEEN=null,GALP=0,GALK=0,COLLECT=false;
function seenGet(){if(!SEEN){try{SEEN=JSON.parse(localStorage.getItem('tbt_seen'))||{};}catch(e){SEEN={};}}return SEEN;}
function picOf(q){for(let k of [sceneKey(q),q.img]){if(k&&!INTROIMG[k])k=SCALIAS[k];if(k&&INTROIMG[k])return k;}return null;}
function seenAdd(L){try{const S=seenGet();let ch=0;for(const q of L){const k=picOf(q);if(!k||!q.t||!q.x)continue;const A=S[k]=S[k]||[],o={t:q.t,x:q.x};['img','fx','cam','bg','tint','hall'].forEach(p=>{if(q[p]!=null)o[p]=q[p];});const i=A.findIndex(z=>z.t===q.t&&z.x.slice(0,24)===q.x.slice(0,24));if(i>=0){if(A[i].x===o.x)continue;A[i]=o;}else if(A.length<8)A.push(o);else continue;ch=1;}
 if(ch)localStorage.setItem('tbt_seen',JSON.stringify(S));}catch(e){}}
// a campaign finished before this list existed: its ending, its betrothal and the opening are known from the save
async function seenSeed(){try{if(localStorage.getItem('tbt_seen0')||REPLAY)return;const r=rawSave(),e=endKeep();if(!r&&!e)return;localStorage.setItem('tbt_seen0','1');seenAdd(INTRO);seenAdd(AFTER);if(!e)return;
 const keep=CS,L=['tbt_legacy','tbt_chron'].map(k=>[k,localStorage.getItem(k)]);REPLAY=COLLECT=true;try{CS=JSON.parse(e);p2Ext();const P=CS.p2;if(P.wed||P.wedB&&!P.wedV)seenAdd([marenScene('')]);if(P.wedV)seenAdd([yrsaScene('')]);seenAdd(endScenes());teaserEnd();await new Promise(q=>setTimeout(q,60));}catch(x){errLog('cutscenes: '+x);}
 REPLAY=COLLECT=false;CS=keep;L.forEach(([k,v])=>v==null?localStorage.removeItem(k):localStorage.setItem(k,v));}catch(x){COLLECT=REPLAY=false;}}
function galKeys(){const S=seenGet();return GALL.concat(Object.keys(S).filter(k=>!GALL.includes(k)&&INTROIMG[k]));}
// six small pictures at a time, one after the other, and each painting is let go once its small copy is made
async function galDraw(){const me=++GALK,K=galKeys(),S=seenGet(),n=Math.ceil(K.length/6);GALP=Math.max(0,Math.min(n-1,GALP));$('galN').textContent=K.filter(k=>S[k]).length+' of '+K.length+' found';$('galI').textContent=(GALP+1)+' / '+n;$('galA').disabled=GALP<=0;$('galB').disabled=GALP>=n-1;
 const G=$('galG');G.querySelectorAll('canvas').forEach(c=>{c.width=c.height=1;});G.innerHTML='';const todo=[];
 K.slice(GALP*6,GALP*6+6).forEach(k=>{const d=document.createElement('div');G.appendChild(d);if(!S[k]){d.className='gc lk';d.textContent='Not found yet';return;}d.className='gc';const c=document.createElement('canvas'),i=document.createElement('i');c.width=320;c.height=180;i.textContent=S[k][0].t;d.appendChild(c);d.appendChild(i);todo.push([k,c]);
  d.onclick=()=>{buzz();$('gal').style.display='none';playScenes(S[k].slice(),()=>{$('gal').style.display='flex';galDraw();});};});
 for(const [k,c] of todo){const had=!!SCIMG[k],im=scImg(k);for(let w=0;w<80&&im&&!(im.complete&&im.naturalWidth);w++){await new Promise(r=>setTimeout(r,50));if(me!==GALK)break;}
  if(me===GALK&&im&&im.naturalWidth)c.getContext('2d').drawImage(im,0,0,320,180);if(!had&&SCIMG[k]===im)delete SCIMG[k];if(me!==GALK)return;}}
function galOpen(){$('gal').style.display='flex';galDraw();}
function galClose(){GALK++;$('galG').innerHTML='';$('gal').style.display='none';}
function playScenes(list,done){seenAdd(list);if(COLLECT){done&&done();return;}try{""")
R("function cDlg(title,html,btns){return","function cDlg(title,html,btns){if(COLLECT)return new Promise(()=>{});return")
R("function showCredits(){return","function showCredits(){if(COLLECT)return Promise.resolve();return")
# the ending and the two betrothals as lists that can be read without playing them
a=s.index(" await new Promise(r=>playScenes([{img:'ethrann',fx:['spray','birds']");b=s.index("  ],r));\n",a)
body=s[a+len(" await new Promise(r=>playScenes("):b]
s=s[:a]+" await new Promise(r=>playScenes(endScenes(),r));\n"+s[b+len("  ],r));\n"):]
R("async function p2End(){","function endScenes(){const P=CS.p2;return "+body+"  ];}\nasync function p2End(){")
for img,fn in (('betrothal','marenScene'),('betroth_y','yrsaScene')):
    a=s.index("await sceneHere([{img:'%s'"%img);b=s.index("}]);",a);ob=s[a+len("await sceneHere(["):b+1]
    s=s[:a]+"await sceneHere([%s(how)]);"%fn+s[b+4:]
    k=s.rindex("\n",0,s.index("async function %s("%('marenWed' if fn=='marenScene' else 'yrsaWed')))+1
    s=s[:k]+"function %s(how){return %s;}\n"%(fn,ob)+s[k:]
R(" window.refreshTitle=()=>{"," $('bGal').onclick=()=>{buzz();galOpen();};$('galX').onclick=()=>{buzz();galClose();};$('galA').onclick=()=>{GALP--;galDraw();};$('galB').onclick=()=>{GALP++;galDraw();};\n window.refreshTitle=()=>{seenSeed().then(()=>{$('bGal').style.display=Object.keys(seenGet()).length?'':'none';if(window.fitScreen)fitScreen();});")
R("  if(vis('cdlg')){return cDlgCancel();}","  if(vis('gal')){galClose();return true;}\n  if(vis('cdlg')){return cDlgCancel();}")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
