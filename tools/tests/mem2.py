from playwright.sync_api import sync_playwright
INIT="""window.__cv=[];const oc=document.createElement.bind(document);document.createElement=function(t,...a){const e=oc(t,...a);if(String(t).toLowerCase()==='canvas')__cv.push(new WeakRef(e));return e;};
const OI=window.Image;window.__im=[];window.Image=function(...a){const e=new OI(...a);__im.push(new WeakRef(e));return e;};window.Image.prototype=OI.prototype;"""
def mb(pg):
    try:
        c=pg.context.new_cdp_session(pg);c.send('HeapProfiler.collectGarbage')
    except Exception as e:pass
    return pg.evaluate("""(()=>{const f=(L,w,h)=>{let s=0,n=0,big=[];for(const r of L){const e=r.deref();if(!e)continue;const q=e[w]*e[h]*4/1e6;if(q>0){s+=q;n++;big.push(e[w]+'x'+e[h]);}}const c={};big.forEach(b=>c[b]=(c[b]||0)+1);return [Math.round(s),n,Object.entries(c).sort((a,b)=>{const m=q=>q[0].split('x').reduce((x,y)=>x*y)*q[1];return m(b)-m(a)}).slice(0,7).map(x=>x.join('*')).join(' ')]};let d=0;document.querySelectorAll('canvas').forEach(c=>d+=c.width*c.height*4/1e6);return {canvas:f(__cv,'width','height'),img:f(__im,'naturalWidth','naturalHeight'),dom:Math.round(d),heap:performance.memory?Math.round(performance.memory.usedJSHeapSize/1e6):0}})()""")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--enable-precise-memory-info'])
    cx=b.new_context(viewport={'width':800,'height':360},device_scale_factor=3);pg=cx.new_page();pg.add_init_script(INIT);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(3000);print('title',mb(pg),flush=True)
    pg.evaluate("cStart(true);0");pg.wait_for_timeout(5000);print('campaign',mb(pg),flush=True)
    import subprocess,re
    def rss():
        o=subprocess.run("ps -eo rss,args | grep 'type=renderer' | grep -v grep | sort -n | tail -1 | awk '{print $1}'",shell=True,capture_output=True,text=True).stdout.strip();return int(o or 0)//1024
    print('rss campaign',rss(),flush=True)
    for i,ks in enumerate(([],['odei','yova'],['odei','yova','trevelle','terfein','vaskar'],['odei','yova','trevelle','terfein','vaskar'])):
      sg=i==3
      pg.evaluate("""(([sg,ks])=>{started=false;['scene','cdlg','camp'].forEach(i=>$(i).style.display='none');const T=['Archers','Horse archers','Crossbowmen','Spearmen','Swordsmen','Pikemen','Axemen','Heavy cavalry','Light cavalry','Spearmen'];const mk=()=>T.map(t=>U(t));const A=mk(),B=mk();ks.forEach((k,j)=>{mk().slice(j,j+6).forEach(u=>{u.ban=k;A.push(u);});});B.push(...mk(),...mk());CB={mine:{u:A},foe:{u:B},done:()=>{}};launchBattle(sg?{land:'arden_fields',siege:true,city:'aurenhall',A,B,enemy:'Ormana',winter:false,wx:'rain'}:{land:'arden_fields',map:'odei_open',siege:false,A,B,enemy:'Ormana',winter:false,wx:'rain'});})(%s);0"""%__import__('json').dumps([sg,ks]));pg.wait_for_timeout(6000)
      pg.evaluate("if(DEPLOY)endDeploy();0");pg.wait_for_timeout(9000);print('SIEGE' if sg else 'field','allies',len(ks),'units',pg.evaluate("units.length+' men '+men.length"),mb(pg),'rss',rss(),flush=True)
    print(errs[:3]);b.close()
