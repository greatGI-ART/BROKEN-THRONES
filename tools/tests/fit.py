import sys
from sgsim import *
W=[(800,360),(760,336),(712,320),(640,300)]
JS="""(()=>{const o=[];const W=innerWidth,H=innerHeight;const vis=e=>{for(let q=e;q&&q!==document.body;q=q.parentElement){const c=getComputedStyle(q);if(c.display==='none'||c.visibility==='hidden'||+c.opacity===0||c.pointerEvents==='none')return false;}return true;};
document.querySelectorAll('button,select,input').forEach(e=>{if(!vis(e))return;const r=e.getBoundingClientRect();if(!r.width)return;
 let sc=null,L=0,T=0,R=W,B=H;for(let q=e.parentElement;q&&q!==document.body;q=q.parentElement){const c=getComputedStyle(q);if(/auto|scroll/.test(c.overflowX+c.overflowY)&&(q.scrollWidth>q.clientWidth+1||q.scrollHeight>q.clientHeight+1)){sc=q.id||q.className;}
  if(c.overflowX!=='visible'||c.overflowY!=='visible'){const z=q.getBoundingClientRect();L=Math.max(L,z.left);T=Math.max(T,z.top);R=Math.min(R,z.right);B=Math.min(B,z.bottom);}}
 if(r.left<L-1||r.top<T-1||r.right>R+1||r.bottom>B+1)o.push((e.id||e.className||'')+':'+(e.innerText||'').slice(0,18).replace(/\\n/g,' ')+(sc?' [scrolls '+sc+']':' [CUT]'));
 else{const x=(r.left+r.right)/2,y=(r.top+r.bottom)/2,h=document.elementFromPoint(x,y);if(h&&h!==e&&!e.contains(h)&&!h.contains(e))o.push((e.id||'')+':'+(e.innerText||'').slice(0,18)+' [UNDER '+(h.id||h.className||h.tagName)+']');}});return o;})()"""
with sync_playwright() as p:
    errs=[]
    for w,h in W:
        b,pg=boot(p,errs);pg.set_viewport_size({'width':w,'height':h});pg.wait_for_timeout(300)
        def rep(n):
            pg.wait_for_timeout(500);print(w,h,n,pg.evaluate(JS));pg.screenshot(path='/tmp/fit_%d_%s.png'%(w,n))
        pg.evaluate("cDlg0=cDlg;0")
        pg.evaluate("cRender();cPanel();0");rep('map')
        pg.evaluate("CSEL=CS.armies.find(z=>z.o==='caelan').id;cPanel();cRender();0");rep('army')
        for n,f in (('recruit','cRecruit'),('diplo','cDiplo'),('menu','openBMenu')):
            try: pg.evaluate("(()=>{try{%s();}catch(e){return ''+e}return 0})()"%f)
            except Exception as e: print(str(e)[:100])
            rep(n);pg.evaluate("$('cdlg').style.display='none';0")
        pg.evaluate("""(()=>{document.querySelectorAll('#bmenu').forEach(e=>e.style.display='none');started=false;const T=['Archers','Crossbowmen','Spearmen','Swordsmen','Pikemen','Heavy cavalry','Axemen','Archers'];const A=T.map(t=>U(t)),B=[U('Swordsmen')];CB={mine:{u:A},foe:{u:B},done:()=>{}};launchBattle({land:'arden_fields',map:'odei_open',siege:false,A,B,enemy:'Bran',winter:false,wx:'clear'});})();0""");pg.wait_for_timeout(900);rep('deploy')
        pg.evaluate("if(DEPLOY)endDeploy();paused=true;sel=new Set(units.filter(u=>!u.side&&u.rng>0));refreshUI();0");rep('battle')
        b.close()
    print(errs)
