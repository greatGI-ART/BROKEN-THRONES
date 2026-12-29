s=open('/home/claude/game.121.html',encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
# Maskhold is held by a war-lord. There is only one Iron Mask, and he is with his host
R("const MASKHOLD=[[\"General's guard\"],['Masked nobles'],","const MASKHOLD=[['Masked nobles'],['Masked nobles'],")
R("function maskArmy(){const P=CS&&CS.p2;if(!P||P.orm!==1||P.mh)return;","""// the Iron Mask himself fights on the mainland. If someone else broke his host before he met Caelan, he comes back with another
const MASKN='The Iron Mask’s host';
function maskIn(){return CS.armies.some(z=>z.o==='ormana'&&z.u.some(x=>x.t==="General's guard"&&x.n>0));}
function maskDue(){const P=CS&&CS.p2;return !!(P&&P.orm===1&&!P.parley&&!maskIn());}
async function maskLand(){const P=CS.p2,q=ormCoast(1)[0];if(!q)return;P.mainClear=0;P.ormT=Math.max(P.ormT,CS.turn-24);CS.prov[q]='ormana';mkArmy('ormana',q,MASKN,ORM_ARMY);cRender();cSave();
 await cDlg('The Iron Mask returns','His first host was broken on our shores, but the Iron Mask reached his ships alive. Now he has come back with another, and he has landed at '+PROV[PI[q]].n+'.<br><br>He is asking for you by name, '+lord()+'.',[['Continue','ok','pri']]);
 say('He could have stayed behind the walls of Maskhold. He wants to face you himself, '+lord()+'. Beat him here, on our own ground, and Ormana has no king to send.');}
function maskArmy(){const P0=CS&&CS.p2;if(P0&&P0.orm===1)for(const a of CS.armies)if(a.o==='ormana'&&a.name==='Maskhold guard')a.u.forEach(x=>{if(x.t==="General's guard")x.t='Masked nobles';});
 const P=CS&&CS.p2;if(!P||P.orm!==1||P.mh)return;""")
R("mkArmy('ormana',L[0],'The Iron Mask’s host',ORM_ARMY);","mkArmy('ormana',L[0],MASKN,ORM_ARMY);")
R("P.wave=(P.wave||1)+1;const ","P.wave=(P.wave||1)+1;const back=maskDue(),")
R("mkArmy('ormana',q,HN[i],ORM_WAVE);});","if(back&&!i)mkArmy('ormana',q,MASKN,ORM_ARMY);else mkArmy('ormana',q,HN[i],ORM_WAVE);});")
R("+'. They keep coming, like the sand of the shore.'","+'. '+(back?'The Iron Mask is with them. The kings broke his first host, but he reached his ships alive, and now he is back.':'They keep coming, like the sand of the shore.')")
R(" if(P.orm===1&&!P.mainClear&&(P.wave||1)>=3&&!ormMain().length"," if(maskDue()&&((P.wave||1)>=3||CS.prov.maskhold!=='ormana'))await maskLand();\n if(P.orm===1&&!P.mainClear&&(P.wave||1)>=3&&!ormMain().length")
R("if(P.orm===1&&!natArmies('ormana').length&&CS.prov.maskhold&&CS.prov.maskhold!=='ormana')await p2End();","if(P.orm===1&&!natArmies('ormana').length&&CS.prov.maskhold&&CS.prov.maskhold!=='ormana'&&!maskDue())await p2End();")
# lighter for phones with 4 GB or less
R("return (navigator.deviceMemory||4)<=2||n>=2;","return (navigator.deviceMemory||8)<=4||n>=2;")
R("if(!LOWMEM){LANDC=c;LANDK=PIX;}","LANDC=c;LANDK=PIX;")
# ram and catapult crews have no uniform sheet: in winter the cloak check stopped the whole frame there
n=s.count("kitOf(u).startsWith(");assert n>=3,n;s=s.replace("kitOf(u).startsWith(","(kitOf(u)||'').startsWith(")
# one bad frame must never stop a battle
R(" const loop=now=>{let dt=Math.min(.05,(now-last)/1000);last=now;\n"," let lerr='';const loop=now=>{requestAnimationFrame(loop);let dt=Math.min(.05,(now-last)/1000);last=now;try{\n")
R("if(uiT<=0){uiT=.25;refreshUI();}requestAnimationFrame(loop);};","if(uiT<=0){uiT=.25;refreshUI();}\n  }catch(e){const q=String(e&&e.stack||e).slice(0,300);if(q!==lerr){lerr=q;errLog('battle: '+q);}try{for(let i=0;i<8;i++)ctx.restore();ctx.globalAlpha=1;ctx.setLineDash([]);}catch(x){}}};")
# the ring round a chosen unit: a dark edge under it, so it shows on stone, snow and in fog
R("  ctx.strokeStyle='rgba(245,226,122,.9)';ctx.setLineDash([6/z,4/z]);ctx.beginPath();ctx.arc(u.cx,u.cy,rmax+1.5,0,6.283);ctx.stroke();ctx.setLineDash([]);","  ctx.beginPath();ctx.arc(u.cx,u.cy,rmax+1.5,0,6.283);ctx.strokeStyle='rgba(20,14,8,.55)';ctx.lineWidth=4.5/z;ctx.stroke();ctx.lineWidth=2.5/z;ctx.strokeStyle='#ffe98a';ctx.setLineDash([6/z,4/z]);ctx.stroke();ctx.setLineDash([]);ctx.lineWidth=2/z;")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
