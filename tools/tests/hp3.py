import sys,time,threading
from http.server import *
from functools import partial
from playwright.sync_api import sync_playwright
DELAY=6;OFF=[0];LOG=[]
class R(SimpleHTTPRequestHandler):
    def do_GET(s):
        if '/art/' in s.path:
            LOG.append(s.path)
            if OFF[0]: s.send_error(503);return
            time.sleep(DELAY if 'saved' in s.path else .05)
        try: super().do_GET()
        except BrokenPipeError: pass
    def end_headers(s): s.send_header('Access-Control-Allow-Origin','*');super().end_headers()
    def log_message(s,*a):pass
class Q(SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
threading.Thread(target=ThreadingHTTPServer(('',8791),partial(R,directory='/home/claude/broken-thrones/www')).serve_forever,daemon=True).start()
threading.Thread(target=ThreadingHTTPServer(('',8790),partial(Q,directory='/home/claude/ph')).serve_forever,daemon=True).start()
PAY="""(()=>{for(const i of ['cdlg','scene','title'])$(i).style.display='none';cStart(true);p2Begin();cBuild();$('scene').style.display='none';CS.p2.orm=1;CS.p2.plg={vaskar:{f:'ormana',how:'free',h:hSeat('vaskar').id,lands:[],due:9}};plgPay('vaskar');})()"""
for name in sys.argv[1:]:
    html=open(name,encoding='utf-8').read();OFF[0]=0
    with sync_playwright() as p:
        c=p.chromium.launch_persistent_context('/tmp/prof_'+name+str(time.time()),executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],viewport={'width':844,'height':390});pg=c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:200]))
        U='http://localhost:8790/index.html?remote=http://localhost:8791/'
        pg.goto(U);pg.wait_for_timeout(1500)
        pg.evaluate("""h=>new Promise(r=>{const q=indexedDB.open('tbt_updates',1);q.onsuccess=()=>{const t=q.result.transaction('game','readwrite');t.objectStore('game').put({build:98,html:h},'latest');t.oncomplete=()=>r(1)}})""",html)
        def fr(): return [f for f in pg.frames if f!=pg.main_frame][0]
        SHOW="(()=>{const i=scImg('saved');return i.naturalWidth+' '+i.src.slice(0,60)})()"
        pg.goto(U);pg.wait_for_timeout(2500);fr().evaluate(PAY)
        for t in (3,5,8): 
            pg.wait_for_timeout(3000 if t==3 else 3000);print(name,'scene +',t,fr().evaluate(SHOW))
        pg.screenshot(path='/tmp/ph_'+name+'.png');pg.wait_for_timeout(20000);print('kept',fr().evaluate("typeof ARTURL=='undefined'?'-':Object.keys(ARTURL).length"))
        OFF[0]=1;pg.goto(U);pg.wait_for_timeout(6000);fr().evaluate(PAY);pg.wait_for_timeout(1500);print('no internet:',fr().evaluate(SHOW),E);c.close()
