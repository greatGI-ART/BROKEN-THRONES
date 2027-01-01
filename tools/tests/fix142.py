s=open('game.141.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("// the map holds two armies in a region, no more. A third one moves next door\n","""// the bigger the region, the more armies can stand in it: 2, 3 or 4. One too many moves next door
let REGA=null;
function capOf(pid){const k=PI[pid];if(k==null||!PIX)return 2;if(!REGA){REGA=[];for(let i=0;i<PIX.length;i++){const v=PIX[i];if(v>=0)REGA[v]=(REGA[v]||0)+1;}}const q=REGA[k]||0;return q>=14500?4:q>=9000?3:2;}
const NUMW={2:'two',3:'three',4:'four'};
""")
R("if(S.length<2||foe&&","if(S.length<capOf(pid)||foe&&")
R("if(L.length<3||CS.sg&&CS.sg[p.id])continue;let n=L.length;","const cap=capOf(p.id);if(L.length<=cap||CS.sg&&CS.sg[p.id])continue;let n=L.length;")
R("{if(n<3)break;","{if(n<=cap)break;")
R("CS.armies.filter(y=>y.prov===q.id).length<2)","CS.armies.filter(y=>y.prov===q.id).length<capOf(q.id))")
R("cToast('Only two armies can stand in one region. '+z.name","cToast(p.n+' has room for only '+NUMW[cap]+' armies. '+z.name")
R("cToast('Two armies already stand in '+PROV[PI[pid]].n+'. There is no room for a third.');","cToast(PROV[PI[pid]].n+' has room for only '+NUMW[capOf(pid)]+' armies, and it is full.');")
R("SPOTS={};OBS=null;fogMake();}","SPOTS={};OBS=null;REGA=null;fogMake();}")
R("Only <b>two armies</b> can stand in one region.","A small region has room for <b>two armies</b>, a larger one for three, and the largest for four.")
R("c+=w3*h3*o[4]*.8/15;","c+=w3*h3*o[4]*1.6/15;")
exec(open('fix142b.py',encoding='utf-8').read())
open('game.html','w',encoding='utf-8').write(s)
