# soldiers of the other lands, built on the same body, poses and light as troop.py
exec(open('/home/claude/m3d/troop.py').read())
WOOD=(.24,.11,.045)
def fuzz(name,pts,m,par,r=.0032):strands(name,pts,r,m,par)
def furball(name,m,par,surf,n,l,seed=3,down=.5,r=.0036):
    """fur over a surface: surf(rng)->(point,normal)"""
    R=random.Random(seed);L=[]
    for k in range(n):
        p,nn=surf(R);d=(nn+Vector((0,0,-down))+Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1)))*.45).normalized();q=l*R.uniform(.6,1.25);L.append([p,p+d*q*.5+nn*.004,p+d*q+Vector((0,0,-.008))])
    strands(name,L,r,m,par)
def ringfur(name,m,par,z,rx,ry,h,n,l,cy=.012,a0=0,a1=2*pi,seed=3):
    def s(R):
        a=R.uniform(a0,a1);b=R.uniform(-1,1);return Vector((rx*sin(a),cy-ry*cos(a),z+h*b)),Vector((sin(a),-cos(a),b*.5)).normalized()
    furball(name,m,par,s,n,l,seed)
def roundshield(M,r=.33,plank=True):
    e=empty('shd',(0,0,0));V=[Vector((0,-.05,0))];F=[];N=32
    for i in range(1,7):
        t=i/6
        for k in range(N):a=2*pi*k/N;V.append(Vector((r*t*sin(a),-.05*(1-t*t),r*t*cos(a))))
    for k in range(N):F.append((0,1+(k+1)%N,1+k))
    for i in range(5):
        for k in range(N):a=1+i*N+k;b=1+i*N+(k+1)%N;F.append((a,b,b+N,a+N))
    o=obj('sf',V,F,[M['shield'],M['wd']],e,solid=.02)
    for i,p in enumerate(o.data.polygons):
        c=p.center;p.material_index=1 if plank and (int((math.atan2(c.x,c.z)/(2*pi)+1)*4)%2==0) else 0
    tube('se',[Vector((r*sin(2*pi*k/40),-.006,r*cos(2*pi*k/40))) for k in range(41)],.017,M['iron'],e);ball('boss',(0,-.055,0),.075,M['iron'],e,(1,.7,1));return e
def axemesh(M,big=1):
    e=empty('sw',(0,0,0));tube('hf',[(0,0,.16),(0,0,-.62*big)],.017,M['wd'],e);z=-.56*big;s=big
    P=[(.0,.045),(.07,.05),(.15,.10),(.205,.135),(.20,.0),(.205,-.12),(.15,-.075),(.07,-.045),(0,-.045)];V=[];n=len(P)
    for d,w in((-1,1),(1,1)):
        for i,(x,y) in enumerate(P):t=.012 if x<.16 else .002;V.append(Vector((x*s,d*t,z+y*s)))
    F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];obj('bl',V,F,M['blade'],e,smooth=False);loft('sk',[(z-.05,.026,.026),(z+.05,.026,.026)],M['iron'],e,seg=10);return e
def sabre(M):
    e=empty('sw',(0,0,0));V=[];F=[];n=14
    for i in range(n+1):t=i/n;x=.13*t*t;w=.026*(1-.75*t**4);V+=[Vector((x-w,0,-.08-.78*t)),Vector((x+w,-.004,-.08-.78*t)),Vector((x+w,.004,-.08-.78*t))]
    for i in range(n):
        for a,b in((0,1),(1,2),(2,0)):F.append((i*3+a,i*3+b,i*3+3+b,i*3+3+a))
    obj('blade',V,F,M['blade'],e,smooth=False);tube('gd',[(-.06,0,-.07),(.06,0,-.07)],.012,M['gold'],e);loft('gr',[(-.07,.016,.014),(.08,.015,.013)],M['leather'],e,seg=10);return e
