s=open('/home/claude/game.138.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# ================= the map of the civil war =================
R("const PI={};PROV.forEach((p,i)=>PI[p.id]=i);","""const PI={};PROV.forEach((p,i)=>PI[p.id]=i);
// ---- the civil war is fought over 12 counties (build 139). They become the five regions above again when it ends ----
const PROV5=PROV.slice(),PROVC=[
 {id:'calder',n:'Calder',x:378,y:345,o:'caelan',s:100,g:110,bf:'arden_fields',ic:'wheat',par:'calder'},
 {id:'ashby',n:'Ashby',x:446,y:288,o:'caelan',s:40,g:60,bf:'arden_fields',ic:'wheat',par:'calder'},
 {id:'horsemarch',n:'Horsemarch',x:343,y:452,o:'bran',s:70,g:40,bf:'odei_open',seat:'bran',ic:'grass',par:'horsemarch'},
 {id:'oxmoor',n:'Oxmoor',x:420,y:430,o:'bran',s:35,g:50,bf:'arden_fields',ic:'grass',par:'horsemarch'},
 {id:'redford',n:'Redford',x:398,y:514,o:'bran',s:40,g:35,bf:'arden_ford',ic:'grass',par:'horsemarch'},
 {id:'northwatch',n:'Northwatch',x:606,y:322,o:'varen',s:60,g:20,bf:'trevelle_glen',seat:'varen',ic:'mount',par:'northwatch'},
 {id:'highpass',n:'Highpass',x:532,y:262,o:'varen',s:40,g:20,bf:'trevelle_ridge',ic:'mount',par:'northwatch'},
 {id:'chapelford',n:'Chapelford',x:545,y:350,o:'varen',s:45,g:40,bf:'arden_ford',ic:'wheat',par:'northwatch'},
 {id:'aurenhall',n:'Aurenhall',x:520,y:512,o:'osric',s:150,g:40,walls:1,seat:'osric',ic:'hill',par:'aurenhall'},
 {id:'kingsfield',n:'Kingsfield',x:487,y:412,o:'osric',s:70,g:60,bf:'arden_fields',ic:'wheat',par:'kingsfield'},
 {id:'goldmere',n:'Goldmere',x:592,y:452,o:'osric',s:110,g:15,bf:'trevelle_glen',ic:'hill',par:'kingsfield'},
 {id:'millbrook',n:'Millbrook',x:464,y:574,o:'osric',s:40,g:70,bf:'arden_ford',ic:'wheat',par:'aurenhall'}];
let PROVK='1';
function provSet(k){if(PROVK===k)return;PROVK=k;PROV.length=0;(k==='c'?PROVC:PROV5).forEach(p=>PROV.push(p));if(k==='2')PROV2.forEach(p=>PROV.push(p));for(const q in PI)delete PI[q];PROV.forEach((p,i)=>PI[p.id]=i);PIX=null;CIMG=null;}
function provFor(){if(CS)provSet(CS.part===2?'2':CS.cty?'c':'1');}
function cty(){return !!(CS&&CS.cty&&CS.part!==2);}
// each county's lord: what he brings, and what wins him without a fight (h Honour, d Dread, s silver; a missing one does not move him)
const LORDT={ashby:{n:'Lord Aldric',men:['Peasants','Peasants'],h:10,d:10,s:120,say:'We are farmers, not soldiers. But this is our land.'},
 oxmoor:{n:'Lord Marrow',men:['Peasants','Peasants','Peasants'],h:12,d:12,s:150,say:'Bran took my oxen and my sons. What will you take?'},
 redford:{n:'Lord Dask',men:['Militia','Militia'],h:18,d:18,s:250,say:'I swore to a prince. I will not break it because another prince came to my gate.'},
 horsemarch:{n:'Lord Kell',men:['Light cavalry','Militia'],h:30,d:30,s:500,say:'My horses are the best in Arden. You will see them soon enough.'},
 highpass:{n:'Lord Tarn',men:['Archers','Archers'],h:22,d:22,s:350,say:'Climb up here, then. My archers have been waiting all morning.'},
 chapelford:{n:'Lord Ansel',men:['Militia','Militia'],h:28,say:'God chose Varen. My men fight for heaven, and heaven pays them well enough.'},
 northwatch:{n:'Lord Greave',men:['Crossbowmen','Militia'],h:30,d:30,s:500,say:'I have held the north for thirty years. I have seen better than you break on it.'},
 millbrook:{n:'Lord Hobb',men:['Peasants','Peasants'],gr:200,h:15,d:15,s:200,say:'Take the grain and go. Must there be blood in the wheat as well?'},
 kingsfield:{n:'Lord Averell',men:['Militia','Archers'],h:32,d:32,s:500,say:'Osric is the crowned king. You are a boy with a story about his father.'},
 goldmere:{n:'Lord Sallow',men:['Militia'],sil:400,h:36,d:28,say:'I have more silver than your whole army has teeth. Why would I kneel?'}};
const LEVY={Militia:1,Peasants:1};
function lordN(pid){return CS.ln&&CS.ln[pid]||(LORDT[pid]||{n:'The lord'}).n;}
function menTxt(L){const q={};L.forEach(x=>{const k=(SHORT[x.t]||x.t).toLowerCase();q[k]=(q[k]||0)+x.n;});const T={'peasants':'peasants','militia':'militia','archers':'archers','x-bows':'crossbowmen','lt cav':'light horsemen','spears':'spearmen','swords':'swordsmen'};return Object.keys(q).map(k=>q[k]+' '+(T[k]||k)).join(' and ');}
// the lord's own men hold his county. They never march, and they serve whoever the lord serves
function garrison0(pid,o,L){const a=mkArmy(o,pid,lordN(pid)+'’s men',L);a.ld=pid;return a;}
function hostOf(o){return CS.armies.find(z=>z.o===o&&!z.ld);}
// a lord's men join Caelan. They take no pay, but they go home if Caelan loses the county
function placeMen(pid,L){L.forEach(x=>{x.ld=pid;});const a=CS.armies.find(z=>z.o==='caelan'&&z.prov===pid&&!z.anim);if(a&&a.u.length+L.length<=10)a.u.push(...L);else{const n=mkArmy('caelan',pid,'Men of '+PROV[PI[pid]].n,[]);n.u=L;n.mv=true;}}
async function lordOath(pid,f){const q=LORDT[pid],P=PROV[PI[pid]],l=CS.lords[pid];if(!q)return;if(isSk(pid)){cToast(lordN(pid)+' kneels in the ashes of '+P.n+'. He has no men left to give.');return;}
 const L=q.men.map(t=>U(t,Math.max(3,Math.round(UT[t][2]*f)))),s=Math.round(L.reduce((a,x)=>a+COST[x.t]*x.n/UT[x.t][2],0)*.7/10)*10,ex=!l.paid&&(q.sil||q.gr);
 const v=await cDlg(lordN(pid)+' of '+P.n,lordN(pid)+' lays his sword at your feet. '+(ex?(q.sil?'He gives you '+q.sil+' silver from his own chest. ':'He opens his barns to you: +'+q.gr+' grain. '):'')+'He can also bring you <b>'+menTxt(L)+'</b>.<br><br>They need no pay and bring their own bread while you hold '+P.n+'. If you lose it, they go home. When the war is over, they go home as well.',[['Take his men','a','pri'],['Let the men stay on their farms and take silver (+'+s+')','b']]);
 if(ex){l.paid=1;CS.silver+=q.sil||0;CS.grain+=q.gr||0;}
 if(v==='b')CS.silver+=s;else placeMen(pid,L);cPanel();}
function lordLeaves(pid,o){let n=0;for(const a of CS.armies)if(a.o==='caelan'){const k=a.u.length;a.u=a.u.filter(x=>x.ld!==pid);n+=k-a.u.length;}CS.armies=CS.armies.filter(a=>a.o!=='caelan'||a.u.length);if(CSEL&&!CS.armies.some(z=>z.id===CSEL))CSEL=null;
 cToast(lordN(pid)+' goes over to '+OWN[o].n+(n?' and calls his men home.':'.'));}
// after anything that moves the borders: new lords swear, lost lords leave, and a dead brother's lords choose again
let LNOW=false;
async function lordsNow(){if(!cty()||CS.done||LNOW||CS.fs&&CS.fs.st<4)return;LNOW=true;try{const L=CS.lords=CS.lords||{},free=freeBro(),T=[];
 for(const p of PROV){const o=CS.prov[p.id];if(!L[p.id])L[p.id]={s:o,t:CS.turn};if(!BROS.includes(o)||free.includes(o)||!free.length)continue;
  const nb=[...CADJ[PI[p.id]]].map(j=>CS.prov[PROV[j].id]),me=nb.includes('caelan'),b=free.find(q=>nb.includes(q)),t=me&&(!b||Math.random()<.7+Math.max(hon(),CS.dread||0)/250)?'caelan':b||(me?'caelan':free[0]);
  T.push(p.n+(LORDT[p.id]?' ('+lordN(p.id)+')':'')+': '+(t==='caelan'?'<b>comes to you</b>':'goes to '+OWN[t].n));CS.prov[p.id]=t;L[p.id].f=.8;if(t!=='caelan'){L[p.id]={s:t,t:CS.turn,paid:L[p.id].paid};if(LORDT[p.id]&&!CS.armies.some(z=>z.prov===p.id))garrison0(p.id,t,LORDT[p.id].men.map(q=>[q,Math.round(UT[q][2]*.7)]));}}
 if(T.length){cRender();await cDlg('The lords choose again','The lords who followed your brother have no prince now. Each of them must find another.<br><br>'+T.join('<br>'),[['Continue','ok','pri']]);}
 CS.armies=CS.armies.filter(a=>!(a.ld&&a.o!=='caelan'&&(a.prov!==a.ld||CS.prov[a.ld]!==a.o)));
 for(const p of PROV){const c=CS.prov[p.id],l=L[p.id];if(c===l.s||c!=='caelan'&&!BROS.includes(c))continue;const was=l.s;l.s=c;l.t=CS.turn;
  if(c==='caelan')await lordOath(p.id,l.f||.6);else if(was==='caelan')lordLeaves(p.id,c);delete l.f;}
 cRender();cPanel();cSave();}catch(e){errLog('lords: '+(e&&e.stack||e));}finally{LNOW=false;}}
// each season: a brother with few men takes the levy of the county he stands in, and an empty county raises some men again
function lordsTurn(){if(!cty())return;const L=CS.lords=CS.lords||{};for(const o of freeBro()){const h=hostOf(o);if(!h||h.u.length>4)continue;const g=CS.armies.find(z=>z.ld&&z.o===o&&z.prov===h.prov);if(g){h.u.push(...g.u.splice(0));CS.armies=CS.armies.filter(z=>z!==g);if(L[h.prov])L[h.prov].t=CS.turn;}}
 for(const p of PROV){const o=CS.prov[p.id],l=L[p.id];if(!LORDT[p.id]||!BROS.includes(o)||CS.bros[o]!=='free'||p.seat||isSk(p.id)||CS.armies.some(z=>z.prov===p.id)||!l||CS.turn<l.t+5)continue;l.t=CS.turn;garrison0(p.id,o,LORDT[p.id].men.map(q=>[q,Math.round(UT[q][2]*.6)]));}}
// send a rider instead of an army: his honour, his fear or his purse
async function lordTalk(pid){const q=LORDT[pid],P=PROV[PI[pid]],G=CS.armies.filter(z=>z.prov===pid&&z.ld),o=CS.prov[pid],n=lordN(pid);
 if(CS.ldT===CS.turn){await cDlg(n+' of '+P.n,'You have already sent a rider to a lord this season.',[['Continue','ok','pri']]);return;}
 const v=await cDlg('A rider to '+n,'“'+q.say+'”<br><br>'+n+' serves '+OWN[o].n+' and holds '+P.n+' with '+menTxt([].concat(...G.map(z=>z.u)))+'. Win him, and the county and all his men are yours without a fight. You can send one rider a season.<br><br>Honour '+hon()+' · Dread '+(CS.dread||0)+' · Silver '+(CS.silver|0),
  [...(q.h?[['Speak of your father and your name (needs Honour '+q.h+')','h',hon()>=q.h?'pri':'dis']]:[]),...(q.d?[['Tell him what happens to those who refuse (needs Dread '+q.d+')','d',(CS.dread||0)>=q.d?'':'dis']]:[]),...(q.s?[['Offer him '+q.s+' silver','s',CS.silver>=q.s?'':'dis']]:[]),['Cancel','no']]);
 if(v!=='h'&&v!=='d'&&v!=='s')return;CS.ldT=CS.turn;if(v==='s')CS.silver-=q.s;const L=[].concat(...G.map(z=>z.u));CS.armies=CS.armies.filter(z=>!G.includes(z));CS.prov[pid]='caelan';const l=CS.lords[pid]=CS.lords[pid]||{};l.s='caelan';l.t=CS.turn;placeMen(pid,L);
 const ex=!l.paid&&(q.sil||q.gr);if(ex){l.paid=1;CS.silver+=q.sil||0;CS.grain+=q.gr||0;}cRender();cPanel();cSave();
 await cDlg(n+' is yours',(v==='h'?'“Your father kept his word to mine. I will see if his son does the same.”':v==='d'?'He reads your letter twice, and his hand is not steady. By evening your banner hangs over his gate.':'He counts the silver himself, slowly, and then he takes '+OWN[o].n+'’s banner down.')+'<br><br>'+P.n+' is yours, and '+n+'’s men march for you.'+(ex?(q.sil?' He adds '+q.sil+' silver from his own chest.':' His barns give you '+q.gr+' grain.'):''),[['Continue','ok','pri']]);cCheckBros();cCheckEnd();}
// the first time a brother is beaten Bran or Varen gets away with a few men, if he holds two more counties. The second time he is finished
function broSlip(o,pid){if(!cty()||o==='osric'||fsHold(o)||CS.bros[o]!=='free'||CS.slp&&CS.slp[o])return null;const L=PROV.filter(p=>p.id!==pid&&CS.prov[p.id]===o&&!CS.armies.some(z=>z.prov===p.id&&z.o!==o));if(L.length<2)return null;L.sort((a,b)=>(b.seat===o)-(a.seat===o)||(b.walls?1:0)-(a.walls?1:0)||CS.armies.some(z=>z.prov===b.id)-CS.armies.some(z=>z.prov===a.id));(CS.slp=CS.slp||{})[o]=CS.turn;return L[0].id;}
function broGuard(a){const g=a.u.find(x=>x.t==="General's guard");if(g)g.n=Math.max(3,g.n);else a.u.unshift(U("General's guard",3));}
// the counties become the five old regions: the lords' men go home, everyone else marches on
function ctyMerge(){if(!CS.cty)return;const M={};PROVC.forEach(p=>M[p.id]=p.par);const reb={};for(const a of CS.armies)if(a.o==='rebels')reb[M[a.prov]||a.prov]=1;
 for(const a of CS.armies){if(a.o==='caelan')a.u=a.u.filter(x=>!x.ld);a.prov=M[a.prov]||a.prov;delete a._x;}CS.armies=CS.armies.filter(a=>a.u.length&&(a.o==='caelan'||a.o==='rebels'));
 const pr={};PROV5.forEach(p=>pr[p.id]=reb[p.id]?'rebels':'caelan');CS.prov=pr;const sk={};for(const k in CS.sacked||{}){const m=M[k]||k;sk[m]=Math.max(sk[m]||0,CS.sacked[k]);}CS.sacked=sk;CS.sg={};
 const fx=v=>typeof v==='string'&&M[v]?M[v]:v&&typeof v==='object'?(Array.isArray(v)?v.map(fx):Object.keys(v).reduce((o,k)=>(o[k]=fx(v[k]),o),{})):v;if(CS.q)CS.q=fx(CS.q);
 if(CS.st)CS.st.m=null;CS.cty=0;delete CS.lords;delete CS.ln;}
// in a battle of the civil war the trained men hold the levy together: once they are broken, the levy loses heart
let RETB={t:0,v:[0,0]};
function retGone(sd){if(!CB||!cty())return 0;if(time<RETB.t)RETB={t:0,v:[0,0]};if(time-RETB.t>.6){RETB.t=time;for(const k of [0,1]){if(RETB.v[k])continue;let n=0,a=0,lv=0;for(const u of units){if(u.side!==k||u.cls==='siege')continue;if(LEVY[u.type]){if(!u.gone&&!u.rout)lv=1;continue;}n+=u.n0;if(!u.gone&&!u.rout)a+=u.alive.length;}
  if(n>=10&&lv&&a<n*.4){RETB.v[k]=1;toast(k?'Their trained men are broken. The levy is losing heart!':'Your trained men are broken. The levy is losing heart!');}}}return RETB.v[sd];}
// the land outside Arden stays in the dark until the war of the brothers is over
let FOGC=null;
function fogMake(){FOGC=null;if(PROVK!=='c'||!PIX)return;const w=CW/4|0,h=CH/4|0,D=new Float32Array(w*h).fill(999),n=PROV.length;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const k=PIX[y*4*CW+x*4];if(k>=0&&k<n)D[y*w+x]=0;}
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x;let v=D[i];if(x)v=Math.min(v,D[i-1]+1);if(y){v=Math.min(v,D[i-w]+1);if(x)v=Math.min(v,D[i-w-1]+1.4);if(x<w-1)v=Math.min(v,D[i-w+1]+1.4);}D[i]=v;}
 for(let y=h-1;y>=0;y--)for(let x=w-1;x>=0;x--){const i=y*w+x;let v=D[i];if(x<w-1)v=Math.min(v,D[i+1]+1);if(y<h-1){v=Math.min(v,D[i+w]+1);if(x)v=Math.min(v,D[i+w-1]+1.4);if(x<w-1)v=Math.min(v,D[i+w+1]+1.4);}D[i]=v;}
 const c=mkCv(w,h),g=c.getContext('2d'),I=g.createImageData(w,h);for(let i=0;i<w*h;i++){const o=i*4;I.data[o]=15;I.data[o+1]=14;I.data[o+2]=17;I.data[o+3]=250*Math.pow(Math.max(0,Math.min(1,(D[i]-2.5)/34)),.62);}g.putImageData(I,0,0);FOGC=c;}
function ctyView(){const top=44,W=innerWidth,H=innerHeight-top,X0=275,Y0=207,VW2=425,VH2=414,s=Math.min(H/VH2,W/VW2);return {s,ox:(W-VW2*s)/2-X0*s,oy:top+(H-VH2*s)/2-Y0*s};}
// the war is won and the camera pulls back: for the first time the whole of Ethrann is on the map
function camReveal(){const a=ctyView();cFit();const b={s:CV.s,ox:CV.ox,oy:CV.oy},t0=performance.now(),W=innerWidth/2,H=innerHeight/2,wx=(W-a.ox)/a.s,wy=(H-a.oy)/a.s,zx=(W-b.ox)/b.s,zy=(H-b.oy)/b.s;CV.s=a.s;CV.ox=a.ox;CV.oy=a.oy;
 const f=()=>{if(CPTR.size)return;let k=Math.min(1,(performance.now()-t0)/4200);const e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,s=a.s*Math.pow(b.s/a.s,e),q=a.s===b.s?e:(1/s-1/a.s)/(1/b.s-1/a.s),x=wx+(zx-wx)*q,y=wy+(zy-wy)*q;CV.s=s;CV.ox=W-x*s;CV.oy=H-y*s;if(k<1)requestAnimationFrame(f);};f();}""")
R("""const P1N=PROV.length;
function p2Ext(){if(PROV.length>P1N)return;PROV2.forEach(p=>PROV.push(p));PROV.forEach((p,i)=>PI[p.id]=i);PIX=null;CIMG=null;}""","""function p2Ext(){provSet('2');}""")
# far strip of land over the water belongs to Terfein
R("for(let k=0;k<S.length;k++){if(!!S[k].isl!==isl)continue;","for(let k=0;k<S.length;k++){if(!!S[k].isl!==isl||PROVK==='c'&&x>642&&y>346&&y<430&&S[k].k==='p')continue;")
R(" CBASE=S;SPOTS={};OBS=null;}"," CBASE=S;SPOTS={};OBS=null;fogMake();}")
# ================= look of the map =================
R("const tScale=()=>CS.part===2?.8:1;","const tScale=()=>CS.part===2?.8:cty()?.62:1;")
R("(p.walls?1.02:.86)*(CS.part===2?.84:1)]);","(p.walls?1.02:.86)*(cty()?.72:tScale()<1?.84:1)]);")
R("""const NAMES=[],CFL=[],BADGE=[];cLife(g,T);""","""const NAMES=[],CFL=[],BADGE=[];cLife(g,T);if(cty()&&FOGC){g.imageSmoothingEnabled=true;g.drawImage(FOGC,0,0,CW,CH);}""")
R("""g.fillText('The Western Sea',660,130);""","""if(!cty())g.fillText('The Western Sea',660,130);""")
R(""" if(CS.part!==2)for(const [k,v] of Object.entries(NB)){""",""" if(cty()){g.font="600 19px Cinzel,Georgia,serif";for(const [n,x,y] of [['TREVELLE',262,556],['YOVA',352,262],['ODEI',566,606],['TERFEIN',722,372]]){g.strokeStyle='rgba(10,8,6,.6)';g.strokeText(n,x,y);g.fillStyle='rgba(222,208,176,.62)';g.fillText(n,x,y);}}
 else if(CS.part!==2)for(const [k,v] of Object.entries(NB)){""")
R("""g.font=n[3]?'800 12px system-ui,sans-serif':"600 16px 'EB Garamond',Georgia,serif";""","""g.font=n[3]?'800 12px system-ui,sans-serif':cty()?"700 18px 'EB Garamond',Georgia,serif":"600 16px 'EB Garamond',Georgia,serif";""")
R("bg.addColorStop(0,'#1187b8');bg.addColorStop(1,'#0a4f86');g.fillStyle=bg;","bg.addColorStop(0,'#1187b8');bg.addColorStop(1,'#0a4f86');g.fillStyle=cty()?'#0f0e11':bg;")
R("function cFit(){","function cFit(){if(cty()){Object.assign(CV,ctyView());return;}")
R("function cClamp(){const W=innerWidth,H=innerHeight;","function cClamp(){const W=innerWidth,H=innerHeight;if(cty()){CV.s=Math.max(ctyView().s*.96,Math.min(5,CV.s));CV.ox=Math.min(W*.5-315*CV.s,Math.max(W*.5-660*CV.s,CV.ox));CV.oy=Math.min(H*.5-240*CV.s,Math.max(H*.5-590*CV.s,CV.oy));return;}")
# ================= the start =================
R("""fate:{},trev:0,nid:1,dread:0,honour:0};
 PROV.forEach(p=>CS.prov[p.id]=p.o);""","""fate:{},trev:0,nid:1,dread:0,honour:0,cty:1,lords:{}};provSet('c');
 PROV.forEach(p=>{CS.prov[p.id]=p.o;CS.lords[p.id]={s:p.o,t:1};});""")
a=s.index(" A('bran','horsemarch',\"Bran's host\"");b=s.index("\n",s.index(" A('osric','aurenhall',\"Osric's host\""))
s=s[:a]+""" // every army is a small retinue of trained men and a levy of farmers
 A('bran','horsemarch',"Bran's host",[U("General's guard"),U('Heavy cavalry'),U('Light cavalry'),U('Militia'),U('Peasants'),U('Peasants')]);
 A('varen','northwatch',"Varen's host",[U("General's guard"),U('Spearmen'),U('Crossbowmen'),U('Militia'),U('Militia')]);
 A('osric','aurenhall',"Osric's host",[U("General's guard"),U('Swordsmen'),U('Heavy cavalry'),U('Spearmen'),U('Archers'),U('Militia'),U('Militia'),U('Peasants'),U('Peasants')]);
 {const a=mkArmy('caelan','ashby','Men of Ashby',[['Peasants'],['Peasants']]);a.u.forEach(x=>x.ld='ashby');}
 for(const k of ['oxmoor','redford','highpass','chapelford','kingsfield','goldmere','millbrook'])garrison0(k,PROV[PI[k]].o,LORDT[k].men.map(t=>[t]));}"""+s[b:]
R("function cMigrate(){if(!CS)return;BJ=null;","function cMigrate(){if(!CS)return;provFor();BJ=null;")
R("cToast('The marshal’s","cToast('The marshal’s",s.count("cToast('The marshal’s"))
# ================= battles =================
R("foeSide(z.o,foe.o)&&!(shutIn(z)","foeSide(z.o,foe.o)&&!((z.ld||foe.ld&&cty())&&z.prov!==pid)&&!(shutIn(z)")
R("['bran','varen'].forEach(o=>BG0[o]=","const hadF=foe.u.some(x=>x.t===\"General's guard\"&&x.n>0);['bran','varen'].forEach(o=>BG0[o]=")
R("  let fell=null,kingLost=false;if(lostGen&&foe.o","  let fell=null,kingLost=false,slip=null;if(auto&&!hadF)lostGen=false;if(win&&hadF&&foe.o!=='caelan'&&(slip=broSlip(foe.o,pid))){lostGen=false;broGuard(foe);}\n  if(lostGen&&foe.o")
R("&&!CS.armies.some(z=>z.o===o&&z.u.some(x=>x.t===\"General's guard\"&&x.n>0)))broTake(o);\n  loser.u=","&&!CS.armies.some(z=>z.o===o&&z.u.some(x=>x.t===\"General's guard\"&&x.n>0))){const to=broSlip(o,pid);if(to){const h=hostOf(o);if(h)broGuard(h);else mkArmy(o,to,OWN[o].n+'’s last men',[[\"General's guard\",3]]);cToast(OWN[o].n+' gets away with a handful of men.');}else broTake(o);}\n  loser.u=")
R("  if(loser.u.length&&loser===att&&loser.prov!==pid){","  if(slip&&loser===foe&&(loser!==att||loser.prov===pid)){loser.prov=slip;loser._x=null;}\n  else if(loser.u.length&&loser===att&&loser.prov!==pid){")
R("  else if(loser.u.length&&back&&(","  else if(loser.u.length&&back&&!loser.ld&&(")
R("if(loser.o!=='caelan'&&CS.bros[loser.o]==='free')broTake(loser.o);}","if(loser.o!=='caelan'&&!loser.ld&&CS.bros[loser.o]==='free')broTake(loser.o);}")
R("CS.prov[q]===z.o&&!CS.armies.some(y=>y.prov===q&&y.o!==z.o));if(h){z.prov=h;z._x=null;}else{CS.armies=CS.armies.filter(y=>y!==z);if(CS.bros[z.o]","!z.ld&&CS.prov[q]===z.o&&!CS.armies.some(y=>y.prov===q&&y.o!==z.o));if(h){z.prov=h;z._x=null;}else{CS.armies=CS.armies.filter(y=>y!==z);if(CS.bros[z.o]")
R("(foe.u.length?(foe.q?foe.name:","(foe.ld?lordN(foe.ld)+'’s men throw down their weapons and go home.':slip?OWN[foe.o].n+' gets away to '+PROV[PI[foe.prov]].n+' with what is left of his guard.':foe.u.length?(foe.q?foe.name:")
R("' men')+' fall back.':''):'Your army is beaten'","' men')+' fall back.':''):'Your army is beaten'")
R("errLog('after battle: '+e);}return w;}","errLog('after battle: '+e);}await lordsNow();return w;}")
R("  const w=!inOwnWalls(f)&&f.o!=='ormana'","  const w=!f.ld&&!inOwnWalls(f)&&f.o!=='ormana'")
R("[['Besiege","[['Besiege",s.count("[['Besiege"))
R("'Besiege (starve them out)','siege']]:[]),['Cancel','no']]);\n  if(v==='no')return;","'Besiege (starve them out)','siege']]:[]),...(cty()&&f.ld&&LORDT[pid]&&foe.every(z=>z.ld)?[['Send a rider to '+lordN(pid),'talk']]:[]),['Cancel','no']]);\n  if(v==='no')return;if(v==='talk'){await lordTalk(pid);return;}")
R(" await broFallQ();await plgNow();cPanel();cSave();cCheckEnd();}\nfunction cToast"," await broFallQ();await lordsNow();await plgNow();cPanel();cSave();cCheckEnd();}\nfunction cToast")
R("function preSpeech(foe){","function preSpeech(foe){if(foe.ld&&cty()&&LORDT[foe.ld])return {who:lordN(foe.ld)+' of '+PROV[PI[foe.ld]].n,t:LORDT[foe.ld].say};")
R(" if(genDead[u.side])M-=20;"," if(genDead[u.side])M-=20;if(LEVY[u.type]&&retGone(u.side))M-=30;")
# ================= seasons =================
R("async function cAI(a){if(await guestLeaves(a))return;","async function cAI(a){if(a.ld&&a.o!=='caelan')return;if(await guestLeaves(a))return;")
R("CS.silver-=payOf(x.t);stS().pay+=payOf(x.t);if(!cut)","if(!x.ld){CS.silver-=payOf(x.t);stS().pay+=payOf(x.t);}if(!cut&&!x.ld)")
R("x.n=Math.min(mx,x.n+Math.ceil(mx*.25));","x.n=Math.min(mx,x.n+Math.ceil(mx*(cty()?.125:.25)));")
assert s.count("Math.ceil(mx*.2));")==2;s=s.replace("Math.ceil(mx*.2));","Math.ceil(mx*(cty()?.1:.2)));",1)
R("const a=CS.armies.find(x=>x.o===o);if(a&&a.u.length<10&&!isSk","const a=hostOf(o);if(a&&a.u.length<10&&(!cty()||(CS.turn+o.length)%3===0)&&!isSk")
R("const ar=CS.armies.find(a=>a.o===o);if(!ar||power","const ar=hostOf(o);if(!ar||power")
R(" await broFallQ();\n CS.turn++;"," await broFallQ();lordsTurn();await lordsNow();\n CS.turn++;")
R("async function broRival(a){if(CS.part===2||Math.random()>.18)","async function broRival(a){if(CS.part===2||Math.random()>(cty()?.3:.18))")
R("const L=NPICK[o];return L[","if(cty()&&BROS.includes(o)&&Math.random()<.6)return ['Militia','Peasants','Archers'][(Math.random()*3)|0];const L=NPICK[o];return L[")
R("num<(k===a.o?2:1);if(LANDU[t])","num<(k===a.o?2:1);if(cty()&&a.o==='caelan'&&!LEVY[t]&&P.id!=='calder')return false;if(LANDU[t])")
# recruiting in the civil war: trained men only in Calder, one unit a season
R("(pay '+payOf(t)+')',t,CS.silver>=c?'':'dis']);\n const v=await cDlg('Recruit in '","(pay '+payOf(t)+')',t,CS.silver>=c&&!(cty()&&!LEVY[t]&&CS.recT===CS.turn)?'':'dis']);\n const v=await cDlg('Recruit in '")
R("Catapults (up to 3 per army) only fight in sieges.'+(a.prov==='calder'?","Catapults (up to 3 per army) only fight in sieges.'+(cty()?(a.prov==='calder'?' <b>Trained soldiers take time: only one unit a season'+(CS.recT===CS.turn?', and you have already raised it':'')+'.</b> Farmers can be called up at any time.':' <b>Only farmers can be called up here.</b> Trained soldiers can be raised only in Calder.'):a.prov==='calder'?")
R("const x=U(v);a.u.push(x);stRec(v,x.n);","if(!LEVY[v])CS.recT=CS.turn;const x=U(v);a.u.push(x);stRec(v,x.n);")
R("eat=us.reduce((a,x)=>a+eatOf(x.t),0),harv","eat=us.reduce((a,x)=>a+(x.ld?0:eatOf(x.t)),0),harv")
R("pay=us.reduce((a,x)=>a+payOf(x.t),0)","pay=us.reduce((a,x)=>a+(x.ld?0:payOf(x.t)),0)")
R("x.n+' men (saves '+payOf(x.t)+')'","x.n+' men ('+(x.ld?'no pay':'saves '+payOf(x.t))+')'")
# the disputed heir: the dead lord is the county's own lord
R("p.id!=='calder'&&!p.isl);const p=opts[(Math.random()*opts.length)|0];\n  if(p){Q.heir=","p.id!=='calder'&&p.id!=='ashby'&&!p.isl);const p=opts[(Math.random()*opts.length)|0];\n  if(p){Q.heir=")
R("x:'Old Lord Bertram of '+p.n","x:'Old '+(cty()?lordN(p.id):'Lord Bertram')+' of '+p.n")
R("if(v==='elder'){Q.heir.st='elder';","if(cty()){CS.ln=CS.ln||{};CS.ln[p.id]=v==='elder'?'Lord Garrick':v==='younger'?'Lord Wystan':'Your steward';}if(v==='elder'){Q.heir.st='elder';")
# ================= the end of the war =================
R("function p2Begin(){p2Ext();","function p2Begin(){ctyMerge();p2Ext();")
R(" cSave();\n await new Promise(r=>playScenes([{img:'seernight',fx:['mist'],cam:[.55,.5,1.15,.5,.45,1.04],t:'The prophecy'",""" cSave();const wasC=!!CS.cty;
 if(wasC)await sceneHere([{img:'gather',fx:['dust'],cam:[.5,.5,1.12,.5,.5,1.02],t:'The lords’ men go home',x:'The lords’ men go home to their fields. Those who have fought beside you since Calder stay.\\n\\nYou put an end to the old counties. There are five regions in Arden now, and one king.',bg:'grass',tint:'rgba(20,14,0,.3)'}]);
 await new Promise(r=>playScenes([{img:'seernight',fx:['mist'],cam:[.55,.5,1.15,.5,.45,1.04],t:'The prophecy'""")
R("function p2Go(scene){MUS.res=null;p2Begin();","function p2Go(scene){MUS.res=null;const rev=!!CS.cty;p2Begin();")
R("$('load').style.display='none';cShow();cFit();\n  setTimeout(()=>p2Say(","$('load').style.display='none';cShow();cFit();if(rev)camReveal();\n  setTimeout(()=>p2Say(")
i=s.index("$('load').style.display='none';cShow();cFit();if(rev)camReveal();");j=s.index(",600);},40);}",i);s=s[:j]+",rev?4600:600);},40);}"+s[j+len(",600);},40);}"):]
# ================= words =================
R("Arden has three kings, and you are none of them. Only Calder stands with you.","Arden has three kings, and you are none of them. Only Calder and little Ashby stand with you.")
R("()=>cAdv('Arden is split between four brothers. Bran’s host waits in Horsemarch","()=>cAdv(cty()?'Arden is split into 12 counties, and each has its own lord. You hold Calder and Ashby. Bran sits in Horsemarch, Varen in Northwatch, and Osric in Aurenhall. Take a county and its lord brings you his men. You can also send a rider and win a lord without a fight. Tap your army, then a lit county to march.':'Arden is split between four brothers. Bran’s host waits in Horsemarch")
R("const GUIDE=[\n","""const GUIDEC=['Counties and lords','During the war of the brothers, Arden is split into 12 counties. Each has a lord with men of his own.<br><br><b>Beat his men</b>, and he kneels and brings you some of them. Or choose <b>Send a rider</b> when you march on him: enough Honour, Dread or silver can win him without a fight, with all his men. You can send one rider a season.<br><br>A lord’s men take no pay and bring their own bread. But if you lose his county, they go home. Leave a county empty, and a brother may take it back.<br><br><b>Trained men and farmers</b><br>Militia and peasants are farmers. They are many, but they run early, and sooner once the trained men on their side are broken. So keep your own trained men alive, and go for theirs. Trained soldiers can be raised only in Calder, one unit a season, and every army takes twice as long to fill its ranks until the war is over.<br><br>Bran and Varen can each get away once when they are beaten, if they still have lands to run to. Take their counties first, and they have nowhere to go.'];
const GUIDE=[
""")
R("async function guideShow(){for(let i=0;i<GUIDE.length;i++){const [t,x]=GUIDE[i];const v=await cDlg(t+' ('+(i+1)+' of '+GUIDE.length+')',x,[[i<GUIDE.length-1?'Next':'Done','n','pri'],...(i<GUIDE.length-1?","async function guideShow(){const GD=cty()?[GUIDE[0],GUIDEC,...GUIDE.slice(1)]:GUIDE;for(let i=0;i<GD.length;i++){const [t,x]=GD[i];const v=await cDlg(t+' ('+(i+1)+' of '+GD.length+')',x,[[i<GD.length-1?'Next':'Done','n','pri'],...(i<GD.length-1?")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
