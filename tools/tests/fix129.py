s=open('/home/claude/game.128.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---- the way through a city: same answers, far less work. The search from a square is kept and carried on when it is asked for again
a=s.index(" const S=cell(ax,ay),E=cell(tx2,ty2);if(S<0)return [[bx,by]];const pv=new Int32Array");b=s.index(" const out=[];let cx=ax,cy=ay,i=0;while(i<P.length)",a)
s=s[:a]+"""  const S=cell(ax,ay),E=cell(tx2,ty2);if(S<0)return [[bx,by]];const t=rtTree(G,S),pv=t.pv;if(E>=0)rtGrow(t,E);else rtGrow(t,-1);
  const got=E>=0&&pv[E]>=0,P=[];let near=S,nd=1e9;if(!got){const Q=t.Q;for(let h=0;h<t.n;h++){const c=Q[h],i=c%W,j=(c/W)|0,dd=(i*2+1-tx2)*(i*2+1-tx2)+(j*2+1-ty2)*(j*2+1-ty2);if(dd<nd){nd=dd;near=c;}}}
  for(let c=got?E:near;c!==S;c=pv[c])P.push([(c%W)*2+1,((c/W)|0)*2+1]);P.reverse();if(got)P.push([bx,by]);if(!P.length)P.push([ax,ay]);
"""+s[b:]
R("function routeSiege(ax,ay,bx,by){","""let RTC=[];
// for every square, which of the eight steps are open (a slant needs both corners free)
function rtMask(G){if(G.m8)return G.m8;const W=TGW,H=TGH,M=new Uint8Array(W*H);for(let j=0;j<H;j++)for(let i=0;i<W;i++){const c=j*W+i,e=i+1<W&&G[c+1],w=i>0&&G[c-1],d=j+1<H&&G[c+W],u=j>0&&G[c-W];M[c]=(e?1:0)|(w?2:0)|(d?4:0)|(u?8:0)|(e&&d&&G[c+W+1]?16:0)|(e&&u&&G[c-W+1]?32:0)|(w&&d&&G[c+W-1]?64:0)|(w&&u&&G[c-W-1]?128:0);}return G.m8=M;}
function rtTree(G,S){for(let k=0;k<RTC.length;k++){const t=RTC[k];if(t.G===G&&t.S===S){if(k){RTC.splice(k,1);RTC.unshift(t);}return t;}}let t=RTC.length>=10?RTC.pop():{pv:new Int32Array(TGW*TGH),Q:new Int32Array(TGW*TGH)};t.G=G;t.S=S;t.pv.fill(-1);t.pv[S]=S;t.Q[0]=S;t.n=1;t.h=0;RTC.unshift(t);return t;}
function rtGrow(t,E){const pv=t.pv,Q=t.Q,W=TGW,M=rtMask(t.G);let h=t.h,n=t.n;while(h<n&&(E<0||pv[E]<0)){const c=Q[h++],m=M[c];
  if(m&1&&pv[c+1]<0){pv[c+1]=c;Q[n++]=c+1;}if(m&2&&pv[c-1]<0){pv[c-1]=c;Q[n++]=c-1;}if(m&4&&pv[c+W]<0){pv[c+W]=c;Q[n++]=c+W;}if(m&8&&pv[c-W]<0){pv[c-W]=c;Q[n++]=c-W;}
  if(m&16&&pv[c+W+1]<0){pv[c+W+1]=c;Q[n++]=c+W+1;}if(m&32&&pv[c-W+1]<0){pv[c-W+1]=c;Q[n++]=c-W+1;}if(m&64&&pv[c+W-1]<0){pv[c+W-1]=c;Q[n++]=c+W-1;}if(m&128&&pv[c-W-1]<0){pv[c-W-1]=c;Q[n++]=c-W-1;}}t.h=h;t.n=n;}
function routeSiege(ax,ay,bx,by){""")
# ---- the player's men sent at an enemy inside the walls, with no way in: foot soldiers bring ladders, the others say why they cannot
R(" if(def&&me&&z>0&&zone(tgt?tgt.cx:x,tgt?tgt.cy:y)===0&&!(u.rng>0&&u.ammo>0&&tgt))toast('Open the gate! They sally out.');\n"," if(me&&!def&&tgt&&kind==='attack'&&wr<0&&!(u.rng>0&&u.ammo>0)&&u.cls!=='siege'&&zone(tgt.cx,tgt.cy)!==z&&!u.onWall&&routeSiege(u.x,u.y,tgt.cx,tgt.cy).short)return ladderIn(u,tgt,z);\n if(def&&me&&z>0&&zone(tgt?tgt.cx:x,tgt?tgt.cy:y)===0&&!(u.rng>0&&u.ammo>0&&tgt))toast('Open the gate! They sally out.');\n")
R("function climbAt(u,x,y,k,foe){","function ladderIn(u,tgt,z){u.path=[];u.tgt=null;u.order='idle';if(u.cls!=='inf'&&u.cls!=='mis'){toast('They cannot get in yet. Break the gate or the wall first.');return true;}\n const ins=zone(tgt.cx,tgt.cy)<z,k=ins?z-1:z,W=climbAt(u,u.cx,u.cy,k,false),q=ins?-(SWW/2+3):SWW/2+2.4,P=[W[0]+W.e.nx*q,W[1]+W.e.ny*q],r=routeSiege(u.x,u.y,P[0],P[1]);if(r.short){toast('They cannot get in yet. Break the gate or the wall first.');return true;}\n u.order='ladder';u.ladder={P,W,k,state:'go',t:0,stairs:ins?1:0,tgt};u.path=r;u.runO=false;toast(ins?'They are going back over the wall.':'Ladders up! They are going over the wall.');return true;}\nfunction climbAt(u,x,y,k,foe){")
R("if(u.path.short&&u.rng>0&&u.ammo>0){u.order='idle';u.tgt=null;u.path=[];}","if(u.path.short&&u.rng>0&&u.ammo>0){u.order='idle';u.tgt=null;u.path=[];}else if(u.path.short&&MODE==='siege'&&u.side===0&&SG.def!==0)order(u,t.cx,t.cy,'attack',t);")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
