s=open('/home/claude/game.119.html',encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
R("'Archers':['mis','Missile',10,5,'bow',5,2,2,1,8,45,4,0]","'Archers':['mis','Missile',10,5,'bow',5,2,2,1,10,45,4,0]")
R("'Outlaw bowmen':['mis','Missile',10,5,'bow',5,2,2,1,8,45,3,0]","'Outlaw bowmen':['mis','Missile',10,5,'bow',5,2,2,1,10,45,3,0]")
R("'Deepwood Rangers':['mis','Missile',10,5,'bow',6,6,5,2,10,50,9,0]","'Deepwood Rangers':['mis','Missile',10,5,'bow',6,6,5,2,12,50,9,0]")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
