from playwright.sync_api import sync_playwright
src=open('v102.py').read();SET=src[src.index('SET="""')+7:src.index('"""',src.index('SET="""')+7)].replace('\\\\n','\\n')
SHOW="const sh=l=>out.push(l+' '+CS.armies.filter(a=>a.o==='ormana').map(a=>a.name+'@'+a.prov+a.u.length+(CS.armies.filter(z=>z.prov===a.prov).length>1?'!!SHARED':'')).join(' ; '));"
T={'normal':SHOW+"await p2Landing();sh('land');await ormWave();sh('w2');await ormWave();sh('w3')",
'cleared between':SHOW+"await p2Landing();sh('land');CS.armies=CS.armies.filter(a=>a.o!=='ormana'||a.prov==='maskhold');await ormWave();sh('w2');CS.armies=CS.armies.filter(a=>a.o!=='ormana'||a.prov==='maskhold');await ormWave();sh('w3')",
'landAt':SHOW+"CS.p2.landAt='whitefell';await p2Landing();sh('land')",
'high':"for(const k of NATIONS)(CS.p2.bn=CS.p2.bn||{})[k]='trust';await bnAll();CS.p2.high=0;CS.p2.orm=1;await bnAll()"}
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  for n,js in T.items():
    E=[];pg=b.new_page(viewport={'width':844,'height':390});pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(1800);pg.evaluate("cStart(true);0");pg.wait_for_timeout(1500);pg.evaluate(SET+"0")
    pg.evaluate("window.out=[];(async()=>{"+js+"})().catch(e=>out.push('ERR '+e.stack.slice(0,300))).then(()=>out.push('END'));0");pg.wait_for_timeout(3000)
    print('=====',n,E);print('\n'.join(x[:700] for x in pg.evaluate("out.concat(LOG)")));pg.close()
  b.close()
