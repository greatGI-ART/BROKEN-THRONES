import bpy,numpy as np,json,math,random,sys
from math import sin,cos,pi,radians as rad
from mathutils import Vector
D='/home/claude/m3d/';W,H=1400,925;U=.01;EL=rad(52)
pix=np.frombuffer(open(D+'o_pix.bin','rb').read(),np.int8).reshape(H,W).astype(int);rd=lambda n:np.frombuffer(open(D+'o_%s.bin'%n,'rb').read(),np.uint8).reshape(H,W).astype(float)
sea,dep,der=rd('sea'),rd('dep'),rd('der');J=json.load(open(D+'o.json'));isl=[i for i,q in enumerate(J['seeds']) if q['y']<215 and q['x']>880 and q['x']<1260];print('isl',isl);land=np.isin(pix,isl);pix=np.where(land,pix,-1)
rng=np.random.default_rng(4)
def noise(sc,oct=5,seed=0,ridge=False,pers=.5):
    r=np.random.default_rng(seed);out=np.zeros((H,W));a=1;t=0;Y,X=np.mgrid[0:H,0:W]
    for o in range(oct):
        n=int(max(W,H)/sc*2**o)+4;G=r.random((n,n));fx=X/sc*2**o;fy=Y/sc*2**o;ix=fx.astype(int);iy=fy.astype(int);u=fx-ix;v=fy-iy;u=u*u*u*(u*(u*6-15)+10);v=v*v*v*(v*(v*6-15)+10)
        q=(G[iy,ix]*(1-u)+G[iy,ix+1]*u)*(1-v)+(G[iy+1,ix]*(1-u)+G[iy+1,ix+1]*u)*v
        if ridge:q=(1-abs(2*q-1))**2
        out+=q*a;t+=a;a*=pers
    return out/t
def blur(a,r):
    k=np.exp(-np.linspace(-2,2,2*r+1)**2);k/=k.sum()
    for ax in(0,1):a=np.apply_along_axis(lambda v:np.convolve(np.pad(v,r,'edge'),k,'valid'),ax,a)
    return a
ty=np.array(['']*0);ic=[s['ic'] for s in J['seeds']];T={k:np.zeros((H,W)) for k in('tree','mount','snow','hill','wheat','grass')}
for n,k in enumerate(ic):T[k][pix==n]=1
T={k:blur(v,14) for k,v in T.items()};s=sum(T.values())+1e-6;T={k:v/s for k,v in T.items()}
Y,X=np.mgrid[0:H,0:W];town=np.ones((H,W))
for p in J['prov']:
    r=np.hypot(X-p['x'],(Y-p['y']-8)*1.35);R=50 if p['w'] else 42;town=np.minimum(town,np.clip((r-R)/34,0,1))
coast=np.clip((sea-3)/10,0,1);coast=coast*coast*(3-2*coast)
rid=noise(74,6,11,True,.5);big=noise(130,3,5);roll=noise(70,4,8)
mm=np.clip((big-.36)/.16,0,1)
amp=(T['mount']*62+T['snow']*60*np.clip((big-.42)/.14,0,1)+T['hill']*46*np.clip((big-.30)/.14,0,1)+T['tree']*22*mm+T['grass']*12*mm+T['wheat']*6)
mount=amp*np.clip(rid*1.5-.28,0,1.2)**1.25*(.45+.55*mm)
h=(mount*town+roll*11*(.35+.65*town)+noise(16,3,77)*2.2)*coast;h[~land]=0
# ----- colours (linear) -----
def c(*v):return np.array(v,float)
grass=c(.10,.29,.03);dry=c(.36,.31,.075);snow=c(.50,.58,.70);wht=c(.30,.33,.05);forest=c(.06,.19,.03);rock=c(.20,.16,.12);cold=c(.15,.18,.24)
col=(T['tree'][...,None]*forest*1.25+T['mount'][...,None]*(grass*.9+dry*.12)+T['snow'][...,None]*snow+T['hill'][...,None]*(grass*1.05+dry*.1)+T['wheat'][...,None]*wht+T['grass'][...,None]*(dry*.55+grass*.55))
v=noise(46,5,21);v2=noise(9,3,22);col*=(.72+.56*v)[...,None]*(.86+.28*v2)[...,None]
patch=np.clip((noise(80,4,31)-.52)/.08,0,1)*(1-T['snow']);col=col*(1-.42*patch[...,None])+dry*.95*(.42*patch[...,None])
gy,gx=np.gradient(blur(h,2));sl=np.hypot(gx,gy);rk=np.clip((sl-.62)/.5,0,1)*np.clip(h/16,0,1);rc=rock*(1-T['snow'][...,None])+cold*T['snow'][...,None];col=col*(1-rk[...,None])+rc*(.75+.6*v2[...,None])*rk[...,None]
cap=np.clip((h-(33-14*T['snow'])+(v2-.5)*16)/9,0,1);col=col*(1-cap[...,None])+c(.70,.76,.86)*cap[...,None]
# farm fields round the towns that grow grain
from PIL import Image,ImageDraw
F=Image.new('L',(W*2,H*2),0);fd=ImageDraw.Draw(F);R=random.Random(3);cols=[None,(.62,.42,.05),(.50,.36,.05),(.22,.34,.04),(.30,.17,.07)];N=0
for n,s0 in enumerate(J['seeds']):
    if s0['k']!='p':continue
    want={'wheat':26,'hill':12,'grass':12}.get(s0['ic'],4);t=0
    while want and t<900:
        t+=1;a=R.uniform(0,2*pi);r=R.uniform(66,132);x=s0['x']+cos(a)*r;y=s0['y']+sin(a)*r*.8
        if not(20<x<W-20 and 20<y<H-20) or pix[int(y),int(x)]!=n or dep[int(y),int(x)]<15 or h[int(y),int(x)]>9:continue
        an=R.choice([.2,.35,-.15])+R.uniform(-.08,.08);w,q=R.uniform(8,14),R.uniform(6,10);P=[(x+(i*w*cos(an)-j*q*sin(an)),y+(i*w*sin(an)+j*q*cos(an))*.85) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))];fd.polygon([(2*a0,2*b0) for a0,b0 in P],fill=R.randint(1,4)*20+R.randint(0,1));want-=1
