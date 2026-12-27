from sg import *
BOT="""window.bot=function(){const A=units.filter(u=>u.side===0&&!u.gone&&!u.rout),F=units.filter(u=>u.side===1&&!u.gone&&!u.rout);const n=SG.rings.length;let tr=0;while(tr<n&&ringOpen(tr))tr++;if(SG.phase===1&&tr>1)tr=1;const g=tr<n?SG.rings[tr].gates[0]:null;const act=!(SG.phase===1&&tr===1);
 for(const u of A){const z=zone(u.cx,u.cy);if(u.wpn==='ram'){if(g&&act&&u.gate!==g){order(u,g.cx,g.cy,'move');}continue;}
  if(u.wpn==='cat'){if(g&&act&&!u.ctgt){const s=SG.secs.filter(q=>q.ring===tr&&!q.broken).sort((a,b)=>dist(a.cx,a.cy,g.cx,g.cy)-dist(b.cx,b.cy,g.cx,g.cy))[1];if(s)order(u,s.cx,s.cy,'move');}continue;}
  if(u.ladder||u.order==='gate')continue;
  if(u.onWall){const w=F.find(f=>f.onWall&&f.wr===u.wr&&dist(f.cx,f.cy,u.cx,u.cy)<60);if(w){if(u.tgt!==w)order(u,w.cx,w.cy,'attack',w);}else if(u.fightN===0){const r=SG.rings[u.wr],q=ringS(r,u.cx,u.cy),dl=dist(q.x,q.y,r.cx,r.cy)||1;order(u,q.x+(r.cx-q.x)/dl*17,q.y+(r.cy-q.y)/dl*17,'move');}continue;}
  const t=F.filter(f=>!f.onWall&&zone(f.cx,f.cy)<=Math.max(tr,z)).sort((a,b)=>dist(a.cx,a.cy,u.cx,u.cy)-dist(b.cx,b.cy,u.cx,u.cy))[0];
  if(u.cls==='mis'&&u.ammo>0){const w=F.filter(f=>f.onWall&&f.wr===tr).sort((a,b)=>dist(a.cx,a.cy,u.cx,u.cy)-dist(b.cx,b.cy,u.cx,u.cy))[0]||t;if(w&&u.tgt!==w){if(w.onWall){u.order='attack';u.tgt=w;u.rt=0;}else order(u,w.cx,w.cy,'attack',w);}continue;}
  if((tr>0||z>0)&&t){if(u.tgt!==t||u.order!=='attack')order(u,t.cx,t.cy,'attack',t);continue;}
  if(LADDERS&&g&&act&&u.cls==='inf'&&!u['sent'+tr]&&time>15&&A.filter(q=>q['sent'+tr]).length<4){u['sent'+tr]=1;const w=wallPt(tr,[-26,26,-40,40][A.filter(q=>q['sent'+tr]).length-1]);order(u,w.x,w.y,'move');continue;}
  if((tr>=n||!act)&&dist(u.x,u.y,SG.sq.x,SG.sq.y)>5&&u.order==='idle')order(u,SG.sq.x,SG.sq.y,'move');
 }};window.simrun=function(T,useBot){const t0=performance.now();let nx=0;while(time<T&&!over){step(.05);if(useBot&&time>nx){nx=time+1;bot();}if(performance.now()-t0>25000)break;}return [time|0,over,performance.now()-t0|0];};
 window.cnt=()=>[0,1].map(s=>men.filter(m=>m.alive&&!m.esc&&m.u.side===s&&!m.u.rout).length).join(' v ');0"""
def run(pg,city,A,B,defend=False,phase=0,lad=True,T=900,bot=True,snaps=(),tag=''):
    start(pg,city,A,B,defend,phase);pg.evaluate("window.LADDERS=%s;0"%('true' if lad else 'false'));c0=pg.evaluate("cnt()")
    for s in list(snaps)+[T]:
        while True:
            r=pg.evaluate("simrun(%d,%s)"%(s,'true' if bot else 'false'))
            if r[1] or r[0]>=s:break
        if s!=T:shot(pg,'/tmp/q_%s%s_%d.jpg'%(city,tag,s),'%s %ds'%(city,s))
        if r[1]:break
    print('==',city,tag,'phase',phase,'defend',defend,'start',c0,'end',pg.evaluate("cnt()"),r,pg.evaluate("ENDS"),'cur',pg.evaluate("SG.cur"),'gates',pg.evaluate("SG.gates.map(g=>g.hp|0)"));print('  ',' | '.join(x for x in pg.evaluate("TL") if not 'fleeing' in x)[:1500])
    shot(pg,'/tmp/q_%s%s_end.jpg'%(city,tag),city+' end')
AR=["General's guard",'Swordsmen','Swordsmen','Spearmen','Spearmen','Axemen','Archers','Archers','Heavy cavalry','Heavy cavalry']
GA=["General's guard",'Archers','Archers','Spearmen','Swordsmen','Swordsmen']
