import sys,json
exec(open('/home/claude/m3d/build.py').read())
from bpy_extras.object_utils import world_to_camera_view as wcv
GREY='#d6d6d6'
def sweep(name,P,m,parent,seg=20,sub=1,cap=True,solid=0,a0=0,a1=2*pi,mod=None):
    """rings along a path in the y/z plane; P=(y,z,rx,rv[,x])"""
    full=abs(a1-a0-2*pi)<1e-6;N=seg if full else seg+1;V=[];F=[]
    for i,p in enumerate(P):
        q0,q1=P[max(0,i-1)],P[min(len(P)-1,i+1)];ty,tz=q1[0]-q0[0],q1[1]-q0[1];l=math.hypot(ty,tz);uy,uz=-tz/l,ty/l # normal in the plane
        if uz<0:uy,uz=-uy,-uz
        for k in range(N):
            a=a0+(a1-a0)*k/seg;x=(p[4] if len(p)>4 else 0)+p[2]*sin(a);n=p[3]*cos(a);v=Vector((x,p[0]+uy*n,p[1]+uz*n));V.append(mod(v,a,i/(len(P)-1)) if mod else v)
    for i in range(len(P)-1):
        for k in range(seg):k2=(k+1)%N if full else k+1;F.append((i*N+k,i*N+k2,(i+1)*N+k2,(i+1)*N+k))
    if cap and full:F.append(tuple(range(N))[::-1]);F.append(tuple(range((len(P)-1)*N,len(P)*N)))
    return obj(name,V,F,m,parent,sub=sub,solid=solid)
