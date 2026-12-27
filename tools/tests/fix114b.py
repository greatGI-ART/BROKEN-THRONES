p='/home/claude/game.html';s=open(p,encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
R("#cdlg{z-index:40!important}","""#cdlg{z-index:40!important}
/* phones: the unit cards get the whole bottom row, the command buttons sit in a row above them */
@media (max-width:1000px){
#dock{height:54px;padding:3px 5px}#bot{gap:4px;padding-top:3px}
.card{flex:1 1 0;width:auto;min-width:64px;max-width:118px;height:44px;padding:2px 4px;gap:4px}.uic{width:18px;height:24px;padding-top:3px}.uic svg{width:13px;height:13px}
.nm{font-size:9.5px}.sub{font-size:9px}.sub .w{display:none}.sub .hd{color:#ff9d80;font-weight:700}
#cmds{position:absolute;right:5px;bottom:58px;pointer-events:none}#cmds .cmd{pointer-events:auto;width:48px;height:38px;gap:1px;font-size:8px;letter-spacing:0;line-height:1}.cmd svg{width:18px;height:18px}.cmd span{display:inline!important;white-space:nowrap}
#cmds #bDis{width:58px}
#selc{right:auto;left:8px;bottom:62px}
}
@media (max-width:560px){#cmds .cmd{width:38px}#cmds .cmd span{display:none!important}}
@media (max-height:480px){
.cdp{max-width:min(780px,94vw)!important;max-height:94vh!important;margin:4px!important;padding:12px 18px!important;box-sizing:border-box}
.tpanel{display:grid;grid-template-columns:1fr 1fr;gap:7px 10px;width:560px;max-width:94vw;padding:8px 10px;box-sizing:border-box}
.tpanel .tbtn{width:auto!important;min-width:0!important;margin:0!important}.tlogo,.tsub,.tload,#tPic,.tfoot{grid-column:1/-1}.tlogo{font-size:34px!important}.tsub{margin:0 0 6px!important;font-size:16px!important}
}
@media (max-width:1300px){#ctop #cseason{position:absolute;left:6px;top:52px;max-width:70vw;padding:3px 10px;font-size:11.5px;flex:none;background:#15130e!important;border:1px solid var(--ckg)!important;border-radius:3px!important}}
#cdMore{position:sticky;bottom:-13px;margin:6px -8px -6px;padding:3px 0;text-align:center;font:600 12px Cinzel,Georgia,serif;color:#e9cf8c;background:#17140f;border-top:1px solid #7a6136;pointer-events:none}""")
R('<div id="cdF"></div></div></div>','<div id="cdF"></div><div id="cdMore" style="display:none">▼ More below</div></div></div>')
R("u.ammo+(u.hf?' held':' shots'):'')","(u.hf?'<span class=\"hd\">':'')+u.ammo+'<span class=\"w\">'+(u.hf?' held':' shots')+'</span>'+(u.hf?'</span>':''):'')")
R("function bowSel(){","""// nothing may run off a small screen: the bar on the map and the title page shrink until they fit
function fitScreen(){try{
 const t=$('ctop');if(t&&t.offsetParent!==null){const k=innerWidth+t.textContent;if(t.dataset.f!==k){t.dataset.f=k;t.style.zoom='';const r=t.clientWidth/t.scrollWidth;if(r<1){let z=Math.max(.6,Math.floor(r*100)/100);t.style.zoom=z;for(let i=0;i<8&&z>.6&&t.scrollWidth>t.clientWidth+1;i++){z-=.02;t.style.zoom=z;}}}}
 const q=document.querySelector('#title .tpanel');if(q&&q.offsetHeight){const k=innerWidth+'x'+innerHeight+[...q.children].map(e=>e.offsetHeight?1:0).join('');if(q.dataset.f!==k){q.dataset.f=k;q.style.zoom='';const r=innerHeight/(q.offsetHeight+4);if(r<1)q.style.zoom=Math.max(.6,Math.floor(r*100)/100);}}
 const d=$('cdlg'),m=$('cdMore');if(m){let on=false;if(d.style.display!=='none'){const w=d.firstElementChild;on=w.scrollHeight-w.clientHeight-w.scrollTop>24;}const v=on?'':'none';if(m.style.display!==v)m.style.display=v;}
}catch(e){}}
if(typeof window!=='undefined'){setInterval(fitScreen,300);window.addEventListener('resize',()=>setTimeout(fitScreen,60));}
function bowSel(){""")
open(p,'w',encoding='utf-8').write(s)
