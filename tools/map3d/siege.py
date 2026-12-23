exec(open('/home/claude/m3d/troop.py').read())
from PIL import Image,ImageOps
def base():
    clear();M=dict(wood=mat('wood',(.26,.12,.045),.6,0,.4,30,var=.3),dark=mat('dark',(.10,.05,.025),.6,0,.3,40),iron=mat('iron',(.35,.36,.38),.35,1,.1,40),gold=mat('gold',(.95,.62,.2),.24,1),cloth=mat('cloth',(.40,.40,.40),.85,0,.3,90),rope=mat('rope',(.42,.32,.18),.8),stone=mat('stone',(.35,.34,.32),.9,0,.6,20))
    return dict(M=M,tint=['cloth'],W=[])
def box(n,c,s,m,p,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot);b=bpy.context.object;b.scale=s;b.data.materials.append(m);b.parent=p;q=b.modifiers.new('b','BEVEL');q.width=.012;return b
def wheel(o,p,x,y,r):
    M=o['M'];e=empty('wh',(x,y,r),p);s=1 if x>0 else -1
    bpy.ops.mesh.primitive_torus_add(major_radius=r-.05,minor_radius=.055,rotation=(0,rad(90),0));t=bpy.context.object;t.data.materials.append(M['wood']);t.parent=e
    bpy.ops.mesh.primitive_torus_add(major_radius=r-.012,minor_radius=.022,rotation=(0,rad(90),0));t=bpy.context.object;t.scale=(1,1,1.6);t.data.materials.append(M['iron']);t.parent=e
    for k in range(4):a=pi*k/4;tube('sp',[(0,(r-.05)*cos(a),(r-.05)*sin(a)),(0,-(r-.05)*cos(a),-(r-.05)*sin(a))],.026,M['wood'],e)
    ball('hub',(0,0,0),.075,M['iron'],e,(1.2,1,1));o['W'].append(e)
def ram():
    o=base();M=o['M'];r=empty('r',(0,0,0));o['r']=r
    for s in(1,-1):
        box('b',(.55*s,0,.45),(.12,2.5,.14),M['wood'],r)
        for y in(-1.0,0,1.0):box('p',(.55*s,y,.95),(.10,.10,1.0),M['wood'],r);tube('raf',[(.62*s,y,1.4),(0,y,2.02)],.05,M['wood'],r)
        for y in(-.85,.85):wheel(o,r,.68*s,y,.42)
        V=[(.78*s,-1.32,1.30),(.78*s,1.32,1.30),(0,1.32,2.10),(0,-1.32,2.10)];g=[Vector(V[0]).lerp(Vector(V[1]),i/12).lerp(Vector(V[3]).lerp(Vector(V[2]),i/12),j/5)+Vector((0,0,-.05*sin(pi*j/5)-.03*abs(sin(i/12*pi*3)))) for j in range(6) for i in range(13)]
        obj('roof',g,[(j*13+i,j*13+i+1,(j+1)*13+i+1,(j+1)*13+i) for j in range(5) for i in range(12)],M['cloth'],r,solid=.04,sub=1);tube('edge',[(.78*s,-1.32,1.29),(.78*s,1.32,1.29)],.035,M['gold'],r)
    tube('ridge',[(0,-1.36,2.12),(0,1.36,2.12)],.05,M['wood'],r)
    for y in(-1,1):box('x',(0,y,.45),(1.2,.12,.12),M['wood'],r)
    lg=empty('log',(0,0,.98),r);o['log']=lg;tube('l',[(0,1.35,0),(0,-1.55,0)],.16,M['dark'],lg,res=6);loft('hd',[(0,.19,.19),(.30,.185,.185),(.46,.10,.10),(.52,.02,.02)],M['iron'],lg).rotation_euler=(rad(90),0,0);bpy.data.objects['hd'].location=(0,-1.4,0)
    for y in(-1,0,.9):tube('b',[(.17*sin(2*pi*k/20),y,.17*cos(2*pi*k/20)) for k in range(21)],.03,M['iron'],lg)
    for y in(-.7,.7):tube('rp',[(0,y,.15),(0,y,1.05)],.02,M['rope'],lg)
    return o
def cat():
    o=base();M=o['M'];r=empty('r',(0,0,0));o['r']=r
    for s in(1,-1):
        box('b',(.5*s,0,.5),(.14,2.4,.17),M['wood'],r)
        for y in(-.85,.85):wheel(o,r,.64*s,y,.42)
        box('u',(.5*s,-.25,1.15),(.13,.16,1.3),M['wood'],r);tube('br',[(.5*s,.75,.58),(.5*s,-.2,1.6)],.055,M['wood'],r)
    box('t',(0,-.25,1.78),(1.15,.17,.17),M['wood'],r);box('pad',(0,-.13,1.78),(.6,.10,.2),M['cloth'],r)
    for y in(-1.1,1.1):box('x',(0,y,.5),(1.0,.14,.14),M['wood'],r)
    tube('sk',[(-.5,.1,.62),(.5,.1,.62)],.12,M['rope'],r,res=5)
    ar=empty('arm',(0,.1,.62),r);ar.rotation_euler=(rad(-62),0,0);tube('a',[(0,0,-.1),(0,0,1.55)],.065,M['wood'],ar,taper=lambda t:1.2-.4*t);loft('cup',[(-.05,.08,.08),(.0,.2,.2),(.10,.24,.24)],M['iron'],ar,cap=False,solid=.02).location=(0,0,1.6);ball('st',(0,-.03,1.72),.19,M['stone'],ar,(1,.95,.9),12)
    # shield-cloth on the front with the army's colour
    V=[(x,-1.28,z) for z in(.42,.7,1.0) for x in(-.52,-.26,0,.26,.52)];obj('fr',V,[(j*5+i,j*5+i+1,j*5+i+6,j*5+i+5) for j in range(2) for i in range(4)],M['cloth'],r,solid=.03);tube('fe',[(-.54,-1.29,1.02),(.54,-1.29,1.02)],.03,M['gold'],r)
    return o
k=sys.argv[1];o=dict(ram=ram,cat=cat)[k]();w,h=250,250;ort,cz=3.45,1.1;setup(o,w,h,32,ort,cz);A=Image.new('RGBA',(w*12,h*2));B=Image.new('L',(w*12,h*2));N=12
for i in range(N):
    for e in o['W']:e.rotation_euler=(i/12*rad(90),0,0)
    if 'log' in o:o['log'].location.y=.06*sin(i/12*2*pi)
    both(o,'/tmp/q_'+k);a=ImageOps.mirror(Image.open('/tmp/q_%s.png'%k));b=ImageOps.mirror(Image.open('/tmp/q_%s_m.png'%k).convert('L'))
    A.paste(a,(i*w,h));B.paste(b,(i*w,h))
    if i==0:
        for q in range(12):A.paste(a,(q*w,0));B.paste(b,(q*w,0))
g=wcv(bpy.context.scene,bpy.context.scene.camera,Vector((0,0,0)))
A.save('sq/%s.png'%k);B.save('sq/%s_m.png'%k);json.dump(dict(w=w,h=h,ax=round(1-g.x,4),ay=round(1-g.y,4),s=0),open('sq/%s.json'%k,'w'))