# ---------- horse, front is -y ----------
def mkhorse(M,coat,manec,cloth):
    H={};r=empty('horse',(0,0,0));H['root']=r;b=empty('hb',(0,0,0),r);H['b']=b
    hm=mat('coat',coat,.42,0,.05,50,.15,.22);mn=mat('mane',manec,.55);hf=mat('hoof',(.03,.022,.018),.4);mz=mat('muz',tuple(c*.45 for c in coat),.5);ey=mat('hey',(.008,.004,.002),.05,coat=1)
    sweep('body',[(.82,1.22,.07,.09),(.76,1.24,.2,.24),(.58,1.24,.29,.33),(.3,1.19,.29,.33),(0,1.15,.28,.33),(-.32,1.18,.28,.36),(-.56,1.22,.24,.33),(-.72,1.2,.14,.2),(-.77,1.2,.05,.07)],hm,b,28)
    nk=empty('nk',(0,-.5,1.32),b);H['nk']=nk
    sweep('neck',[(.08,-.08,.2,.36),(-.12,.14,.165,.29),(-.27,.37,.125,.225),(-.39,.58,.1,.17),(-.46,.72,.088,.13)],hm,nk,22)
    hh=empty('hh',(0,-.44,.70),nk);H['hh']=hh
    sweep('hhead',[(.07,.05,.05,.06),(.01,.04,.09,.125),(-.10,-.05,.10,.14),(-.22,-.17,.078,.10),(-.34,-.30,.062,.075),(-.43,-.39,.066,.076),(-.48,-.45,.045,.05),(-.495,-.47,.012,.015)],[hm],hh,20)
    ball('mz',(0,-.44,-.415),.074,mz,hh,(.95,1,.95))
    for s in(1,-1):
        ball('he',(.083*s,-.10,.0),.021,ey,hh,(.6,1,1));ball('ns',(.045*s,-.485,-.40),.014,ey,hh,(.6,1,1))
        loft('ear',[(0,.034,.024),(.07,.036,.02),(.13,.02,.012),(.165,.002,.002)],hm,hh,seg=10).location=(.055*s,.02,.13)
    # bridle
    st=M['gold']
    for y,z,rx,rv in((-.345,-.305,.068,.082),(-.05,.0,.102,.145)):
        tube('br',[Vector((rx*sin(2*pi*k/24),y-.64*rv*cos(2*pi*k/24),z+.70*rv*cos(2*pi*k/24))) for k in range(25)],.010,st if y<-.2 else M['leather'],hh)
    for s in(1,-1):tube('rein',[Vector((.075*s,-.84,1.66)),Vector((.16*s,-.62,1.55)),Vector((.12*s,-.3,1.62)),Vector((.04*s,-.16,1.75))],.009,M['leather'],b)
    R=random.Random(2);L=[]
    for k in range(520):
        t=R.random();y=-.02-.42*t;z=.20+.60*t+.0;top=Vector((R.gauss(0,.012),y+.06+.11*(1-t),z+.02+.06*(1-t)));s=1 if R.random()<.5 else -1;p=[top]
        for i in range(6):top=top+Vector((s*(.04 if i<3 else .012),.012+R.uniform(-.01,.01),.012-.030*i*.6));p.append(top.copy())
        L.append(p)
    for k in range(90):
        q=Vector((R.gauss(0,.02),.03,.15));p=[q]
        for i in range(5):q=q+Vector((R.uniform(-.008,.008),-.045,-.005-.02*i));p.append(q.copy())
        L.append([a+Vector((0,-.44,.70)) for a in p])
    strands('mane',L,.011,mn,nk)
    tl=empty('tl',(0,.80,1.36),b);H['tl']=tl;L=[]
    for k in range(260):
        q=Vector((R.gauss(0,.02),0,R.gauss(0,.02)));p=[q];dx=R.gauss(0,.012)
        for i in range(9):q=q+Vector((dx,.075*max(0,1-i*.24)+R.uniform(-.006,.006),.01-.022*min(i,5)));q=q+Vector((0,0,-.012*i*.6));p.append(q.copy())
        L.append(p)
    strands('tail',L,.013,mn,tl)
    for nm,x,y,z in(('fl',.15,-.50,1.02),('fr',-.15,-.50,1.02),('hl',.16,.56,1.08),('hr',-.16,.56,1.08)):
        fr=nm[0]=='f';u=empty('u'+nm,(x,y,z),b);
        if fr:
            sweepz('up',[(.12,.10,.17,0),(-.06,.092,.14,0),(-.24,.07,.09,0),(-.42,.056,.062,0),(-.48,.058,.064,0)],hm,u);k=empty('k'+nm,(0,0,-.47),u);
            sweepz('lo',[(.02,.056,.060,0),(-.06,.05,.052,0),(-.14,.038,.043,0),(-.28,.036,.042,0),(-.36,.047,.052,0),(-.40,.042,.048,-.012)],hm,k);h=empty('h'+nm,(0,-.01,-.41),k);zz=-.14
        else:
            sweepz('up',[(.14,.12,.22,-.0),(-.05,.115,.21,-.02),(-.22,.09,.15,-.0),(-.36,.062,.085,.07),(-.47,.05,.066,.125)],hm,u);k=empty('k'+nm,(0,.12,-.47),u)
            sweepz('lo',[(.05,.047,.066,.01),(-.03,.05,.06,.0),(-.12,.041,.047,-.01),(-.30,.038,.043,-.02),(-.40,.048,.053,-.02),(-.45,.043,.048,-.03)],hm,k);h=empty('h'+nm,(0,-.03,-.46),k);zz=-.15
        loft('fth',[(.05,.052,.058,0,.01),(.0,.062,.07,0,.005),(-.04,.056,.064,0,0)],mz if coat[0]<.4 else hm,h,seg=14)
        loft('hoof',[(-.02,.05,.056,0,0),(zz,.072,.085,0,-.02),(zz-.001,.03,.03,0,-.02)],hf,h,seg=16,sub=0);H['u'+nm],H['k'+nm],H['h'+nm]=u,k,h
    # caparison and neck cloth, with a gold hem
    U,R2=72,15;V=[Vector()]*(U*R2);F=[(j*U+i,j*U+(i+1)%U,(j+1)*U+(i+1)%U,(j+1)*U+i) for j in range(R2-1) for i in range(U)];cp=obj('cap',V,F,[cloth,M['gold']],b,sub=1,solid=.012);H['cap']=cp
    for i,p in enumerate(cp.data.polygons):p.material_index=1 if i//U==R2-3 else 0
    sweep('ncl',[(.10,-.02,.235,.385),(-.10,.14,.19,.325),(-.25,.36,.148,.255),(-.36,.555,.122,.20)],cloth,nk,24,cap=False,solid=.012);sweep('nch',[(-.345,.53,.130,.212),(-.367,.565,.127,.205)],M['gold'],nk,24,cap=False,solid=.012,sub=0)
    loft('chan',[(0,.05,.03),(.01,.06,.04)],M['gold'],hh,seg=10).location=(0,-.10,.12)
    sweep('saddle',[(.32,1.60,.12,.05),(.28,1.66,.20,.07),(.16,1.56,.24,.07),(-.02,1.545,.24,.07),(-.14,1.61,.2,.08),(-.19,1.68,.10,.05)],M['leather'],b,18)
    return H
