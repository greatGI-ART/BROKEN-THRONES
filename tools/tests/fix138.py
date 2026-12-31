s=open('/home/claude/game.137.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("“But you were holding your father’s hand. You knew you had heard nothing. And you kept your eyes on the ground, and let Holm say it.”","“But you were holding your father’s hand, and though you knew Holm lied, you let him go on. Some of the lords stood close enough to know it too. And when he bribed them to hold their tongues, you did not restrain him.”")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
