exec(open('/home/claude/m3d/man.py').read())
import numpy as np
RNG=random.Random(5)
def symbol_png(path,col,sym,symcol):
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(1024,1024),tuple(int(col.lstrip('#')[i:i+2],16) for i in(0,2,4)));d=ImageDraw.Draw(im);S=symcol;cx,cy=512,330;w=30
    if sym=='spears':
        for s in(1,-1):
            a=(cx-150*s,cy+190);b=(cx+150*s,cy-190);d.line([a,b],fill=S,width=w);d.polygon([(b[0]+24*s,b[1]-34),(b[0]-34*s,b[1]+8),(b[0]+4*s,b[1]+44)],fill=S);d.line([(a[0]-16*s,a[1]-16),(a[0]+22*s,a[1]+20)],fill=S,width=w)
    if sym=='crown':d.polygon([(cx-150,cy+110),(cx-170,cy-90),(cx-80,cy),(cx,cy-140),(cx+80,cy),(cx+170,cy-90),(cx+150,cy+110)],fill=S)
    if sym=='horse':d.arc([cx-140,cy-150,cx+140,cy+130],135,45,fill=S,width=58)
    if sym=='tower':
        d.rectangle([cx-85,cy-60,cx+85,cy+160],fill=S)
        for x in(-120,-30,60):d.rectangle([cx+x,cy-150,cx+x+60,cy-55],fill=S)
        d.rectangle([cx-120,cy-80,cx+120,cy-40],fill=S)
    if sym=='mask':
        d.ellipse([cx-105,cy-150,cx+105,cy+150],fill=S);k=(20,16,18);d.rectangle([cx-75,cy-45,cx-22,cy-22],fill=k);d.rectangle([cx+22,cy-45,cx+75,cy-22],fill=k);d.rectangle([cx-9,cy-20,cx+9,cy+60],fill=k)
    im.save(path)