def sweepz(n,R,m,p):return loft(n,[(z,rx,ry,0,cy) for z,rx,ry,cy in R],m,p,seg=16)
def setcap(ob,ph,walk):
    U,R2=72,15;i=0;me=ob.data
    for j in range(R2):
        t=j/(R2-1);q=min(1,t/.36);e=sin(q*pi/2);dr=max(0,(t-.36)/.64)
        for k in range(U):
            a=2*pi*k/U;s,c=sin(a),cos(a);sx=math.copysign(abs(s)**.62,s);cc=math.copysign(abs(c)**.8,c)
            f=(.25+.75*dr)*min(1,t*3)*(.040*sin(a*12+.4)+.018*sin(a*23+ph))+walk*.045*dr*dr*sin(ph*2+a*3)
            x=sx*((.335)*e+.05*dr+f);y=.03+cc*(.80*(.62+.38*e)+.06*dr+f);z=1.60-(1-cos(q*pi/2))*.36-.0*q-dr*.62+.03*dr*abs(sin(a*2))
            if y<-.5 and t<.36:z-=.02
            z-=.05*(1-q)*(1 if abs(y)<.35 else 0)
            me.vertices[i].co=(x,y,z);i+=1
    me.update()
def posehorse(H,ph,walk):
    A={'hl':0,'fl':.25,'hr':.5,'fr':.75}
    for nm,o in A.items():
        q=ph+o*2*pi;hind=nm[0]=='h'
        if walk:sw=rad(21)*sin(q);lift=max(0,cos(q))**1.3;kn=rad(52 if not hind else 38)*lift;up=sw+rad(14)*lift*(1 if not hind else .7)
        else:sw=0;kn=0;up=rad({'hl':5,'hr':-7,'fl':-2,'fr':3}[nm])
        # swing: + is forwards (towards -y) so rotate about -x
        H['u'+nm].rotation_euler=(-up,0,0);H['k'+nm].rotation_euler=(kn if not hind else kn*.9,0,0);H['h'+nm].rotation_euler=((up-kn)*.5+(rad(26)*max(0,cos(q)) if walk else 0),0,0)
    b=-.018*abs(sin(ph*2))*1 if walk else 0;H['b'].location=(0,0,b);H['b'].rotation_euler=(rad(1.0)*sin(ph*2) if walk else 0,0,0)
    H['nk'].rotation_euler=((rad(6)+rad(4)*sin(ph*2+.6)) if walk else rad(1.5)*sin(ph)+rad(2),0,rad(0 if walk else 5)*sin(ph));H['hh'].rotation_euler=(rad(4)*sin(ph*2) if walk else rad(3)*sin(ph+1),0,0);H['tl'].rotation_euler=(rad(14) if walk else 0,0,rad(12)*sin(ph));setcap(H['cap'],ph,walk)
    return b
