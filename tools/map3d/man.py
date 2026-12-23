import bpy,math,random,sys,os
from mathutils import Vector,Matrix,Euler,noise
from math import sin,cos,pi,radians as rad
MH='/home/claude/m3d/'
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
# ---------- materials ----------
def mat(name,col,rough=.5,metal=0,bump=0,bscale=60,sheen=0,var=0,coat=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if sheen:b.inputs['Sheen Weight'].default_value=sheen
    if coat:b.inputs['Coat Weight'].default_value=coat
    tc=n.new('ShaderNodeTexCoord')
    if bump:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bscale;t.inputs['Detail'].default_value=6;l.new(tc.outputs['Object'],t.inputs['Vector'])
        bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.01;l.new(t.outputs['Fac'],bp.inputs['Height']);l.new(bp.outputs['Normal'],b.inputs['Normal'])
    if var:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=9;t.inputs['Detail'].default_value=8;l.new(tc.outputs['Object'],t.inputs['Vector'])
        r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.72
        r.color_ramp.elements[0].color=(*[c*(1-var) for c in col],1);r.color_ramp.elements[1].color=(*[min(1,c*(1+var*.5)) for c in col],1);l.new(t.outputs['Fac'],r.inputs['Fac']);l.new(r.outputs['Color'],b.inputs['Base Color'])
    return m
def lin(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4 for c in v)
# ---------- mesh helpers ----------
def obj(name,verts,faces,m,parent=None,smooth=True,sub=0,solid=0,bevel=0):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in verts],[],faces);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    if isinstance(m,(list,tuple)):
        for x in m:me.materials.append(x)
    elif m:me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    if solid:
        s=o.modifiers.new('s','SOLIDIFY');s.thickness=solid;s.offset=0
    if bevel:
        s=o.modifiers.new('b','BEVEL');s.width=bevel;s.segments=2;s.limit_method='ANGLE'
    if sub:
        s=o.modifiers.new('u','SUBSURF');s.levels=sub;s.render_levels=sub
    if parent:o.parent=parent
    return o
def loft(name,rings,m,parent=None,seg=24,sub=1,cap=True,mod=None,solid=0,a0=0,a1=2*pi,p=2.0):
    """rings: (z,rx,ry,cx,cy); angle 0 = front (-y), grows towards the man's left (+x)"""
    full=abs(a1-a0-2*pi)<1e-6;N=seg if full else seg+1;V=[];F=[]
    for i,r in enumerate(rings):
        z,rx,ry=r[:3];cx=r[3] if len(r)>3 else 0;cy=r[4] if len(r)>4 else 0
        for k in range(N):
            a=a0+(a1-a0)*k/seg;s,c=sin(a),cos(a);e=2/p
            x=cx+rx*math.copysign(abs(s)**e,s);y=cy-ry*math.copysign(abs(c)**e,c);v=Vector((x,y,z))
            if mod:v=mod(v,a,i/(len(rings)-1))
            V.append(v)
    for i in range(len(rings)-1):
        for k in range(seg if full else seg):
            k2=(k+1)%N if full else k+1;F.append((i*N+k,i*N+k2,(i+1)*N+k2,(i+1)*N+k))
    if cap and full:F.append(tuple(range(N))[::-1]);F.append(tuple(range((len(rings)-1)*N,len(rings)*N)))
    return obj(name,V,F,m,parent,sub=sub,solid=solid)
def ball(name,loc,r,m,parent=None,sc=(1,1,1),seg=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2+2,radius=r,location=loc);o=bpy.context.object;o.name=name;o.scale=sc;o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    if parent:o.parent=parent
    return o
def tube(name,pts,r,m,parent=None,res=3,taper=None):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=res;s=cu.splines.new('POLY');s.points.add(len(pts)-1)
    for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=taper(i/(len(pts)-1)) if taper else 1
    o=bpy.data.objects.new(name,cu);bpy.context.collection.objects.link(o);cu.materials.append(m)
    if parent:o.parent=parent
    return o
def empty(name,loc,parent=None):
    o=bpy.data.objects.new(name,None);o.location=loc;bpy.context.collection.objects.link(o)
    if parent:o.parent=parent
    return o
def strands(name,L,r,m,parent=None):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=1
    for pts in L:
        s=cu.splines.new('POLY');s.points.add(len(pts)-1)
        for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=1-.75*(i/(len(pts)-1))**1.6
    o=bpy.data.objects.new(name,cu);bpy.context.collection.objects.link(o);cu.materials.append(m)
    if parent:o.parent=parent
    return o
# ---------- human head from the CC0 MakeHuman base ----------
def headmesh(tg):
    V=[];F=[];grp=''
    for ln in open(MH+'base.obj'):
        if ln.startswith('v '):V.append([float(x) for x in ln.split()[1:4]])
        elif ln.startswith('g '):grp=ln.split()[1]
        elif ln.startswith('f ') and grp in('body','helper-l-eye','helper-r-eye'):F.append((grp,[int(x.split('/')[0])-1 for x in ln.split()[1:]]))
    for f,w in tg:
        for ln in open(MH+'mh/'+f+'.target'):
            if ln.strip() and ln[0]!='#':
                a=ln.split();i=int(a[0])
                for k in range(3):V[i][k]+=w*float(a[1+k])
    return V,F
def head(parent,skin,tg,neckz,topz):
    V,F=headmesh(tg);ys=[V[i][1] for g,f in F if g=='body' for i in f];top=max(ys)
    P=[Vector((v[0]*.1,-v[2]*.1,v[1]*.1)) for v in V];T=top*.1
    cut=T-.30;use=[(g,f) for g,f in F if min(P[i].z for i in f)>cut and max(abs(P[i].x) for i in f)<.075+max(0,min(P[i].z for i in f)-T+.24)*3 and not(max(P[i].y for i in f)>.045+max(0,min(P[i].z for i in f)-T+.24)*2.2 and min(P[i].z for i in f)<T-.17)]
    ids={};VV=[];FF=[];mi=[]
    ex=[P[i] for g,f in use if g=='body' for i in f if P[i].z>T-.2];cy=(max(p.y for p in ex)+min(p.y for p in ex))/2
    for g,f in use:
        r=[]
        for i in f:
            if i not in ids:ids[i]=len(VV);q=P[i];VV.append(Vector((q.x,q.y-cy,q.z-T+topz)))
            r.append(ids[i])
        FF.append(tuple(r));mi.append(0 if g=='body' else 1)
    eye=mat('eye',(.8,.78,.74),.15);o=obj('head',VV,FF,[skin,eye],parent,sub=1)
    for p,k in zip(o.data.polygons,mi):p.material_index=k
    E=[]
    for s in(1,-1):
        c=[VV[i] for f,k in zip(FF,mi) if k==1 for i in f if VV[i].x*s>0];c=sum(c,Vector())/len(c);y=min(VV[i].y for f,k in zip(FF,mi) if k==1 for i in f if VV[i].x*s>0);E.append((c,y))
    return o,VV,FF,mi,E
