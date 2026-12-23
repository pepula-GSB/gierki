# Lasek przy Zapłociu za bramą Pepuli, wg zdjęcia z ulicy. Układ jak dom143.
import numpy as np, trimesh, dom62 as d, dom143 as p
def seg(m,a,b,r0,r1,n=3):
    """gałąź bez denek, zwężana"""
    a,b=np.array(a,float),np.array(b,float);v=b-a;v/=np.linalg.norm(v)+1e-9;u=np.cross(v,[.3,.8,.5]);u/=np.linalg.norm(u);w=np.cross(v,u);T=[]
    for i in range(n):
        p0,p1=[u*np.cos(q)+w*np.sin(q) for q in (2*np.pi*i/n,2*np.pi*(i+1)/n)];A,B,C,D=a+p0*r0,a+p1*r0,b+p1*r1,b+p0*r1;T+=[A,B,C,A,C,D]
    d.add(m,T)
@d.roslina('drzewo')
def bare(zr,x,y,H,rng,r0=.2,lean=(0,0),spread=.36,m='Galezie_szare',depth=5,stems=1):
    """bezlistne drzewo: rozgałęzienia losowe"""
    ends=[]
    def grow(a,dr,l,r,k):
        dr=dr/np.linalg.norm(dr);b=a+dr*l;seg(m,a,b,r,r*.66,7 if k<2 else 4 if k<4 else 3)
        if k>=depth: ends.append(b);return
        n=3 if k in(1,2) else 2
        for j in range(n):
            q=rng.uniform(0,6.28);s=spread*rng.uniform(.6,1.25);v=np.array([np.cos(q)*s,np.sin(q)*s,0]);nd=dr*(1 if j else 1.05)+v*(1 if j else .45)+[0,0,.16]
            grow(a+dr*l*(1 if j<2 else rng.uniform(.6,.95)),nd,l*rng.uniform(.68,.86),r*.64,k+1)
    z=zr(x,y)
    for s in range(stems): q=s*2.5;grow(np.array([x+np.cos(q)*.2*(stems>1),y+np.sin(q)*.2*(stems>1),z-.3]),np.array([lean[0]+np.cos(q)*.1*(stems>1),lean[1]+np.sin(q)*.1*(stems>1),1.]),H*.27,r0,0)
    return ends
@d.roslina('sosna')
def pine(zr,x,y,H,R,rng,m='Sosna'):
    z=zr(x,y);d.cyl('Kora_sosny',[x,y,z-.3],[x+.2,y,z+H*.96],.13,7)
    for k in range(int(9+H*2)):
        h=rng.uniform(.3,1.0)*H;rr=R*np.sin(np.clip((1.06-h/H)/.76,0,1)*np.pi*.7)+.2;q=k*2.4;c=np.array([x+np.cos(q)*rr*rng.uniform(.4,.95),y+np.sin(q)*rr*rng.uniform(.4,.95),z+h]);d.cyl('Kora_sosny',[x+.1,y,c[2]-.45],c,.028,4);p.blobm(m,*c,rng.uniform(.42,.75),.6,rng)
def build(zr):
    from dom85 import leaf
    d.G={};rng=np.random.default_rng(77)
    # wysokie bezlistne przy granicy działki
    bare(zr,18.9,.4,15.5,rng,.2,(-.03,.0),.34,stems=2);bare(zr,20.9,1.6,14,rng,.18,(.04,.03),.34,stems=2)
    # młode sosny i drobne pnie
    pine(zr,21.8,-5.0,8.6,2.1,rng);pine(zr,24.6,-2.3,7.6,1.7,rng);pine(zr,23.2,1.6,6.4,1.7,rng)
    # ogłowione drzewo z jemiołą przy samej ulicy i dwa pnie obok
    e=[];KL=[]
    for a in ((28.9,-4.5,12,rng,.42,(.16,-.1),.42,'Kora_szara',5),(28.3,-2.9,12.5,rng,.24,(-.05,.02),.28,'Kora_szara',5),(27.2,-1.3,11.5,rng,.2,(-.07,.05),.3,'Kora_szara',5)):
        k=d.start('jemiolowe',a[0],a[1],zr(*a[:2]));n_=bare(zr,*a);e+=n_;KL+=[k]*len(n_)
    d.stop()
    E=np.array(e);KL=np.array(KL);wy=E[:,2]>np.median(E[:,2]);top=E[wy];KL=KL[wy]
    for i_ in rng.choice(len(top),34,replace=False):
        c=top[i_];d.wroc(str(KL[i_]))
        p.blobm('Jemiola',*(c-[0,0,.3]),rng.uniform(.3,.62),.85,rng)
        for _ in range(4): leaf(c+rng.normal(0,.3,3)-[0,0,.3],rng,.4,'Jemiola',6,.09)
    d.stop()
    for x,y in ((31.5,-1.6),(34.2,1.2),(37.5,2.6)): bare(zr,x,y,9.5,rng,.16,(.02,.02),.34)
    # jasne drzewko i krzaki przy płocie
    for x,y,h,m,k in ((15.9,2.2,6.8,'Liscie_blade',9),):
        d.start('drzewo',x,y,zr(x,y))
        for c in bare(zr,x,y,h,rng,.12,(-.2,0),.42,depth=4): leaf(c,rng,.7,m,k,.11)
    d.stop()
    for x,y,r,m in ((17.4,-4.8,1.0,'Liscie_jasne'),(20.2,-3.2,.9,'Liscie_jasne'),(23.0,-.6,1.1,'Liscie_jasne'),(26.2,-4.2,.7,'Galezie'),(12.4,-6.2,1.0,'Kwiaty')):
        z=zr(x,y);d.start('krzak',x,y,z)
        for _ in range(26):
            q=rng.uniform(0,6.28);l=rng.uniform(.2,1)*r;e_=np.array([x+np.cos(q)*l,y+np.sin(q)*l,z+rng.uniform(.5,1.5)*r]);d.cyl('Deski',[x,y,z-.1],e_,.012,3)
            if m!='Galezie': leaf(e_,rng,.4,m,9,.09)
    d.stop()
    # stary płot między działkami
    P=[(18.75,-9.55),(18.0,1.0),(16.3,11.5)]   # granica działki Pepuli od wschodu
    for a,b in zip(P[:-1],P[1:]):
        a,b=np.array(a),np.array(b);l=np.hypot(*(b-a));v=(b-a)/l;n=int(l/.15)
        for i in range(n):
            c=a+v*(i+.5)*l/n;z=zr(*c);h=1.35+rng.uniform(-.06,.05);d.add('Sztachety',trimesh.convex.convex_hull(np.array([[*(c+v*s),z+q] for s in (-.05,.05) for q in (.05,h)]+[[*(c+v*s+np.array([-v[1],v[0]])*.02),z+q] for s in (-.05,.05) for q in (.05,h)]+[[*c,z+h+.07]])).triangles)
        for h in (.4,1.1): d.cyl('Sztachety',[*a,zr(*a)+h],[*b,zr(*b)+h],.025,4)
    marysia(zr,rng)
    return d.G

