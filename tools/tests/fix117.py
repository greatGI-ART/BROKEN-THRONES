s=open('/home/claude/game.116.html',encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
# Ormana lands only where there is a shore
i=s.index("// where a fleet of n armies comes ashore");j=s.index("async function ormWave()",i)
s=s[:i]+"""// where a fleet of n armies comes ashore: only regions with a real shore, the ones nearest Ormana first. Never inland, never on top of another army
const SHORES=['frostmark','yovard','whitefell','northwatch','icewater','brackwater','thornwood','northreach','redsteppe','saltplain','kurgan','skarn','silverpass','stonegate','redcliff','ironhold','dunmere','sunmere'];
function ormCoast(n,first){const L=first?[first]:[];
 for(const q of SHORES)if(L.length<n&&!L.includes(q)&&!CS.armies.some(z=>z.prov===q)&&!isBesieged(q))L.push(q);
 return L.slice(0,n);}
"""+s[j:]
R("async function ormWave(){const P=CS.p2;P.wave=(P.wave||1)+1;const L=ormCoast(4),","async function ormWave(){const P=CS.p2,L=ormCoast(4);if(!L.length)return;P.wave=(P.wave||1)+1;const ")
# skirmishing: in the open field, archers told to do so step back from foot soldiers who come at them
R("function step(dt){\n time+=dt;buildGrid();\n","""let skT=0;const SKMAX=5;
function skirmish(){const own=units.filter(o=>!o.side&&!o.gone&&!o.rout&&o.rng===0&&o.cls!=='cav');
 for(const u of units){if(u.side||!u.sk||u.gone||u.rout||!(u.rng>0)||u.wpn==='cat')continue;
  if(u.skB){if(u.path.length&&u.order==='move')continue;const t=u.skB.t;u.skB=null;if(t&&!t.gone&&!t.rout){order(u,t.cx,t.cy,'attack',t);continue;}}
  if((u.skN||0)>=SKMAX||(u.path.length&&u.order==='move'))continue;
  let th=null,bd=18;for(const f of units){if(!f.side||f.gone||f.rout||f.hid||f.rng>0&&f.ammo>0||(f.cls==='cav'&&u.cls!=='cav'))continue;const d=dist(u.cx,u.cy,f.cx,f.cy);if(d<bd&&(f.fightN===0||u.fightN>0)){bd=d;th=f;}}
  if(!th)continue;
  let ax=u.cx-th.cx,ay=u.cy-th.cy,l=Math.hypot(ax,ay)||1;ax/=l;ay/=l;
  // back, and a little towards our own foot if they are not on the enemy's side
  let near=null,nd=90;for(const o of own){const d=dist(u.cx,u.cy,o.cx,o.cy);if(d>10&&d<nd){nd=d;near=o;}}
  if(near){const hx=(near.cx-u.cx)/nd,hy=(near.cy-u.cy)/nd;if(hx*ax+hy*ay>-.2){ax+=hx*.6;ay+=hy*.6;}}
  const a0=Math.atan2(ay,ax);for(const da of [0,.6,-.6,1.2,-1.2]){const a=a0+da,bx=u.cx+Math.cos(a)*22,by=u.cy+Math.sin(a)*22;
   if(bx<8||bx>MW-8||by<8||by>MH-8||blocked(bx,by)||blocked((bx+u.cx)/2,(by+u.cy)/2))continue;
   const t=u.order==='attack'?u.tgt:null,hit=u.fightN>0;order(u,bx,by,'move',null,Math.atan2(th.cy-by,th.cx-bx));if(hit)u.dis=4.5;u.runO=true;for(const m of u.men)m.dl=Math.random()*.2;u.skB={t};u.skN=(u.skN||0)+1;break;}}}
function step(dt){
 time+=dt;buildGrid();
 if(MODE==='field'&&!DEPLOY&&(skT-=dt)<=0){skT=.4;skirmish();}
""")
R('<button id="bFire" class="cmd" style="display:none"></button>','<button id="bFire" class="cmd" style="display:none"></button><button id="bSkir" class="cmd" style="display:none"></button>')
R("setBtn('bFire',IC.bow,'Auto fire');\n" if s.count("setBtn('bFire',IC.bow,'Auto fire');\n")==1 else "setBtn('bRun',IC.run,'Run');setBtn('bFire',IC.bow,'Auto fire');","setBtn('bRun',IC.run,'Run');setBtn('bFire',IC.bow,'Auto fire');setBtn('bSkir',IC.diseng,'Stand');" if s.count("setBtn('bFire',IC.bow,'Auto fire');\n")!=1 else "setBtn('bFire',IC.bow,'Auto fire');setBtn('bSkir',IC.diseng,'Stand');\n")
R("B.classList.toggle('on',h);}}\n","B.classList.toggle('on',h);}\n  const q=W.length>0&&W.every(u=>u.sk),z=W.length&&MODE==='field'?(q?'s':'n'):'',K=$('bSkir');if(K.dataset.k!==z){K.dataset.k=z;K.style.display=z?'':'none';if(z)setBtn('bSkir',IC.diseng,q?'Fall back':'Stand');K.classList.toggle('on',q);}}\n")
R(" $('bFire').onclick="," $('bSkir').onclick=()=>{const L=bowSel();if(!L.length||MODE!=='field')return;const h=!L.every(u=>u.sk);L.forEach(u=>{u.sk=h;});toast(h?'They will step back when enemy foot soldiers come close.':'They will stand their ground.');refreshUI();};\n $('bFire').onclick=")
R("Tap it again to let them shoot freely.","Tap it again to let them shoot freely.<br><br>In the open field, archers also have a <b>Stand</b> button. Tap it and it changes to <b>Fall back</b>: when enemy foot soldiers come close, they run a short way towards your own lines, turn and shoot again. They can do this five times in a battle. They cannot outrun horsemen.")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
