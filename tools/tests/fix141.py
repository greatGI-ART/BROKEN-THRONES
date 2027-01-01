import re
s=open('game.140.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# --- no lords, two armies a brother
i=s.index("// each county's lord:");j=s.index("const LEVY={");s=s[:i]+"// the lords are gone (build 141): every brother has two armies, one that attacks and one that stays home\nconst LORDT={};\n"+s[j:]
R("function hostOf(o){return CS.armies.find(z=>z.o===o&&!z.ld);}","""function hostOf(o){return CS.armies.find(z=>z.o===o&&!z.ld&&!z.hm);}
function homeOf(o){return CS.armies.find(z=>z.o===o&&z.hm);}
// the army that never leaves a brother's homeland
function homeArmy(o,pid){const a=mkArmy(o,pid,o==='osric'?'Osric’s home army':OWN[o].n+'’s home army',o==='bran'?[['Spearmen'],['Light cavalry'],['Militia'],['Peasants']]:o==='varen'?[['Spearmen'],['Crossbowmen'],['Militia'],['Militia']]:[['Swordsmen'],['Spearmen'],['Archers'],['Crossbowmen'],['Militia'],['Militia'],['Peasants']]);a.hm=1;return a;}
function homeMigrate(){if(!cty()||CS.two)return;CS.two=1;CS.armies=CS.armies.filter(a=>!(a.ld&&a.o!=='caelan'));for(const o of freeBro()){const L=PROV.filter(p=>CS.prov[p.id]===o&&!CS.armies.some(z=>z.prov===p.id&&z.o!==o));L.sort((x,y)=>(y.seat===o)-(x.seat===o));if(L[0])homeArmy(o,L[0].id);}}
// the map holds two armies in a region, no more. A third one moves next door
function roomFor(a,pid){const S=CS.armies.filter(z=>z!==a&&z.prov===pid&&z.u.length),foe=S.some(z=>z.o!=='caelan'&&!isPasser(z));if(S.length<2||foe&&!guest(CS.prov[pid]))return true;return S.some(z=>z.o==='caelan'&&z.u.length+a.u.length<=10);}
function twoMax(){if(!CS||BJ||CB||!CADJ||!CS.armies)return;for(const p of PROV){const L=CS.armies.filter(z=>z.prov===p.id&&z.u.length&&!z.anim);if(L.length<3||CS.sg&&CS.sg[p.id])continue;let n=L.length;
  for(const z of L.slice().reverse().sort((x,y)=>(x.o==='caelan')-(y.o==='caelan'))){if(n<3)break;if(CS.sg&&Object.keys(CS.sg).some(q=>CS.sg[q].a===z.id))continue;const q=[...CADJ[PI[p.id]]].map(j=>PROV[j]).find(q=>!q.isl&&(CS.prov[q.id]===z.o||z.o==='caelan'&&guest(CS.prov[q.id]))&&!(CS.sg&&CS.sg[q.id])&&!CS.armies.some(y=>y.prov===q.id&&y.o!==z.o)&&CS.armies.filter(y=>y.prov===q.id).length<2);if(!q)continue;z.prov=q.id;z._x=null;n--;if(z.o==='caelan')cToast('Only two armies can stand in one region. '+z.name+' camps in '+q.n+'.');}}}""")
i=s.index("// after anything that moves the borders: new lords swear");j=s.index("// send a rider instead of an army");s=s[:i]+"""// when a brother falls, his towns must find another prince
let LNOW=false;
async function lordsNow(){if(!cty()||CS.done||LNOW||CS.fs&&CS.fs.st<4)return;LNOW=true;try{const free=freeBro(),T=[];
 if(free.length)for(const p of PROV){const o=CS.prov[p.id];if(!BROS.includes(o)||free.includes(o))continue;
  const nb=[...CADJ[PI[p.id]]].map(j=>CS.prov[PROV[j].id]),me=nb.includes('caelan'),b=free.find(q=>nb.includes(q)),t=me&&(!b||Math.random()<.7+Math.max(hon(),CS.dread||0)/250)?'caelan':b||(me?'caelan':free[0]);
  T.push(p.n+': '+(t==='caelan'?'<b>comes to you</b>':'goes to '+OWN[t].n));CS.prov[p.id]=t;}
 if(T.length){cRender();await cDlg('His towns must choose','The towns that followed your brother have no prince now. Each of them opens its gates to another.<br><br>'+T.join('<br>'),[['Continue','ok','pri']]);cPanel();cSave();}}catch(e){errLog('towns: '+(e&&e.stack||e));}finally{LNOW=false;}}
"""+s[j:]
i=s.index("// send a rider instead of an army");j=s.index("// the first time a brother is beaten Bran");s=s[:i]+s[j:]
i=s.index("// a lord's men join Caelan.");j=s.index("// when a brother falls, his towns");s=s[:i]+s[j:]
R("await broFallQ();lordsTurn();await lordsNow();","await broFallQ();await lordsNow();")
R(""",...(cty()&&f.ld&&LORDT[pid]&&foe.every(z=>z.ld)?[['Send a rider to '+lordN(pid),'talk']]:[])""","")
R("if(v==='talk'){await lordTalk(pid);return;}","")
# start
R("honour:0,cty:1,lords:{}};provSet('c');","honour:0,cty:1,two:1};provSet('c');")
R("CS.prov[p.id]=p.o;CS.lords[p.id]={s:p.o,t:1};","CS.prov[p.id]=p.o;")
R("A('bran','horsemarch',\"Bran's host\"","A('bran','oxmoor',\"Bran's host\"")
R("A('varen','northwatch',\"Varen's host\"","A('varen','chapelford',\"Varen's host\"")
i=s.index(" A('osric','aurenhall',\"Osric's host\"");j=s.index("let MEMSAVE=null");s=s[:i]+""" A('osric','kingsfield',"Osric's host",[U('Swordsmen'),U('Heavy cavalry'),U('Spearmen'),U('Spearmen'),U('Archers'),U('Militia'),U('Militia'),U('Peasants'),U('Peasants')]);
 // Osric never fights: he sits in Aurenhall with his champion, behind the walls
 homeArmy('bran','horsemarch');homeArmy('varen','northwatch');homeArmy('osric','aurenhall').u.unshift(U("General's guard"));}
"""+s[j:]
# a beaten army only ends its brother if he was in it
R("if(loser.o!=='caelan'&&!loser.ld&&CS.bros[loser.o]==='free')broTake(loser.o);","if(loser.o!=='caelan'&&!loser.ld&&CS.bros[loser.o]==='free'&&(hadF||!CS.armies.some(z=>z.o===loser.o)))broTake(loser.o);")
R("CS.bros.osric='captured';CS.armies=CS.armies.filter(z=>z!==foe);cToast(","CS.bros.osric='captured';CS.armies=CS.armies.filter(z=>z!==foe&&(!cty()||z.o!=='osric'));cToast(")
R("cToast('Osric is taken alive!');return;}","if(cty())CS.armies=CS.armies.filter(a=>a.o!=='osric');cToast('Osric is taken alive!');return;}")
# the home army's own mind
R("async function cAI(a){if(a.ld&&a.o!=='caelan')return;","async function cAI(a){if(a.ld&&a.o!=='caelan')return;if(a.hm&&CS.part===2)a.hm=0;")
R(" for(const j2 of CADJ[PI[a.prov]]){const pid=PROV[j2].id,t=mine.find(m=>m.prov===pid);\n"," for(const j2 of CADJ[PI[a.prov]]){const pid=PROV[j2].id,t=mine.find(m=>m.prov===pid);if(a.hm&&PROV[j2].o!==a.o)continue;\n")
s=s.replace("for(const j2 of CADJ[PI[a.prov]]){const pid=PROV[j2].id;if(CS.prov[pid]==='caelan'&&!mine","for(const j2 of CADJ[PI[a.prov]]){const pid=PROV[j2].id;if(a.hm&&PROV[j2].o!==a.o)continue;if(CS.prov[pid]==='caelan'&&!mine")
R(" if(BROS.includes(a.o)&&await broRival(a))return;"," if(a.hm){const H=PROV.find(p=>p.seat===a.o);if(H&&H.id!==a.prov&&CS.prov[H.id]===a.o){const st=cPath(a.prov,c=>PROV[c].id===H.id);if(st&&CS.prov[st]===a.o&&!CS.armies.some(z=>z.prov===st&&z.o!==a.o))await cWalk(a,st);}return;}\n if(BROS.includes(a.o)&&await broRival(a))return;")
R("if(d){if(CS.armies","if(d){if(d.u.some(x=>x.t===\"General's guard\"))continue;if(CS.armies")
R("if(seat&&!CS.armies.some(z=>z.prov===seat.id)){CS.bs[o]-=900;","if(seat&&!CS.armies.some(z=>z.prov===seat.id&&(!cty()||z.o!==o))){CS.bs[o]-=900;")
R("[[\"General's guard\"],...pk.map(x=>[x])]);cToast(","[...(homeOf(o)&&homeOf(o).u.some(x=>x.t===\"General's guard\")?[]:[[\"General's guard\"]]),...pk.map(x=>[x])]);cToast(")
R("x.n=Math.min(mx,x.n+Math.ceil(mx*(cty()?.1:.2)));});}","x.n=Math.min(mx,x.n+Math.ceil(mx*(cty()?.1:.2)));});\n  {const h=homeOf(o);if(h&&CS.prov[h.prov]===o&&!isBesieged(h.prov)&&!isSk(h.prov))h.u.forEach(x=>{const mx=UT[x.t][2];x.n=Math.min(mx,x.n+Math.ceil(mx*.1));});}}")
R("const ar=hostOf(o);if(!ar||power(ar)<top*.5)","const ar=CS.armies.filter(z=>z.o===o).reduce((q,z)=>q+power(z),0);if(ar<top*.5)")
# two armies in a region
R("async function cMove(a,pid){","async function cMove(a,pid){if(!roomFor(a,pid)){buzz();cToast('Two armies already stand in '+PROV[PI[pid]].n+'. There is no room for a third.');return;}")
R("const mate=CS.armies.find(z=>z!==a&&z.o==='caelan'&&z.prov===pid);if(mate)cMergeInto(a,mate);}","const mate=CS.armies.filter(z=>z!==a&&z.o==='caelan'&&z.prov===pid).sort((x,y)=>x.u.length-y.u.length)[0];if(mate)cMergeInto(a,mate);}")
R("try{capArmies();}catch(e){errLog('cap: '+e);}","try{capArmies();twoMax();}catch(e){errLog('cap: '+e);}")
R("function cMigrate(){if(!CS)return;provFor();","function cMigrate(){if(!CS)return;provFor();homeMigrate();")
# --- a bigger map: everything standing on it is smaller, and the camera starts closer
R("const tScale=()=>","const AS=.76,VZ=1.38; // size of the armies on the map, and how close the camera starts\nconst tScale=()=>")
R("function cFit(){if(cty())","""function cFit(){cFit0();const a=CS&&(CS.armies.find(z=>z.o==='caelan'&&z.u.some(x=>x.t==="General's guard"))||CS.armies.find(z=>z.o==='caelan')),p=PROV[PI[a?a.prov:'calder']]||PROV[0];CV.s*=VZ;CV.ox=innerWidth/2-p.x*CV.s;CV.oy=innerHeight/2+20-p.y*CV.s;
 // never more empty land at the edge than the whole view had
 const b=cty()?[275,207,700,621]:[0,0,CW,CH],W=innerWidth,T=44,lo=(m,a,z)=>Math.min(a,Math.max(z,m));if((b[2]-b[0])*CV.s>W)CV.ox=lo(CV.ox,-b[0]*CV.s,W-b[2]*CV.s);if((b[3]-b[1])*CV.s>innerHeight-T)CV.oy=lo(CV.oy,T-b[1]*CV.s,innerHeight-b[3]*CV.s);cClamp();}
function cFit0(){if(cty())""")
R("const a=ctyView();cFit();const b=","const a=ctyView();cFit0();const b=")
# villages
R("function campSpot(p,i){","""// a town without walls is a cluster of cottages round a church, roofs in its owner's colour
const VILS={};
function villImg(o){if(VILS[o])return VILS[o];const Z=3,c=mkCv(110*Z,66*Z),g=c.getContext('2d'),C=MCOL[o]||'#888888';g.scale(Z,Z);g.lineJoin='round';const poly=(f,...P)=>{g.fillStyle=f;g.beginPath();P.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();g.stroke();};
 const e=g.createRadialGradient(55,42,6,55,42,50);e.addColorStop(0,'rgba(176,146,92,.95)');e.addColorStop(.7,'rgba(160,132,80,.6)');e.addColorStop(1,'rgba(150,124,74,0)');g.fillStyle=e;g.save();g.translate(0,18);g.scale(1,.58);g.beginPath();g.arc(55,42,50,0,7);g.fill();g.restore();
 const hut=(x,y,w,d,h,r)=>{g.strokeStyle='#2a1a10';g.lineWidth=.9;g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.ellipse(x+d/2+2,y+1.5,w/2+d/2+3,4,0,0,7);g.fill();
  poly('#e9dcbc',[x-w/2,y],[x-w/2,y-h],[x,y-h-r],[x+w/2,y-h],[x+w/2,y]);poly('#c4b189',[x+w/2,y],[x+w/2,y-h],[x+w/2+d,y-h-3],[x+w/2+d,y-3]);
  poly(mShade(C,.95),[x,y-h-r-1],[x+d,y-h-r-4],[x+w/2+d+1.5,y-h-2.2],[x+w/2+1.5,y-h+.8]);poly(mShade(C,1.25),[x-w/2-1.6,y-h+.8],[x,y-h-r-1],[x+1.6,y-h-r-.4],[x-w/2+.6,y-h+1.4]);
  g.fillStyle='#4a2f1a';g.fillRect(x-1.5,y-5,3,5);g.strokeStyle='#7a5632';g.lineWidth=.7;g.beginPath();g.moveTo(x-w/2,y-h);g.lineTo(x+w/2,y-h);g.stroke();};
 const tree=(x,y,r)=>{g.strokeStyle='#22301a';g.lineWidth=.8;g.fillStyle='#4a3320';g.fillRect(x-.8,y-3,1.6,4);g.fillStyle='#4f7a34';g.beginPath();g.arc(x,y-3-r,r,0,7);g.fill();g.stroke();g.fillStyle='rgba(160,200,90,.45)';g.beginPath();g.arc(x-r*.3,y-3-r*1.3,r*.45,0,7);g.fill();};
 tree(18,34,4);tree(91,32,4.4);hut(33,33,11,8,7,6);hut(75,32,11,8,7,6);
 // the church
 hut(54,38,12,13,10,8);g.strokeStyle='#2a1a10';g.lineWidth=.9;poly('#d9cba8',[42,38],[42,17],[49,17],[49,38]);poly(mShade(C,1.1),[40.6,17.5],[45.5,5],[50.4,17.5]);g.fillStyle='#3a2a1c';g.fillRect(44.4,21,2.4,4.5);g.strokeStyle='#f3d878';g.lineWidth=1.1;g.beginPath();g.moveTo(45.5,5.5);g.lineTo(45.5,.6);g.moveTo(43.8,2.4);g.lineTo(47.2,2.4);g.stroke();
 hut(22,46,12,9,7,6.5);hut(81,46,13,9,7.5,6.5);hut(42,54,12,9,7,6.5);hut(64,55,11,8,7,6);tree(98,50,3.6);tree(9,48,3.4);
 g.strokeStyle='#7a5632';g.lineWidth=1;g.beginPath();g.moveTo(20,57);g.lineTo(33,60);g.moveTo(77,60);g.lineTo(92,56);for(const q of [[20,57],[26,58.4],[32,59.8],[78,59.8],[85,58],[91,56.3]]){g.moveTo(q[0],q[1]+2);g.lineTo(q[0],q[1]-3);}g.stroke();return VILS[o]=c;}
// where a place's picture, flag and name sit
function plcBox(q){const z=tScale(),w=(q.walls?118:84)*z,h=w*(q.walls?.68:.6);return {w,h,R:w/92*(q.walls?1:.9),fs:q.walls?1.02*(cty()?.72:z<1?.84:1):.6,ft:q.y-h*(q.walls?.5:.42),ly:q.y+h*.38+13};}
function campSpot(p,i){""")
R("const o=CS.prov[p.id],im=MIMG.town[(p.walls?'capital':'town')+'_'+o],w=(p.walls?118:92)*tScale();","const o=CS.prov[p.id],im=p.walls?MIMG.town['capital_'+o]:villImg(o),PB=plcBox(p),w=PB.w;")
R("const ly=p.y+h*.38+15;NAMES.push","const ly=p.y+h*.38+13;NAMES.push")
R("p.y-h*(p.walls?.50:.46),(p.walls?1.02:.86)*(cty()?.72:tScale()<1?.84:1)]);","p.y-h*(p.walls?.50:.42),PB.fs]);")
i=s.index("  for(const q of V){const R=(q.walls?1.28:1)*z");j=s.index("  for(const q of V)campSpot(q,0);");s=s[:i]+"""  for(const q of V){const B=plcBox(q),hw=q.n.length*3.6+3;OBS.push([q.x-42*B.R,q.y-40*B.R,q.x+42*B.R,q.y+26*B.R,1],[q.x-4,B.ft-44*B.fs,q.x+36*B.fs,B.ft-4,3],[q.x-hw,B.ly-12,q.x+hw,B.ly+4,2.6]);}
"""+s[j:]
i=s.index(" let best=[p.x+60,p.y+30],bs=1e9;");j=s.index("// where a chosen army can march");s=s[:i]+""" const K=AS;let best=[p.x+40,p.y+24],bs=1e9;for(let dy=-100;dy<=140;dy+=4)for(let dx=-150;dx<=150;dx+=4){const x=p.x+dx,y=p.y+dy;let c=Math.hypot(dx,dy-10)*.22;if(c>=bs)continue;
  // the men must stand inside their own region
  for(const [a,b] of [[0,0],[-38,0],[36,0],[-24,10],[24,10],[0,22],[-20,-12],[20,-12]]){if(at(x+a*K,y+b*K)!==k)c+=a||b?60:400;}if(c>=bs)continue;
  for(const o of near){const w1=Math.min(x+42*K,o[2])-Math.max(x-44*K,o[0]);if(w1<=0)continue;const h1=Math.min(y+11*K,o[3])-Math.max(y-26*K,o[1]);if(h1>0)c+=w1*h1*o[4]/15;
   const w2=Math.min(x+17*K,o[2])-Math.max(x-17*K,o[0]),h2=Math.min(y+30*K,o[3])-Math.max(y+13*K,o[1]);if(w2>0&&h2>0)c+=w2*h2*o[4]*1.6/15;
   const w3=Math.min(x+34*K,o[2])-Math.max(x-16*K,o[0]),h3=Math.min(y-26*K,o[3])-Math.max(y-56*K,o[1]);if(w3>0&&h3>0)c+=w3*h3*o[4]*.8/15;}
  if(c<bs){bs=c;best=[x,y];}}
 OBS.push([best[0]-44*K,best[1]-52*K,best[0]+42*K,best[1]+30*K,2]);return SPOTS[key]=best;}
"""+s[j:]
R("flip=walking&&a.anim.x1<a.anim.x0;\n","flip=walking&&a.anim.x1<a.anim.x0;g.save();g.translate(x,y);g.scale(AS,AS);g.translate(-x,-y);\n")
R("  drawSquad(g,a,x,y,T,walking,flip);\nBADGE.push(a);}","  drawSquad(g,a,x,y,T,walking,flip);g.restore();\nBADGE.push(a);}")
R("for(const a of BADGE){const x=a._x,y=a._y;","for(const a of BADGE){const x=a._x,y=a._y;g.save();g.translate(x,y);g.scale(.86,.86);g.translate(-x,-y-1);")
R("g.fillText('z',x+27,y+25.5);}}","g.fillText('z',x+27,y+25.5);}g.restore();}")
R("dA(a)<44).sort","dA(a)<34).sort");R("if(hit&&hit!==sa&&dA(hit)<34)","if(hit&&hit!==sa&&dA(hit)<26)")
R("cty()?\"700 18px 'EB Garamond',Georgia,serif\":\"600 16px 'EB Garamond',Georgia,serif\"","\"700 15px 'EB Garamond',Georgia,serif\"");R("g.font=n[3]?'800 12px","g.font=n[3]?'800 10.5px");R("g.textAlign='center';g.lineWidth=4.5;g.lineJoin='round';for(const n of NAMES)","g.textAlign='center';g.lineWidth=3.8;g.lineJoin='round';for(const n of NAMES)")
exec(open('fix141b.py',encoding='utf-8').read())
open('game.html','w',encoding='utf-8').write(s)
