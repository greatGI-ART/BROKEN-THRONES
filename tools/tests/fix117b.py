p='/home/claude/game.html';s=open(p,encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
R("function cSave(){try{ormSack();}","""// no army is ever larger than ten units. Anything over that forms a new army next to it, or beside it if there is no room
let BJ=null;
function capArmies(){if(!CS||!CS.armies||BJ)return false;let ch=false;
 for(const a of CS.armies.slice()){if(!a.u||a.u.length<=10)continue;ch=true;if(a.u.some(x=>x.ban))a.u=a.u.filter(x=>!x.ban);
  const g=a.u.findIndex(x=>x.t==="General's guard");if(g>0)a.u.unshift(a.u.splice(g,1)[0]);
  let rest=a.u.splice(10),k=2;const shut=CS.sg&&CS.sg[a.prov];
  while(rest.length){let to=a.prov;if(CADJ&&!shut){const q=[...(CADJ[PI[a.prov]]||[])].map(j=>PROV[j]).find(p=>!p.isl&&CS.prov[p.id]===a.o&&!CS.armies.some(z=>z.prov===p.id)&&!(CS.sg&&CS.sg[p.id]));if(q)to=q.id;}
   const n=a.o==='caelan'&&!/banner/.test(a.name)?'Arden’s army':a.name.replace(/ \\(\\d\\)$/,'');CS.armies.push({id:CS.nid++,o:a.o,prov:to,name:n+' ('+k+++')',u:rest.splice(0,10),mv:!!a.mv});}}
 if(ch)setTimeout(()=>{try{if(!CB&&$('camp').style.display!=='none'){cRender();cPanel();}}catch(e){}},30);
 return ch;}
function cSave(){try{capArmies();}catch(e){errLog('cap: '+e);}try{ormSack();}""")
R("function cSaveStr(){return JSON.stringify(CS,(k,v)=>k==='_x'||k==='_y'||k==='anim'?undefined:v);}","""function cSaveStr(){const b=BJ,m=b&&b.mine.u,f=b&&b.foe.u;if(b){b.mine.u=m.filter(x=>!b.r.has(x));b.foe.u=f.filter(x=>!b.e.has(x));}
 const s=JSON.stringify(CS,(k,v)=>k==='_x'||k==='_y'||k==='anim'||(b&&k==='ban')?undefined:v);if(b){b.mine.u=m;b.foe.u=f;}return s;}""")
R(" const st0=armyMen(mine),st1=armyMen(foe);\n"," BJ={mine,foe,r:rset,e:eset};\n const st0=armyMen(mine),st1=armyMen(foe);\n")
R(" const split=()=>{if(rf.length)"," const split=()=>{BJ=null;if(rf.length)")
# armies are separated first thing after the battle, before anything else can go wrong
R("const tally=warAdd(win,l0,l1,pm,pf,foe);try{stBattle(","split();const tally=warAdd(win,l0,l1,pm,pf,foe);try{stBattle(")
R("}catch(e){}split();{const fin=","}catch(e){}{const fin=")
R("function cMigrate(){if(!CS)return;","function cMigrate(){if(!CS)return;BJ=null;setTimeout(()=>{try{if(capArmies())cSave();}catch(e){}},0);")
R("cRender();\n return 'The soldiers of '+N+' march home","capArmies();cRender();\n return 'The soldiers of '+N+' march home")
R("else to.u.push(...M);\n delete P.rec[k];","else to.u.push(...M);capArmies();\n delete P.rec[k];")
open(p,'w',encoding='utf-8').write(s)