def build(C):
    clear();o={}
    col=lin(C['col']);dk=tuple(c*.42 for c in col)
    st=C.get('steel',(.62,.64,.67))
    M=dict(steel=mat('steel',st,.27,1,.06,35,var=.18),dsteel=mat('dsteel',tuple(c*.45 for c in st),.4,1,.1,50),gold=mat('gold',(.95,.62,.2),.24,1),
      mail=mat('mail',tuple(c*.42 for c in st),.42,.9,1.0,260),cloth=mat('cloth',col,.86,0,.3,120,.08,.18),cloak=mat('cloak',lin(C.get('cloak',C['col'])),.9,0,.35,90,.1,.3),
      lining=mat('lining',tuple(c*.3 for c in lin(C.get('cloak',C['col']))),.9),leather=mat('leather',(.09,.04,.02),.5,0,.3,60),skin=mat('skin',C.get('skin',(.62,.36,.25)),.48,0,.06,80),
      hair=mat('hair',C.get('hair',(.02,.013,.01)),.42),fur=mat('fur',C.get('fur',(.05,.035,.028)),.8),blade=mat('blade',(.8,.82,.85),.16,1),red=mat('gem',(.5,.01,.02),.1,coat=1))
    png=MH+'sym_%s.png'%C['id'];symbol_png(png,C['col'],C['sym'],C.get('symcol',(250,232,180)))
    n=M['cloth'].node_tree.nodes;l=M['cloth'].node_tree.links;t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(png);uv=n.new('ShaderNodeUVMap');uv.uv_map='UVMap';l.new(uv.outputs['UV'],t.inputs['Vector']);l.new(t.outputs['Color'],n['Principled BSDF'].inputs['Base Color'])
    root=empty('root',(0,0,0));pel=empty('pel',(0,0,.96),root);tor=empty('tor',(0,0,.10),pel);hd=empty('hd',(0,.0,.50),tor)
    o.update(root=root,pel=pel,tor=tor,hd=hd,M=M)
    W=C.get('w',1.0) # breadth
    # ----- legs -----
    for s,nm in((1,'l'),(-1,'r')):
        th=empty('th'+nm,(.098*s*W,0,-.02),pel);sh=empty('sh'+nm,(0,0,-.43),th);ft=empty('ft'+nm,(0,0,-.42),sh);o['th'+nm]=th;o['sh'+nm]=sh;o['ft'+nm]=ft
        loft('cuisse',[(.03,.088,.095),(-.08,.092,.1),(-.2,.082,.09),(-.33,.066,.074),(-.40,.062,.07)],M['steel'],th,p=2.3)
        loft('cuisseband',[(-.33,.071,.079),(-.345,.074,.082),(-.36,.071,.079)],M['gold'] if C.get('trim') else M['dsteel'],th,sub=0,cap=False,solid=.004)
        ball('knee',(0,-.022,0),.07,M['steel'],sh,(.95,.92,1.0));ball('kneer',(.05*s,-.01,0),.034,M['steel'],sh,(.5,1,1.2))
        loft('greave',[(-.03,.056,.062,0,.0),(-.1,.062,.07,0,.008),(-.18,.058,.067,0,.008),(-.3,.045,.05),(-.40,.042,.046)],M['steel'],sh,p=2.3)
        loft('gbt',[(-.375,.049,.053),(-.39,.052,.056),(-.405,.049,.053)],M['gold'] if C.get('trim') else M['dsteel'],sh,sub=0,cap=False,solid=.004)
        # armoured shoe
        V=[];F=[];prof=[(.055,.045,.075),(.02,.05,.085),(-.05,.05,.075),(-.11,.047,.05),(-.165,.034,.032),(-.19,.012,.018)]
        for(y,w,h)in prof:
            for k in range(9):a=pi*k/8;V.append(Vector((w*cos(a),y,-.085+.02+h*sin(a))))
            V.append(Vector((-w,y,-.085)));V.append(Vector((w,y,-.085)))
        for i in range(len(prof)-1):
            for k in range(11):a=i*11+k;b=i*11+(k+1)%11;F.append((a,b,b+11,a+11))
        F.append(tuple(range(11))[::-1]);F.append(tuple(range(len(prof)*11-11,len(prof)*11)));obj('sabaton',V,F,M['steel'],ft,sub=1)
    # ----- body -----
    loft('mailskirt',[(.12,.165*W,.13),(.0,.185*W,.15),(-.12,.2*W,.17),(-.2,.205*W,.175)],M['mail'],pel,sub=1,cap=False,solid=.01)
    B=[(-.02,.155*W,.12),(.06,.158*W,.125),(.16,.178*W,.142),(.27,.195*W,.155,0,-.004),(.36,.19*W,.14,0,.0),(.415,.15*W,.105,0,.005),(.45,.085*W,.075,0,.01)]
    loft('cuirass',B,M['steel'],tor,seg=32,p=2.35)
    # surcoat: chest and back panels plus a skirt that follows the legs
    sv=[(.40,.166*W,.128,0,.004),(.34,.194*W,.152,0,.0),(.25,.202*W,.165,0,-.004),(.14,.186*W,.152),(.05,.167*W,.135),(-.0,.166*W,.134)]
    sc=loft('surcoat',sv,M['cloth'],tor,seg=48,sub=1,cap=False,solid=.008,p=2.35);uvmap(sc,.0,.43,C)
    sk=skirt(M['cloth'],pel,W,C);o['skirt']=sk
    loft('belt',[(.035,.171*W,.14),(.012,.176*W,.145),(-.012,.171*W,.14)],M['leather'],tor,seg=32,sub=1,cap=False,solid=.01,p=2.35)
    bpy.ops.mesh.primitive_torus_add(major_radius=.026,minor_radius=.007,location=(0,-.152,.012),rotation=(rad(90),0,0));b=bpy.context.object;b.data.materials.append(M['gold']);b.parent=tor
    loft('gorget',[(.40,.115,.1,0,.005),(.44,.088,.082,0,.01),(.485,.076,.076,0,.008),(.51,.08,.08,0,.006)],M['steel'] if not C.get('trim') else M['steel'],tor,sub=1,cap=False,solid=.008)
    # ----- arms -----
    for s,nm in((1,'l'),(-1,'r')):
        ua=empty('ua'+nm,(.226*s*W,.0,.345),tor);fa=empty('fa'+nm,(0,0,-.285),ua);ha=empty('ha'+nm,(0,0,-.255),fa);o['ua'+nm]=ua;o['fa'+nm]=fa;o['ha'+nm]=ha
        loft('sleeve',[(.03,.06,.065),(-.1,.057,.06),(-.2,.05,.053),(-.275,.045,.048)],M['mail'],ua);loft('rere',[(-.13,.062,.064),(-.2,.057,.058),(-.25,.052,.054)],M['steel'],ua,cap=False,solid=.006)
        ball('elbow',(0,.01,0),.056,M['steel'],fa,(1,1,1));loft('vamb',[(-.03,.05,.052),(-.09,.053,.055),(-.17,.044,.046),(-.24,.038,.037)],M['steel'],fa,p=2.2)
        loft('vt',[(-.215,.045,.045),(-.228,.048,.048),(-.24,.045,.045)],M['gold'] if C.get('trim') else M['dsteel'],fa,sub=0,cap=False,solid=.004)
        # layered pauldron
        for q,(r,z,off)in enumerate(((.108,.03,0),(.098,-.02,.012),(.088,-.065,.02))):
            V=[];F=[]
            for i in range(7):
                ph=pi*.52*i/6
                for k in range(17):a=2*pi*k/16;V.append(Vector((s*(off*.6)+r*sin(ph)*cos(a)*.92,r*sin(ph)*sin(a)*1.05,z+r*.82*cos(ph)-.02)))
            for i in range(6):
                for k in range(16):F.append((i*17+k,i*17+k+1,(i+1)*17+k+1,(i+1)*17+k))
            obj('pauld',V,F,M['steel'],ua,sub=1,solid=.007)
            if C.get('trim') and q!=1:tube('pt',[Vector((s*(off*.6)+r*cos(2*pi*k/24)*.93,r*sin(2*pi*k/24)*1.06,z-.026)) for k in range(25)],.0045,M['gold'],ua)
        # gauntlet: cuff, palm, closed fingers
        loft('cuff',[(.045,.055,.055),(.0,.043,.042),(-.02,.04,.034)],M['steel'],ha,cap=False,solid=.005)
        ball('palm',(0,-.004,-.05),.046,M['dsteel'],ha,(.72,.95,1.1))
        for k in range(4):tube('fin',[Vector((-.012*s,-.036+.021*k,-.075)),Vector((.0,-.036+.021*k,-.105)),Vector((-.03*s,-.036+.021*k,-.112)),Vector((-.042*s,-.036+.021*k,-.085))],.0118,M['steel'],ha,res=2)
        tube('thumb',[Vector((-.01*s,-.045,-.03)),Vector((-.034*s,-.058,-.062)),Vector((-.05*s,-.045,-.085))],.012,M['steel'],ha,res=2)
    # ----- head -----
    tg=[('ymale',1),('umy',1)]+C.get('face',[]);hz=.28
    h,V,F,mi,E=head(hd,M['skin'],tg,0,hz);o['head']=h
    eyes_brows(hd,E,M,C)
    if C.get('hairstyle'):hair(hd,h,V,F,mi,E,M,C)
    if C.get('beard'):beard(hd,h,V,F,mi,E,M,C)
    if C.get('helm'):globals()['helm_'+C['helm']](hd,M,C,E)
    if C.get('crown'):crown(hd,M)
    # ----- cloak -----
    o['cloak']=cloak(M,tor,C);
    if C.get('furcollar'):fur(M,tor,W)
    else:
        for s in(1,-1):ball('brooch',(.125*s*W,-.135,.375),.026,M['gold'],tor,(1,.45,1))
        tube('chain',[Vector((.125*W*cos(pi*k/12),-.145-.012*sin(pi*k/12),.372-.035*sin(pi*k/12))) for k in range(13)],.0055,M['gold'],tor)
    # ----- sword -----
    sw=empty('sw',(0,0,0));o['sword']=sw;swordmesh(sw,M,C);
    sc=empty('scab',(.2*W,.02,.0),pel);sc.rotation_euler=Euler((rad(24),rad(-6),0));o['scab']=sc
    loft('scabb',[(.03,.026,.012),(-.3,.023,.011),(-.68,.017,.009),(-.74,.006,.004)],M['leather'],sc,seg=12);loft('scabt',[(.035,.029,.015),(-.03,.028,.014)],M['gold'],sc,seg=12,cap=False,solid=.003,sub=0);loft('scabe',[(-.66,.0195,.0115),(-.745,.007,.006)],M['gold'],sc,seg=12,cap=False,solid=.003,sub=0)
    return o
