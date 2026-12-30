s=open('/home/claude/game.127.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R('const INTROIMG={','const INTROIMG={"betrothal":"art/betrothal.webp",')
R('const ARTB={','const ARTB={"betrothal":128,')
R("const SCALIAS={betrothal:'wedding',","const SCALIAS={")
R(" betroth_y wedding onebanner"," betroth_y betrothal onebanner");R(" kingeth wed_yrsa"," kingeth wedding wed_yrsa")
# betrothals already found move from the wedding picture to their own
R("catch(e){SEEN={};}}return SEEN;","catch(e){SEEN={};}const W=SEEN.wedding,B=W&&W.filter(z=>z.t==='A royal betrothal');if(B&&B.length){SEEN.betrothal=B;SEEN.wedding=W.filter(z=>!B.includes(z));if(!SEEN.wedding.length)delete SEEN.wedding;}}return SEEN;")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
