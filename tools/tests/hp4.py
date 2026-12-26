# every painting, in a phone app that lacks many of them: does each scene really paint?
import re
src=open('/home/claude/hp3.py').read().split('PAY=')[0].replace('DELAY=6','DELAY=.3');exec(src)
html=open('/home/claude/game.html',encoding='utf-8').read()
with sync_playwright() as p:
    c=p.chromium.launch_persistent_context('/tmp/prof4'+str(time.time()),executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],viewport={'width':844,'height':390});pg=c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:200]));U='http://localhost:8790/index.html?remote=http://localhost:8791/'
    pg.goto(U);pg.wait_for_timeout(1500);pg.evaluate("""h=>new Promise(r=>{const q=indexedDB.open('tbt_updates',1);q.onsuccess=()=>{const t=q.result.transaction('game','readwrite');t.objectStore('game').put({build:99,html:h},'latest');t.oncomplete=()=>r(1)}})""",html)
    fr=lambda:[f for f in pg.frames if f!=pg.main_frame][0]
    pg.goto(U);pg.wait_for_timeout(5000);pg.screenshot(path='/tmp/t1.png');pg.wait_for_timeout(25000);print(fr().evaluate("$('tVer').textContent"));pg.screenshot(path='/tmp/t2.png')
    OFF[0]=1;pg.goto(U);pg.wait_for_timeout(7000)
    print(fr().evaluate("""(async()=>{const bad=[],K=Object.keys(INTROIMG);for(const k of K){sceneHere([{img:k,t:'zz',x:'x',bg:'grass'}]);let ok=0;for(let i=0;i<40&&!ok;i++){await new Promise(r=>setTimeout(r,50));const m=scImg(null,k);ok=m&&m.complete&&m.naturalWidth>500;}if(!ok)bad.push(k);await new Promise(r=>setTimeout(r,40));SCN&&SCN.next();}return K.length+' scenes, no picture: '+JSON.stringify(bad)})()"""),E);c.close()