Fa=np.array(F.resize((W,H),0))
for k in range(1,5):
    m=(Fa//20==k)&land&(h<12);st=.80+.34*(np.sin((X*.55+Y*1.1)*1.55)>0);col[m]=(c(*cols[k])*st[...,None])[m];h[m]=h[m]*.4+1.2
beach=np.clip(1-(sea-1)/5,0,1)[...,None]*(1-.55*T['snow'][...,None]);col=col*(1-beach)+c(.78,.60,.30)*beach
# ----- blender -----
bpy.ops.wm.read_factory_settings(use_empty=True)
im=bpy.data.images.new('col',W,H,float_buffer=True);A=np.ones((H,W,4),np.float32);A[...,:3]=np.clip(col,0,1);im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(A[::-1].ravel())
st=2;ys=np.arange(0,H,st);xs=np.arange(0,W,st);ny,nx=len(ys),len(xs);yy,xx=np.meshgrid(ys,xs,indexing='ij');hh=blur(h,1)[yy,xx]
VV=np.stack([xx*U,-(yy*U)/sin(EL),hh*U],-1).reshape(-1,3);ld=land[yy,xx]|(np.pad(land,2)[2:-2,2:-2][yy,xx])
idx=np.arange(ny*nx).reshape(ny,nx);q=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4)
me=bpy.data.meshes.new('t');me.vertices.add(len(VV));me.vertices.foreach_set('co',VV.ravel());me.loops.add(q.size);me.loops.foreach_set('vertex_index',q.ravel());me.polygons.add(len(q));me.polygons.foreach_set('loop_start',np.arange(0,q.size,4));me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',[True]*len(q))
uv=me.uv_layers.new(name='UVMap');uu=np.stack([(xx+.5)/W,1-(yy+.5)/H],-1).reshape(-1,2)[q.ravel()];uv.data.foreach_set('uv',uu.ravel())
def M(name,base=None,img=None,rough=.95):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.15
    if img:t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=img;t.interpolation='Cubic';m.node_tree.links.new(t.outputs['Color'],b.inputs['Base Color'])
    else:b.inputs['Base Color'].default_value=(*base,1)
    return m
