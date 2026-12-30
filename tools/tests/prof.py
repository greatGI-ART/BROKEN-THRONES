# which functions take the time in a big siege: drawing at middle zoom, and the slowest steps
import sys,collections
from sgsim import *
F=sys.argv[1] if len(sys.argv)>1 else ''
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.set_viewport_size({'width':800,'height':360});cd=pg.context.new_cdp_session(pg)
    pg.evaluate("""(()=>{started=false;['scene','cdlg','camp','end'].forEach(i=>$(i).style.display='none');const T=['Archers','Horse archers','Crossbowmen','Spearmen','Swordsmen','Pikemen','Axemen','Heavy cavalry','Light cavalry','Spearmen'],mk=()=>T.map(t=>U(t));const A=mk(),B=mk();for(const k of ['odei','yova'])mk().forEach(u=>{u.ban=k;A.push(u);});B.push(...mk(),...mk());CB={mine:{u:A},foe:{u:B},done:()=>{}};launchBattle({land:'arden_fields',siege:true,city:'aurenhall',A,B,enemy:'Bran',winter:false,wx:'rain'});})();0""");pg.wait_for_timeout(4000)
    pg.evaluate("paused=true;if(DEPLOY)endDeploy();window.go=()=>units.filter(u=>!u.side).forEach(u=>{const F=units.filter(q=>q.side&&!q.gone);const e=F[Math.random()*F.length|0];if(e)order(u,e.cx,e.cy,'attack',e);});go();for(let i=0;i<360;i++)step(1/30);0")
    cd.send('Profiler.enable');cd.send('Profiler.setSamplingInterval',{'interval':200})
    def prof(js,tag):
        cd.send('Profiler.start');r=pg.evaluate(js);P=cd.send('Profiler.stop')['profile'];N={n['id']:n for n in P['nodes']};par={}
        for n in P['nodes']:
            for c in n.get('children',[]):par[c]=n['id']
        S=collections.Counter();T=collections.Counter()
        for s,d in zip(P['samples'],P['timeDeltas']):
            seen=set();n=s;first=1
            while n is not None:
                k=N[n]['callFrame']['functionName'] or '(anon:%d)'%N[n]['callFrame']['lineNumber']
                if first:S[k]+=d;first=0
                if k not in seen:T[k]+=d;seen.add(k)
                n=par.get(n)
        print('##',tag,r);print('  self',[(k,round(v/1000)) for k,v in S.most_common(16)]);print('  total',[(k,round(v/1000)) for k,v in T.most_common(28)],flush=True)
    for nm,z,x,y in (('mid whole city',5,330,150),('walls',9,270,150),('near',16,250,150)):
        prof("(()=>{cam.z=%f;cam.x=%d;cam.y=%d;clampCam();const L=[];for(let i=0;i<60;i++){const a=performance.now();render();ctx.getImageData(0,0,1,1);L.push(performance.now()-a);}L.sort((a,b)=>a-b);return [L[30],L[58]].map(x=>+x.toFixed(1));})()"%(z,x,y),'draw '+nm)
    prof("(()=>{const L=[];for(let i=0;i<1500;i++){if(i%240===0)go();const a=performance.now();step(1/30);L.push([+(performance.now()-a).toFixed(1),i]);}L.sort((a,b)=>b[0]-a[0]);return JSON.stringify([L[750][0],L.slice(0,14)]);})()",'steps')
    b.close()