# ----- heads -----
def helm_viking(hd,M,C,E):
    ez=E[0][0].z;shell('coif',M['mail'],hd,[(-.05,.15,.14),(0,.12,.124),(ez-.05,.110,.122),(ez+.04,.108,.123),(ez+.1,.09,.10)],a0=.75,a1=2*pi-.75,solid=.012)
    shell('kt',M['iron'],hd,[(ez+.028,.112,.131),(ez+.07,.111,.130),(ez+.13,.088,.104),(ez+.18,.05,.058),(ez+.215,.014,.016),(ez+.23,.001,.001)])
    tube('rim',[Vector((.115*sin(2*pi*i/40),-.133*cos(2*pi*i/40)+.012,ez+.034)) for i in range(41)],.012,M['gold'],hd)
    for s in(1,-1):tube('spc',[Vector((s*(.034+.030*cos(a)),-.126+.012*abs(cos(a)),ez+.002+.026*sin(a))) for a in[2*pi*i/18 for i in range(19)]],.0062,M['iron'],hd)
    tube('nas',[Vector((0,-.124,ez+.05)),Vector((0,-.133,ez-.03))],.012,M['iron'],hd)
def helm_furcap(hd,M,C,E):
    ez=E[0][0].z;shell('cp',M['cloth'],hd,[(ez+.04,.113,.130),(ez+.09,.106,.122),(ez+.15,.072,.082),(ez+.21,.030,.034),(ez+.25,.010,.011),(ez+.262,.001,.001)]);ball('kn',(0,.012,ez+.27),.017,M['gold'],hd)
    ringfur('fr',M['fur'],hd,ez+.055,.115,.132,.026,1500,.038);shell('ear',M['leather'],hd,[(-.03,.105,.10),(ez-.04,.108,.115),(ez+.05,.110,.125)],a0=1.15,a1=2*pi-1.15,solid=.012);ringfur('ef',M['fur'],hd,ez-.04,.112,.118,.05,900,.03,a0=1.1,a1=2*pi-1.1,seed=5)
def helm_steppe(hd,M,C,E):
    ez=E[0][0].z;shell('av',M['mail'],hd,[(-.06,.14,.135),(0,.12,.124),(ez,.112,.124),(ez+.05,.110,.125)],a0=.7,a1=2*pi-.7,solid=.012);shell('kt',M['iron'],hd,[(ez+.03,.113,.131),(ez+.08,.109,.127),(ez+.14,.078,.09),(ez+.20,.034,.038),(ez+.27,.009,.01),(ez+.31,.004,.004)])
    ringfur('fr',M['fur'],hd,ez+.045,.114,.132,.014,1100,.028);strands('pl',[[Vector((random.gauss(0,.004),.012,ez+.30)),Vector((random.gauss(0,.02),.05+random.random()*.03,ez+.31)),Vector((random.gauss(0,.03),.10+random.random()*.04,ez+.26)),Vector((random.gauss(0,.035),.12+random.random()*.04,ez+.18))] for k in range(300)],.004,M['plume'],hd)
def helm_wolf(hd,M,C,E):
    ez=E[0][0].z
    shell('wh',M['fur'],hd,[(-.12,.20,.17),(-.03,.165,.155),(.05,.132,.145),(ez,.124,.143),(ez+.06,.121,.142),(ez+.12,.10,.12),(ez+.16,.05,.07),(ez+.17,.002,.002)],a0=.70,a1=2*pi-.70,solid=.014,cy=.014)
    def s(R):
        a=R.uniform(.62,2*pi-.62);t=R.random();z=-.12+t*(ez+.28);rx=.20-.07*min(1,t*1.8) if t<.55 else .127*math.sqrt(max(.02,1-((t-.55)/.45)**2));return Vector((rx*sin(a),.014-rx*1.12*cos(a),z)),Vector((sin(a),-cos(a),.3)).normalized()
    furball('wf',M['fur'],hd,s,5200,.042,7,.6,.004)
    # the wolf's snout and ears over the brow
    loft('sn',[(0,.045,.05),(.07,.04,.04),(.12,.026,.026),(.135,.004,.004)],M['fur'],hd,seg=14).matrix_local=Matrix.Translation((0,-.115,ez+.075))@Euler((rad(78),0,0)).to_matrix().to_4x4();ball('nz',(0,-.25,ez+.055),.014,M['dk'],hd)
    for q in(1,-1):loft('er',[(0,.030,.014),(.05,.024,.01),(.085,.002,.002)],M['fur'],hd,seg=10).location=(.062*q,-.0,ez+.135);ball('we',(.030*q,-.150,ez+.108),.007,M['amber'],hd)
