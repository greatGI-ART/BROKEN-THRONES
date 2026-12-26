from playwright.sync_api import sync_playwright
SET="""for(const i of ['cdlg','scene','title'])$(i).style.display='none';CS.fate={osric:'execute'};p2Begin();cBuild();$('scene').style.display='none';CS.p2.reveal=1;CS.p2.obey=false;window.LOG=[];window.PICK=null;window.cDlg=(t,x,o)=>{LOG.push('DLG '+t+': '+x.replace(/<[^>]*>/g,' ').slice(0,230)+' ['+o.map(q=>q[0]+(q[2]==='dis'?'(off)':'')).join('|').slice(0,200)+']');return Promise.resolve(PICK?PICK(t,o):o[o.length-1][1])};window.playScenes=(L,d)=>{L.forEach(q=>LOG.push('SCENE '+q.t+' {'+sceneKey(q)+'} '+q.x.replace(/\\n/g,' ')));setTimeout(d,5)};window.sceneHere=L=>{L.forEach(q=>LOG.push('SCENE '+q.t+' {'+sceneKey(q)+'} '+q.x.replace(/\\n/g,' ')));return Promise.resolve()};"""
T={
'saved':"""CS.p2.orm=1;const st=hSeat('vaskar');const at=[...CADJ[PI[st.id]]].map(j=>PROV[j].id).find(q=>!CS.armies.some(z=>z.prov===q));for(const a of natArmies('vaskar'))a.u=a.u.slice(0,2);mkArmy('ormana',at,'Host',[['Heavy cavalry'],['Heavy cavalry'],['Swordsmen'],['Swordsmen'],['Swordsmen'],['Swordsmen']]);PICK=(t,o)=>{const h=o.find(q=>q[1]==='hand');return h?'hand':o[o.length-1][1]};out.push(JSON.stringify(danger('vaskar')));kbAdd(helpEv('call_vaskar'));await kbDecide(kbList().find(q=>q.id==='call_vaskar'));out.push(JSON.stringify(CS.p2.plg));CS.armies=CS.armies.filter(a=>a.o!=='ormana');if(CS.p2.plg.vaskar){CS.p2.plg.vaskar.did=1;await plgNow();}out.push('wed '+wedTo())""",
'betray':"""await yrsaWed('propose');PICK=(t,o)=>'yes';await p2Declare('vaskar');out.push('wed '+wedTo()+' war '+CS.p2.war.vaskar)""",
}
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  for n,js in T.items():
    E=[];pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=1.5);pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1800);pg.evaluate("cStart(true);0");pg.wait_for_timeout(1500);pg.evaluate(SET+"0")
    pg.evaluate("window.out=[];(async()=>{"+js+"})().catch(e=>out.push('ERR '+e.stack.slice(0,300))).then(()=>out.push('END'));0");pg.wait_for_timeout(3000)
    print('=====',n,E);print('\n'.join(pg.evaluate("out.concat(LOG)")));pg.close()
  b.close()