# ---------- soldiers' kit ----------
def mkshield(M,cloth,s=1.0):
    e=empty('shd',(0,0,0));V=[];F=[];n,m2=12,14
    for j in range(m2+1):
        t=j/m2;hw=.235*(1 if t<.38 else math.sqrt(max(0,1-((t-.38)/.62)**2.1)));z=.30-.66*t
        for i in range(n+1):u=i/n*2-1;V.append(Vector((u*hw*s,-.055*(1-u*u*(hw/.235)**2)*s,(z+.02*(1-u*u)*(1-t))*s)))
    for j in range(m2):
        for i in range(n):F.append((j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i))
    obj('sf',V,F,cloth,e,solid=.02,sub=1)
    ed=[V[i] for i in range(n+1)]+[V[j*(n+1)+n] for j in range(1,m2+1)]+[V[j*(n+1)] for j in range(m2,-1,-1)];tube('se',[v+Vector((0,-.008,0)) for v in ed],.017*s,M['gold'],e);return e
def spearmesh(M,lo,hi,r=.02):
    e=empty('spr',(0,0,0));w=mat('wood',(.30,.13,.045),.55,0,.2,40);tube('sh',[(0,0,-lo),(0,0,hi)],r,w,e);V=[Vector((.0,0,hi+.34)),Vector((.055,0,hi+.09)),Vector((0,-.018,hi+.09)),Vector((-.055,0,hi+.09)),Vector((0,.018,hi+.09)),Vector((0,0,hi-.02))]
    obj('tip',V,[(0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4)],M['blade'],e,smooth=False);loft('sock',[(hi-.10,r*1.4,r*1.4),(hi+.05,r*1.2,r*1.2)],M['steel'],e,seg=10);return e
def kettle(hd,M,C,E):
    ez=E[0][0].z;shell('coif',M['mail'],hd,[(-.05,.15,.14),(0,.118,.122),(ez-.06,.108,.121),(ez+.04,.107,.122),(ez+.1,.09,.10)],a0=.62,a1=2*pi-.62,solid=.01);shell('kt',M['steel'],hd,[(ez+.03,.112,.130),(ez+.07,.111,.130),(ez+.115,.095,.112),(ez+.155,.055,.065),(ez+.185,.012,.014),(ez+.20,.001,.001)])
    tube('rim',[Vector((.115*sin(2*pi*i/40),-.133*cos(2*pi*i/40)+.012,ez+.035)) for i in range(41)],.011,M['gold'],hd);tube('nas',[Vector((0,-.122,ez+.05)),Vector((0,-.128,ez+.01)),Vector((0,-.132,ez-.03))],.012,M['steel'],hd)
def hoodb(hd,M,C,E):
    ez=E[0][0].z;f=lambda v,a,t:Vector((v.x,v.y+.03*t*t,v.z))
    shell('hood',M['cloak'],hd,[(-.10,.20,.175),(-.03,.165,.155),(.05,.128,.142),(ez,.122,.142),(ez+.06,.119,.140),(ez+.11,.100,.12),(ez+.15,.055,.075),(ez+.17,.012,.02),(ez+.172,.002,.002)],ex=f,a0=.66,a1=2*pi-.66,seg=48,solid=.014,cy=.012)