def helm_wood(hd,M,C,E):hoodb(hd,M,C,E)
def helm_iron(hd,M,C,E):helm_mask(hd,M,C,E)
for f in('viking','furcap','steppe','wolf','wood','iron'):pass
CF={
 't_sword':dict(b='sword',helm='viking',beard=.055,hair=(.30,.13,.04),steel=(.42,.44,.47),fur=1,axe=1,rs=1,soft='legs'),
 't_spear':dict(b='spear',helm='viking',beard=.05,hair=(.45,.26,.09),steel=(.42,.44,.47),rs=1,soft='legs'),
 't_rider':dict(b='knight',helm='viking',beard=.05,hair=(.30,.13,.04),steel=(.42,.44,.47),fur=1,rs=.27,bare=1,coat=(.20,.17,.14),mane=(.55,.50,.42),soft='legs'),
 'v_sword':dict(b='sword',helm='wolf',beard=.045,hair=(.06,.035,.02),steel=(.15,.085,.045),furc=(.17,.13,.10),fur=1,axe=1.18,noshield=1,soft='all'),
 'v_spear':dict(b='spear',helm='wolf',beard=.04,hair=(.10,.05,.025),steel=(.15,.085,.045),furc=(.24,.19,.14),fur=1,noshield=1,soft='all'),
 'v_bow':dict(b='bow',helm='wolf',beard=.03,hair=(.06,.035,.02),furc=(.20,.155,.115),soft='all'),
 'o_spear':dict(b='spear',helm='steppe',beard=.02,hair=(.012,.01,.009),skin=(.56,.33,.20),steel=(.17,.10,.05),rs=.27,soft='all',furc=(.10,.06,.035)),
 'o_knight':dict(b='knight',helm='steppe',beard=.02,hair=(.012,.01,.009),skin=(.56,.33,.20),steel=(.40,.38,.36),rs=.25,bare=1,coat=(.30,.16,.07),mane=(.03,.02,.015),soft='legs',furc=(.10,.06,.035)),
 'o_hbow':dict(b='knight',helm='furcap',beard=.02,hair=(.012,.01,.009),skin=(.56,.33,.20),steel=(.17,.10,.05),bare=1,hbow=1,coat=(.42,.30,.17),mane=(.06,.04,.025),soft='all',furc=(.12,.07,.04)),
 'y_sword':dict(b='sword',helm='wood',beard=.03,hair=(.12,.06,.025),steel=(.15,.09,.045),axe=.9,rs=.27,soft='all'),
 'y_spear':dict(b='spear',helm='wood',beard=.025,hair=(.07,.04,.02),steel=(.15,.09,.045),rs=.27,soft='all'),
 'r_pike':dict(b='spear',helm='kt',beard=.035,hair=(.38,.13,.035),steel=(.55,.56,.58),noshield=1,pike=1,soft='legs',kilt=1),
 'm_sword':dict(b='sword',helm='iron',steel=(.13,.13,.15),sab=1,rs=.27,soft='',dark=1),
 'm_spear':dict(b='spear',helm='iron',steel=(.13,.13,.15),rs=.27,soft='',dark=1),
 'm_knight':dict(b='knight',helm='iron',steel=(.13,.13,.15),coat=(.018,.015,.014),mane=(.01,.008,.008),dark=1,rs=.25),
 'm_hbow':dict(b='knight',helm='iron',steel=(.13,.13,.15),bare=1,hbow=1,coat=(.05,.03,.022),mane=(.01,.008,.008),soft='all',dark=1),
 'a_light':dict(b='knight',helm='kt',beard=.012,steel=(.60,.62,.66),bare=1,coat=(.22,.085,.03),mane=(.018,.011,.008),soft='legs',rs=0)}
def nm(o):return o.name.split('.')[0]
def paint(o,m):
    if o.type in('MESH','CURVE'):o.data.materials.clear();o.data.materials.append(m)
