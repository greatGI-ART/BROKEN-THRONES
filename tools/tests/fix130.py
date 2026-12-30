s=open('/home/claude/game.129.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("{id:'kb_veterans',img:'ev_deserter',","{id:'kb_veterans',img:'veterans',")
R("'Forty old soldiers wait in the yard, some on crutches, some with one arm. They fought in your father’s wars and were promised pensions that were never paid. Now they ask you to keep his word.'","'Four old soldiers stand before you in the hall, speaking for forty more who wait outside. They fought in your father’s wars and were promised pensions that were never paid. The eldest holds out a letter with your father’s seal on it, and asks you to keep his word.'")
R("Old men who have not cheered in years cheer your name in the yard.","Outside, old men who have not cheered in years cheer your name.")
R("The old soldiers waited in your yard for three days and then went home.","The old soldiers waited outside your hall for three days and then went home.")
R('const INTROIMG={','const INTROIMG={"veterans":"art/veterans.webp",');R('const ARTB={','const ARTB={"veterans":130,')
R("img:'veterans',when","img:'veterans',cam:[.5,.3,1.02,.47,1,1.1],when")
R("fx:['dust'],cam:[.5,.5,1.06,.5,.48,1.14],t:e.t,x:e.x(),bg:'dirt',tint:'rgba(10,5,0,.4)'}]);\n const v=await cDlg(e.t,'What will you do","fx:['dust'],cam:e.cam||[.5,.5,1.06,.5,.48,1.14],t:e.t,x:e.x(),bg:'dirt',tint:e.cam?'rgba(10,5,0,.12)':'rgba(10,5,0,.4)'}]);\n const v=await cDlg(e.t,'What will you do")
R("t:e.t,x:e.x(),bg:'dirt',tint:e.cam","hold:e.cam?2.2:0,t:e.t,x:e.x(),bg:'dirt',tint:e.cam")
# a scene may show its picture alone for a moment before the words come in
R("const b=$('sbox');b.classList.remove('in');void b.offsetWidth;b.classList.add('in');$('stitle').textContent=q.t;","const b=$('sbox');b.classList.remove('in');void b.offsetWidth;b.style.animationDelay=q.hold?q.hold+'s':'';b.style.animationFillMode=q.hold?'backwards':'';$('stint').style.transition='none';$('stint').style.opacity=q.hold?0:1;if(q.hold)setTimeout(()=>{$('stint').style.transition='opacity .9s';$('stint').style.opacity=1;},q.hold*1000);b.classList.add('in');$('stitle').textContent=q.t;")
R("pg++;const b=$('sbox');","pg++;const b=$('sbox');b.style.animationDelay='';")
R("['img','fx','cam','bg','tint','hall']","['img','fx','cam','bg','tint','hall','hold']")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