def uvmap(ob,z0,z1,C):
    me=ob.data;u=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for li in p.loop_indices:
            v=me.vertices[me.loops[li].vertex_index].co;front=v.y<.02
            u.data[li].uv=(.5+(v.x*1.75 if front else .49),1-(.30+(.27-v.z)*1.9) if front else .02)
def skirt(m,pel,W,C):
    seg=72;R=9;V=[];F=[]
    for i in range(R):
        for k in range(seg+1):V.append(Vector((0,0,0)))
    for i in range(R-1):
        for k in range(seg):F.append((i*(seg+1)+k,i*(seg+1)+k+1,(i+1)*(seg+1)+k+1,(i+1)*(seg+1)+k))
    ob=obj('skirt',V,F,m,pel,sub=1,solid=.008);ob['W']=W;setskirt(ob,0,0,0,C);me=ob.data;u=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for li in p.loop_indices:u.data[li].uv=(.02,.02)
    return ob
def setskirt(ob,al,ar,ph,C):
    W=ob['W'];seg=72;R=9;L=C.get('skirt',.40);me=ob.data;i=0
    for r in range(R):
        t=r/(R-1);z=.11-t*(L+.11)
        for k in range(seg+1):
            a=.10+(2*pi-.20)*k/seg if t>.18 else 2*pi*k/seg # split at the front
            f=1+t*.52;rx=.168*W*f;ry=.137*f;fold=.013*t*sin(a*11+.6)+.007*t*sin(a*19+ph)
            x=(rx+fold)*sin(a);y=-(ry+fold)*cos(a)
            lg=al if x>0 else ar;wt=min(1,abs(x)/.09)*t;push=-sin(lg)*(.11-z)*.92*wt*(1 if (cos(a)>0)==(lg>0) else .25)
            y+=push;y+=.022*t*t*sin(ph*2+a*2);me.vertices[i].co=(x,y,z);i+=1
    me.update()
def eyes_brows(hd,E,M,C):
    iris=mat('iris',C.get('eye',(.12,.06,.025)),.1,coat=1);pup=mat('pup',(.002,.002,.002),.1,coat=1);L=[]
    for c,y in E:
        ball('ir',(c.x,y+.0022,c.z-.001),.0062,iris,hd,(1,.45,1));ball('pu',(c.x,y+.0010,c.z-.001),.0032,pup,hd,(1,.5,1));s=1 if c.x>0 else -1
        for k in range(60):
            u=k/59;x=c.x+s*(-.017+.036*u);z=c.z+.0165+.0065*sin(u*2.4)-.004*u+RNG.uniform(-.002,.002);yy=y-.0075+.010*u*u+.0035*abs(u-.2)
            L.append([Vector((x,yy,z)),Vector((x+s*.004,yy-.002,z+.0022)),Vector((x+s*.008,yy+.0005,z+.0018))])
    strands('brow',L,.0009*C.get('browk',1.2),M['hair'],hd)