def mkn(name):
    c=CF[name];b=c['b'];ride=b=='knight'
    K=dict(id='sq',col=GREY,cloak=GREY,sym='',steel=c.get('steel',(.16,.085,.04)),w=1.24,trim=0,cloaklen=.62 if ride else 1.0,skirt=.46 if c.get('kilt') else .40,helm=c['helm'])
    for k in('beard','hair','skin'):
        if k in c:K[k]=c[k]
    if 'beard' in c and c['beard']>.03:K['beardn']=1.8
    if c.get('furc'):K['fur']=c['furc']
    globals().update(helm_kt=kettle,helm_hoodb=hoodb)
    # materials the new helmets need are made inside build(), so hand them over through mat()
    B=globals()['clear']
    def pre(M):
        M['iron']=mat('iron',(.36,.37,.40) if not c.get('dark') else (.10,.10,.11),.38,1,.12,40,var=.2);M['wd']=mat('wd',WOOD,.6,0,.3,30,var=.3);M['dk']=mat('dkk',(.01,.008,.007),.4);M['amber']=mat('amb',(.7,.35,.04),.2);M['plume']=mat('plume',(.42,.42,.42),.6);M['shield']=mat('shieldc',(.40,.40,.40),.55)
    h0=globals()['helm_'+c['helm']]
    def h1(hd,M,C,E):pre(M);h0(hd,M,C,E)
    globals()['helm_zz']=h1;K['helm']='zz';o=build(K);M=o['M'];o['C']=K;o['kind']=b
    for m,v in((M['cloth'],.40),(M['cloak'],.34 if not c.get('dark') else .05)):
        n=m.node_tree;[n.links.remove(l) for l in list(n.links) if l.to_socket.name=='Base Color'];n.nodes['Principled BSDF'].inputs['Base Color'].default_value=(v,v,v,1);n.nodes['Principled BSDF'].inputs['Roughness'].default_value=.85
    o['tint']=['cloth','shieldc','plume']+([] if c.get('dark') else ['cloak'])
    lea=mat('lea2',(.13,.07,.035) if not c.get('dark') else (.03,.022,.02),.7,0,.35,60,var=.25);trou=mat('trou',(.10,.065,.04) if not c.get('dark') else (.025,.02,.022),.9,0,.3,70,var=.2)
    for q in list(o['tor'].children):
        if nm(q) in('cloak','brooch','chain') and not(ride and name in('t_rider','m_knight')):q.hide_render=True
        if nm(q)=='gorget' and c.get('soft')=='all':q.hide_render=True
    if c.get('soft') in('all','legs'):
        for q in('thl','thr','shl','shr','ftl','ftr'):
            for z in o[q].children:
                if nm(z) in('knee','kneer','cuisseband','gbt'):z.hide_render=True
                else:paint(z,trou if q[:2]=='th' else lea)
    if c.get('soft')=='all':
        for q in('ual','uar'):
            for z in o[q].children:
                if nm(z) in('pauld','pt','rere'):z.hide_render=True
            loft('slv',[(.05,.03,.035),(.03,.078,.085),(-.08,.078,.082),(-.2,.066,.068),(-.29,.060,.060)],M['cloth'],o[q])
        for q in('fal','far'):
            for z in o[q].children:paint(z,lea)
        for q in('hal','har'):
            for z in o[q].children:paint(z,M['skin'] if nm(z) in('palm','fin','thumb') else lea)
    elif c.get('soft')=='legs':
        for q in('ual','uar'):
            for z in o[q].children:
                if nm(z) in('pauld','pt'):z.hide_render=True
            loft('slv',[(.05,.03,.035),(.03,.080,.088),(-.08,.080,.084),(-.17,.072,.074)],M['mail'],o[q],cap=False,solid=.01)
    for z in o['pel'].children:
        if ride and nm(z) in('skirt','mailskirt'):z.hide_render=True
        if nm(z)=='scab':
            for y in z.children_recursive:y.hide_render=True
    for q in('thl','thr','shl','shr','ual','uar','fal','far'):
        for z in o[q].children:
            if z.type!='EMPTY':z.scale=[a*d for a,d in zip(z.scale,(1.24,1.24,1.04))]
    for z in o['tor'].children:
        if z.type=='MESH' and nm(z) in('cuirass','surcoat','belt'):z.scale=(1.0,1.16,1)
    for q in('ftl','ftr'):o[q].scale=(1.2,1.12,1.1)
    o['hd'].location=(0,-.005,.455);o['hd'].scale=(1.13,1.10,1.10)
    for q in 'lr':o['ha'+q].scale=(1.2,1.2,1.2)
    if c.get('fur'):fur(M,o['tor'],1.24)
    if c.get('kilt'): # a belted plaid: dark lines across the dyed cloth, and a sash over the shoulder
        for z in o['pel'].children:
            if nm(z)=='mailskirt':z.hide_render=True
        tube('sash',[Vector((.20*cos(t*pi)*1.05,-.19-.02*sin(t*pi),.36-.36*t)) for t in[i/12 for i in range(13)]],.034,M['cloak'],o['tor'])
    for z in o['sword'].children:z.hide_render=True
    if b=='sword':
        w=axemesh(M,c['axe']) if c.get('axe') else sabre(M);w.parent=None;o['sword']=w;w.scale=(1.35,1.35,1.12)
    else:o['sword'].scale=(.0001,)*3
    if b=='spear':o['spr']=spearmesh(M,1.12,1.05 if not c.get('pike') else 1.62,.023)
    if c.get('hbow'):o['spr']=empty('spr',(0,0,0))
    if ride and not c.get('hbow'):o['spr']=spearmesh(M,.9,1.28 if not c.get('bare') else 1.05,.026)
    if not c.get('noshield') and not c.get('hbow') and b!='bow' and c.get('rs')!=0:o['shd']=roundshield(M,c['rs'] if c.get('rs') and c['rs']!=1 else .33,plank=not c.get('dark'))
    if b=='bow' or c.get('hbow'):
        k=.74 if b=='bow' else .5;e=empty('bow',(0,0,0));o['bow']=e;w=mat('bw',(.36,.16,.05),.45)
        tube('bl',[Vector((0,(-.02+.30*(i/14)**2 if b=='bow' else -.02+.30*(i/14)**2-.16*max(0,abs(i/14)-.72)/.28*1.6),k*i/14)) for i in range(-14,15)],.021,w,e,taper=lambda t:1-.55*abs(t*2-1)**2);y=.28 if b=='bow' else .10;tube('bs',[Vector((0,y,-k)),Vector((0,y,k))],.005,mat('st',(.8,.75,.6),.6),e)
        q=empty('qv',(-.03,.19,.20),o['tor']) if b=='bow' else empty('qv',(-.24,.05,-.05),o['tor']);q.rotation_euler=(rad(-10),rad(-28),0) if b=='bow' else (rad(14),rad(-10),0);loft('qb',[(-.28,.05,.04),(.2,.068,.055)],M['leather'],q);R=random.Random(1);fw=mat('fl',(.85,.83,.78),.7)
        for i in range(9):x,y=R.uniform(-.045,.045),R.uniform(-.03,.03);tube('as',[(x,y,.1),(x*1.3,y*1.3,.36)],.006,w,q);obj('af',[(x*1.3-.022,y*1.3,.27),(x*1.3+.022,y*1.3,.27),(x*1.3+.022,y*1.3,.37),(x*1.3-.022,y*1.3,.37)],[(0,1,2,3)],fw,q)
    if ride:
        H=o['horse']=mkhorse(M,c['coat'],c['mane'],M['cloth'])
        if c.get('bare'):
            H['cap'].hide_render=True
            for z in list(H['nk'].children):
                if nm(z) in('ncl','nch'):z.hide_render=True
            sweep('scl',[(.42,1.215,.305,.345),(.2,1.19,.305,.352),(-.05,1.165,.30,.352),(-.22,1.17,.298,.36)],M['cloth'],H['b'],24,cap=False,solid=.014,a0=-1.75,a1=1.75)
            if name in('t_rider','o_hbow','o_knight'):ringy=[(.36,1.22,.32,.36),(-.18,1.18,.31,.37)]
        if c.get('dark') and not c.get('bare'):pass
    return o
def posen(o,ph,walk,name):
    c=CF[name];poset(o,ph,walk);ride=c['b']=='knight';L=(1,.6,-.7);R=(-1,.6,-.7)
    if ride:
        base=o['pel'].location.z-.96;sw=.05*sin(ph) if walk else 0
        if c.get('hbow'):
            p=(.40,-.34+.06-sw,1.10+base);o['bow'].location=p;o['bow'].rotation_euler=(rad(-14),0,rad(24));ik(o,'l',p,L);ik(o,'r',(-.20,-.30,1.02+base),R)
        elif 'shd' not in o:ik(o,'l',(.10,-.34,1.0+base),L)
    if c['b']=='spear' and c.get('noshield'):
        s=o['spr'].location;ik(o,'l',(s.x+.10,s.y-.02,s.z-.26),L)
    if c['b']=='sword' and c.get('noshield'):
        s=o['sword'].matrix_world@Vector((0,0,.13));ik(o,'l',(s.x+.02,s.y,s.z),L)
    bpy.context.view_layer.update()
def szn(name):return SZ[CF[name]['b']] if name!='r_pike' else (150,240,3.158,1.30)
