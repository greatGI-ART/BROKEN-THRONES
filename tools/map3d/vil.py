# the village of the campaign map, in the same 3D style as the castles. roofs are red here: the game dyes them
import bpy,math,random
from mathutils import Vector
R=random.Random(7)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
def mat(n,c,rough=.85,bump=.0,scale=20):
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rough
    t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;r=N.new('ShaderNodeMix');r.data_type='RGBA';r.inputs[6].default_value=(*[v*.72 for v in c],1);r.inputs[7].default_value=(*[min(1,v*1.18) for v in c],1)
    g=N.new('ShaderNodeTexCoord');L.new(g.outputs['Object'],t.inputs['Vector']);L.new(t.outputs['Fac'],r.inputs[0]);L.new(r.outputs[2],b.inputs['Base Color'])
    if bump:
        u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;L.new(t.outputs['Fac'],u.inputs['Height']);L.new(u.outputs['Normal'],b.inputs['Normal'])
    return m
ROOF=mat('roof',(.80,.035,.03),.7,.35,26);WALL=mat('wall',(.62,.53,.38),.9,.2,18);STONE=mat('stone',(.40,.38,.35),.9,.4,14);WOOD=mat('wood',(.13,.07,.035),.8);LEAF=mat('leaf',(.07,.16,.035),.9,.6,9);HAY=mat('hay',(.62,.42,.10),.95,.5,30);GOLD=mat('gold',(.8,.5,.1),.4)
def mesh(n,V,F,m):
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],F);me.materials.append(m);o=bpy.data.objects.new(n,me);C.objects.link(o);return o
def box(x,y,z,w,d,h,m,a=0):
    o=mesh('b',[(sx*w/2,sy*d/2,sz*h) for sz in(0,1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m);o.location=(x,y,z);o.rotation_euler[2]=a;return o
def gable(x,y,z,w,d,h,a,m,ov=.14,t=.09):
    W=w/2+ov;D=d/2+ov;o=mesh('r',[(-W,-D,-.08),(W,-D,-.08),(0,-D,h),(-W,D,-.08),(W,D,-.08),(0,D,h),(-W,-D,-.08-t),(W,-D,-.08-t),(-W,D,-.08-t),(W,D,-.08-t)],[(0,2,5,3),(1,4,5,2),(0,6,8,3),(1,4,9,7),(6,7,9,8)],m);o.location=(x,y,z);o.rotation_euler[2]=a;return o
def tri(x,y,z,w,d,h,a,m):
    o=mesh('t',[(-w/2,-d/2,0),(w/2,-d/2,0),(0,-d/2,h),(-w/2,d/2,0),(w/2,d/2,0),(0,d/2,h)],[(0,1,2),(3,5,4)],m);o.location=(x,y,z);o.rotation_euler[2]=a
def off(x,y,a,dx,dy):return x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a)
def hut(x,y,a,w=1.25,d=1.75,h=.85,r=.95,stone=False):
    box(x,y,0,w,d,h,STONE if stone else WALL,a);tri(x,y,h,w,d,r*.9,a,STONE if stone else WALL);gable(x,y,h,w,d,r,a,ROOF)
    for sx in(-1,1):
        for sy in(-1,1):
            p=off(x,y,a,sx*w/2,sy*d/2);box(p[0],p[1],0,.1,.1,h,WOOD,a)
    p=off(x,y,a,0,-d/2);box(p[0],p[1],0,.34,.06,.56,WOOD,a);p=off(x,y,a,w*.28,d*.18);box(p[0],p[1],h+.2,.24,.24,r*.95,STONE,a)
    for s in(-1,1):
        p=off(x,y,a,s*w/2,0);box(p[0],p[1],.36,.05,.3,.26,WOOD,a)
def tree(x,y,s):
    bpy.ops.mesh.primitive_cylinder_add(radius=.08*s,depth=.7*s,location=(x,y,.35*s));bpy.context.object.data.materials.append(WOOD)
    for k in range(4):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=(.5-.05*k)*s,location=(x+R.uniform(-.2,.2)*s,y+R.uniform(-.2,.2)*s,(.8+.2*k)*s));o=bpy.context.object;o.data.materials.append(LEAF)
        for v in o.data.vertices:v.co*=1+R.uniform(-.09,.09)
# church: nave, tower with a tall roof, cross
def church(x,y,a):
    w,d,h,r=1.7,2.9,1.45,1.35;box(x,y,0,w,d,h,STONE,a);tri(x,y,h,w,d,r*.92,a,STONE);gable(x,y,h,w,d,r,a,ROOF)
    for s in(-1,1):
        for k in(-.8,0,.8):
            p=off(x,y,a,s*w/2,k);box(p[0],p[1],.45,.06,.24,.62,WOOD,a)
    p=off(x,y,a,0,-d/2-.45);tw=1.15;box(p[0],p[1],0,tw,tw,3.1,STONE,a);box(p[0],p[1],3.05,tw+.2,tw+.2,.14,STONE,a)
    for q,dx,dy in((0,0,-1),(1,1,0),(2,-1,0)):
        z=off(p[0],p[1],a,dx*tw/2,dy*tw/2);box(z[0],z[1],2.2,.3 if dy else .06,.3 if dx else .06,.55,WOOD,a)
    z=off(p[0],p[1],a,0,-tw/2);box(z[0],z[1],0,.46,.07,.85,WOOD,a)
    W=tw/2+.16;o=mesh('sp',[(-W,-W,0),(W,-W,0),(W,W,0),(-W,W,0),(0,0,2.1)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(0,3,2,1)],ROOF);o.location=(p[0],p[1],3.18);o.rotation_euler[2]=a
    box(p[0],p[1],5.2,.07,.07,.6,GOLD,a);box(p[0],p[1],5.52,.34,.07,.07,GOLD,a)
