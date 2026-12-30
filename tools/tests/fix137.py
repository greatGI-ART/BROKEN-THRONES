s=open('/home/claude/game.136.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# Caelan's death: with Holm beside him, or alone once Holm has turned on him. Losing every land keeps the empty field
a=s.index(" await sceneHere([{img:'defeat',fx:['dust','embers']");b=s.index("}]);",a)+4
old=s[a:b]
assert "why==='lands'" in old and "“" not in old
s=s[:a]+""" const bet=!!(CS.p2&&(CS.p2.holmR||CS.p2.holm));
 await sceneHere([why==='lands'?{img:'defeat',fx:['dust','embers'],cam:[.5,.5,1.12,.5,.52,1.0],t:'Defeat',x:'Your last army is gone and your lands are taken. Arden’s banner lies in the mud among your dead.\\n\\nAfter the battle, your body is found among them. Caelan, the youngest son of King Halvard, is dead, and the dream of a new Arden dies with him.',bg:'dirt',tint:'rgba(20,0,0,.55)'}:
  bet?{img:'caelanrain',hold:2.5,cam:[.62,.5,1.16,.5,.5,1.02],t:'No one comes',x:'Your army is broken. You die alone in the rain, and no one comes for you. Caelan of Arden is dead, and the dream of a new Arden dies with him.',bg:'dirt',tint:'rgba(10,8,8,.12)'}:
  {img:'caelanfallen',hold:2.5,fx:['dust'],cam:[.5,.56,1.18,.5,.5,1.02],t:'Caelan falls',x:'Your army is broken. Holm finds you among the dead and holds your hand until it is cold. Caelan, the youngest son of King Halvard, is dead, and the dream of a new Arden dies with him.',bg:'dirt',tint:'rgba(20,5,0,.12)'}]);"""+s[b:]
# Ormana keeps the mainland: the Iron Mask before the kneeling city, then Caelan taken over the sea
R("CS.done=1;cSave();await p2Scene([{img:'rising',fx:['embers'],cam:[.5,.5,1.05,.5,.5,1.15],t:'Black sails over Ethrann'","CS.done=1;CS.lost=1;cSave();await p2Scene([{img:'ormwins',hold:2.5,fx:['embers'],cam:[.5,.42,1.16,.5,.5,1.02],t:'Black sails over Ethrann'")
R("and Arden kneels to the Iron Mask.',bg:'sand',tint:'rgba(0,0,0,.6)'}]);","and Arden kneels to the Iron Mask.',bg:'sand',tint:'rgba(0,0,0,.12)'},{img:'taken',hold:2.5,cam:[.42,.42,1.2,.5,.5,1.02],t:'Carried off by Ormana',x:'You are chained by the neck in a line of slaves and led to the black ships. No one asks your name. Caelan of Arden is never seen again.',bg:'sand',tint:'rgba(0,0,0,.12)'}]);")
R("if(o.done===9)achGive('dead');","if(o.done===9||o.lost)achGive('dead');")
import os
rain=os.path.exists('/home/claude/broken-thrones/www/art/caelanrain.webp')
R('"ormwins":"art/ormwins.webp"','"ormwins":"art/ormwins.webp","caelanfallen":"art/caelanfallen.webp","taken":"art/taken.webp"'+(',"caelanrain":"art/caelanrain.webp"' if rain else ''))
R('"ormwins":52','"ormwins":137,"caelanfallen":137,"taken":137'+(',"caelanrain":137' if rain else ''))
R("knife:'k_lamentpe',ormwins:'k_defeat'};","knife:'k_lamentpe',ormwins:'k_defeat',caelanfallen:'k_lamentpe',caelanrain:'k_lamentpe'};")
if not rain:s=s.replace("bet?{img:'caelanrain'","bet?{img:'defeat'")
print('rain picture:',rain)
open('/home/claude/game.html','w',encoding='utf-8').write(s)
