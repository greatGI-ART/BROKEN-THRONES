import re
s=open('/home/claude/game.134.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# the brothers' women and sons are gone from the story (owner's decision)
i=s.index(" {id:'varenwoman',");j=s.index(" {id:'rooklord',",i);s=s[:i]+s[j:]
R("if(CS.bros.varen==='dead')CS.varenT=CS.turn;","")
i=s.index(" if(CS.varenSons)L.push(");j=s.index("\n",s.index(" if(CS.branSons)L.push(",i))+1;s=s[:i]+s[j:]
R("branSons:CS.branSons||null,varenSons:CS.varenSons||null,","")
R("'varenwoman','eve'","'eve'");R(",'isoldesons','varensons'","")
R('"dl_widow":"art/dl_widow.webp",','');R('"dl_widow":73,','');R("dl_widow:'natfall_trevelle',","")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
