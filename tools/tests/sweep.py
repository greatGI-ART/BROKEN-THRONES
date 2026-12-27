import sys
from playwright.sync_api import sync_playwright
P=int(sys.argv[1]);RUNS=int(sys.argv[2]);TT=int(sys.argv[3])
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':900,'height':412});pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2000);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2000)
    pg.evaluate("""window.BADT={};window.TITLES={};window.LASTD='';window.ELOG=[];window.chkT=(w,t)=>{t=String(t==null?'':t);const m=t.match(/.{0,50}(undefined|NaN|\\[object|Infinity|null).{0,40}/);if(m)BADT[w+': '+m[0]]=1;const d=t.replace(/<[^>]*>/g,' ').match(/.{0,30}(\\b(\\w{3,}) \\2\\b|  \\.|\\.\\.(?!\\.)| ,).{0,20}/);if(d&&!/that that|had had/.test(d[0]))BADT['text '+w+': '+d[0]]=1;};
    const oErr=errLog;errLog=x=>{ELOG.push(String(x).slice(0,200));};
    cDlg=async(t,h,bt)=>{chkT('dlg '+t,t);chkT('dlg '+t,h);bt.forEach(q=>chkT('btn '+t,q[0]));TITLES[t]=(TITLES[t]||0)+1;LASTD=t+' '+bt.map(q=>q[1]);const ok=bt.filter(q=>q[2]!=='dis');const au=ok.find(q=>q[1]==='auto');window._rf=[];if(au&&Math.random()<.8)return au[1];const k=ok.filter(q=>q[1]!=='fight'&&q[1]!=='siege'||q[1]==='siege');return (k.length?k:ok)[Math.random()*(k.length||ok.length)|0][1];};
    sceneHere=async L=>{for(const q of L){chkT('scene '+q.t,q.t);chkT('scene '+q.t,q.x);if(q.img&&!INTROIMG[q.img]&&!SCALIAS[q.img])BADT['no picture '+q.img]=1;TITLES['S '+q.t]=1;}};
    window.TR=[];const oB=cBattle0;cBattle0=async(x,y,pid,...r)=>{const w=await oB(x,y,pid,...r);TR.push('battle '+x.name+'>'+y.name+' at '+pid+' win '+w+' now '+x.prov+','+y.prov);return w;};window.BO=1.6;const oP=power;power=a=>oP(a)*(a.o==='caelan'?BO:1);const oMM=cMove;cMove=async(a,q)=>{TR.push('move '+a.name+' '+a.prov+'>'+q);return oMM(a,q);};const oAI=cAI;cAI=async a=>{const f=a.prov;await oAI(a);if(a.prov!==f)TR.push('ai '+a.name+' '+f+'>'+a.prov);};const oMg=cMergeInto;cMergeInto=(a,b)=>{TR.push('merge '+a.name+' '+a.u.length+'>'+b.name+' '+b.u.length);return oMg(a,b);};
    caelanDies=async()=>{};cWalk=async(a,to)=>{TR.push('walk '+a.name+' '+a.prov+'>'+to);a.prov=to;a._x=null;};const tt=toast;toast=t=>{chkT('toast',t);};0""")
    for r in range(RUNS):
        pg.evaluate("cNew&&0;0") if pg.evaluate("typeof cNew!=='undefined'") else None
        pg.evaluate("cStart(true);0");pg.wait_for_timeout(300)
        if P==2:pg.evaluate("p2Begin();CS.armies=CS.armies.filter(a=>!['osric','bran','varen'].includes(a.o));0");pg.wait_for_timeout(300)
        o=pg.evaluate("""(async T=>{CBUSY=false;TR=[];BO=[1.8,2.5,3.5][Math.random()*3|0];$('camp').style.display='block';const seen=[];for(let i=0;i<T;i++){if(CS.done&&CS.done!==9)break;CS.done=0;TR.push('-- turn '+CS.turn);if(!CS.armies.some(z=>z.o==='caelan')){const h=PROV.find(p=>CS.prov[p.id]==='caelan'&&!CS.armies.some(z=>z.prov===p.id));if(!h)break;mkArmy('caelan',h.id,"Caelan's army",[["General's guard"],['Spearmen'],['Swordsmen'],['Archers']]);}
          for(const a of CS.armies.filter(z=>z.o==='caelan')){while(a.u.length<10&&CS.silver>300){a.u.push(U(['Spearmen','Swordsmen','Archers','Heavy cavalry'][Math.random()*4|0]));CS.silver-=(Math.random()<.5?300:120);}
            if(!CS.armies.includes(a)||a.mv||Math.random()<.35)continue;const H=hTargets(a);if(H.length){const q=H[Math.random()*H.length|0];try{await Promise.race([cMove(a,q.p.id),new Promise((_,j)=>setTimeout(()=>j('move hung '+q.p.id),6000))]);}catch(e){ELOG.push('move '+(e&&e.stack||e).toString().slice(0,900));CBUSY=false;}}}
          try{await Promise.race([cEndTurn(),new Promise((_,j)=>setTimeout(()=>j('turn hung '+CS.turn+' last '+LASTD+' SHOWN '+[...document.querySelectorAll('body>div,body>section')].filter(e=>getComputedStyle(e).display!=='none'&&e.id).map(e=>e.id+':'+(e.innerText||'').slice(0,70).replace(/\s+/g,' ')).join(' ; ').slice(0,700)),9000))]);}catch(e){ELOG.push('turn '+(e&&e.stack||e).toString().slice(0,900));CBUSY=false;}
          for(const a of CS.armies){if(!PROV[PI[a.prov]])ELOG.push('army nowhere '+a.name);if(!a.u.length)ELOG.push('empty army '+a.name);if(a.u.some(x=>!(x.n>0)))ELOG.push('bad unit '+a.name+' '+JSON.stringify(a.u.find(x=>!(x.n>0))));}
          for(const [k,v] of [['silver',CS.silver],['grain',CS.grain],['dread',CS.dread],['honour',CS.honour]])if(v!=null&&!isFinite(v))ELOG.push('bad '+k);
          if(CS.part===2)for(const a of CS.armies.filter(z=>z.o==='caelan'))for(const z of CS.armies)if(z.prov===a.prov&&z.o!=='caelan'&&!isAllyArmy(z)&&(z.o==='ormana'||z.o==='rebels'||CS.p2.war[z.o]))ELOG.push('shares '+a.prov+' with foe '+z.name+' t'+CS.turn+' :: '+TR.slice(-6).join(' | '));const by={};for(const a of CS.armies){const k=a.prov;if(by[k]&&by[k].o!==a.o&&CS.part!==2)ELOG.push('two sides in '+k+' '+by[k].name+' / '+a.name+' t'+CS.turn+' :: '+TR.slice(-7).join(' | '));by[k]=a;}
        }return [CS.turn,CS.done||0,CS.part||1,Object.values(CS.prov).filter(o=>o==='caelan').length,CS.armies.length];})(%d)"""%TT)
        print('run',r,o,flush=True)
    for k in pg.evaluate("Object.keys(BADT)"):print('  TEXT',k[:220])
    import collections
    for k,v in collections.Counter(pg.evaluate("ELOG")).most_common(25):print('  LOG',v,k[:900])
    print('titles',len(pg.evaluate("Object.keys(TITLES)")),'ERR',errs[:6]);b.close()