def surf(V,F,mi,test,n,rng):
    tri=[]
    for f,k in zip(F,mi):
        if k:continue
        c=sum((V[i] for i in f),Vector())/len(f);nn=(V[f[1]]-V[f[0]]).cross(V[f[2]]-V[f[0]])
        if nn.length<1e-9:continue
        if test(c):tri.append((f,nn.length,nn.normalized()))
    w=[t[1] for t in tri];out=[]
    for f,_,nn in rng.choices(tri,w,k=n):
        a,b=rng.random(),rng.random()
        p=V[f[0]].lerp(V[f[1]],a).lerp(V[f[3 if len(f)>3 else 2]].lerp(V[f[2]],a),b);out.append((p,nn))
    return out
def hair(hd,h,V,F,mi,E,M,C):
    ez=E[0][0].z;st=C['hairstyle'];cen=Vector((0,.012,ez+.02));L=[]
    def scalp(c):
        if C.get('helm'):return c.z<ez+.035 and c.z>ez-.06 and c.y>.0
        line=ez+.055+(.0 if c.y<-.06 else 0);back=c.y>.02
        return c.z>line if c.y<-.055 else c.z>ez+.028 if c.y<-.02 else (c.z>ez+.0 if c.y<.012 else c.z>ez-.06)
    N={'curly':2600,'long':2600,'short':2200}[st];ln={'curly':.046,'long':.27,'short':.03}[st]
    for p,nn in surf(V,F,mi,scalp,N,RNG):
        d=(p-cen).normalized();d=(d+nn*.4).normalized();q=p.copy();pts=[p-d*.004];K={'curly':9,'long':12,'short':4}[st];ph=RNG.random()*6.28;amp={'curly':.0065,'long':.004,'short':.001}[st];l=ln*RNG.uniform(.7,1.15);side=Vector((-d.y,d.x,0)).normalized() if abs(d.z)<.98 else Vector((1,0,0))
        for k in range(1,K+1):
            t=k/K;g=Vector((0,0,-1));dirn=(d*(1-t)*(1.0 if st!='long' else .8)+g*t*(1.0 if st=='curly' else 1.4)+Vector((0,.35,0))*(1 if st=='long' else .35)).normalized()
            q=q+dirn*l/K;r=q-cen;rr=Vector((r.x/.088,r.y/.105,r.z/.115)).length # keep off the skull
            if rr<1.05 and st!='short':q=cen+r*(1.05/rr)
            if st=='long' and rr>1.22 and q.z>ez-.06:q=cen+r*(1.22/rr)
            if st=='curly' and rr>1.2:q=cen+r*(1.2/rr)
            if st=='long' and q.z<ez-.05:q.y=max(q.y,.03+.02*(1-t));
            pts.append(q+side*amp*sin(ph+t*13)+Vector((0,0,1))*amp*.8*cos(ph+t*13)+d*amp*.5*cos(ph*2+t*11))
        L.append(pts)
    strands('hair',L,{'curly':.0025,'long':.0017,'short':.0013}[st],M['hair'],hd)
    if C.get('helm'):return
    c=ball('cap',(0,.014,ez+.032),.1,M['hair'],hd,(.86,1.04,.93),32)
    c.location.y=.022;c.scale=(.84,.97,.9)
def beard(hd,h,V,F,mi,E,M,C):
    ez=E[0][0].z;b=C['beard'];L=[]
    def jaw(c):
        mouth=abs(c.x)<.026 and ez-.075<c.z<ez-.058
        low=c.z<ez-.058-.0*abs(c.x) and c.z>ez-.125 and c.y<.0 and not mouth
        side=abs(c.x)>.05 and c.z<ez-.02 and c.z>ez-.12 and -.05<c.y<-.005
        must=abs(c.x)<.03 and ez-.058<c.z<ez-.047 and c.y<-.08
        return low or side or must
    for p,nn in surf(V,F,mi,jaw,int(2600*C.get('beardn',1)),RNG):
        l=b*RNG.uniform(.6,1.2)*(1.5 if p.z<ez-.095 and abs(p.x)<.03 else 1);g=Vector((0,-.1,-1));q=p-nn*.001;pts=[q.copy()]
        for k in range(1,5):q=q+(nn*(1-k*.2)+g*(.35+.25*k)).normalized()*l/4+Vector((RNG.uniform(-1,1),RNG.uniform(-1,1),RNG.uniform(-1,1)))*l*.07;pts.append(q.copy())
        L.append(pts)
    strands('beard',L,.0012,M['hair'],hd)
def crown(hd,M):
    z=.232;R=(.099,.117);seg=48;V=[];F=[]
    for k in range(seg):
        a=2*pi*k/seg;x,y=sin(a),-cos(a);pt=.026+.036*max(0,cos(a*4))**1.5
        for zz,g in((0,1),(.018,1.01),(pt+.012,1.06)):V.append(Vector((x*R[0]*g,y*R[1]*g+.012,z+zz)))
    for k in range(seg):
        b=((k+1)%seg)*3;a=k*3
        for j in(0,1):F.append((a+j,b+j,b+j+1,a+j+1))
    obj('crown',V,F,M['gold'],hd,solid=.0055,smooth=False,bevel=.0012)
    for zz in(.002,.019):tube('cr',[Vector((sin(2*pi*k/48)*(R[0]+.002),-cos(2*pi*k/48)*(R[1]+.002)+.012,z+zz)) for k in range(49)],.0038,M['gold'],hd)
    for k in range(4):a=2*pi*k/4;ball('cg',(sin(a)*R[0]*1.07,-cos(a)*R[1]*1.07+.012,z+.036),.0085,M['red'],hd);ball('ct',(sin(a)*R[0]*1.07,-cos(a)*R[1]*1.07+.012,z+.080),.0075,M['gold'],hd)
