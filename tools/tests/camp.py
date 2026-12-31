# plays the war of the brothers by itself with auto-resolved battles: length, battles, who wins. usage: camp.py game N [skill]
import sys
from sgsim import *
ARGK=next((a[2:] for a in sys.argv if a.startswith('k=')),'1');G,N=sys.argv[1],int(sys.argv[2]);TALK=len(sys.argv)<4 or sys.argv[3]!='notalk'
BOTC="""(()=>{window.LOG=[];window.NBAT=0;window.NG=0;window.TK=0;const real=cDlg;window.SHUT=0;
 cDlg=async(t,x,b)=>{window.LD=t+' | '+b.map(q=>q[1]).join();window.DC=(window.DC||0)+1;if(DC%400===0)await new Promise(r=>setTimeout(r,0));const L=b.filter(q=>q[2]!=='dis'),v=k=>L.some(q=>q[1]===k);if(/^Send a rider|A rider to/.test(t)){TK++;return ['h','d','s'].find(k=>v(k))||'no';}
  if(/^(Victory|Defeat)$/.test(t))LOG.push(CS.turn+':'+t[0]);if(v('talk')&&window.WANT==='talk'){window.WANT=0;return 'talk';}if(v('auto')){if(window.WANT==='no')return 'no';NBAT++;return 'auto';}
  if(t==='A letter from King Aldous'&&v('yes'))return 'yes';if(v('a')&&/lays his sword/.test(x))return 'a';if(v('spare'))return 'spare';if(v('free')&&v('ransom'))return Math.random()<.5?'free':'ransom';const p=L.find(q=>q[2]==='pri')||L[0];return p?p[1]:'no';};
 cRender=()=>{};cDraw=()=>{};cPanel=()=>{};cToast=()=>{};advSay=()=>{};render=()=>{};sceneHere=async()=>{};p2Scene=async()=>{};playScenes=(l,r)=>{setTimeout(r,0);};cWalk=async(a,to)=>{a.prov=to;a._x=null;};cActEnd=async()=>{window.ENDED=CS.turn;};caelanDies=async()=>{window.DIED=CS.turn;CS.done=9;};guideOffer=async()=>{};
 window.KK=1;const tp0=trPow;trPow=a=>tp0(a)*(a.o==='caelan'?KK:1);
 window.turnBot=async()=>{const c=typeof cty==='function'&&cty();for(let pass=0;pass<3;pass++)for(const a of CS.armies.filter(z=>z.o==='caelan'&&!z.mv)){if(!CS.armies.includes(a)||CS.done)continue;const main=a.u.some(x=>x.t==="General's guard");
   const near=[...CADJ[PI[a.prov]]].map(j=>PROV[j]);
   if(c&&TALKON&&CS.ldT!==CS.turn){const t=near.find(p=>{const f=CS.armies.filter(z=>z.prov===p.id&&z.o!=='caelan');if(!f.length||!f.every(z=>z.ld)||!LORDT[p.id])return false;const q=LORDT[p.id];return q.h&&hon()>=q.h||q.d&&(CS.dread||0)>=q.d||q.s&&CS.silver>=q.s+350;});if(t){WANT='talk';await cMove(a,t.id);WANT=0;continue;}}
   if(!main){const m=CS.armies.find(z=>z.o==='caelan'&&z!==a&&z.prov===a.prov&&z.u.length<10);if(m){cMergeInto(a,m);continue;}
     const M=CS.armies.find(z=>z.o==='caelan'&&z.u.some(x=>x.t==="General's guard"));if(M&&M.prov!==a.prov){const st=cPath(a.prov,q=>PROV[q].id===M.prov);if(st&&!CS.armies.some(z=>z.prov===st&&z.o!=='caelan')&&CS.prov[st]==='caelan')await cMove(a,st);}continue;}
   const help=t=>cNearby(t,a,'x').filter(z=>!z.mv).reduce((q,z)=>q+power(z),0),opt=near.map(p=>{const f=CS.armies.filter(z=>z.prov===p.id&&z.o!=='caelan'),fp=f.reduce((q,z)=>q+power(z),0)*(p.walls?1.3:1)+(f[0]?cFoeNear(p.id,f[0]).filter(z=>!f.includes(z)).reduce((q,z)=>q+power(z),0):0);return {p,f,fp,r:KK*(power(a)+help(p.id))/Math.max(1,fp),own:CS.prov[p.id]==='caelan'};});
   const good=opt.filter(o=>!o.own&&(o.f.length?o.r>1.3:1)).sort((x,y)=>(y.f.length>0)-(x.f.length>0)||x.fp-y.fp);
   if(good.length&&armyMen(a)>25){await cMove(a,good[0].p.id);continue;}
   if(armyMen(a)>40){const st=cPath(a.prov,q=>CS.prov[PROV[q].id]!=='caelan'&&!CS.armies.some(z=>z.prov===PROV[q].id&&z.o!=='caelan'&&power(z)*1.2>power(a)*KK));if(st&&CS.prov[st]==='caelan'&&!CS.armies.some(z=>z.prov===st&&z.o!=='caelan')){await cMove(a,st);continue;}}
   if(a.prov!=='calder'&&a.u.length<7&&CS.silver>400){const st=cPath(a.prov,q=>PROV[q].id==='calder');if(st&&CS.prov[st]==='caelan'&&!CS.armies.some(z=>z.prov===st&&z.o!=='caelan'))await cMove(a,st);}}
  // recruit
  for(const a of CS.armies.filter(z=>z.o==='caelan'&&CS.prov[z.prov]==='caelan'&&z.u.length<10)){for(let i=0;i<2;i++){const T=['Swordsmen','Spearmen','Heavy cavalry','Archers'].filter(t=>canRaise(t,a)&&CS.silver>=costOf(t)+150&&!(c&&CS.recT===CS.turn));if(!T.length||a.u.length>=10)break;const t=T[Math.random()*T.length|0];CS.silver-=costOf(t);a.u.push(U(t));if(c)CS.recT=CS.turn;}}
  for(const k in CS.gw)if(CS.gw[k]<20&&CS.grain>400&&!gwSent(k)){CS.grain-=100;CS.gw[k]+=20;gwMark(k);addH(2);}
  if(CS.grain<150&&CS.silver>300){CS.silver-=100;CS.grain+=250;}
 };0})()"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);import collections;res=[];errs=[]
    pg=b.new_page(viewport={'width':760,'height':360});pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.goto('http://localhost:8765/'+G);pg.wait_for_timeout(1800)
    pg.evaluate("localStorage.clear();localStorage.setItem('tbt_guide','1');MIMG.ok=true;0");pg.evaluate(BOTC);pg.evaluate("window.TALKON=%s;window.KK=%s;0"%('true' if TALK else 'false',ARGK))
    pg.set_default_timeout(20000)
    for i in range(N):
        r=pg.evaluate("""async()=>{ENDED=0;DIED=0;LOG=[];NBAT=0;TK=0;WANT=0;window.HX=[];cNew();if(typeof provFor==='function')provFor();if(!PIX)cBuild();cMigrate();CS.guided=1;let t=0;const T0=performance.now();while(!CS.done&&t++<90&&performance.now()-T0<15000){window.STG='bot '+CS.turn;await turnBot();if(CS.done)break;STG='end '+CS.turn;await cEndTurn();await new Promise(r=>setTimeout(r,0));if(t%4===0)HX.push([CS.turn,PROV.filter(p=>CS.prov[p.id]==='caelan').length,CS.armies.filter(a=>a.o==='caelan').reduce((q,a)=>q+armyMen(a),0),CS.silver|0,hon(),CS.dread|0,freeBro().map(o=>o[0]+':'+(hostOf?armyMen(hostOf(o)||{u:[]}):0)).join(' ')].join('/'));}return {end:ENDED,died:DIED,turn:CS.turn,nb:NBAT,talk:TK,log:LOG.join(' '),h:HX,bros:JSON.stringify(CS.bros)};}""" if 'game.138' not in G else """async()=>{window.hostOf=0;ENDED=0;DIED=0;LOG=[];NBAT=0;TK=0;WANT=0;window.HX=[];cNew();if(!PIX)cBuild();cMigrate();CS.guided=1;let t=0;const T0=performance.now();while(!CS.done&&t++<90&&performance.now()-T0<15000){window.STG='bot '+CS.turn;await turnBot();if(CS.done)break;STG='end '+CS.turn;await cEndTurn();await new Promise(r=>setTimeout(r,0));}return {end:ENDED,died:DIED,turn:CS.turn,nb:NBAT,talk:0,log:LOG.join(' '),h:HX,bros:JSON.stringify(CS.bros)};}""")
        res.append(r);print(i,r['turn'],r['end'],r['died'],flush=True) if '-q' in sys.argv else 0
    e=[r for r in res if r['end']];d=[r for r in res if r['died']];import statistics as S
    print(G,'won',len(e),'lost',len(d),'stuck',N-len(e)-len(d),'| seasons',S.mean([r['end'] for r in e]) if e else '-',sorted(r['end'] for r in e),'| battles',round(S.mean([r['nb'] for r in e]),1) if e else '-','| riders',round(S.mean([r['talk'] for r in res]),1),'| lost at',sorted(r['died'] for r in d))
    if '-v' in sys.argv:
        for r in res[:4]:print(r['end'],r['died'],r['bros'],r['log'][:300]);print('   ','  '.join(r['h']))
    print(errs[:5],pg.evaluate("localStorage.getItem('tbt_errs')"));b.close()
