# random battles looking for errors, broken numbers, stuck men and battles that never end
import sys,json,random,time
from sgsim import *
seed=int(sys.argv[1]);dur=float(sys.argv[2]);R=random.Random(seed)
MAPS=['arden_ford','arden_fields','terfein_pass','terfein_stream','odei_open','odei_kurgans','trevelle_ridge','trevelle_glen','yova_fen','yova_wood','ormana_beach','ormana_head']
CITY=['aurenhall','yovard','aldmoor','hollin','varda','farwood','maskhold','calder']
NAT=['odei','yova','trevelle','terfein','vaskar']
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);T=pg.evaluate("Object.keys(UT)");t0=time.time();n=0;bad={}
    pg.evaluate("window.__e={};const E0=errLog;errLog=m=>{const k=String(m).slice(0,220);__e[k]=(__e[k]||0)+1;};0")
    while time.time()-t0<dur:
        n+=1;sg=R.random()<.55;d=R.random()<.4;wx=R.choice(['clear','rain','fog','snow']);c=R.choice(CITY)
        mk=lambda k,al:[[R.choice(T),R.choice(NAT) if al and R.random()<.5 else None] for _ in range(k)]
        A=mk(R.randint(2,10),0)+mk(R.choice([0,0,5,10,20]),1);B=mk(R.randint(2,10),0)+mk(R.choice([0,0,5,10]),0)
        cfg=dict(sg=sg,d=d,wx=wx,win=wx=='snow',c=c,m=R.choice(MAPS),A=A,B=B,en=R.choice(['Bran','Ormana','Trevelle','Yova','Odei','Vaskar','Terfein']))
        try:
            pg.evaluate("""(o=>{started=false;['scene','cdlg','camp','end'].forEach(i=>$(i).style.display='none');const f=L=>L.map(([t,k])=>{const u=U(t);if(k)u.ban=k;return u;});const A=f(o.A),B=f(o.B);CB={mine:{u:A},foe:{u:B},done:()=>{}};launchBattle(o.sg?{land:'arden_fields',siege:true,defend:o.d,city:o.c,A,B,enemy:o.en,winter:o.win,wx:o.wx}:{land:o.m,map:o.m,siege:false,A,B,enemy:o.en,winter:o.win,wx:o.wx});})(%s);0"""%json.dumps(cfg))
            for _ in range(40):
                pg.wait_for_timeout(200)
                if pg.evaluate("started&&units.length>0"):break
            r=pg.evaluate("""(()=>{paused=true;const o_sg=MODE==='siege'&&SG.def===1;const bad=[],E=[];const add=k=>{if(!bad.includes(k))bad.push(k);};try{if(DEPLOY)endDeploy();}catch(e){add('deploy: '+String(e.stack).slice(0,200));}const t0=performance.now();let i=0;const old=new Map();
             for(;i<30*60*14&&!over&&performance.now()-t0<22000;i++){
              if(i%240===0){const M=units.filter(u=>!u.side&&!u.gone&&!u.rout&&u.cls!=='siege'),F=units.filter(u=>u.side&&!u.gone&&!u.rout);for(const u of M)if(F.length&&Math.random()<.7){const e=F.slice().sort((a,b)=>dist(a.cx,a.cy,u.cx,u.cy)-dist(b.cx,b.cy,u.cx,u.cy))[0];try{order(u,e.cx,e.cy,'attack',e);}catch(x){add('order: '+String(x.stack).slice(0,200));}}
               for(const u of units){if(u.gone)continue;if(o_sg&&!u.side&&!u.rout&&u.cls!=='siege'&&u.order==='attack'&&u.path.short&&!u.alive.some(m=>m.fight)&&!u.ladder){u.__st=(u.__st||0)+1;if(u.__st===8)add('stands at the wall: '+u.cls);}else u.__st=0;if(!isFinite(u.cx)||!isFinite(u.cy))add('no position: '+u.type);for(const m of u.men)if(m.alive&&(!isFinite(m.x)||!isFinite(m.y))){add('man without position: '+u.type);break;}else if(m.alive&&!u.rout&&!m.esc&&(m.x<-2||m.y<-2||m.x>MW+2||m.y>MH+2)){add('man off the field: '+u.type);break;}}
               // draw every unit close up and far away
               for(const z of [2.4,9,20])for(const u of [units[i/240%units.length|0]])if(u&&!u.gone){cam.x=u.cx;cam.y=u.cy;cam.z=z;sel=new Set([u]);try{render();}catch(e){add('draw: '+String(e.stack).slice(0,220));}}}
              try{step(1/30);}catch(e){add('step: '+String(e.stack).slice(0,220));if(bad.length>6)break;}}
             return {t:time|0,over,steps:i,bad,left:[0,1].map(s=>units.filter(u=>u.side===s&&!u.gone&&!u.rout&&u.cls!=='siege').length)};})()""")
            if r['bad']:
                for q in r['bad']:bad.setdefault(q,[0,cfg['wx'],'siege' if sg else 'field',cfg['c'] if sg else cfg['m']]);bad[q][0]+=1
            if not r['over'] and r['t']>800:bad.setdefault('no end after %d min, %s %s'%(r['t']//60,'siege'+(' defend' if d else '') if sg else 'field','walls' if sg else ''),[0,[]]);k='no end after %d min, %s %s'%(r['t']//60,'siege'+(' defend' if d else '') if sg else 'field','walls' if sg else '');bad[k][0]+=1;bad[k][1]=(bad[k][1] if isinstance(bad[k][1],list) else [])+[[c if sg else cfg['m'],r['left']]]
        except Exception as e:bad.setdefault('crash '+str(e)[:260],[0,sg,c,wx]);bad['crash '+str(e)[:260]][0]+=1
    print('battles',n);[print(v,k) for k,v in sorted(bad.items(),key=lambda q:-q[1][0])];print('log',pg.evaluate("__e"));print('page',errs[:5]);b.close()
