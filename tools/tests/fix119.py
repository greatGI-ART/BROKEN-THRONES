s=open('/home/claude/game.118.html',encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
# riders see the danger sooner, ride further, and can do it ten times
R("  if((u.skN||0)>=SKMAX||(u.path.length&&u.order==='move'))continue;\n  let th=null,bd=18;","  const hs=u.cls==='cav',go=hs?42:22;if((u.skN||0)>=(hs?10:SKMAX)||(u.path.length&&u.order==='move'))continue;\n  let th=null,bd=hs?30:18;")
R("for(const da of [0,.6,-.6,1.2,-1.2]){const a=a0+da,bx=u.cx+Math.cos(a)*22,by=u.cy+Math.sin(a)*22;","for(const da of hs?[0,.5,-.5,1,-1,1.5,-1.5,1.9,-1.9]:[0,.6,-.6,1.2,-1.2]){const a=a0+da,bx=u.cx+Math.cos(a)*go,by=u.cy+Math.sin(a)*go;")
R("toast(h?'They will step back when enemy foot soldiers come close.'","toast(h?(L.every(u=>u.cls==='cav')?'They will ride back when any enemy comes close.':'They will step back when enemy foot soldiers come close.')")
R("They can do this five times in a battle. They cannot outrun horsemen.","They can do this five times in a battle. They cannot outrun horsemen. Horse archers ride back further, from any enemy, up to ten times.")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
