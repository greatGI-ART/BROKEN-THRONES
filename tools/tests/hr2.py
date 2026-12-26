from playwright.sync_api import sync_playwright
C={'pardon':"CS.fate={osric:'pardon',bran:'pardon',varen:'died in battle'};CS.bros={osric:'captured',bran:'captured',varen:'dead'};",'exile':"CS.fate={osric:'exile',bran:'execute'};CS.bros={osric:'captured',bran:'dead',varen:'dead'};",'dead':"CS.fate={osric:'execute',bran:'execute',varen:'execute'};CS.bros={osric:'dead',bran:'dead',varen:'dead'};"}
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  for n,js in C.items():
    E=[];pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=1.5);pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2000)
    pg.evaluate("for(const i of ['cdlg','scene','title'])$(i).style.display='none';"+js+"p2Begin();cBuild();$('scene').style.display='none';CS.p2.obey=false;window.LOG=[];window.cDlg=(t,x,o)=>{LOG.push(t);const u=o.find(z=>z[1]==='auto');return Promise.resolve((u||o[0])[1])};window.playScenes=(L,d)=>{L.forEach(q=>LOG.push('SCENE '+q.t+' ['+(q.img||'')+'] '+q.x.slice(0,90)));setTimeout(d,5)};window.cWalk=(a,t)=>{a.prov=t;return Promise.resolve()};CS.turn=CS.p2.ormT-9;0")
    pg.evaluate("window.go=async()=>{};0");pg.evaluate("""window.pp=(async()=>{const o=window.OUT=[];await holmRise();o.push('early: '+!!CS.p2.holm);CS.turn++;LOG=[];await holmRise();const a=CS.armies.find(z=>z.id===CS.p2.holm.army);o.push(LOG.join('\\n'));o.push([a.o,a.name,a.prov,a.u.length,Math.round(power(a)),'mine '+Math.round(Math.max(...natArmies('caelan').map(power))),cmdLine(a).slice(0,40),voice(),preSpeech(a).who].join(' | '));await holmRise();o.push('again '+CS.armies.filter(z=>/Holm/.test(z.name)).length);
     const s=cSaveStr();o.push('save '+(s.length>100));LOG=[];const from=a.prov;o.push('moves '+from+'>'+a.prov+' '+LOG.join(';'));LOG=[];const m=natArmies('caelan')[0];if(m&&CS.armies.includes(a)){const f=a;f.u.forEach(x=>x.n=1);m.u=[...Array(10)].map(()=>U('Heavy cavalry'));for(let i=0;i<4&&CS.armies.includes(f);i++)await cBattle(m,f,f.prov,true,true,[]);await p2Check();o.push('beaten: '+LOG.join(' ; ').slice(0,500)+' holm '+JSON.stringify(CS.p2.holm));}
     LOG=[];CS.p2.gone={};await p2Coalition();o.push('later coalition: '+LOG.join(' / ').slice(0,400));o.push('END')})();0""");pg.wait_for_timeout(9000);R=pg.evaluate("OUT.join('\\n')+' LOG '+LOG.slice(-6).join(';')")
    print('=====',n);print(R,E)
    if n=='dead':
      pg2=b.new_page(viewport={'width':844,'height':390},device_scale_factor=1.5);pg2.goto('http://localhost:8765/game.html');pg2.wait_for_timeout(2500);pg2.evaluate("cStart(true);0");pg2.wait_for_timeout(2000)
      pg2.evaluate("for(const i of ['cdlg','scene','title'])$(i).style.display='none';p2Begin();cBuild();CS.p2.orm=1;CS.p2.wed=0;const st=hSeat('yova');CS.armies=CS.armies.filter(z=>z.o!=='yova');mkArmy('ormana',[...CADJ[PI[st.id]]].map(j=>PROV[j].id)[0],'Host',[['Heavy cavalry'],['Swordsmen'],['Swordsmen']]);window.tipOnce=()=>{};helpTurn();0");pg2.wait_for_timeout(3500);pg2.screenshot(path='/tmp/pl.png')
    pg.close()
  b.close()
