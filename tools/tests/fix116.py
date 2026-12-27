s=open('/home/claude/game.115.html',encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
R("{t:'Part 2',x:'Betray","{t:'A king’s choice',x:'Betray")
R("'Part 2':'part2'","'A king’s choice':'part2'")
R("p2Say('Part 2. The five","p2Say('The five")
R("This is where the free part ends, '+lord()+'. Unlock the rest of the war with <b>one payment of '+pr+'</b>.","This is where Part 1 ends, '+lord()+'. Unlock Part 2 with <b>one payment of '+pr+'</b>.")
R("[['Unlock the rest','buy','pri']","[['Unlock Part 2','buy','pri']")
R("The first part of this war is free. Later, one payment unlocks the rest for good.","This is still Part 1, and it is free. Later, one payment unlocks Part 2 for good.")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
