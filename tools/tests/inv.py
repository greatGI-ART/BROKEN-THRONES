from sgsim import *
import sys,random
files=sys.argv[1] if len(sys.argv)>1 else 'game.html'
CIT=sys.argv[2].split(',') if len(sys.argv)>2 else list(LAND)
modes=sys.argv[3] if len(sys.argv)>3 else 'da'
seed=int(sys.argv[4]) if len(sys.argv)>4 else 1
INV="""window.BAD={};window.EX=[];window.rec=(k,m)=>{BAD[k]=(BAD[k]||0)+1;if(BAD[k]<3)EX.push(k+' t'+(time|0)+' s'+m.u.side+' '+m.u.type+' '+m.x.toFixed(1)+','+m.y.toFixed(1)+' ord '+m.u.order+' wall '+m.u.onWall+' lad '+(m.u.ladder&&m.u.ladder.state)+' rout '+m.u.rout);};
window.inv=()=>{for(const m of men){if(!m.alive||m.esc||m.gl||m.x<0)continue;const u=m.u,t=tAt(m.x,m.y),d=u.side===SG.def;if(m.onWall&&!onWallCell(t)&&!SG.cor[ci(m.x,m.y)])rec('on wall flag, off the wall',m);if(!m.onWall&&(t===8))rec('ground man inside wall',m);if(t===10)rec('in a house',m);
 if(d&&!m.onWall&&zone(m.x,m.y)===0&&!ringOpen(0)&&u.rout&&!u.flo&&time-u.routT>30)rec('defender fled outside',m);if(u.onWall&&!m.onWall)rec('left below',m);if(!u.onWall&&m.onWall&&!u.ladder)rec('orphan on wall',m);
 const ds=dist(m.x,m.y,m.sx,m.sy);if(!u.rout&&!m.fight&&!u.path.length&&ds>5&&m.spd<.4){m.Q=(m.Q||0)+1;if(m.Q===12)rec('stuck away from unit',m);}else m.Q=0;
 if(u.rout&&!d&&m.spd<.2){m.Z=(m.Z||0)+1;if(m.Z===20)rec('fleeing but stuck',m);}else m.Z=0;}
 for(const u of units)if(!u.gone&&!u.rout&&u.path.length&&u.fightN===0&&!u.alive.some(m=>m.gl)){const k=(u.cx|0)+','+(u.cy|0);if(u._k===k){u._n=(u._n||0)+1;if(u._n===15)rec('unit ordered to move but not moving',u.alive[0]);}else{u._k=k;u._n=0;}}else u._n=0;};
let sd=1;window.rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};window.seed=x=>{sd=x*7919+1;};
window.rbot=()=>{const A=units.filter(u=>u.side===0&&!u.gone&&!u.rout),F=units.filter(u=>u.side===1&&!u.gone&&!u.rout);if(!A.length||!F.length)return;const n=1+(rnd()*2|0);sel=new Set();for(let i=0;i<n;i++)sel.add(A[rnd()*A.length|0]);const q=rnd();
 if(q<.45){const c=[...sel][0],W=F.filter(f=>upOn(f)>=0);const t=W.length&&rnd()<.6?W[rnd()*W.length|0]:F.slice().sort((a,b)=>dist(a.cx,a.cy,c.cx,c.cy)-dist(b.cx,b.cy,c.cx,c.cy))[0];attackOrder(t);}
 else if(q<.7){const r=SG.rings[rnd()*SG.rings.length|0],w=ringAt(r,r.gates[0].s+(rnd()-.5)*90);moveOrder(w.x,w.y);}
 else{const r=SG.rings[0];moveOrder(r.cx+(rnd()-.5)*200,r.cy+(rnd()-.5)*160);}};if(typeof upOn==='undefined')window.upOn=t=>t.onWall?t.wr:-1;0"""
AT=["General's guard",'Swordsmen','Spearmen','Pikemen','Axemen','Swordsmen','Archers','Crossbowmen','Heavy cavalry','Light cavalry','Spearmen','Archers']
DF=["General's guard",'Archers','Archers','Spearmen','Swordsmen','Spearmen','Crossbowmen','Heavy cavalry','Axemen']
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate(BOT);pg.evaluate(INV)
    for city in CIT:
        for md in modes:
            d=md=='d';start(pg,city,DF if d else AT,AT if d else DF,d,0);pg.evaluate("BAD={};EX=[];seed(%d);LADDERS=true;0"%seed);pg.evaluate("inv()")
            shot(pg,'sgx/%s_%s0.jpg'%(city,md),city+(' defended' if d else ' attacked')+' start')
            r=pg.evaluate("""(T=>{const t0=performance.now();let n=0;if(!%s)n=1e9;while(time<T&&!over){const t1=time+1;while(time<t1&&!over)step(.05);inv();%s;if((time|0)%%7===0)rbot();if(performance.now()-t0>100000)break;}return [time|0,over,performance.now()-t0|0];})(420)"""%('true','' if d else 'bot()'))
            print('==',city,'DEF' if d else 'ATT',r,pg.evaluate("cnt()"),pg.evaluate("ENDS"),pg.evaluate("BAD"));
            for e in pg.evaluate("EX"):print('    ',e)
            sys.stdout.flush()
    print('ERR',errs);b.close()