def helm_full(hd,M,C,E):
    ez=E[0][0].z;g=M['gold'];shell('gh',M['steel'],hd,[(-.055,.112,.128),(.03,.120,.140),(ez-.01,.122,.144),(ez+.05,.119,.140),(.265,.110,.128),(.288,.096,.112),(.297,.05,.06),(.299,.001,.001)],p=2.3)
    blk=mat('slit',(.002,.002,.002),.9);A=[-1.05+2.1*i/20 for i in range(21)]
    tube('slt',[Vector((.1235*sin(a),-.1455*cos(a)+.012,ez+.008)) for a in A],.0115,blk,hd)
    for d in(-.013,.030):tube('gb',[Vector((.1245*sin(a),-.1465*cos(a)+.012,ez+d)) for a in[-1.2+2.4*i/20 for i in range(21)]],.0062,g,hd)
    tube('gv',[Vector((0,-.139,-.01)),Vector((0,-.147,ez-.02)),Vector((0,-.139,.25))],.010,g,hd)
    tube('gr',[Vector((.111*sin(2*pi*i/40),-.129*cos(2*pi*i/40)+.012,.266)) for i in range(41)],.0065,g,hd)
    for s in(1,-1):
        for r in range(3):
            for c in range(3):a=s*(.25+.2*c);ball('h',(.123*sin(a),-.143*cos(a)+.012,ez-.05-.024*r),.0055,blk,hd)
