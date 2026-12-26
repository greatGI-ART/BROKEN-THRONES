import sys,json
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]) if len(sys.argv)>1 else 20
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1100,'height':600})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
  logs=[];pg.on('console',lambda m:logs.append(m.text[:200]) if 'T64' in m.text else None)
  pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500)
  pg.evaluate("""try{localStorage.removeItem('tbt_save')}catch(e){};cStart(true);0""");pg.wait_for_timeout(3000)
  pg.evaluate("""const a=CS.armies.find(z=>z.o==='caelan');['Spearmen','Swordsmen','Archers','Heavy cavalry'].forEach(t=>a.u.push(U(t)));mkArmy('caelan',a.prov,'Second army',[['Spearmen'],['Spearmen'],['Swordsmen'],['Archers'],['Light cavalry'],['Crossbowmen']]);CS.silver+=2000;window.caelanDies=async()=>{console.log('T64 caelan would die');const a=CS.armies.find(z=>z.o==='caelan');if(!a)mkArmy('caelan','calder',\"Caelan's army\",[[\"General's guard\"],['Spearmen']]);else if(!a.u.some(x=>x.t===\"General's guard\"))a.u.unshift(U(\"General's guard\"));};0""")
  pg.evaluate("""window._seen=[];setInterval(()=>{try{
   if($('scene').style.display!=='none'&&$('scene').style.display!==''){const t=$('stitle')&&$('stitle').textContent;if(t&&_seen[_seen.length-1]!=='S:'+t){_seen.push('S:'+t);console.log('T64 scene '+t);}$('sskip')&&$('sskip').click();$('scene').click&&$('scene').click();}
   if($('cdlg').style.display==='flex'){const T=$('cdT').textContent;const bs=[...document.querySelectorAll('#cdF button')].filter(b=>!b.disabled&&!b.classList.contains('dis'));
    let b=bs.find(b=>/Auto-resolve/.test(b.textContent))||bs.find(b=>/^Skip/.test(b.textContent))||bs[(Math.random()*bs.length)|0];if(b){if(_seen[_seen.length-1]!=='D:'+T){_seen.push('D:'+T);console.log('T64 dlg '+T+' -> '+b.textContent);}b.click();}}
  }catch(e){console.log('T64 err '+e)}},120);0""")
  for t in range(N):
    pg.wait_for_timeout(400)
    for k in range(200):
      st=pg.evaluate("[typeof CBUSY!=='undefined'&&CBUSY,$('camp').style.display,CS.turn,CS.done||0]")
      if not st[0] and st[1]=='block':break
      pg.wait_for_timeout(250)
    if st[3]:print('DONE',st);break
    s=pg.evaluate("'turn '+CS.turn+' D'+CS.dread+' H'+CS.honour+' bros '+JSON.stringify(CS.bros)+' arm '+CS.armies.map(a=>a.o[0]+':'+a.prov+':'+a.u.length).join(' ')+' q '+JSON.stringify(CS.q||{})")
    print(s[:400])
    pg.evaluate("""for(const a of CS.armies.filter(z=>z.o==='caelan'))while(a.u.length<10&&CS.silver>300){a.u.push(U(['Spearmen','Swordsmen','Archers','Heavy cavalry','Pikemen'][(Math.random()*5)|0]));CS.silver-=150;}""")
    pg.evaluate("window._e=cEndTurn();0")
  print(pg.evaluate("JSON.stringify(CS.war)"));print(pg.evaluate("warLine()"));print([l for l in logs if "Victory" in l or "Defeat" in l][:5])
  print('ERR',errs[:8]);b.close()