def cloak(M,tor,C):
    U,VN=60,26;V=[Vector((0,0,0))]*((U+1)*(VN+1));F=[(j*(U+1)+i,j*(U+1)+i+1,(j+1)*(U+1)+i+1,(j+1)*(U+1)+i) for j in range(VN) for i in range(U)]
    ob=obj('cloak',V,F,[M['cloak'],M['lining']],tor,sub=1);s=ob.modifiers.new('so','SOLIDIFY');s.thickness=.010;s.offset=1;s.material_offset=1;s.material_offset_rim=0
    ob['W']=C.get('w',1.0);setcloak(ob,0,0,C)
    if C.get('trim'):o2=None
    return ob
def setcloak(ob,ph,walk,C):
    U,VN=60,26;W=ob['W'];i=0;H=C.get('cloaklen',1.29);me=ob.data
    for j in range(VN+1):
        t=j/VN
        for k in range(U+1):
            u=k/U*2-1 # -1..1 across the back
            A=(2.12-.62*min(1,t*2.2)+.10*t)*u # angle from the back
            top=.405-.03*abs(u)-.02*u*u;z=top-H*t
            rx=(.145+.085*min(1,t*3)+.14*t)*W;ry=.115+.085*min(1,t*5)+.12*t+walk*.17*t*t
            fold=t*(.030*sin(u*13+.5*sin(ph))+.014*sin(u*23+ph))*(.4+.6*t);wav=walk*(.05*t*t*sin(ph*2-t*4+u*2))+(1-walk)*.014*t*t*sin(ph+u*3-t*3)
            r1=rx+fold;r2=ry+fold+wav;x=r1*sin(A)+walk*.02*t*t*sin(ph+t*3);y=r2*cos(A)+.01
            if t<.12:y+=.012
            # shoulders: lie over the pauldrons
            if t<.3:
                sh=max(0,1-abs(abs(A)-1.35)/.85)*sin(pi*min(1,t/.3));x*=1+.44*sh;z+=.035*sh
            z+=walk*.10*t*t*max(0,cos(A))+.012*t*sin(u*13)
            me.vertices[i].co=(x,y,z);i+=1
    me.update()
def fur(M,tor,W):
    L=[];r=random.Random(3)
    for k in range(5200):
        a=r.uniform(-2.45,2.45);h=r.gauss(0,1)*.036;b=r.uniform(-pi*.55,pi*.62);R=.05
        rx=.165*W+.03;ry=.125;c=Vector((sin(a)*rx*(1.18 if abs(abs(a)-1.4)<.6 else 1),cos(a)*ry+.004,.405-.02*abs(sin(a))-.075*max(0,-cos(a))))
        nr=Vector((sin(a),cos(a),0));n=(nr*cos(b)+Vector((0,0,1))*sin(b)).normalized();p=c+n*R*.8;d=(n+Vector((0,0,-.75))+Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))*.4).normalized();l=r.uniform(.03,.062)
        L.append([p,p+d*l*.5+n*.004,p+d*l+Vector((0,0,-.01))])
    strands('fur',L,.0032,M['fur'],tor)
def swordmesh(sw,M,C): # grip at the origin, blade along -z
    V=[];F=[];pr=[(-.10,.027),(-.55,.024),(-.86,.019),(-.94,.001)]
    for z,w in pr:V+= [Vector((w,0,z)),Vector((0,-.0055*(w/.027),z)),Vector((-w,0,z)),Vector((0,.0055*(w/.027),z))]
    for i in range(3):
        for k in range(4):F.append((i*4+k,i*4+(k+1)%4,i*4+4+(k+1)%4,i*4+4+k))
    F.append((0,1,2,3));obj('blade',V,F,M['blade'],sw,smooth=False)
    tube('guard',[Vector((-.115,0,-.105)),Vector((-.06,0,-.092)),Vector((0,0,-.09)),Vector((.06,0,-.092)),Vector((.115,0,-.105))],.0115,M['gold'],sw);ball('g1',(.118,0,-.106),.015,M['gold'],sw);ball('g2',(-.118,0,-.106),.015,M['gold'],sw)
    loft('grip',[(-.085,.0145,.0125),(.0,.0165,.0145),(.085,.0135,.012)],M['leather'],sw,seg=12);ball('pommel',(0,0,.105),.026,M['gold'],sw,(1,.6,1));ball('pg',(0,-.014,.105),.011,M['red'],sw,(1,.6,1))
