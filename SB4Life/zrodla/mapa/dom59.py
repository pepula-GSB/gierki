# Dom 59 (Zapłocie Małe 128): szary tynk, bordowa blachodachówka, przybudówka pod wspólnym daszkiem, niski garaż na końcu.
# x wzdłuż ściany od ulicy z południa na północ, y w głąb (zachód).
import numpy as np, trimesh, dom62 as d, moduly as mo
from wsp import *
from shapely.geometry import box as sb
Bp,ex,ey=rama((32.4,56.7),(-3.8,8.9));toW=lambda x,y:Bp+ex*x+ey*y
loc=lambda X,Y:((np.array([X,Y],float)-Bp)@ex,(np.array([X,Y],float)-Bp)@ey)
L,LG,D,HE,HR=19.9,23.47,8.8,3.5,8.2
X0,X1,YP=4.66,9.66,-3.3                                                     # przybudówka
GL,GP=np.array([42.5,56.6]),np.array([44.0,60.4]);FU=np.array([37.52,51.285])      # filary bramy, furtka (przy narożniku od bramy, wskazane przez użytkownika na zrzucie z gry)
PODJ=[loc(*p) for p in ((42.4,56.9),(47.0,56.2),(50.0,60.6),(43.9,60.2),(40.4,64.6),(35.8,70.6),(29.6,78.6),(23.9,77.4),(26.0,72.4),(30.8,70.0),(35.6,64.4),(39.2,59.6))]
def blacha(P0,P1,P2,P3,rng,dz=.36,dx=.22):
    """blachodachówka: P0-P1 okap, P3-P2 góra; schodki co rząd i lekka fala"""
    P0,P1,P2,P3=[np.array(p,float) for p in (P0,P1,P2,P3)];h=np.linalg.norm(P3-P0);n=max(1,round(h/dz));N=np.cross(P1-P0,P3-P0);N/=np.linalg.norm(N);N=N if N[2]>0 else -N
    for i in range(n):
        t0,t1=i/n,(i+1)/n;A,B,C,E=P0+(P3-P0)*t0,P1+(P2-P1)*t0,P1+(P2-P1)*t1,P0+(P3-P0)*t1;k=max(1,round(np.linalg.norm(B-A)/dx))
        for j in range(k):
            a,b,c,e=A+(B-A)*j/k,A+(B-A)*(j+1)/k,E+(C-E)*(j+1)/k,E+(C-E)*j/k;m=(a+b)/2;g=(c+e)/2
            for (p,q_,u,v,x,y) in ((a,m,g,e,.05,.085),(m,b,c,g,.085,.05)):
                Q=[p+N*x,q_+N*y,u+N*(y-.035),v+N*(x-.035)];nn=np.cross(Q[1]-Q[0],Q[2]-Q[0]);mt='Blacha_bordo' if (i+j)%7 else 'Blacha_bordo2';d.quad(mt,*(Q if nn[2]>0 else Q[::-1]))
                F=[p,q_,q_+N*y,p+N*x];d.quad('Blacha_bordo2',*F);d.quad('Blacha_bordo2',*F[::-1])
    Q=[P0,P1,P2,P3];nn=np.cross(P1-P0,P2-P0);d.quad('Podbitka_59',*(Q[::-1] if nn[2]>0 else Q))
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(59);zb=-1.6;m=D/2;T='Tynk_59';tp=(HR-HE)/m;f=lambda y:HE+tp*(m-abs(y-m));R='Ramy_59';d.FR=R;d.PAR=R;W=lambda c,b,a,h:(c,b,a,h,'okno1')
    def glif(o,u,c,b,a,h):
        """czerwono malowane glify okien"""
        o=np.array([*o,0.]);u=np.array([*u,0.]);n=np.array([u[1],-u[0],0.])*.006
        for s0,s1 in ((c-a/2-.09,c-a/2),(c+a/2,c+a/2+.05)): d.quad('Glif_59',o+u*s0+n+[0,0,b],o+u*s1+n+[0,0,b],o+u*s1+n+[0,0,b+h],o+u*s0+n+[0,0,b+h])
        for k in (-.04,): P=o+u*(c-a/2-.22)+n*22+[0,0,b+.08];S=o+u*(c+a/2+.22)+n*22+[0,0,b+.08];cyl('Metal_ciemny',list(P),list(S),.012,5)
    # ściana od ulicy
    w((0,0),(1,0),L,HE,zb,[W(2.05,1.2,1.15,1.3),(13.0,.0,.95,2.05,'wneka0'),(16.2,-.05,2.7,2.5,'wneka0')],T);glif((0,0),(1,0),2.05,1.2,1.15,1.3)
    bx('Blacha_bordo2',12.53,13.47,.08,.13,-.05,2.05);bx('Metal_jasny',13.3,13.36,.05,.08,1.0,1.12)
    for i in range(15): x=14.87+i*.18;bx('Deski_ciemne' if i%3 else 'Drewno_ciemne',x,x+.172,.08,.12,-.05,2.45)
    # szczyt od południa
    pr=[(0,zb),(D,zb),(D,HE),(m,HR),(0,HE)];dol=[(1.95,1.25,.85,1.3),(6.15,1.2,1.1,1.35)];gor=[(3.0,4.45,.95,1.55),(5.0,4.55,.95,1.55)]
    w((0,D),(0,-1),D,0,zb,[W(*o) for o in dol+gor],T,prof=pr)
    for o in dol: glif((0,D),(0,-1),*o)
    G_=Polygon(pr).intersection(sb(0,3.75,D,HR-.05))
    for c,b,a,h in gor: G_=G_.difference(sb(c-a/2-.02,b-.02,c+a/2+.02,b+h+.02))
    dziura('Tynk_59z',(0,D),(0,-1),G_,.012)
    for c,b,a,h in gor:
        r=sb(c-a/2-.14,b-.02,c+a/2+.14,b+h+.14).difference(sb(c-a/2-.02,b-.05,c+a/2+.02,b+h+.02));dziura('Tynk_59',(0,D),(0,-1),r,.03)
    for _ in range(60):
        x,z=rng.uniform(.8,D-.8),rng.uniform(3.9,6.6);P=Polygon([(x+rng.uniform(.1,.4)*np.cos(t),z+rng.uniform(.06,.25)*np.sin(t)) for t in np.linspace(0,6.28,9)[:-1]]).buffer(0).intersection(G_.buffer(-.05))
        if not P.is_empty: dziura('Tynk_59z2',(0,D),(0,-1),P,.016)
    # deski pod kalenicą z falistym dołem
    n=26;zd=6.75;hw=(HR-zd)/tp
    for i in range(n): y=m-hw+2*hw*i/n;y1=m-hw+2*hw*(i+1)/n;c=(y+y1)/2;hull('Deski_ciemne',[[-.12-.02*(i%2)+e,yy,z] for e in (0,.05) for yy,z in ((y+.005,zd+.06),(c,zd-.03),(y1-.005,zd+.06),(y+.005,f(y)-.03),(y1-.005,f(y1)-.03))])
    bx('Metal_jasny',-.3,-.12,m-.35,m-.15,7.1,7.3)
    # pas starych dachówek między piętrami
    polac(-.02,D+.02,0,0,1,1,rng,['Podbitka_59'],1,9) if 0 else None
    for i in range(3):
        for j in range(36):
            y0,y1=D*j/36,D*(j+1)/36;a,b=-.72+.24*i,-.72+.24*(i+1)+.03;za,zb_=3.42+.14*i,3.42+.14*(i+1);k=rng.uniform(0,.012);M=['Dach_rudy','Dach_rudy2','Dach_rudy3'][int(rng.choice(3,p=[.5,.3,.2]))];hull(M,[[x,y,z+h] for y in (y0+.004,y1-.004) for x,z in ((a,za+.045+k),(b,zb_+.02)) for h in (0,.03)])
    hull('Podbitka_59',[[x,y,z] for y in (0,D) for x,z in ((-.7,3.28),(0,3.3),(-.7,3.42),(0,3.84))])
    bx('Czern',-.02,0,1.3,1.6,-.35,-.05);dziura('Tynk_59c',(0,D),(0,-1),sb(0,zb,D,.28),.01);dziura('Tynk_59c',(0,0),(1,0),sb(0,zb,X0-.05,.24),.01)
    # tył, szczyt od północy (zgadnięte)
    w((L,D),(-1,0),L,HE,zb,[W(c,1.2,1.1,1.3) for c in (3.5,8,12,16.5)],T);w((L,0),(0,1),D,0,zb,[W(4.4,4.4,1.0,1.4)],T,prof=pr)
    # przybudówka
    HP=2.78;w((X0,YP),(1,0),X1-X0,HP,zb,[W(3.95,.95,.55,1.35)],T);w((X0,0),(0,-1),-YP,HP+.5,zb,[W(1.75,.85,.62,1.4)],T);w((X1,YP),(0,1),-YP,HP+.5,zb,[],T);glif((X0,YP),(1,0),3.95,.95,.55,1.35)
    for a in ((X0-.03,X1+.03,YP-.03,YP),(X0-.03,X0,YP,-.6),(X1,X1+.03,YP,0)): bx('Papa',*a,zb,.22+.0)
    for a,b in (((X0+.45,YP-.06,-.3),(X0+.45,YP-.06,1.3)),((X0+.45,YP-.06,1.3),(X0+.75,YP-.06,1.3)),((X0+.75,YP-.06,1.3),(X0+.75,YP-.06,1.05)),((X0-.06,YP+.1,.3),(X0-.06,YP+1.9,.35))): cyl('PCV_biale',a,b,.035,7)
    bx('Metal_ciemny',X0-1.32,X0-1.2,YP-.42,YP-.3,zb,HP+.02);bx('Beton_plama',X0-1.5,X0,YP+.2,0,zb,.0);bx(R,X0-1.1,X0-.1,-.02,.0,.02,2.1);q('Szyba',[X0-.95,-.03,1.1],[X0-.25,-.03,1.1],[X0-.25,-.03,1.95],[X0-.95,-.03,1.95])
    # --- dach
    a,b=-.85,L+.35;ya=.35;za=f(ya);yo,zo=-.62,za-.40;yc,zc=-3.95,za-1.12;XA,XB=X0-1.6,X1+.55
    blacha([a,ya,za],[b,ya,za],[b,m,HR],[a,m,HR],rng);blacha([a,yo,zo],[XA,yo,zo],[XA,ya,za],[a,ya,za],rng);blacha([XB,yo,zo],[b,yo,zo],[b,ya,za],[XB,ya,za],rng);blacha([XA,yc,zc],[XB,yc,zc],[XB,ya,za+.02],[XA,ya,za+.02],rng)
    ye,ze=D+.55,HE-.55*tp*.7;blacha([a,ye,ze],[b,ye,ze],[b,m,HR],[a,m,HR],rng)
    for x in (a,b):
        for P in (((ya,za),(m,HR)),((yo,zo),(ya,za)),((ye,ze),(m,HR))): hull('Blacha_bordo3',[[x+e,y,z+h] for e in (-.03,.03) for y,z in P for h in (-.17,.1)])
    for x in (XA,XB): hull('Blacha_bordo3',[[x+e,y,z+h] for e in (-.025,.025) for y,z in ((yc,zc),(yo*.2,za-.15)) for h in (-.16,.1)])
    cyl('Blacha_bordo2',[a,m,HR+.06],[b,m,HR+.06],.1,8)
    for x in np.arange(a+.3,b,1.0): cyl('Metal',[x,m,HR+.14],[x,m,HR+.3],.008,4)
    cyl('Metal',[a,m,HR+.3],[b,m,HR+.3],.006,4)
    for x in (a+.1,7.5): cyl('Metal',[x,m,HR+.1],[x,m,HR+1.7],.012,5)
    for x0,x1,y,z in ((a,XA,yo-.06,zo),(XA,XB,yc-.06,zc),(XB,b,yo-.06,zo),(a,b,ye+.06,ze)): cyl('Metal_brazowy',[x0,y,z],[x1,y,z],.07,8)
    for x,y in ((.12,-.08),(X1+.1,-.1),(14.5,-.08)): cyl('Metal_brazowy',[x,yo,zo-.05],[x,y,zo-.5],.045,7);cyl('Metal_brazowy',[x,y,zo-.5],[x,y,.0],.045,7)
    bx('Klinkier',6.4,7.65,m-.6,m+.1,f(m-.6)-.3,HR+1.0);bx('Metal_ciemny',6.3,7.75,m-.7,m+.2,HR+1.0,HR+1.14)
    for j in range(16): z=HR-.8+j*.11;bx('Klinkier_jasny',6.395,7.655,m-.605,m+.105,z,z+.014)
    N=np.array([0,-tp,1]);N/=np.linalg.norm(N);B=lambda x,y,h:np.array([x,y,f(y)])+N*h;hull('Metal_ciemny',[B(x,y,h) for x in (7.95,8.85) for y in (1.35,2.15) for h in (0,.15)]);hull('Szyba_jasna',[B(x,y,h) for x in (8.04,8.76) for y in (1.42,2.08) for h in (.1,.165)])
    # antena siatkowa na maszcie
    x,y,z=XA+1.5,yc+.9,zc+.25;cyl('Metal',[x,y,z],[x,y,z+2.1],.022,6)
    for i in range(9): t=-.55+i*.14;cyl('Metal_jasny',[x-.4,y-.18-.22*(1-(t/.6)**2),z+1.9+t],[x+.4,y-.18-.22*(1-(t/.6)**2),z+1.9+t],.008,4)
    for s in (-.4,0,.4):
        for i in range(8): t,u=-.55+i*.14,-.55+(i+1)*.14;cyl('Metal_jasny',[x+s,y-.18-.22*(1-(t/.6)**2),z+1.9+t],[x+s,y-.18-.22*(1-(u/.6)**2),z+1.9+u],.009,4)
    # niski garaż
    w((L,0),(1,0),LG-L,2.75,zb,[(1.75,-.05,2.4,2.15,'wneka0')],T);w((LG,0),(0,1),D*.75,2.75,zb,[],T);w((LG,D*.75),(-1,0),LG-L,2.75,zb,[],T);bx('Trafo_szary',L+.55,L+2.95,.1,.15,-.05,2.1)
    hull('Eternit_falisty',[[x,y,z+h] for x in (L-.02,LG+.5) for y,z in ((-.95,2.72),(D*.75+.3,3.2)) for h in (0,.06)]);bx(R,L,LG+.5,-.97,-.92,2.6,2.76)
    # --- ogrodzenie
    Z=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h];lc=lambda p:np.array(loc(*p))
    def filar(p,u,r,h):
        u=np.array(u)/np.hypot(*u);v=np.array([-u[1],u[0]]);z=zr(*p);hull('Beton_slup',[[*(np.array(p)+u*i*r+v*j*r),z+k] for i in (-1,1) for j in (-1,1) for k in (-.5,h)]);hull('Beton_jasny',[[*(np.array(p)+u*i*(r-.05)+v*j*(r-.02)),z+k] for i in (-1,1) for j in (-1,1) for k in (h,h+.05)])
    A,E_=lc(GL),lc(GP);u=(E_-A)/np.hypot(*(E_-A))
    for p in (A-u*.36,E_+u*.36): filar(p,u,.33,1.55)
    # brama: pręty na dwóch ramach, niższa w środku
    l=np.hypot(*(E_-A));H=lambda s:1.5-.16*np.sin(np.pi*s/l);P=lambda s,h:[*(A+u*s),zr(*(A+u*s))+h];k=34
    _in=lc((24.,66.))-A;_in=_in-u*(_in@u)
    for pol in (0,1):
      d.skrzydlo(*P(0 if pol==0 else l,0),u*(1-2*pol),_in,l/2)
      for i in range(k//2*pol,k//2*(pol+1)):
        s,t=l*i/k,l*(i+1)/k
        for h in (lambda s:.2,lambda s:H(s)-.17): cyl('Brama_59',P(s,h(s)),P(t,h(t)),.034,6)
      for i in range(k//2*pol+pol,k//2*(pol+1)+pol): s=.06+(l-.12)*i/k;cyl('Brama_59',P(s,.07),P(s,H(s)),.015,5)
      for s in ((.04,l/2-.045),(l/2+.045,l-.04))[pol]: cyl('Brama_59',P(s,.07),P(s,H(s)-.1),.035,6)
      d.stop()
    hull('Beton_stary',[Z(A+u*s+np.array([-u[1],u[0]])*t,h) for s in (-.1,l+.1) for t in (-.18,.18) for h in (-.4,.05)])
    # siatka na podmurówce, furtka z grubymi słupami
    F=lc(FU);W1,W2=lc((20.72,44.47)),lc((38.3,51.6));u1=(W2-W1)/np.hypot(*(W2-W1));v1=np.array([-u1[1],u1[0]]);F1,F2=F-u1*.62,F+u1*.62
    for a_,b_ in ((W1,F1-u1*.22),(W2,A-u*.75),(E_+u*.75,lc((50.6,68.4)))):
        n=max(1,round(np.hypot(*(b_-a_))/2.6))
        for i in range(n):
            p,s=a_+(b_-a_)*i/n,a_+(b_-a_)*(i+1)/n;q('Siatka',Z(p,.08),Z(s,.08),Z(s,1.4),Z(p,1.4));vv=np.array([-(s-p)[1],(s-p)[0]])/np.hypot(*(s-p));hull('Beton_jasny',[Z(c+vv*e,h) for c in (p,s) for e in (-.07,.07) for h in (-.35,.1)])
    for p in (F1,F2): filar(p,u1,.2,1.55)
    bx('Znak_bialy',*(lambda c:(c[0]-.02,c[0]+.02,c[1]-.02,c[1]+.02))(F2),zr(*F2)+1.6,zr(*F2)+1.62)
    _s=1 if (lc((33.,60.))-F)@v1>0 else -1;c0,c1=F-v1*2.2*_s,F+v1*2.6*_s;n=5
    for i in range(n): p=c0+(c1-c0)*(i+.5)/n;t=(c1-c0)/np.hypot(*(c1-c0));s=np.array([-t[1],t[0]]);hull('Plyta' if i%2 else 'Plyta2',[Z(p+t*e*np.hypot(*(c1-c0))/n*.48+s*g,h) for e in (-1,1) for g in (-.5,.5) for h in (-.08,.05)])
    # buda
    b0=lc((26.9,48.7));M=lambda a_,b_,h:Z(b0+u1*a_+v1*b_,h);z0=Z(b0)[2];K=lambda a_,b_,h:[*(b0+u1*a_+v1*b_),z0+h]
    hull('Buda_59',[K(i*.6,j*.5,h) for i in (-1,1) for j in (-1,1) for h in (0,.95)]);hull('Buda_59',[K(i*.6,j,h) for i in (-1,1) for j,h in ((-.5,.95),(.5,.95),(0,1.45))])
    for j in (-1,1): hull('Blacha_bordo3',[K(i*.75,y,h+e) for i in (-1,1) for y,h in ((0,1.5),(j*.68,.84)) for e in (0,.05)])
    # altana i trzepak
    c=lc((45.6,68.6));z=Z(c)[2];Ka=lambda a_,b_,h:[c[0]+a_,c[1]+b_,z+h]
    for i in (-1,1):
        for j in (-1,1): cyl('Buda_59',Ka(i*1.4,j*1.4,-.2),Ka(i*1.4,j*1.4,2.3),.06,6)
    for i,j,i2,j2 in ((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1)):
        for h in (.1,.8): cyl('Buda_59',Ka(i*1.4,j*1.4,h),Ka(i2*1.4,j2*1.4,h),.035,5)
        for t in np.linspace(0,1,13): cyl('Buda_59',Ka(1.4*(i+(i2-i)*t),1.4*(j+(j2-j)*t),.1),Ka(1.4*(i+(i2-i)*t),1.4*(j+(j2-j)*t),.8),.03,4)
    hull('Blacha_bordo',[Ka(i*1.9,j*1.9,2.25) for i in (-1,1) for j in (-1,1)]+[Ka(0,0,3.2)])
    for p in ((40.6,67.2),(42.4,64.6)): p=lc(p);cyl('Metal_brazowy',Z(p,-.2),Z(p,1.9),.04,6);cyl('Metal_brazowy',[p[0]-.6,p[1],Z(p,1.9)[2]],[p[0]+.6,p[1],Z(p,1.9)[2]],.03,6)
    # krzewy (kopiowane moduły) i słupy
    for n_,p,s in (('Krzew_czerwony',(34.4,52.7),1.0),('Krzew_czerwony',(33.9,56.2),.32),('Krzew_zloty',(39.2,55.4),.5),('Krzew_bialy',(35.0,57.4),.42),('Krzew_bialy',(34.7,58.8),.36),('Krzew_bialy',(45.2,63.0),.3)): mo.postaw(zr,n_,*lc(p),(rng.uniform(-1,1),.5),s,s*rng.uniform(.9,1.1))
    mo.postaw(zr,'Slup_beton',*lc((40.6,53.5)),(1,0));mo.postaw(zr,'Slup_drewniany',*lc((41.7,54.6)),u)
    for _ in range(200): t=rng.uniform(0,1);p=W1+(W2-W1)*t+v1*rng.normal(0,.22);leaf(Z(p,.1),rng,rng.uniform(.14,.3),'Trawa_kepka',5,.07)
    d.FR=d.PAR='Drewno_ciemne';return d.G
_t=lambda M_,x,y,h,w,o:(M_,x,y,h,w,o,'059','Dom 59')
DRZ=[_t('Plantation pine',45.0,61.9,6.0,4.0,'Sosna'),_t('Birch',23.6,46.6,7.5,4.6,'Brzoza brodawkowata'),_t('Hornbeam',27.2,45.6,4.4,3.8,'Jabłoń'),_t('Hedge cypress',35.0,50.6,2.0,1.3,'Żywotnik (tuja)'),_t('Hedge cypress',33.4,50.0,1.7,1.2,'Żywotnik (tuja)'),_t('Hedge cypress',31.9,49.4,1.5,1.1,'Żywotnik (tuja)'),_t('Juniper',40.6,57.4,1.1,2.2,'Jałowiec'),
 _t('Hornbeam',36.5,74.5,5.0,4.6,'Jabłoń'),_t('Hazel',41.5,72.5,4.2,4.2,'Jabłoń'),_t('Hornbeam',32.5,81.5,5.2,4.6,'Jabłoń'),_t('Hedge cypress',38.6,53.4,3.4,2.0,'Świerk lub jałowiec')]
