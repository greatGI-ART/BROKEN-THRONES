// ================= CITY PLANS =================
// every walled city: rings of walls from the outside in; gates are [side, where along it]
var CITY={
 aurenhall:{n:'Aurenhall',land:'arden_fields',rings:[{r:[272,48,436,252],g:[['W',150]]},{r:[352,104,420,196],g:[['W',150]]}],h:'grid'},
 aldmoor:{n:'Aldmoor',land:'trevelle_ridge',rings:[{r:[290,40,436,206],g:[['W',150]]},{r:[362,52,424,118],g:[['S',392]]}],h:'terrace',rock:[[280,20,9],[300,12,10],[330,14,9],[372,16,10],[412,14,9],[300,232,11],[330,240,13],[366,236,11],[404,238,12],[436,230,9]]},
 yovard:{n:'Yovard',land:'yova_fen',rings:[{r:[296,62,438,246],g:[['W',110],['S',352]]},{r:[366,120,426,196],g:[['N',396]]}],h:'scatter',marsh:[[276,190,20],[284,232,18],[300,40,16],[250,60,14]],wood:[[330,30,20],[390,26,20],[260,268,18]]},
 hollin:{n:'Hollin',land:'terfein_pass',rings:[{r:[278,62,438,238],g:[['W',150]]},{r:[306,88,424,212],g:[['W',122]]}],h:'dense',inner:1},
 varda:{n:'Varda',land:'odei_kurgans',rings:[{r:[262,40,436,260],g:[['W',104],['W',196]]},{r:[330,116,396,184],g:[['W',150]]}],h:'tents'},
 farwood:{n:'Farwood',land:'yova_wood',rings:[{r:[300,70,430,230],g:[['W',150]]},{r:[362,82,420,142],g:[['S',392]]}],h:'halls',wood:[[290,40,24],[350,42,22],[410,44,22],[290,262,24],[350,260,22],[410,258,22],[258,92,16],[258,214,16]]},
 maskhold:{n:'Maskhold',land:'ormana_beach',rings:[{r:[248,26,442,274],g:[['W',150]]},{r:[298,58,430,242],g:[['N',330]]},{r:[352,112,420,190],g:[['S',386]]}],h:'dense',twr:1,rock:[[236,30,8],[240,270,8]]}
};
var CITYK='aurenhall';
function mkGate(k,q){const [x0,y0,x1,y1]=k.r,[s,a]=q,W=SWW;const v=s==='W'||s==='E';const bx=v?[s==='W'?x0:x1-W,a-5,s==='W'?x0+W:x1,a+5]:[a-5,s==='N'?y0:y1-W,a+5,s==='N'?y0+W:y1];const o={W:[-1,0],E:[1,0],N:[0,-1],S:[0,1]}[s];return{side:s,at:a,x0:bx[0],y0:bx[1],x1:bx[2],y1:bx[3],cx:(bx[0]+bx[2])/2,cy:(bx[1]+bx[3])/2,o,hp:100,max:100};}
var inR=(r,x,y,p)=>x>=r[0]+p&&x<r[2]-p&&y>=r[1]+p&&y<r[3]-p;
function genCity(key){const C=CITY[key],rings=C.rings.map((k,i)=>({lv:i,r:k.r,gates:k.g.map(q=>mkGate(k,q))})),nR=rings.length,last=rings[nR-1],R0=rings[0].r,h2=(a,b)=>hs(a*13+7,b*29+3);
 const kc=[(last.r[0]+last.r[2])/2,(last.r[1]+last.r[3])/2],lg=last.gates[0],kw=C.inner?28:26,kh=C.inner?20:18,off=C.inner?22:15;
 // the keep itself stands behind the yard; the yard is where the last stand is made
 const keep={x:kc[0]-lg.o[0]*off-kw/2,y:kc[1]-lg.o[1]*off-kh/2,w:kw,h:kh,roof:.1,keep:1},sq={x:kc[0]+lg.o[0]*7,y:kc[1]+lg.o[1]*7,r:10},houses=[keep];
 const free=(x,y,w,h)=>{for(const k of rings){const r=k.r;if(x+w>r[0]-8&&x<r[2]+8&&y+h>r[1]-8&&y<r[3]+8&&!(x>r[0]+12&&y>r[1]+12&&x+w<r[2]-12&&y+h<r[3]-12))return false;for(const g of k.gates){const gx=g.cx,gy=g.cy,L=k.lv<nR-1&&g.o[0]?60:30;if(g.o[0]?(Math.abs(y+h/2-gy)<h/2+5&&Math.abs(x+w/2-gx)<L+w/2):(Math.abs(x+w/2-gx)<w/2+5&&Math.abs(y+h/2-gy)<L+h/2))return false;}}
  if(Math.hypot(x+w/2-sq.x,y+h/2-sq.y)<sq.r+8+w/2)return false;for(const q of houses)if(x<q.x+q.w+3&&x+w+3>q.x&&y<q.y+q.h+3&&y+h+3>q.y)return false;return true;};
 const put=(x,y,w,h,s,k)=>{if(inR(R0,x,y,12)&&inR(R0,x+w,y+h,12)&&!inR(last.r,x+w/2,y+h/2,C.inner?0:-6)&&free(x,y,w,h))houses.push({x,y,w,h,roof:s,k});};
 const [x0,y0,x1,y1]=R0,st=C.h;
 if(C.inner){const r=last.r;for(let gx=r[0]+13;gx<r[2]-14;gx+=15)for(let gy=r[1]+13;gy<r[3]-12;gy+=13){const w=8+h2(gx|0,gy|0)*4,h=6+h2(gy|0,gx|0)*3;if(free(gx,gy,w,h))houses.push({x:gx,y:gy,w,h,roof:h2(gx|0+5,gy|0+5)});}}
 const step={grid:[17,15],dense:[14.5,12.5],terrace:[24,13],scatter:[23,20],tents:[13,13],halls:[30,20]}[st];
 for(let gx=x0+12;gx<x1-12;gx+=step[0])for(let gy=y0+12;gy<y1-12;gy+=step[1]){const a=h2(gx|0,gy|0),b=h2(gy|0,gx|0),c=h2((gx|0)+5,(gy|0)+5);
  if(st==='grid')put(gx+a*2,gy+b*2,9+a*4,7+b*3,c);else if(st==='dense')put(gx+a,gy+b,8+a*3.5,6+b*3,c);else if(st==='terrace')put(gx+a*2,gy,14+a*6,6+b*1.5,c*.24+.26*(c>.5));else if(st==='scatter'){if(a>.2)put(gx+a*8,gy+b*7,8+b*4,7+a*2,.4);}else if(st==='tents'){if(a>.38)put(gx+b*4,gy+a*4,5.5,5.5,c,'tent');}else put(gx+a*4,gy+b*3,18+b*5,8+a*2,.3);}
 const wood=C.wood||[[60,45,32],[200,262,24]],rock=(C.rock||[]).concat([[150,40,5],[230,280,6]]);
 for(let y=0;y<MH;y++)for(let x=0;x<MW;x++){const i=y*MW+x,e=4*Math.exp(-((x-90)**2+(y-150)**2)/3200)+(fb(x/60,y/60)-.5)*1.6;EL[i]=Math.max(0,e);let t=0;const n=(fb(x/33+5,y/33+5)-.5)*.9;
  for(const w of wood)if(Math.hypot(x-w[0],y-w[1])/w[2]+n<1)t=1;for(const w of C.marsh||[])if(Math.hypot(x-w[0],y-w[1])/w[2]+n<1)t=2;for(const w of rock)if(Math.hypot(x-w[0],y-w[1])/w[2]+n*.6<1)t=7;
  for(const g of rings[0].gates)if(g.o[0]&&x<g.cx&&Math.abs(y-g.cy-(1-Math.min(1,(g.cx-x)/110))*0)<2.6)t=6;
  for(const k of rings){const r=k.r;if(!inR(r,x,y,0))continue;t=k===last&&!C.inner?13:12;if(!inR(r,x,y,SWW)){t=8;for(const g of k.gates)if(x>=g.x0&&x<g.x1&&y>=g.y0&&y<g.y1)t=9;}}
  if(t===12||t===13){if(Math.hypot(x-sq.x,y-sq.y)<sq.r)t=13;for(const h of houses)if(x>=h.x&&x<h.x+h.w&&y>=h.y&&y<h.y+h.h){t=10;break;}}
  T[i]=t;}
 const secs=[],towers=[];for(const k of rings){const [a0,b0,a1,b1]=k.r;const side=(s,p,q)=>{const G=k.gates.filter(g=>g.side===s).sort((u,v)=>u.at-v.at);let c=p;const run=(u,v)=>{const n=Math.max(1,Math.round((v-u)/20));for(let i=0;i<n;i++){const m=u+(v-u)*i/n,z=u+(v-u)*(i+1)/n;secs.push(s==='W'?{x0:a0,y0:m,x1:a0+SWW,y1:z}:s==='E'?{x0:a1-SWW,y0:m,x1:a1,y1:z}:s==='N'?{x0:m,y0:b0,x1:z,y1:b0+SWW}:{x0:m,y0:b1-SWW,x1:z,y1:b1});Object.assign(secs[secs.length-1],{side:s,ring:k.lv,hp:100});}};for(const g of G){run(c,g.at-5);c=g.at+5;}run(c,q);
   const T1=(t)=>{const o=s==='W'?[a0+2,t]:s==='E'?[a1-2,t]:s==='N'?[t,b0+2]:[t,b1-2];if(!towers.some(w=>Math.hypot(w.x-o[0],w.y-o[1])<13))towers.push({x:o[0],y:o[1],r:4.5,ring:k.lv,hp:150,cd:Math.random()*3});};
   for(const g of G){T1(g.at-11);T1(g.at+11);}const L=q-p,n=Math.round(L/(C.twr?46:74));for(let i=1;i<n;i++)T1(p+L*i/n);};
  for(const [x,y] of [[a0+2,b0+2],[a1-2,b0+2],[a0+2,b1-2],[a1-2,b1-2]])towers.push({x,y,r:k===last&&nR>1&&!C.inner?5.2:4.5,ring:k.lv,hp:150,cd:Math.random()*3});
  side('W',b0,b1);side('E',b0,b1);side('N',a0+SWW,a1-SWW);side('S',a0+SWW,a1-SWW);}
 SG={def:1,key,rings,gate:rings[0].gates[0],secs,towers,houses,sq,hold:0,oilT:8,oilFx:0,ladders:[]};}
function drawGate(g){const im=ART.gate&&ART.gate[0];if(!im)return;ctx.save();ctx.translate(g.cx,g.cy);ctx.rotate({W:0,E:Math.PI,N:Math.PI/2,S:-Math.PI/2}[g.side]);ctx.drawImage(im,-SWW/2,-5,SWW,10);ctx.restore();}