# ---------- posing ----------
def ik(o,nm,target,pole):
    """bend an arm so the hand reaches target (world)"""
    ua,fa,ha=o['ua'+nm],o['fa'+nm],o['ha'+nm];bpy.context.view_layer.update();S=ua.matrix_world.translation;T=Vector(target);L1,L2=.285,.255+.075;d=T-S;D=min(d.length,L1+L2-.002);u=d.normalized()
    a=math.acos(max(-1,min(1,(L1*L1+D*D-L2*L2)/(2*L1*D))));pv=(Vector(pole)-u*Vector(pole).dot(u)).normalized();E=S+(u*cos(a)+pv*sin(a))*L1
    def aim(ob,frm,to,hint):
        z=(frm-to).normalized();x=(hint-z*hint.dot(z)).normalized();y=z.cross(x);R=Matrix((x,y,z)).transposed().to_4x4();ob.matrix_world=Matrix.Translation(frm)@R;bpy.context.view_layer.update()
    s=1 if nm=='l' else -1;aim(ua,S,E,Vector((1,0,0)));aim(fa,E,S+u*D,Vector((1,0,0)))
def pose(o,C,ph,walk):
    for k in('thl','thr','shl','shr','ftl','ftr','ual','uar','fal','far','hal','har','tor','hd','pel'):o[k].rotation_euler=(0,0,0)
    for nm in 'lr':o['fa'+nm].location=(0,0,-.285);o['ha'+nm].location=(0,0,-.255);s=1 if nm=='l' else -1;o['ua'+nm].location=(.226*s*C.get('w',1),0,.345);o['ua'+nm].scale=(1,1,1)
    if walk:
        A={}
        for nm,q in(('l',ph),('r',ph+pi)):
            hip=rad(25)*sin(q)+rad(4);kn=rad(8)+rad(52)*max(0,cos(q))**1.4*(1 if True else 0);A[nm]=hip
            o['th'+nm].rotation_euler=(-hip,0,0);o['sh'+nm].rotation_euler=(kn,0,0);o['ft'+nm].rotation_euler=(hip-kn+ (rad(-14) if sin(q)>.6 else rad(16)*max(0,-sin(q))),0,0)
        o['pel'].location=(0,0,.955-.026*abs(sin(ph)));o['pel'].rotation_euler=(rad(0),rad(2)*cos(ph),rad(5)*sin(ph));o['tor'].rotation_euler=(rad(4),0,rad(-9)*sin(ph));o['hd'].rotation_euler=(rad(-2),0,rad(-8)+rad(4)*sin(ph))
        for nm,q in(('l',ph+pi),('r',ph)):
            s=1 if nm=='l' else -1;sw=rad(20)*sin(q);o['ua'+nm].rotation_euler=(-sw,-s*rad(9),0);o['fa'+nm].rotation_euler=(-rad(24)-rad(12)*max(0,sin(q)),0,0)
        setskirt(o['skirt'],A['l'],A['r'],ph,C);setcloak(o['cloak'],ph,1,C)
        o['sword'].parent=o['scab'];o['sword'].location=(0,0,.12);o['sword'].rotation_euler=(0,0,0);hide(o['sword'],'blade',True)
    else:
        b=sin(ph);o['pel'].location=(0,0,.958);o['thl'].rotation_euler=(rad(-7),-rad(5),rad(16));o['thr'].rotation_euler=(rad(3),rad(6),rad(-20));o['shl'].rotation_euler=(rad(7),0,0);o['ftl'].rotation_euler=(rad(0),rad(3),0);o['ftr'].rotation_euler=(rad(-3),rad(-4),0)
        o['tor'].rotation_euler=(rad(.6)*b,0,rad(-3));o['tor'].scale=(1,1+.006*b,1);o['hd'].rotation_euler=(rad(3)+rad(1)*b,0,rad(-10)+rad(6)*sin(ph));setskirt(o['skirt'],rad(6),rad(-3),ph,C);setcloak(o['cloak'],ph,0,C)
        o['sword'].parent=None;o['sword'].location=(0,-.36,1.0);o['sword'].rotation_euler=(rad(-4),0,0);hide(o['sword'],'blade',False);bpy.context.view_layer.update()
        ik(o,'r',(-.03,-.335,1.115),(-1,.35,-.45));ik(o,'l',(.03,-.35,1.075),(1,.35,-.45))
def hide(e,nm,v):
    for c in e.children:
        if c.name.startswith(nm):c.hide_render=v
