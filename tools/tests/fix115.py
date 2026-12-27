import re
s=open('/home/claude/game.114.html',encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
R("@media (max-width:560px){#cmds .cmd{width:38px}","""/* tablets: the same two rows, at full size */
@media (min-width:1001px) and (max-width:1700px){
#dock{height:69px}#bot{gap:5px}.card{flex:1 1 0;width:auto;min-width:80px;max-width:140px}
#cmds{position:absolute;right:6px;bottom:74px;pointer-events:none}#cmds .cmd{pointer-events:auto;width:56px;height:48px}#cmds #bDis{width:64px}
#selc{right:auto;left:10px;bottom:79px}
}
@media (max-width:1300px){.sub .w{display:none}.sub .hd{color:#ff9d80;font-weight:700}}
#pGo{position:sticky;bottom:-16px;z-index:2;margin:6px -6px 8px;padding:7px 6px;background:#1a1712;border-top:1px solid #7a6136}
@media (max-height:900px){#help .panel{max-width:min(860px,94vw)!important;max-height:92vh!important;margin:4px!important;box-sizing:border-box}}
@media (max-width:560px){#cmds .cmd{width:38px}""")
# custom battle: choices and the Start button first, instructions underneath
i=s.index('  <div id="pick">');j=s.index('</div></div>',s.index('id="bSiege"',i));blk=s[i:j];s=s[:i]+s[j:]
k=s.index('<h2>The Broken Thrones — Battles</h2>')+len('<h2>The Broken Thrones — Battles</h2>');s=s[:k]+'\n'+blk.rstrip()+s[k:]
z0=s.index('<button id="bStart">');e=s.index('</button>',s.index('id="bSiege"',z0))+9;s=s[:z0]+'<div id="pGo">'+s[z0:e]+'</div>'+s[e:]
R("if(t.dataset.f!==k){t.dataset.f=k;t.style.zoom='';const r=t.clientWidth/t.scrollWidth;if(r<1){let z=Math.max(.6,Math.floor(r*100)/100);t.style.zoom=z;for(let i=0;i<8&&z>.6&&t.scrollWidth>t.clientWidth+1;i++){z-=.02;t.style.zoom=z;}}}}","const over=()=>$('cMenu').getBoundingClientRect().right>t.getBoundingClientRect().right-3;if(t.dataset.f!==k||over()){t.dataset.f=k;t.style.zoom='';for(let z=.98;z>=.6&&over();z-=.02)t.style.zoom=z.toFixed(2);}}")
R("const k=innerWidth+'x'+innerHeight+[","const k=innerWidth+'x'+innerHeight+(document.fonts?document.fonts.status:'')+[")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
