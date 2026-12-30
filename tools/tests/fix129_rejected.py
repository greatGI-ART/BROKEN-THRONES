s=open('/home/claude/game.128.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("for(const [k,v] of Object.entries(MAPART.fig)){ld(v.a,im=>ARTI[k]=im);ld(v.m,im=>ARTI[k+'_m']=im);}","")
# the soldiers on the campaign map: opened when the map needs them, put away when a battle starts
R("function fig(o,k){","""let FIGV=0,FIGMISS=0,FIGHIDE=1,FIGH0=0,FIGW={};
function figReq(k){const now=performance.now(),W=FIGW[k];if(W&&(W.on||now-W.t<700))return;const v=MAPART.fig[k];if(!v)return;const tok=FIGV,w=FIGW[k]={on:1,t:now},a=new Image(),m=new Image();let n=0;
 const ok=()=>{if(++n<2||tok!==FIGV)return;delete FIGW[k];ARTI[k]=a;ARTI[k+'_m']=m;},bad=()=>{w.on=0;w.t=performance.now();};a.onload=m.onload=ok;a.onerror=m.onerror=bad;a.src=v.a;m.src=v.m;}
function figDrop(){FIGV++;FIGW={};for(const k in MAPART.fig)for(const q of [k,k+'_m'])if(ARTI[q]){ARTI[q].onload=ARTI[q].onerror=null;ARTI[q].src='';delete ARTI[q];}FIGHIDE=1;FIGH0=0;const c=$('cmap');if(c)c.style.opacity=0;}
// the map stays dark until its armies are drawn, 2.5 seconds at the very most
function figShow(){const c=$('cmap');if(!FIGHIDE)return;const now=performance.now();if(!FIGH0){FIGH0=now;c.style.opacity=0;}if(!FIGMISS||now-FIGH0>2500){FIGHIDE=0;c.style.opacity=1;}}
function fig(o,k){""")
R(" if(FIGT<=0)return null;FIGT--;const I=MAPART.fig[k],im=ARTI[k],mk=ARTI[k+'_m'];if(!im||!mk)return null;"," const I=MAPART.fig[k],im=ARTI[k],mk=ARTI[k+'_m'];if(!im||!mk){FIGMISS=1;figReq(k);return null;}if(FIGT<=0){FIGMISS=1;return null;}FIGT--;")
R("FIGT=2;const NAMES","FIGT=2;FIGMISS=0;const NAMES")
R("return;}cDraw(performance.now()/1000);}","return;}cDraw(performance.now()/1000);figShow();}")
R("window.launchBattle=o=>{campFree();sprFree();","window.launchBattle=o=>{campFree();figDrop();sprFree();")
R("#stext{white-space:pre-line}","#cmap{transition:opacity .2s}#stext{white-space:pre-line}")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
