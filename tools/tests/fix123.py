s=open('/home/claude/game.122.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("#cdMore{position:sticky;","""#stext{white-space:pre-line}#toast{white-space:normal;width:max-content;max-width:92vw;box-sizing:border-box;text-align:center}
#advt{max-height:calc(100vh - 230px);min-height:19px;overflow:auto}
@media (max-height:480px){#sbox{left:6%;right:6%;bottom:5%}#stitle{font-size:21px!important;margin-bottom:5px}#stext{font-size:17.5px!important;line-height:1.42!important;max-width:none}#shint{margin-top:7px}
.cdp{max-width:min(720px,92vw)}#cdlg .panel{max-height:94vh;margin:4px;box-sizing:border-box}#end .panel{max-height:94vh;margin:4px;box-sizing:border-box}}
#cdMore{position:sticky;""")
# story writing: as many pages as the screen needs, and time enough to read them
R(" const durOf=q=>Math.min(16,Math.max(5.5,3+q.x.length*.055));\n",""" const readT=t=>Math.max(6.5,4+t.length*.09);
 // cut the words into pages that fit this screen, at the end of a paragraph or a sentence
 const pagesOf=q=>{const b=$('sbox'),e=$('stext'),lim=innerHeight*.76;$('stitle').textContent=q.t;const fits=t=>{e.textContent=t;return b.offsetHeight<=lim;};
  if(fits(q.x))return [q.x];const bits=q.x.split(/(\\n\\n)/).reduce((A,p)=>{if(p==='\\n\\n')A.push(p);else A.push(...(p.match(/[^.!?]*(?:[.!?]+[”’"]*\\s*|$)/g)||[p]).filter(Boolean));return A;},[]);
  const out=[];let c='';for(const t of bits){if(c.trim()&&!fits((c+t).trim())){out.push(c.trim());c='';}c+=t;}if(c.trim())out.push(c.trim());return out;};
 let pages=[],pg=0;
""")
R("cur={q,t0:performance.now(),D:durOf(q),P:","pages=pagesOf(q);pg=0;cur={q,t0:performance.now(),D:pages.reduce((n,t)=>n+readT(t),0),P:")
R("$('stitle').textContent=q.t;$('stext').textContent=q.x;if(i===0)sceneMus(q);","$('stitle').textContent=q.t;$('stext').textContent=pages[0];if(i===0)sceneMus(q);")
R("me.t0=performance.now();timer=setTimeout(show,me.D*1000);};go();};","me.t0=performance.now();timer=setTimeout(turn,readT(pages[pg])*1000);};go();};\n const turn=()=>{if(pg+1>=pages.length){show();return;}clearTimeout(timer);pg++;const b=$('sbox');b.classList.remove('in');void b.offsetWidth;b.classList.add('in');$('stext').textContent=pages[pg];timer=setTimeout(turn,readT(pages[pg])*1000);};")
R("SCN={next:show};\n sc.onclick=e=>{if(e.target.id==='sskip')return;buzz();show();};","SCN={next:()=>turn()};\n sc.onclick=e=>{if(e.target.id==='sskip')return;buzz();turn();};")
# short notices stay up longer when they are long
R("toastT=setTimeout(()=>e.classList.remove('show'),2300);}","toastT=setTimeout(()=>e.classList.remove('show'),Math.max(2300,1200+String(msg).length*65));}")
R("opts.warn?6000:9000","Math.max(opts.warn?6000:9000,3000+String(txt).length*80)")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