# ---------- camera, light, render ----------
def stage(w,h,samples,yaw=40,elev=24,ortho=2.35,cz=.98):
    S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=samples;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.render.threads_mode='AUTO';S.render.film_transparent=True;S.render.resolution_x=w;S.render.resolution_y=h;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
    S.view_settings.view_transform='Standard';S.view_settings.look='None';S.view_settings.exposure=.0
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=ortho;co=bpy.data.objects.new('c',cam);bpy.context.collection.objects.link(co);S.camera=co;d=6;y,e=rad(yaw),rad(elev);p=Vector((-sin(y)*cos(e)*d,-cos(y)*cos(e)*d,sin(e)*d));t=Vector((0,0,cz));co.location=t+p;co.rotation_euler=(-p).to_track_quat('-Z','Y').to_euler()
    W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;n=W.node_tree.nodes;l=W.node_tree.links;bg=n['Background'];tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');l.new(tc.outputs['Generated'],sp.inputs['Vector']);mp=n.new('ShaderNodeMapRange');mp.inputs[1].default_value=-1;l.new(sp.outputs['Z'],mp.inputs[0]);l.new(mp.outputs[0],r.inputs['Fac']);l.new(r.outputs['Color'],bg.inputs['Color'])
    E=r.color_ramp.elements;E[0].position=.40;E[0].color=(.10,.085,.06,1);E[1].position=1;E[1].color=(.75,.95,1.35,1);x=E.new(.5);x.color=(.95,.88,.75,1);x=E.new(.56);x.color=(.42,.52,.7,1);bg.inputs['Strength'].default_value=.85
    def sun(rot,en,col,ang):
        L=bpy.data.lights.new('s','SUN');L.energy=en;L.color=col;L.angle=rad(ang);q=bpy.data.objects.new('s',L);bpy.context.collection.objects.link(q);q.rotation_euler=[rad(a) for a in rot]
    sun((48,0,-78),4.2,(1,.93,.8),3);sun((62,0,150),2.2,(.6,.78,1),8)
def shot(path):bpy.context.scene.render.filepath=path;bpy.ops.render.render(write_still=True)
CH={'caelan':dict(id='caelan',col='#c4151c',sym='spears',cloak='#c4151c',trim=1,crown=1,hairstyle='curly',beard=.013,hair=(.022,.013,.009),w=1.02,face=[('chin-prominent-incr',.4),('l-cheek-bones-incr',.5),('r-cheek-bones-incr',.5)])}

def shell(name,m,hd,prof,seg=32,ex=None,p=2.0,solid=.005,a0=0,a1=2*pi,cy=.012,sub=1):return loft(name,[(z,rx,ry,0,cy) for z,rx,ry in prof],m,hd,seg=seg,sub=sub,cap=False,solid=solid,a0=a0,a1=a1,p=p,mod=ex)
def helm_great(hd,M,C,E):
    ez=E[0][0].z;k=M['steel'];shell('gh',k,hd,[(-.03,.108,.125),(.05,.112,.13),(ez,.113,.132),(ez+.05,.111,.13),(.27,.104,.120),(.292,.085,.098),(.302,.03,.035),(.303,.001,.001)],p=2.5)
    blk=mat('slit',(.003,.003,.003),.9)
    for s in(1,-1):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(s*.044,-.118,ez+.006),rotation=(0,0,s*rad(24)));b=bpy.context.object;b.scale=(.068,.022,.011);b.data.materials.append(blk);b.parent=hd
        for r in range(3):
            for c in range(4):ball('h',(s*(.022+.017*c),-.123+.0075*c,ez-.045-.018*r),.0036,blk,hd)
    tube('cx',[Vector((0,-.124,ez-.10)),Vector((0,-.127,ez)),Vector((0,-.120,.27))],.0085,M['gold'],hd);tube('cy',[Vector((.112*sin(a),-.13*cos(a)+.010,ez+.024)) for a in[(-1.5+3*i/20) for i in range(21)]],.0065,M['gold'],hd)
    for s in(1,-1): # small horns of steel, a northern lord's helm
        tube('horn',[Vector((s*(.085+.075*sin(t*1.5)),.01,.262+.115*t*t+.0*t)) for t in[i/12 for i in range(13)]],.017,M['dsteel'],hd,taper=lambda t:1-.92*t)
def helm_open(hd,M,C,E):
    ez=E[0][0].z;k=M['steel'];shell('oh',k,hd,[(ez+.036,.104,.122),(ez+.06,.106,.125),(ez+.10,.094,.112),(ez+.135,.064,.078),(ez+.158,.025,.03),(ez+.163,.001,.001)])
    tube('rim',[Vector((.107*sin(2*pi*i/40),-.125*cos(2*pi*i/40)+.012,ez+.041)) for i in range(41)],.0075,M['gold'],hd);tube('nas',[Vector((0,-.118,ez+.05)),Vector((0,-.124,ez+.01)),Vector((0,-.128,ez-.022))],.0085,M['gold'],hd)
    for s in(1,-1):
        V=[Vector((s*(.099-.004*j),-.075+.05*i+.012*j*(1 if i<1 else -.6),ez+.03-.05*j)) for j in range(4) for i in range(3)];obj('chk',V,[(j*3+i,j*3+i+1,j*3+i+4,j*3+i+3) for j in range(3) for i in range(2)],k,hd,sub=2,solid=.005)
    r=random.Random(4);L=[]
    for q in range(1500):
        t=r.random();a=r.uniform(-1,1);b=Vector((r.gauss(0,.008),.012+r.gauss(0,.008),ez+.165));pts=[b];v=Vector((a*.12,.35+t*.7,1.3-.5*t)).normalized()
        for i in range(9):v=(v+Vector((0,.10,-.33))).normalized();b=b+v*.043;b.y=max(b.y,.07+.05*(b.z<ez+.05)) if b.z<ez+.1 else b.y;pts.append(b.copy())
        L.append(pts)
    strands('plume',L,.0021,mat('pl',lin(C.get('plume','#e9e2d2')),.6),hd);loft('pt',[(ez+.155,.018,.018,0,.012),(ez+.185,.012,.012,0,.012)],M['gold'],hd,seg=12)
