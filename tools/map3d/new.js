// ================= CAMPAIGN MAP LOOK (build 92) =================
// The land, the figures and their colour masks live in MAPART (made in Blender, all our own work).
const LOWMEM=(navigator.deviceMemory||4)<=2,MCOL={caelan:'#e01018',osric:'#ffc800',bran:'#0aa836',varen:'#7a22d8',terfein:'#2f8ff0',odei:'#ff7a14',trevelle:'#a8c414',yova:'#00a884',vaskar:'#f0308c',ormana:'#2e2c36',rebels:'#77716a'};
const ARTI={};let LANDC=null,LANDK=null;let SPOTS={},OBS=null,FIGS={},FIGT=0,DUST=[];const SQW=new WeakMap();
const mShade=(h,f)=>'rgb('+hexRgb(h).map(v=>Math.max(0,Math.min(255,f>1?v+(255-v)*(f-1):v*f))|0)+')';
const ownOf=s=>s.k==='p'?CS.prov[PROV[s.i].id]:s.k;
function mkCv(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c;}
// the pale lawn baked round each castle picture becomes a soft shadow on the real ground
function lawn(){const M=MIMG.town,mk={};for(const t of ['town','capital']){const im=M[t+'_caelan'];if(!im)continue;const c=mkCv(im.width,im.height),g=c.getContext('2d');g.drawImage(im,0,0);const D=g.getImageData(0,0,c.width,c.height).data,m=new Uint8Array(c.width*c.height);
  for(let i=(c.height*.4|0)*c.width;i<m.length;i++){const o=i*4;if(D[o+1]>D[o]+12&&D[o+1]>D[o+2]+30&&D[o]>D[o+2]+4)m[i]=1;}mk[t]=m;}
 for(const k in M){const m=mk[k.split('_')[0]],im=M[k];if(!m)continue;const c=mkCv(im.width,im.height),g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,c.width,c.height),D=d.data;if(m.length*4!==D.length)continue;for(let i=0;i<m.length;i++)if(m[i]){const o=i*4;D[o]=30;D[o+1]=26;D[o+2]=10;D[o+3]*=.3;}g.putImageData(d,0,0);M[k]=c;}}
// one picture several times, slightly moved: turns stair-steps into a smooth edge
function softDraw(im,w,h,r){const c=mkCv(w,h),g=c.getContext('2d');g.imageSmoothingEnabled=true;g.globalCompositeOperation='lighter';g.globalAlpha=1/9;for(let q=0;q<9;q++){const e=q<3?r*.4:r,a=q*2.4;g.drawImage(im,Math.cos(a)*e,Math.sin(a)*e,w,h);}return c;}
function landPic(W,H,Z){if(LANDC&&LANDK===PIX&&LANDC.width===W)return LANDC;const N=CW*CH,mq=mkCv(CW,CH),fq=mkCv(CW,CH),mk=mq.getContext('2d'),fk=fq.getContext('2d'),mi=mk.createImageData(CW,CH),fi=fk.createImageData(CW,CH),c=mkCv(W,H),g=c.getContext('2d');
 for(let i=0;i<N;i++){const o=i*4;if(PIX[i]!==-1)mi.data[o+3]=255;else{const ds=DSEA[i];if(ds<5){fi.data[o]=236;fi.data[o+1]=252;fi.data[o+2]=250;fi.data[o+3]=ds<2?230:(5-ds)*46;}}}
 mk.putImageData(mi,0,0);fk.putImageData(fi,0,0);g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(softDraw(mq,W,H,Z*.9),0,0);g.globalCompositeOperation='source-in';if(ARTI.land)g.drawImage(ARTI.land,0,0,W,H);else{g.fillStyle='#96784f';g.fillRect(0,0,W,H);}
 g.globalCompositeOperation='source-over';{const t=softDraw(fq,W,H,Z*.9);g.drawImage(t,0,0);g.globalAlpha=.6;g.drawImage(t,0,0);g.globalAlpha=1;}
 // turquoise shallows round the coast
 const w=CW/4|0,h=CH/4|0,q=mkCv(w,h),k=q.getContext('2d'),id=k.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4;id.data[o]=60;id.data[o+1]=214;id.data[o+2]=206;id.data[o+3]=PIX[y*4*CW+x*4]===-1?0:255;}k.putImageData(id,0,0);
 const r=mkCv(w,h),m=r.getContext('2d');for(let a=0;a<40;a++){const t=a*2.4,d=Math.sqrt(a/40)*7;m.globalAlpha=.055;m.drawImage(q,Math.cos(t)*d,Math.sin(t)*d);}
 g.globalCompositeOperation='destination-over';g.drawImage(r,0,0,W,H);if(!LOWMEM){LANDC=c;LANDK=PIX;}return c;}