def marysia(zr,rng):
    """ogrodzenie Maryśki: siatka od ostatniego słupka Pepuli przez narożnik i wzdłuż Grawerskiej, potem sztachety od północy"""
    e=p.L(p.POSTS[-1]);P=[tuple(e),(-2.6,-21.45),(-6.4,-23.5),(-11.0,-25.45),(-11.6,-22.6),(-11.88,-18.5),(-11.85,-13.0),(-12.0,-9.0),(-12.3,-5.5),(-12.3,10.6)]   # wg czerwonej linii użytkownika
    def post(x,y,h=1.45): z=zr(x,y);d.cyl('Metal_ciemny',[x,y,z-.4],[x,y,z+h],.03,6)
    for a,b in zip(P[:-1],P[1:]):
        a,b=np.array(a,float),np.array(b,float);n=max(1,round(np.hypot(*(b-a))/2.8));Q=[a+(b-a)*i/n for i in range(n+1)]
        for u,v in zip(Q[:-1],Q[1:]):
            zu,zv=zr(*u),zr(*v);d.quad('Siatka',[*u,zu],[*v,zv],[*v,zv+1.4],[*u,zu+1.4])
    N=[(-12.3,10.6),(-12.2,15.6),(-.5,16.2)]
    for a,b in zip(N[:-1],N[1:]):
        a,b=np.array(a),np.array(b);l=np.hypot(*(b-a));v=(b-a)/l;w=np.array([-v[1],v[0]]);n=int(l/.135)
        for i in range(n):
            c=a+v*(i+.5)*l/n;z=zr(*c);h=1.25+rng.uniform(-.02,.02);d.add('Sztachety_rude',trimesh.convex.convex_hull(np.array([[*(c+v*s+w*k),z+q] for s in (-.048,.048) for k in (-.011,.011) for q in (.06,h)]+[[*c,z+h+.06]])).triangles)
        for h in (.35,1.0): d.cyl('Sztachety_rude',[*(a-w*.03),zr(*a)+h],[*(b-w*.03),zr(*b)+h],.03,5)
        for i in range(int(l/2.4)+1): c=a+v*min(l,i*2.4)-w*.07;z=zr(*c);d.bx('Sztachety_rude',c[0]-.05,c[0]+.05,c[1]-.05,c[1]+.05,z-.4,z+1.2)
    # drzewa w narożniku: przycięte przed siatką, brzozy za nią
    from dom85 import leaf
    d.start('drzewo',-3.9,-20.4,zr(-3.9,-20.4))
    for c in bare(zr,-3.9,-20.4,6.5,rng,.15,(.03,0),.5,'Kora_szara',4): leaf(c,rng,.5,'Liscie_blade',5,.09)
    for x,y,h in ((-2.9,-15.2,10.5),(.2,-14.6,11.5),(-6.2,-9.2,9.0)):
        d.start('brzoza',x,y,zr(x,y))
        for c in bare(zr,x,y,h,rng,.15,(rng.uniform(-.06,.06),0),.3,'Brzoza',4): leaf(c-[0,0,.2],rng,.75,'Liscie_wiosna',9,.1)
    d.stop()
    # kwiaty w trawie przy siatce
    for _ in range(420):
        t=rng.uniform(0,1);x=1.2-12*t+rng.uniform(-.8,.8);y=-20.3+5.2*t**1.6-rng.uniform(0,2.2);z=zr(x,y)+.09;q=.026;m='Mlecz' if rng.random()<.65 else 'Fiolet'
        for T in ([[x-q,y,z],[x+q,y,z],[x,y+q,z+.05]],[[x,y-q,z+.02],[x+q,y+q,z+.02],[x-q,y+q,z+.06]]): d.add(m,T);d.add(m,T[::-1])
