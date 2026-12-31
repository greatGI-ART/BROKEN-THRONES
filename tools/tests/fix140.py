s=open('/home/claude/game.139.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# a scene that has a song of its own always starts it, however soon it follows the last one
R("if(MUS.res&&String(MUS.res).startsWith('f:')&&MUS.runUntil&&now<MUS.runUntil){MUS.runUntil=0;return;}const id=q.run||runId(q),f=RUNMUS[id]||SEQMUS[id]||SCMUS[id]||RUNMUS._default;","const id=q.run||runId(q),own=RUNMUS[id]||SEQMUS[id]||SCMUS[id],f=own||RUNMUS._default;if(MUS.res&&String(MUS.res).startsWith('f:')&&MUS.runUntil&&now<MUS.runUntil&&(!own||MUS.res==='f:'+own)){MUS.runUntil=0;return;}MUS.runUntil=0;")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
