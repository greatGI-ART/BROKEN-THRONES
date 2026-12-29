s=open('/home/claude/game.124.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# Holm acted alone: he wanted a king he could steer
R("“It was Holm who gave him words, for the price the two of you had agreed. And you knelt there with your eyes on the ground, as if you were too humble to repeat them. By nightfall, you had paid half the lords of Arden to have heard them too.”","“It was Holm who put your name in his mouth. He asked no one, not even you. A youngest son with no lords behind him would need his marshal for everything, and Holm wanted a king he could steer.”\\n\\n“But you were holding your father’s hand. You knew you had heard nothing. And you kept your eyes on the ground, and let Holm say it.”")
import re
s,n=re.subn(r"// the Seer tells Caelan what he is:[^\n]*","// the Seer tells Caelan what he is: Halvard never said the words. Holm made them up on his own, to have a king he could steer, and Caelan kept silent",s);assert n==1
# Thorne speaks on the beach, right after the search for the mask
L="  {t:voice(),x:'“They will call it luck, my lord. It was never luck. You have become as inevitable as death.”',bg:'dirt',tint:'rgba(20,10,0,.6)'},\n"
R(L,"")
R("  {img:'coronation',fx:['candles','dust'],cam:[.5,.55,1.02,.5,.4,1.18],t:'King of Ethrann',",L.replace('t:voice()',"t:'Lord Edric Thorne'")+"  {img:'coronation',fx:['candles','dust'],cam:[.5,.55,1.02,.5,.4,1.18],t:'King of Ethrann',")
# the statue, for a king who won without the High King's crown (the High King has seen it already)
R("  ...seerEnd(),\n","""  ...seerEnd(),
  ...(P.high?[]:[{img:'kingstatue',fx:['birds'],cam:[.5,.95,1.12,.5,.02,1.02],t:'The statue',x:'Before midsummer, a statue of you stands over Aurenhall, with a garland on its head. Every kingdom in Ethrann was made to send stone for it.',bg:'grass',tint:'rgba(30,20,0,.05)'},
   {img:'kingstatue',fx:['dust'],cam:[.4,.98,1.3,.6,.98,1.2],t:'Those who built it',x:'The hands came to you hungry: refugees from the cities your wars broke, and from the towns Ormana sacked. They were fed, and they were not free to leave. Thousands of them dragged the stone and raised it.\\n\\nWhen it was done, the crowd cheered. Nobody asked who had built it.',bg:'grass',tint:'rgba(30,20,0,.3)'}]),
""")
# Yrsa runs with him, with a sword of her own
R("He bought your palace while you were winning his war.\\n\\nThe king of Ethrann runs through the kitchens of his own castle with a sword in his hand.'","He bought your palace while you were winning his war.\\n\\n'+(P.wedV?'You run through the kitchens of your own castle with a sword in your hand, and Yrsa runs beside you. She has a long sword of her own, taken from the first man who came through your door.':'The king of Ethrann runs through the kitchens of his own castle with a sword in his hand.')")
R("She takes your father’s sword out of your hand, as if it were hers, and sets her back to the door,","She lifts her long sword and sets her back to the door,")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
