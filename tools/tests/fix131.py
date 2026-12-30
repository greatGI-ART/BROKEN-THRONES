s=open('/home/claude/game.130.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("{id:'mother',img:'dl_mother',when:()=>CS.part!==2&&CS.bros.osric==='free'&&CS.turn>=6,","{id:'mother',img:'dl_mother',pri:1,when:()=>CS.part!==2&&CS.bros.osric==='free'&&CS.turn>=3,")
R(" let e=now.find(q=>q.pri);"," let e=now.find(q=>q.id==='mother')||now.find(q=>q.pri);")
# matters that a brother's fall, the crown or the landing would take away come before those that can be heard at any time
R(" if(later.length&&kbList().length<4&&CS.turn>(CS.kbT||0)&&Math.random()<.6)kbAdd(later[(Math.random()*later.length)|0]);}"," const soon=later.filter(q=>KBSOON.includes(q.id)),L=soon.length?soon:later;\n if(L.length&&kbList().length<4&&CS.turn>(CS.kbT||0)&&Math.random()<.6)kbAdd(L[(Math.random()*L.length)|0]);}")
R("async function storyEv(){","const KBSOON=['banner','village','preacher','envoy','confession','spy','ormbargain','refugees','famine'];\nasync function storyEv(){")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
