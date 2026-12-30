import json
s=open('/home/claude/game.135.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("let AIHOLD=false,STORY=false,ADV='full';","""// the cheer when an achievement is unlocked. It follows the music switch
function achCheer(){if(!MUS.on||!MUS.unlocked)return;const P=(()=>{try{return window.parent!==window&&window.parent.TBT;}catch(e){return null;}})(),go=(u,next)=>{const a=new Audio(u);a.volume=.8;a.onerror=()=>{if(next){const n=next;next=null;go(n);}};const p=a.play();if(p&&p.catch)p.catch(()=>{});};go('sfx/cheer.mp3',P&&P.remote?P.remote+'sfx/cheer.mp3':null);}
// ---- achievements. They are kept apart from the saves, and the counts add up over every campaign ----
// id, name, what to do, the count it needs (or 0), the number needed, hidden until found
const ACHS=[['first','First Blood','Win your first battle','w',1],['w10','Battle-hardened','Win 10 battles','w',10],['w50','Warlord','Win 50 battles','w',50],
 ['k1','Butcher','Kill 1,000 enemies','k',1000],['k5','Reaper','Kill 5,000 enemies','k',5000],['k10','Mass Murderer','Kill 10,000 enemies','k',10000],['k50','Angel of Death','Kill 50,000 enemies','k',50000],
 ['c1','Jailer','Capture 1,000 men','c',1000],['c5','Lord of Chains','Capture 5,000 men','c',5000],['x5','No Mercy','Put 500 prisoners to death','x',500],
 ['st1','Over the Wall','Storm a walled city','storm',1],['st10','Wall Breaker','Storm 10 cities','storm',10],['wa5','These Walls Hold','Defend a walled city 5 times','wall',5],['sk5','The Sacker','Sack 5 cities','sk',5],['rg','Conqueror','Hold 20 regions at the same time in one campaign',0],
 ['under','Against the Odds','Win a battle against twice your numbers',0],['clean','Untouched','Beat 100 men or more and lose fewer than 10',0],
 ['rec','Call to Arms','Recruit 5,000 men','rec',5000],['tax','Tax Collector','Raise 50,000 silver in taxes','tax',50000],['elite','The Best They Have','Raise an elite unit in another kingdom’s capital',0],
 ['l5','The Price of a Crown','Lose 5,000 of your own men','l',5000],['d10','Learn the Hard Way','Lose 10 battles','d',10],
 ['bros','Last Brother Standing','Defeat all three of your brothers',0],['mercy','Brotherly Love','Pardon a brother',0],['hon','A Good King','Reach 100 Honour',0],['dread','Feared by All','Reach 100 Dread',0],['long','Long Reign','Reach season 60 in one campaign',0],
 ['high','High King','Unite every kingdom under your banner',0,0,1],['wed','A Royal Match','Win the hand of a queen or a chief’s daughter',0,0,1],['orm','The Black Sails Burn','Beat Ormana and finish the story',0,0,1],['dead','The Dream Ends','Lose the war',0,0,1]];
let ACH=null,ACHQ=[],ACHON=false;
function achGet(){if(!ACH){try{ACH=JSON.parse(localStorage.getItem('tbt_ach'))||null;}catch(e){}if(!ACH||!ACH.u)ACH={u:{},s:{}};if(!ACH.s)ACH.s={};}return ACH;}
function achPut(){try{localStorage.setItem('tbt_ach',JSON.stringify(ACH));}catch(e){}}
function achSum(){const A=achGet(),T={};for(const i in A.s)for(const k in A.s[i])T[k]=(T[k]||0)+A.s[i][k];return T;}
function achGive(id){const A=achGet();if(A.u[id])return;A.u[id]=1;ACHQ.push(id);A.ch=1;}
// read the numbers of one campaign. Each campaign has its own id, so going back to an older save never counts anything twice
function achRead(o,id){const A=achGet(),W=o.war||{},S=o.st||{},Q=A.s[id]=A.s[id]||{},N={k:(W.k||0)+(W.x||0),c:W.c,x:W.x,l:W.l,w:W.w,d:W.d,storm:S.storm,wall:S.wall,sk:S.sk,rec:(S.rec||0)+(S.ref||0),tax:S.tax};
 for(const k in N){const v=Math.round(N[k]||0);if(v>(Q[k]||0)){Q[k]=v;A.ch=1;}}
 const P=o.p2||{},F=o.fate||{},B=['osric','bran','varen'];
 if(o.bros&&B.every(b=>o.bros[b]&&o.bros[b]!=='free'))achGive('bros');if(B.some(b=>F[b]==='pardon'))achGive('mercy');if((o.honour||0)>=100)achGive('hon');if((o.dread||0)>=100)achGive('dread');if((o.turn||0)>=60)achGive('long');if(o.prov&&Object.keys(o.prov).filter(k=>o.prov[k]==='caelan').length>=20)achGive('rg');
 if(S.by&&Object.keys(S.by).some(t=>ELITEOF[t]))achGive('elite');if(P.high||P.highH)achGive('high');if(P.wed||P.wedV)achGive('wed');if(o.done===2&&o.part===2)achGive('orm');if(o.done===9)achGive('dead');}
function achCheck(){if(REPLAY||COLLECT||!CS)return;try{const A=achGet();
  if(!A.seed){A.seed=1;A.ch=1;const e=endKeep();if(e){try{const o=JSON.parse(e);if(!o.aid)achRead(o,'end');}catch(x){}}}
  if(!CS.aid)CS.aid=Date.now().toString(36)+((Math.random()*1296)|0).toString(36);achRead(CS,CS.aid);
  const T=achSum();for(const q of ACHS)if(q[3]&&(T[q[3]]||0)>=q[4])achGive(q[0]);if(A.ch){delete A.ch;achPut();}}catch(e){errLog('achievements: '+e);}}
function achBattle(win,st0,st1,l0){if(!win||REPLAY)return;try{if(st1>=st0*2&&st1>=60)achGive('under');if(st1>=100&&l0<10)achGive('clean');}catch(e){}}
// the banner waits until the battle, the scenes and the dialogs are over
function achTick(){if(!ACHQ.length||ACHON||REPLAY)return;const v=i=>{const e=$(i);return !!e&&getComputedStyle(e).display!=='none';};if(!v('camp')&&!v('title')||v('scene')||v('cdlg')||v('load')||v('gal')||v('ach')||v('end'))return;
 let t,n,x;if(ACHQ.length>3){t='Achievements unlocked';n=ACHQ.length+' at once';x='See them under Achievements on the title screen';ACHQ=[];}else{const q=ACHS.find(z=>z[0]===ACHQ[0]);ACHQ.shift();if(!q)return;t='Achievement unlocked';n=q[1];x=q[2];}
 const e=$('achB');$('achB1').textContent=t;$('achB2').textContent=n;$('achB3').textContent=x;ACHON=true;e.classList.add('on');achCheer();buzz();setTimeout(()=>e.classList.remove('on'),4300);setTimeout(()=>{ACHON=false;},5000);}
setInterval(achTick,700);
function achOpen(){const A=achGet(),L=ACHS.filter(q=>A.u[q[0]]).concat(ACHS.filter(q=>!A.u[q[0]]));$('achN').textContent=ACHS.filter(q=>A.u[q[0]]).length+' of '+ACHS.length+' unlocked';
 $('achG').innerHTML=L.map(q=>{const on=A.u[q[0]];return '<div class="ac'+(on?' on':'')+'"><i>'+(on?'★':'☆')+'</i><div><b>'+(q[5]&&!on?'Hidden':q[1])+'</b><span>'+(on?q[2]:'Locked')+'</span></div></div>';}).join('');$('achG').scrollTop=0;$('ach').style.display='flex';}
function achClose(){$('ach').style.display='none';$('achG').innerHTML='';}
let AIHOLD=false,STORY=false,ADV='full';""")
R("const tally=warAdd(win,l0,l1,pm,pf,foe);","const tally=warAdd(win,l0,l1,pm,pf,foe);achBattle(win,st0,st1,l0);")
R("function cSave(){if(REPLAY)return;try{capArmies();}catch(e){errLog('cap: '+e);}try{ormSack();}catch(e){}try{if(CS)stMap();}catch(e){}","function cSave(){if(REPLAY)return;try{capArmies();}catch(e){errLog('cap: '+e);}try{ormSack();}catch(e){}try{if(CS)stMap();}catch(e){}achCheck();")
# ---------- screens ----------
R('  <button id="bFile" class="tbtn">','  <button id="bAch" class="tbtn">Achievements</button>\n  <button id="bFile" class="tbtn">')
R('<div id="gal"><div id="galT">','<div id="achB"><small id="achB1"></small><b id="achB2"></b><span id="achB3"></span></div>\n<div id="ach"><div id="achT"><b>Achievements</b><span id="achN"></span><button id="achX">Close</button></div><div id="achG"></div></div>\n<div id="gal"><div id="galT">')
R("#gal{position:fixed;","""#achB{position:fixed;top:0;left:50%;z-index:60;box-sizing:border-box;width:86%;max-width:400px;padding:9px 18px 12px;text-align:center;pointer-events:none;color:#f3e6c4;background:linear-gradient(#5a1512,#2b0b0a);border:2px solid #d2a950;border-top:0;border-radius:0 0 10px 10px;box-shadow:0 6px 18px rgba(0,0,0,.6);transform:translate(-50%,-115%);visibility:hidden;transition:transform .55s cubic-bezier(.2,1.2,.4,1),visibility 0s .55s}
#achB.on{transform:translate(-50%,0);visibility:visible;transition:transform .55s cubic-bezier(.2,1.2,.4,1)}
#achB small{display:block;font:600 12px Cinzel,Georgia,serif;color:#e9cf8c}#achB b{display:block;font:700 20px Cinzel,Georgia,serif;margin:2px 0}#achB span{display:block;font:15px 'EB Garamond',Georgia,serif}
#ach{position:fixed;top:0;right:0;bottom:0;left:0;z-index:30;display:none;flex-direction:column;box-sizing:border-box;padding:8px 14px;background:#12100c;color:var(--ckt)}
#achT{display:flex;align-items:center;gap:14px;flex:none}#achT b{font:600 19px Cinzel,Georgia,serif;color:#e9cf8c}#achT span{flex:1;font:15px 'EB Garamond',Georgia,serif;opacity:.85}
#ach button{min-width:56px;min-height:38px;padding:4px 14px;border:1px solid var(--ckg);border-radius:3px;background:linear-gradient(#3b352b,#1f1b15);color:var(--ckt);font:600 14px Cinzel,Georgia,serif}
#achG{flex:1;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px;margin-top:8px;align-content:start}
.ac{display:flex;gap:10px;padding:8px 10px;border:1px solid #3a3325;border-radius:3px;background:#1a1917;filter:grayscale(1);opacity:.45}.ac.on{border-color:#d2a950;background:#2a2217;filter:none;opacity:1}
.ac i{font:22px/1 Georgia,serif;color:#6d6146;font-style:normal}.ac.on i{color:#f0c65a}.ac div{flex:1;min-width:0}.ac b{display:block;font:600 15px Cinzel,Georgia,serif;color:#f3e6c4}.ac span{display:block;font:15px/1.2 'EB Garamond',Georgia,serif}
#gal{position:fixed;""")
R(" $('bGal').onclick="," $('bAch').onclick=()=>{buzz();achOpen();};$('achX').onclick=()=>{buzz();achClose();};\n $('bGal').onclick=")
R("  if(vis('gal')){galClose();return true;}","  if(vis('gal')){galClose();return true;}\n  if(vis('ach')){achClose();return true;}")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
