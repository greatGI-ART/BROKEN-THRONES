from sgsim import *
import re
src=open('/home/claude/game.html',encoding='utf-8').read()
X=[];
for m in re.finditer(r"[ ,{]t:'((?:[^'\\\n]|\\.)*)',x:'((?:[^'\\\n]|\\.)*)'((?:\+(?:\([^\n]{0,700}?\)|'(?:[^'\\\n]|\\.)*'))*)",src):
    # every branch joined together: longer than anything the game can show
    x=m[2]+''.join(re.findall(r"'((?:[^'\\]|\\.)*)'",m[3])) if m[3] else m[2];X.append((m[1],x.replace('\\n','\n').replace("\\'","'")))
print('scenes',len(X),'longest',sorted(len(x) for _,x in X)[-3:])
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in ((640,320),(640,360),(760,360),(800,360),(915,412),(820,300),(1280,800)):
        pg=b.new_page(viewport={'width':w,'height':h});pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500)
        r=pg.evaluate("""async X=>{let bad=[],multi=0,small=1;for(const [t,x] of X){let done=0;playScenes([{t,x,bg:'dirt'}],()=>done=1);let all='',n=0;while(!done&&n<12){n++;const q=$('sbox').getBoundingClientRect(),z=$('sskip').getBoundingClientRect(),y=$('stitle').getBoundingClientRect();if(q.top<4||q.bottom>innerHeight||$('stext').scrollWidth>$('stext').clientWidth+1)bad.push(t+' '+Math.round(q.top));all+=$('stext').textContent+' ';SCN.next();}
          if(n>1)multi++;const N=s=>s.replace(/\\s+/g,'');if(N(all)!==N(x))bad.push('LOST '+t);}return [bad.slice(0,6),bad.length,'more than one page: '+multi]}""",X)
        print(w,h,r,errs[:2])
        if (w,h)==(800,360):
            pg.evaluate("ts=>{playScenes(ts.map(([t,x])=>({t,x,img:'te_mask',bg:'dirt'})),()=>{});0}",sorted(X,key=lambda q:-len(q[1]))[3:4]);pg.wait_for_timeout(1800);pg.screenshot(path='/tmp/w0.png');pg.evaluate("$('scene').style.display='none';toast('Your men at Thornwood have eaten the last of their bread and Ormana holds every road around the city, my king.');0");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/w1.png')
        pg.close()
    b.close()