function cRender(){if(!PIX)cBuild();const Z=LOWMEM?1.4:2,S=CBASE,W=CW*Z|0,H=CH*Z|0,land=landPic(W,H,Z),c=CIMG||mkCv(W,H),g=c.getContext('2d'),N=CW*CH;c.width=W;c.height=H;
 const bq=mkCv(CW,CH),bk=bq.getContext('2d'),bi=bk.createImageData(CW,CH),B=bi.data,on=S.map(ownOf),own=on.map(k=>hexRgb(MCOL[k]||'#888888')),BO=[7,-7,7*CW,-7*CW,5*CW+5,5*CW-5,-5*CW+5,-5*CW-5],put=(o,r,gg,b,a)=>{B[o]=r;B[o+1]=gg;B[o+2]=b;B[o+3]=a;};
 for(let i=0;i<N;i++){const k=PIX[i],dp=DEP[i];if(k<0||dp>=6.5||DSEA[i]<=4)continue;const o=i*4,w=own[k];
  // borders in the owner's colour; where two owners meet, a thin dark line between them
  let foe=false;for(let q=0;q<8&&!foe;q++){const n=PIX[i+BO[q]];if(n>=0&&n!==k&&on[n]!==on[k])foe=true;}
  if(foe){if(dp<1.2)put(o,26,14,8,235);else put(o,w[0],w[1],w[2],dp<4.6?255:Math.max(0,255-(dp-4.6)*135));}
  else if(dp<2.2)put(o,w[0]*.9,w[1]*.9,w[2]*.9,215);}
 bk.putImageData(bi,0,0);g.drawImage(land,0,0);const t=softDraw(bq,W,H,Z*.9);g.drawImage(t,0,0);g.globalAlpha=.6;g.drawImage(t,0,0);g.globalAlpha=1;CIMG=c;}
// ---- the armies: one 3D figure for every unit, dyed in its owner's colour ----
function figKind(t){const u=UT[t];if(!u)return 'sword';const w=u[4];return w==='ram'||w==='cat'?w:u[0]==='cav'?'knight':w==='bow'||w==='xbow'?'bow':w==='spear'||w==='pike'||w==='jav'?'spear':'sword';}
function squad(a){const key=a.o+a.u.map(x=>x.t).join('|'),o=SQW.get(a);if(o&&o.key===key)return o.L;const G="General's guard",rk={knight:0,sword:1,spear:2,bow:3,ram:4,cat:5};
 const L=a.u.map(x=>({k:figKind(x.t),g:x.t===G})).sort((p,q)=>q.g-p.g||rk[p.k]-rk[q.k]).slice(0,10);if(L[0]&&L[0].g&&a.o==='caelan')L[0].k='king';for(const q of L)q.m=q.k==='sword'||q.k==='spear'||q.k==='bow'?0:1;
 let x=0;if(L[0]){L[0].x=0;L[0].y=0;x=L[0].m?-19:-12;}for(let i=1;i<L.length;){const m=L[i].m,rows=m?2:3,c=[];while(c.length<rows&&i<L.length&&L[i].m===m)c.push(L[i++]);c.forEach((q,r)=>{q.x=x-(r%2?3:0);q.y=c.length===1?0:(r-(c.length-1)/2)*(m?12:9);});x-=m?21:11.5;}
 const mid=L.length?Math.min.apply(0,L.map(q=>q.x))/2:0;for(const q of L)q.x-=mid;SQW.set(a,{key,L});return L;}
function fig(o,k){const id=o+'_'+k,F=FIGS[id];if(F){F.u=performance.now();return F.c;}
 if(FIGT<=0)return null;FIGT--;const I=MAPART.fig[k],im=ARTI[k],mk=ARTI[k+'_m'];if(!im||!mk)return null;const w=im.width,h=im.height,c=mkCv(w,h),g=c.getContext('2d');g.drawImage(mk,0,0);const m=g.getImageData(0,0,w,h).data;g.clearRect(0,0,w,h);g.drawImage(im,0,0);const d=g.getImageData(0,0,w,h),D=d.data,C=hexRgb(MCOL[o]||'#888888');
 for(let i=0;i<D.length;i+=4){const a=m[i]/255;if(!D[i+3]||a<.02)continue;const v=Math.max(0,Math.min(1.15,((D[i]+D[i+1]+D[i+2])/765-.3)/.5)),b=.22+.8*v,x=41*Math.max(0,v-.8);for(let q=0;q<3;q++)D[i+q]=D[i+q]*(1-a)+Math.min(255,C[q]*b+x)*a;}
 g.putImageData(d,0,0);const sy=(OWN[o]||{}).sym;if(I.s&&sy)for(let r=0;r<2;r++)for(let f=0;f<12;f++){const s=I.s[r*12+f],X=I.w,Y=I.h;g.setTransform((s[0]-s[2])*X/9,(s[1]-s[3])*Y/9,(s[4]-s[0])*X/9,(s[5]-s[1])*Y/9,(f+s[0])*X,(r+s[1])*Y);drawSym(g,sy,0,-.5,2.7,'#fff6dc');}
 FIGS[id]={c,u:performance.now()};const K=Object.keys(FIGS);if(K.length>(LOWMEM?18:32)){const now=performance.now();for(const q of K)if(now-FIGS[q].u>4000)delete FIGS[q];}return c;}
