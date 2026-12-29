s=open('/home/claude/game.125.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("(P.wedV?'You run through the kitchens of your own castle with a sword in your hand, and Yrsa runs beside you. She has a long sword of her own, taken from the first man who came through your door.':'The king of Ethrann runs through the kitchens of his own castle with a sword in his hand.')","'The king of Ethrann runs through the kitchens of his own castle with a sword in his hand.'")
R("(P.wed?' Queen Maren stands at his side. The wedding is set for midsummer.':P.wedV?' Yrsa of Vaskar stands at his side in her furs, with her spear in her hand. Nobody has dared to ask her to put it down.':'')","(P.wed?' His wedding to Queen Maren is set for midsummer.':P.wedV?' His wedding to Yrsa of Vaskar is set for midsummer.':'')")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
