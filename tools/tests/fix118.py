s=open('/home/claude/game.117.html',encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
# the first landing never comes down on top of an army, whoever's it is
R("'icewater'].filter(q=>!CS.armies.some(z=>z.prov===q&&z.o==='caelan'));","'icewater'].filter(q=>!CS.armies.some(z=>z.prov===q));")
# a town with a defending army in it cannot be burned until that army is beaten
R("if(CS.prov[p.id]!=='ormana'||!prev||prev==='ormana'||p.o==='ormana')continue;","if(CS.prov[p.id]!=='ormana'||!prev||prev==='ormana'||p.o==='ormana')continue;\n  if(CS.armies.some(z=>z.prov===p.id&&z.o!=='ormana'&&z.u.length&&(z.o==='caelan'||z.o===prev))){CS.prov[p.id]=prev;P.osk[p.id]=prev;continue;}")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