const PXM=13.6,FOFF={silverpass:[21,5]};
function drawSquad(g,a,x,y,T,walking,flip){const L=squad(a),d=flip?-1:1,Q=L.map((q,i)=>({q,i,x:x+q.x*d,y:y+q.y})).sort((p,q)=>p.y-q.y);
 for(const p of Q){let w=walking,fl=flip,px=p.x,ph=T*(p.q.m?7:7.4)+p.i*1.3;
  if(!walking&&p.i&&!p.q.m){const c=(T*.12+hs(a.id*7+p.i,3)*3)%3,r=3;if(c<.5){px+=-r+2*r*(c/.5);w=true;fl=false;ph=T*5+p.i;}else if(c<1.5){px+=r;fl=hs(a.id,p.i)>.5;}else if(c<2){px+=r-2*r*((c-1.5)/.5);w=true;fl=true;ph=T*5+p.i;}else px+=-r;}
  if(!w)ph=T*1.7+p.i;const I=MAPART.fig[p.q.k],sh=fig(a.o,p.q.k),f=((ph/6.283*12|0)%12+12)%12,S=PXM/I.p*(p.q.k==='ram'||p.q.k==='cat'?.86:1),W=I.w*S,H=I.h*S;
  g.fillStyle='rgba(10,12,4,.20)';for(const e of [1,.72]){g.beginPath();g.ellipse(px+3,p.y+.5,(p.q.m?15:6.4)*e,(p.q.m?4.6:2.6)*e,0,0,7);g.fill();}
  if(walking&&Math.random()<.10)DUST.push({x:px-d*10,y:p.y,t:T});
  if(p.i===0)armyFlag(g,a.o,px-d*(p.q.m?9:5),p.y,T,fl);
  if(sh){g.save();g.translate(px,p.y);if(fl)g.scale(-1,1);g.drawImage(sh,f*I.w,(w?1:0)*I.h,I.w,I.h,-I.ax*W,-I.ay*H,W,H);g.restore();}}}
function flagCloth(g,c,W,H,t,T,ph,cut){const wv=k=>Math.sin(T*5-k*.75+ph)*3.2*(k/8);g.beginPath();g.moveTo(0,t);for(let k=0;k<=8;k++)g.lineTo(k*W/8,t+wv(k));if(cut)g.lineTo(W-7,t+H/2+wv(7));for(let k=8;k>=0;k--)g.lineTo(k*W/8,t+H+wv(k));g.closePath();const gr=g.createLinearGradient(0,0,W,0);for(let k=0;k<=4;k++)gr.addColorStop(k/4,mShade(c,1+.24*Math.sin(T*5-k*1.5+ph+1)));g.fillStyle=gr;g.fill();g.strokeStyle='#1b120c';g.lineWidth=1.5;g.stroke();return wv(4);}
// armies carry a forked banner
function armyFlag(g,o,x,y,T,flip){const c=MCOL[o]||'#888888',sy=(OWN[o]||{}).sym,top=-66;g.save();g.translate(x,y);g.scale(.74,.74);g.lineCap='round';g.lineJoin='round';g.strokeStyle='#1b120c';g.lineWidth=3.6;g.beginPath();g.moveTo(0,-4);g.lineTo(0,top);g.stroke();g.strokeStyle='#a8743a';g.lineWidth=2;g.stroke();g.fillStyle='#ffd75a';g.strokeStyle='#1b120c';g.lineWidth=1;g.beginPath();g.moveTo(0,top-8);g.lineTo(3,top-2);g.lineTo(0,top+1);g.lineTo(-3,top-2);g.closePath();g.fill();g.stroke();
 const s=flip?1:-1;g.scale(s,1);const w=flagCloth(g,c,27,19,top+2,T,x*.1,true);g.scale(s,1);if(sy)drawSym(g,sy,s*27*.42,top+11.5+w,1.25,'#fff8e2');g.restore();}