g=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(g);me.materials.append(M('ground',img=im))
# trees
def tree(kind,seed,cs):
    r=random.Random(seed);V=[];F=[];mi=[]
    def cone(z,rad0,ht,n,m,j=.12):
        b=len(V)
        for k in range(n):a=2*pi*k/n;f=1+r.uniform(-j,j)*(1 if k%2 else -.4);V.append((rad0*f*cos(a),rad0*f*sin(a),z+r.uniform(-.02,.02)))
        V.append((0,0,z+ht))
        for k in range(n):F.append((b+k,b+(k+1)%n,b+n));mi.append(m)
    if kind=='pine':
        for i in range(4):cone(.16+i*.21,.34-.075*i,.36,12,0,.2)
    else:
        for i in range(8):
            a=r.uniform(0,2*pi);d=r.uniform(.05,.2);s=r.uniform(.17,.26);cx,cy,cz=d*cos(a),d*sin(a),r.uniform(.34,.62);b=len(V)
            for la in range(5):
                for lo in range(9):t=pi*la/4;p=2*pi*lo/9;j=1+r.uniform(-.13,.13);V.append((cx+s*j*sin(t)*cos(p),cy+s*j*sin(t)*sin(p),cz+s*.9*j*cos(t)))
            for la in range(4):
                for lo in range(9):F.append((b+la*9+lo,b+(la+1)*9+lo,b+(la+1)*9+(lo+1)%9,b+la*9+(lo+1)%9));mi.append(0)
    b=len(V)
    for k in range(5):a=2*pi*k/5;V.append((.035*cos(a),.035*sin(a),0));V.append((.03*cos(a),.03*sin(a),.34))
    for k in range(5):F.append((b+2*k,b+2*((k+1)%5),b+2*((k+1)%5)+1,b+2*k+1));mi.append(1)
    m=bpy.data.meshes.new(kind);m.from_pydata(V,[],F);m.materials.append(M('leaf',cs));m.materials.append(M('trunk',(.08,.045,.02)));[setattr(p,'material_index',k) for p,k in zip(m.polygons,mi)];return m
TB=[tree('oak',i,cs) for i,cs in enumerate([(.05,.20,.022),(.085,.27,.03),(.13,.30,.035),(.04,.15,.02)])];TP=[tree('pine',i+9,cs) for i,cs in enumerate([(.022,.115,.05),(.03,.15,.065),(.05,.17,.09)])];TS=[tree('pine',i+20,cs) for i,cs in enumerate([(.10,.21,.17),(.35,.45,.48),(.045,.14,.09)])]
fr=noise(58,4,44);fr2=noise(22,3,45);n=0
for t in range(60000):
    x,y=rng.integers(6,W-6),rng.integers(6,H-6)
    if not land[y,x] or sea[y,x]<6 or town[y,x]<.55 or Fa[y,x] or der[y,x]<4:continue
    dens=T['tree'][y,x]*np.clip((fr[y,x]-.40)/.08,0,1)*.95+T['snow'][y,x]*np.clip((fr[y,x]-.50)/.05,0,1)*.6+(T['hill'][y,x]+T['grass'][y,x]*.5+T['wheat'][y,x]*.45)*np.clip((fr[y,x]-.44)/.05,0,1)*.6+T['mount'][y,x]*np.clip((fr[y,x]-.5)/.06,0,1)*.6
    if h[y,x]>24 or sl[y,x]>1.0:dens*=.1
    if rng.random()>dens*.62:continue
    L=TS if T['snow'][y,x]>.5 else TP if(T['mount'][y,x]>.5 and rng.random()<.75)or(T['tree'][y,x]>.5 and rng.random()<.3) else TB
    o=bpy.data.objects.new('tr',L[rng.integers(len(L))]);s=U*rng.uniform(11,16)*(1.08 if L is not TB else 1);o.scale=(s,s,s*rng.uniform(.95,1.25));o.rotation_euler=(0,0,rng.uniform(0,6.28));o.location=(x*U,-y*U/sin(EL),h[y,x]*U-.004);bpy.context.collection.objects.link(o);n+=1
print('trees',n)
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=int(sys.argv[2]) if len(sys.argv)>2 else 24;S.cycles.use_denoising=True;S.cycles.max_bounces=3;S.render.film_transparent=True;sc=float(sys.argv[1]);S.render.resolution_x=int(W*sc);S.render.resolution_y=int(H*sc);S.view_settings.view_transform='Standard'
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=W*U;co=bpy.data.objects.new('c',cam);bpy.context.collection.objects.link(co);S.camera=co;cv=Vector((W*U/2,-H*U/2/sin(EL),0));dr=Vector((0,-cos(EL),sin(EL)));co.location=cv+dr*20;co.rotation_euler=(-dr).to_track_quat('-Z','Y').to_euler();cam.clip_end=60
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.72,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75
l=bpy.data.lights.new('s','SUN');l.energy=4.6;l.color=(1,.92,.76);l.angle=rad(1.2);lo=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(lo);lo.rotation_euler=(rad(12),rad(-50),rad(-28))
S.render.image_settings.color_mode='RGBA';S.render.filepath=D+'isle.png';bpy.ops.render.render(write_still=True)
