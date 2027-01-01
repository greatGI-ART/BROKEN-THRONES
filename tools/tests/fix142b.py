# towns in the 3D style of the castles (vil/vil.py renders the picture in Blender; the game dyes the roofs)
import base64,io
from PIL import Image
im=Image.open('/home/claude/vil/vil.png').crop((40,20,530,370));px=im.load();W0,H0=im.size
for y in range(H0):
    for x in range(W0):
        r,g,b,a=px[x,y];e=min(1,min(x,W0-1-x,y,H0-1-y)/38);px[x,y]=(r,g,b,int(a*e))
bf=io.BytesIO();im.save(bf,'WEBP',quality=86);D='data:image/webp;base64,'+base64.b64encode(bf.getvalue()).decode()
i=s.index("// a town without walls is a cluster of cottages");j=s.index("// where a place's picture, flag and name sit")
s=s[:i]+"""// a town without walls: cottages round a church, in the 3D style of the castles, roofs in its owner's colour
const VILS={},VILP=new Image();VILP.src='"""+D+"""';
function villImg(o){if(VILS[o])return VILS[o];if(!VILP.complete||!VILP.width)return mkCv(490,350);return VILS[o]=tintImg(VILP,'#'+hexRgb(MCOL[o]||'#888888').map(v=>('0'+Math.round(v*.66+10).toString(16)).slice(-2)).join(''));}
"""+s[j:]
R("w=(q.walls?118:84)*z,h=w*(q.walls?.68:.6);","w=(q.walls?118:regArea(q.id)<7200?82:116)*z,h=w*(q.walls?.68:.714);")
R("function capOf(pid){const k=PI[pid];if(k==null||!PIX)return 2;if(!REGA){REGA=[];for(let i=0;i<PIX.length;i++){const v=PIX[i];if(v>=0)REGA[v]=(REGA[v]||0)+1;}}const q=REGA[k]||0;return q>=14500?4:q>=9000?3:2;}",
"function regArea(pid){const k=PI[pid];if(k==null||!PIX)return 0;if(!REGA){REGA=[];for(let i=0;i<PIX.length;i++){const v=PIX[i];if(v>=0)REGA[v]=(REGA[v]||0)+1;}}return REGA[k]||0;}\nfunction capOf(pid){if(pid==='maskhold')return 3;const q=regArea(pid);return q>=14500?4:q>=9000?3:2;}")
R("B.R,q.y+26*B.R,1]","B.R,q.y+26*B.R,2.2]")
# worn earth under a castle, the same as under the towns
R("  if(im){h=w*im.height/im.width;","  if(im&&p.walls){const Y=p.y+3,q=g.createRadialGradient(0,0,w*.2,0,0,w*.72);q.addColorStop(0,'rgba(96,66,34,.75)');q.addColorStop(.6,'rgba(110,78,42,.45)');q.addColorStop(1,'rgba(120,88,48,0)');g.save();g.translate(p.x,Y);g.scale(1,.6);g.fillStyle=q;g.beginPath();g.arc(0,0,w*.72,0,7);g.fill();g.restore();}\n  if(im){h=w*im.height/im.width;")