def mk(kind):
    K=dict(id='sq',col=GREY,cloak=GREY,sym='',steel=(.70,.73,.78),w=1.24,trim=kind in('king','knight'),cloaklen=1.0,skirt=.34)
    K.update(dict(sword=dict(helm='full'),spear=dict(helm='kt',beard=.012),bow=dict(helm='hoodb',steel=(.16,.085,.04),beard=.01),knight=dict(helm='full',cloaklen=.62),king=dict(crown=1,hairstyle='curly',beard=.014,hair=(.05,.022,.012),cloaklen=.68))[kind])
    globals()['helm_kt'],globals()['helm_hoodb']=kettle,hoodb
    o=build(K);M=o['M'];o['C']=K;o['kind']=kind
    # plain cloth, tinted in the game
    n=M['cloth'].node_tree;[n.links.remove(l) for l in list(n.links) if l.to_socket.name=='Base Color'];n.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.40,.40,.40,1)
    M['cloth'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.8;M['shield']=mat('shieldc',(.40,.40,.40),.42,coat=.3);M['cloak'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.34,.34,.34,1);[M['cloak'].node_tree.links.remove(l) for l in list(M['cloak'].node_tree.links) if l.to_socket.name=='Base Color'];o['tint']=['cloth','cloak','shieldc','plume']
    for c in list(o['tor'].children):
        if kind in('sword','spear','bow') and c.name.split('.')[0] in('cloak','brooch','chain'):c.hide_render=True
        if kind=='bow' and c.name.split('.')[0]=='gorget':c.hide_render=True
    if kind=='bow':
        for q in('ual','uar'):
            for c in o[q].children:
                if c.name.startswith('pauld') or c.name.startswith('pt'):c.hide_render=True
            loft('slv',[(.05,.03,.035),(.03,.078,.085),(-.08,.078,.082),(-.2,.066,.068),(-.27,.066,.066)],M['cloth'],o[q])
        for q in('thl','thr','shl','shr'):
            for c in o[q].children:
                if c.type=='MESH':c.data.materials.clear();c.data.materials.append(mat('br',(.13,.07,.035),.75,0,.3,60))
    for c in o['pel'].children:
        if kind in('knight','king') and c.name.split('.')[0] in('skirt','mailskirt'):c.hide_render=True
        if c.name.startswith('scab') and kind!='x':
            for z in c.children_recursive:z.hide_render=True
    for q in('thl','thr','shl','shr','ual','uar','fal','far'):
        for c in o[q].children:
            if c.type!='EMPTY':c.scale=[a*b for a,b in zip(c.scale,(1.24,1.24,1.04))]
    for c in o['tor'].children:
        if c.type=='MESH' and c.name.split('.')[0] in('cuirass','surcoat','belt'):c.scale=(1.0,1.16,1)
    for q in('ftl','ftr'):o[q].scale=(1.2,1.12,1.1)
    o['hd'].location=(0,-.005,.455);o['hd'].scale=(1.13,1.10,1.10) # a touch larger so faces and helms read on a phone
    for nm in'lr':o['ha'+nm].scale=(1.2,1.2,1.2)
    if kind in('sword','king'):o['sword'].scale=(1.5,1.6,1.06)
    else:
        o['sword'].scale=(.0001,)*3
    if kind=='spear':o['spr']=spearmesh(M,1.12,1.05,.023)
    if kind=='knight':o['spr']=spearmesh(M,.9,1.28,.028)
    if kind in('sword','spear','knight'):o['shd']=mkshield(M,M['shield'],1.04 if kind!='knight' else .94)
    if kind=='bow':
        e=empty('bow',(0,0,0));o['bow']=e;w=mat('bw',(.36,.16,.05),.45);tube('bl',[Vector((0,-.02+.30*(i/14)**2,.74*i/14)) for i in range(-14,15)],.021,w,e,taper=lambda t:1-.6*abs(t*2-1)**2);tube('bs',[Vector((0,.28,-.74)),Vector((0,.28,.74))],.005,mat('st',(.8,.75,.6),.6),e);loft('bg',[(-.08,.027,.027,0,-.02),(.08,.027,.027,0,-.02)],M['leather'],e,seg=10)
        q=empty('qv',(-.03,.19,.20),o['tor']);q.rotation_euler=(rad(-10),rad(-28),0);loft('qb',[(-.28,.05,.04),(.2,.068,.055)],M['leather'],q);loft('qr',[(.17,.074,.061),(.21,.074,.061)],M['gold'],q,cap=False,solid=.004)
        R=random.Random(1);fw=mat('fl',(.85,.83,.78),.7)
        for k in range(9):x,y=R.uniform(-.045,.045),R.uniform(-.03,.03);tube('as',[(x,y,.1),(x*1.3,y*1.3,.36)],.006,w,q);obj('af',[(x*1.3-.022,y*1.3,.27),(x*1.3+.022,y*1.3,.27),(x*1.3+.022,y*1.3,.37),(x*1.3-.022,y*1.3,.37),(x*1.3,y*1.3-.022,.27),(x*1.3,y*1.3+.022,.27),(x*1.3,y*1.3+.022,.37),(x*1.3,y*1.3-.022,.37)],[(0,1,2,3),(4,5,6,7)],fw,q)
    if kind in('knight','king'):
        o['horse']=mkhorse(M,(.62,.58,.52) if kind=='king' else (.17,.062,.022),(.72,.69,.62) if kind=='king' else (.018,.011,.008),M['cloth'])
    if kind=='knight':
        ez=.2;r=random.Random(4);L=[]
        for q in range(900):
            b=Vector((r.gauss(0,.012),.02+r.gauss(0,.012),.30));v=Vector((r.gauss(0,.12),.45+r.random()*.7,1.25-.4*r.random())).normalized();p=[b]
            for i in range(8):v=(v+Vector((0,.12,-.30))).normalized();b=b+v*.042;p.append(b.copy())
            L.append(p)
        pm=mat('plume',(.42,.42,.42),.6);strands('plume',L,.004,pm,o['hd'])
    return o
def poset(o,ph,walk):
    k=o['kind'];C=o['C'];ride=k in('knight','king');pose(o,C,ph,walk);W=C['w']
    if ride:
        b=posehorse(o['horse'],ph,walk);z0=1.66+b+(.012*sin(ph*2) if walk else 0);o['pel'].location=(0,.06,z0);o['pel'].rotation_euler=(0,0,0);o['tor'].rotation_euler=(rad(3)*(1+sin(ph*2)*.5) if walk else rad(1),0,rad(-4));o['hd'].rotation_euler=(rad(2),0,rad(6 if not walk else 2)*sin(ph)+rad(8))
        for nm,s in(('l',1),('r',-1)):o['th'+nm].rotation_euler=(rad(-42),-s*rad(38),0);o['sh'+nm].rotation_euler=(rad(50),s*rad(26),0);o['ft'+nm].rotation_euler=(rad(-22),0,0)
        setcloak(o['cloak'],ph,1 if walk else .25,C);cme=o['cloak'].data
        for v in cme.vertices:t=min(1,max(0,.405-v.co.z)/.62);v.co.y+=(.30+.10*walk)*t**1.2;v.co.x*=1+.10*t
        cme.update();base=z0-.96
    else:
        base=o['pel'].location.z-.958;o['tor'].rotation_euler.z*=.5
        if not walk:o['thr'].rotation_euler=(rad(6),rad(7),rad(-10));o['thl'].rotation_euler=(rad(-9),-rad(6),rad(8))
    o['hd'].rotation_euler.z+=rad(24);bpy.context.view_layer.update();sw=.05*sin(ph) if walk else 0;L=(1,.6,-.7);R=(-1,.6,-.7);oy=.06 if ride else 0
    def put(e,p,rot):e.location=p;e.rotation_euler=[rad(a) for a in rot]
    if k in('sword','king'):
        p=(-.36,-.36+oy+sw,1.12+base+.01*sin(ph));put(o['sword'],p,(180-24+(5*sin(ph) if walk else 2*sin(ph)),10,0));o['sword'].parent=None;hide(o['sword'],'blade',False);ik(o,'r',p,R)
    if k in('spear','knight'):
        p=(-.36,-.30+oy+sw*.6,(1.08 if k=='spear' else 1.02)+base);put(o['spr'],p if k=='knight' or walk else (p[0],p[1],1.12),(5 if k=='spear' else 9,-3,0));ik(o,'r',p,R)
    if 'shd' in o:
        q=(.40,-.20+oy-sw*.7,1.10+base) if not ride else (.43,-.12+oy,1.12+base);put(o['shd'],q,(4,3,62 if not ride else 70));ik(o,'l',(q[0]-.07,q[1]+.0,q[2]+.0),L)
    if k=='king':ik(o,'l',(.05,-.30+oy,1.05+base),L)
    if k=='bow':
        p=(.38,-.36-sw,1.10+base);put(o['bow'],p,(-8,0,18));ik(o,'l',p,L)
        if not walk:ik(o,'r',(-.32,-.12,.98),R)
    bpy.context.view_layer.update()
def setup(o,w,h,smp,ortho,cz):
    stage(w,h,smp,yaw=-46,elev=25,ortho=ortho,cz=cz)
    for q in bpy.context.scene.objects:
        if q.type=='LIGHT':q.rotation_euler.z*=-1;q.data.energy*=1.12
    T=[]
    for m in bpy.data.materials:
        if not m.use_nodes:continue
        n=m.node_tree.nodes;out=[x for x in n if x.type=='OUTPUT_MATERIAL'][0];e=n.new('ShaderNodeEmission');b=m.name.split('.')[0];v=1.0 if b in o['tint'] else 0.0;e.inputs[0].default_value=(v,v,v,1);T.append((m,out,out.inputs[0].links[0].from_socket,e.outputs[0]))
    o['T']=T;o['smp']=smp
def both(o,path):
    S=bpy.context.scene;shot(path+'.png')
    for m,out,a,b in o['T']:m.node_tree.links.new(b,out.inputs[0])
    S.cycles.samples=6;S.cycles.use_denoising=False;shot(path+'_m.png');S.cycles.samples=o['smp'];S.cycles.use_denoising=True
    for m,out,a,b in o['T']:m.node_tree.links.new(a,out.inputs[0])
    r=None
    if 'shd' in o:
        e=o['shd'];mw=e.matrix_world;r=[]
        for v in((0,-.06,.06),(.1,-.06,.06),(0,-.06,-.04)):p=wcv(S,S.camera,mw@Vector(v));r+=[round(1-p.x,4),round(1-p.y,4)]
    return r
SZ={'sword':(150,190,2.5,1.02),'spear':(150,190,2.5,1.02),'bow':(150,190,2.5,1.02),'knight':(250,250,3.45,1.42),'king':(250,250,3.45,1.42)}