def helm_visor(hd,M,C,E):
    ez=E[0][0].z;k=M['steel'];shell('vb',k,hd,[(-.03,.105,.118),(.04,.108,.122),(ez-.03,.107,.124),(ez+.05,.106,.126),(ez+.11,.088,.108),(ez+.155,.045,.06),(ez+.178,.012,.016),(ez+.182,.001,.001)])
    def beak(v,a,t):
        f=max(0,cos(a))**3;v.y-=.055*f*sin(pi*min(1,t*1.05));return v
    shell('vis',k,hd,[(.045,.111,.126),(.08,.114,.131),(ez-.02,.115,.133),(ez+.012,.114,.134),(ez+.05,.109,.13)],ex=beak,a0=-1.75,a1=1.75,seg=40)
    blk=mat('slit',(.003,.003,.003),.9)
    for s in(1,-1):
        tube('sl',[Vector((s*(.012+.07*i/8),-.166+.0068*i+.0003*i*i*2,ez+.022)) for i in range(9)],.0052,blk,hd)
        for r in range(2):
            for c in range(4):ball('h',(s*(.018+.016*c),-.176+.0105*c+.004*r,ez-.035-.02*r),.0038,blk,hd)
        ball('piv',(s*.114,-.0,ez+.03),.017,M['gold'],hd,(.5,1,1))
    tube('comb',[Vector((0,-.118*cos(a)+.012,ez+.05+.135*sin(a))) for a in[(.1+2.7*i/20) for i in range(21)]],.0075,M['gold'],hd)
    r=random.Random(4);L=[]
    for q in range(1700):
        a=r.uniform(.55,2.9);b=Vector((r.gauss(0,.007),-.112*cos(a)+.012,ez+.055+.13*sin(a)));v=Vector((r.gauss(0,.25),-cos(a)*.8+.25,sin(a)*1.2)).normalized();pts=[b]
        for i in range(5):v=(v+Vector((0,.12,-.10))).normalized();b=b+v*.017;pts.append(b.copy())
        L.append(pts)
    strands('crest',L,.0023,mat('pl',lin(C.get('plume','#b3121a')),.6),hd)
def helm_mask(hd,M,C,E):
    ez=E[0][0].z;k=mat('mask',(.50,.51,.53),.22,1,.05,40,var=.12);blk=mat('slit',(.002,.002,.002),.9)
    def face(v,a,t):
        z=v.z-ez;x=v.x;f=max(0,cos(a));n=math.exp(-(x/.012)**2)*max(0,1-abs((z+.022)/.045));v.y-=.026*n;v.y+=.012*math.exp(-((abs(x)-.03)/.016)**2-((z)/.014)**2);v.y-=.006*math.exp(-(x/.03)**2-((z+.062)/.010)**2);v.y-=.007*math.exp(-((z-.022)/.008)**2)*f;return v
    shell('mk',k,hd,[(ez-.135+.0155*i,.03+.066*min(1,(i/5)**.6) if i<6 else .097,.118 if i>3 else .10+.0045*i) for i in range(16)],ex=face,a0=-1.35,a1=1.35,seg=56)
    for s in(1,-1):ball('ey',(s*.031,-.104,ez+.002),.0125,blk,hd,(1.25,.6,.52))
    tube('mo',[Vector((.026*i/6,-.1115+.0006*i*i,ez-.064+.0006*abs(i))) for i in range(-6,7)],.0028,blk,hd)
    shell('coif',mat('coif',(.02,.006,.008),.9),hd,[(-.03,.10,.115),(ez,.104,.121),(ez+.05,.103,.121),(ez+.10,.085,.104),(ez+.135,.045,.06),(ez+.146,.002,.002)])
    # hood
    def hd2(v,a,t):v.y+=.02*t;v.x*=1+.02*sin(a*7);return v
    shell('hood',M['cloak'],hd,[(-.06,.165,.155),(.0,.142,.142),(.06,.128,.142),(ez,.124,.145),(ez+.06,.12,.142),(ez+.11,.098,.12),(ez+.145,.055,.075),(ez+.155,.002,.002)],ex=hd2,a0=.74,a1=2*pi-.74,seg=48,solid=.012,cy=.02)
CH.update({
'bran':dict(id='bran',col='#128a2e',sym='horse',cloak='#128a2e',trim=1,helm='open',hairstyle='long',beard=.016,hair=(.20,.075,.02),eye=(.05,.16,.12),steel=(.60,.50,.36),w=1.0,plume='#f3ecdc',cloaklen=1.12),
'varen':dict(id='varen',col='#6a1fb0',sym='tower',cloak='#4a1488',helm='great',furcollar=1,steel=(.24,.25,.29),w=1.08,fur=(.022,.018,.02)),
'aldric':dict(id='aldric',col='#f0a800',sym='crown',symcol=(120,20,16),cloak='#e89a00',trim=1,helm='visor',steel=(.78,.79,.82),w=1.05,plume='#c4151c'),
'mask':dict(id='mask',col='#1a1114',sym='mask',symcol=(150,150,158),cloak='#7a0714',helm='mask',steel=(.16,.16,.18),w=1.04,trim=0,cloaklen=1.28,skirt=.52)})