church(-.1,.75,math.radians(-24))
H=[(-3.3,1.5,-62),(-3.5,-.6,-100),(-2.2,-2.3,-30),(-.2,-3.0,12),(1.9,-2.5,38),(3.5,-.9,95),(3.3,1.3,70),(1.9,2.9,150),(-1.8,3.1,-150)]
for i,(x,y,a) in enumerate(H):hut(x,y,math.radians(a),1.25+R.uniform(-.1,.2),1.75+R.uniform(-.15,.35),.85,.95)
for x,y,s in((-4.7,.5,1),(-4.1,2.9,1.15),(4.7,.2,1.05),(4.3,2.7,1.2),(-3.9,-2.5,.9),(3.6,-3.0,.9),(.2,4.0,1.1),(-.3,3.9,.85)):tree(x,y,s)
for x,y in((2.3,.3),(2.75,.05),(-1.9,-.6)):
    bpy.ops.mesh.primitive_cone_add(radius1=.36,radius2=.1,depth=.6,location=(x,y,.3));bpy.context.object.data.materials.append(HAY)
def fence(P):
    for (a,b),(c,d) in zip(P,P[1:]):
        n=max(1,int(math.hypot(c-a,d-b)/.5));an=math.atan2(d-b,c-a)
        for k in range(n+1):box(a+(c-a)*k/n,b+(d-b)*k/n,0,.07,.07,.42,WOOD,an)
        for z in(.18,.33):box((a+c)/2,(b+d)/2,z,math.hypot(c-a,d-b),.04,.05,WOOD,an)
fence([(-4.6,-1.8),(-3.4,-3.6),(-1.4,-4.2)]);fence([(1.3,-4.1),(3.2,-3.8),(4.7,-2.0)])
# well
bpy.ops.mesh.primitive_cylinder_add(radius=.3,depth=.36,location=(.95,-1.0,.18));bpy.context.object.data.materials.append(STONE)
# worn earth with paths, fading into the land
bpy.ops.mesh.primitive_plane_add(size=18);g=bpy.context.object;m=bpy.data.materials.new('g');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=1
def nd(t,**k):
    n=N.new(t)
    for a,v in k.items():setattr(n,a,v)
    return n
tc=nd('ShaderNodeTexCoord');ns=nd('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=1.1;ns.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],ns.inputs['Vector'])
mx=nd('ShaderNodeMix',data_type='RGBA');mx.inputs[6].default_value=(.20,.125,.055,1);mx.inputs[7].default_value=(.46,.32,.16,1);L.new(ns.outputs['Fac'],mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color'])
ln=nd('ShaderNodeVectorMath',operation='LENGTH');L.new(tc.outputs['Object'],ln.inputs[0]);ad=nd('ShaderNodeMath',operation='MULTIPLY_ADD');ad.inputs[1].default_value=3.2;L.new(ns.outputs['Fac'],ad.inputs[0]);L.new(ln.outputs['Value'],ad.inputs[2])
mr=nd('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');mr.inputs[1].default_value=5.3;mr.inputs[2].default_value=7.6;mr.inputs[3].default_value=.96;mr.inputs[4].default_value=0;L.new(ad.outputs[0],mr.inputs[0]);L.new(mr.outputs[0],b.inputs['Alpha']);g.data.materials.append(m)
# light from the upper left, as on the castles
su=bpy.data.lights.new('s','SUN');su.energy=3.6;su.angle=.12;so=bpy.data.objects.new('s',su);so.rotation_euler=(math.radians(42),math.radians(-20),math.radians(-28));C.objects.link(so)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75
ca=bpy.data.cameras.new('c');ca.type='ORTHO';ca.ortho_scale=13.6;co=bpy.data.objects.new('c',ca);C.objects.link(co);S.camera=co;e=math.radians(48);co.location=(0,-30*math.cos(e),30*math.sin(e)+.6);co.rotation_euler=(math.pi/2-e,0,0)
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=72;S.render.film_transparent=True;S.render.resolution_x=560;S.render.resolution_y=420;S.view_settings.view_transform='Standard';S.render.image_settings.color_mode='RGBA';S.render.filepath='/home/claude/vil/vil.png'
try:S.cycles.use_denoising=True
except Exception:pass
bpy.ops.render.render(write_still=True)