// castles fly a square flag: it tells whose town this is
function cityFlag(g,o,x,y,T,s){const c=MCOL[o];if(!c)return;const sy=(OWN[o]||{}).sym,H=40;g.save();g.translate(x,y);g.scale(s,s);g.lineCap='round';g.lineJoin='round';g.strokeStyle='#1b120c';g.lineWidth=3.6;g.beginPath();g.moveTo(0,6);g.lineTo(0,-H);g.stroke();g.strokeStyle='#b07a3c';g.lineWidth=1.9;g.stroke();g.fillStyle='#ffd75a';g.strokeStyle='#1b120c';g.lineWidth=1;g.beginPath();g.arc(0,-H-2.5,3,0,7);g.fill();g.stroke();
 const w=flagCloth(g,c,34,23,1-H,T,x,false);if(sy)drawSym(g,sy,17,12.5-H+w,1.5,'#fff8e2');g.restore();}
// where an army camps: open ground of its region, clear of castles, flags, names and other camps
const tScale=()=>CS.part===2?.8:1;
function campSpot(p,i){const key=p.id+'_'+i;if(SPOTS[key])return SPOTS[key];if(!OBS){OBS=[];const V=PROV.filter(q=>!q.isl||ormSeen()),z=tScale();
  for(const q of V){const R=(q.walls?1.28:1)*z,f=(q.walls?1.02:.86)*(z<1?.84:1),ft=q.y-(q.walls?46:35)*z,ly=q.y+(q.walls?37:28)*z+15,hw=q.n.length*4.2+3;OBS.push([q.x-42*R,q.y-40*R,q.x+42*R,q.y+26*R,1],[q.x-4,ft-44*f,q.x+36*f,ft-4,3],[q.x-hw,ly-14,q.x+hw,ly+5,2.6]);}
  for(const q of V)campSpot(q,0);if(SPOTS[key])return SPOTS[key];}
 const k=PI[p.id],at=(x,y)=>{x|=0;y|=0;return x>0&&y>0&&x<CW&&y<CH?PIX[y*CW+x]:-1;},near=OBS.filter(o=>o[2]>p.x-200&&o[0]<p.x+200&&o[3]>p.y-170&&o[1]<p.y+200);
 let best=[p.x+60,p.y+30],bs=1e9;for(let dy=-90;dy<=140;dy+=5)for(let dx=-140;dx<=140;dx+=5){const x=p.x+dx,y=p.y+dy;let c=Math.hypot(dx,dy-10)*.22;if(c>=bs)continue;
  for(const [a,b] of [[0,0],[-38,0],[36,0],[-24,10],[24,10],[0,22]]){const t=at(x+a,y+b);if(t!==k)c+=t===-1?48:(a||b)?17:120;}if(c>=bs)continue;
  for(const o of near){const w1=Math.min(x+42,o[2])-Math.max(x-44,o[0]);if(w1<=0)continue;const h1=Math.min(y+11,o[3])-Math.max(y-26,o[1]);if(h1>0)c+=w1*h1*o[4]/26;
   const w2=Math.min(x+17,o[2])-Math.max(x-17,o[0]),h2=Math.min(y+30,o[3])-Math.max(y+13,o[1]);if(w2>0&&h2>0)c+=w2*h2*o[4]*1.6/26;
   const w3=Math.min(x+34,o[2])-Math.max(x-16,o[0]),h3=Math.min(y-26,o[3])-Math.max(y-56,o[1]);if(w3>0&&h3>0)c+=w3*h3*o[4]*.8/26;}
  if(c<bs){bs=c;best=[x,y];}}
 OBS.push([best[0]-44,best[1]-52,best[0]+42,best[1]+30,2]);return SPOTS[key]=best;}
function cWalk(a,to){return new Promise(res=>{const p0=PROV[PI[a.prov]],p1=PROV[PI[to]],q=campSpot(p1,Math.min(3,CS.armies.filter(z=>z!==a&&z.prov===to&&!z.anim).length)),sx=a._x!=null?a._x:p0.x+58,sy=a._y!=null?a._y:p0.y+22;
 a.anim={x0:sx,y0:sy,x1:q[0],y1:q[1],t0:performance.now(),dur:Math.min(2300,700+Math.hypot(q[0]-sx,q[1]-sy)*9)};setTimeout(()=>{a.anim=null;a.prov=to;res();},a.anim.dur);});}
