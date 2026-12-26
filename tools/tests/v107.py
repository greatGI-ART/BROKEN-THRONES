# a phone with an old app, and a bad line: one picture hangs for ever, one fails twice, everything drops for a while
import sys,time,threading,os
from http.server import *
from functools import partial
from playwright.sync_api import sync_playwright
HANG=set(['plea_odei']);FAIL={'yrsa_door':2,'onebanner':1};OFF=[0]
class R(SimpleHTTPRequestHandler):
    def do_GET(s):
        if '/art/' in s.path:
            k=s.path.split('/art/')[1].split('.')[0]
            if OFF[0]:s.send_error(503);return
            if k in HANG:time.sleep(300);return
            if FAIL.get(k,0)>0:FAIL[k]-=1;s.send_error(500);return
        try:super().do_GET()
        except (BrokenPipeError,ConnectionResetError):pass
    def end_headers(s):s.send_header('Access-Control-Allow-Origin','*');super().end_headers()
    def log_message(s,*a):pass
class Q(SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
for port,d,H in((8793,'/home/claude/broken-thrones/www',R),(8792,'/home/claude/ph',Q)):
    x=ThreadingHTTPServer(('',port),partial(H,directory=d));x.daemon_threads=True;threading.Thread(target=x.serve_forever,daemon=True).start()
for name in sys.argv[1:]:
    HANG.add('plea_odei');FAIL.update({'yrsa_door':2,'onebanner':1});OFF[0]=0
    html=open('/home/claude/'+name,encoding='utf-8').read()
    with sync_playwright() as p:
        c=p.chromium.launch_persistent_context('/tmp/prof7'+str(time.time()),executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],viewport={'width':844,'height':390});pg=c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:200]));U='http://localhost:8792/index.html?remote=http://localhost:8793/'
        pg.goto(U);pg.wait_for_timeout(1500);pg.evaluate("h=>new Promise(r=>{const q=indexedDB.open('tbt_updates',1);q.onsuccess=()=>{const t=q.result.transaction('game','readwrite');t.objectStore('game').put({build:104,html:h},'latest');t.oncomplete=()=>r(1)}})",html)
        fr=lambda:[f for f in pg.frames if f!=pg.main_frame][0]
        pg.goto(U);T=lambda:fr().evaluate("[BUNDLEDB,PICN,PICW,ARTURL.plea_odei?1:0]")
        for t in(8,20,20,20):pg.wait_for_timeout(t*1000);print(name,'+%ds'%t,T())
        HANG.clear();pg.wait_for_timeout(45000);print(name,'line better',T(),E)
        if 'picCheck' in html:
            fr().evaluate("cStart(true);0");pg.wait_for_timeout(2500);fr().evaluate("for(const i of ['cdlg','scene','title'])$(i).style.display='none';picCheck();0");pg.wait_for_timeout(9000);pg.screenshot(path='/tmp/pc.png');print(fr().evaluate("$('cdB').textContent"))
            OFF[0]=1;pg.goto(U);pg.wait_for_timeout(7000);print('no internet, after restart',T())
        c.close()
