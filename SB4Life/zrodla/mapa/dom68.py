# Dom 68 (Grawerska 21): stary biały dom z ceglanymi szczytami. x wzdłuż frontu od południa na północ, y w głąb (zachód).
import numpy as np, trimesh, dom62 as d
from wsp import *
from shapely.geometry import box as sb, Point
from shapely import affinity
from shapely.ops import unary_union
Bp,ex,ey=rama((66.9,-148.1),(-7.5,22.0));toW=lambda x,y:Bp+ex*x+ey*y
L,D,HE,HR=23.24,11.0,3.15,8.9
def build(zr):
    from dom18 import ribbon
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(68);g=0.;zb=-1.7;m=D/2;T='Tynk_stary';d.FR='Ramy_stare';d.PAR='Tynk_stary'
    f=lambda y:HE+(HR-HE)*(1-abs(y-m)/m);E,N=(0,0),(1,0)
    # --- front: wnęka z łukiem i drzwiami, okna
    X0,X1=8.35,10.4;luk=sb(X0,-.1,X1,1.45).union(affinity.scale(Point((X0+X1)/2,1.45).buffer(1.,32),(X1-X0)/2,.98))
    ok=[(2.82,.45,.95,1.45),(13.68,.5,.95,1.4),(16.62,.45,1.05,1.5)];kr=[(19.12,1.3,.8,.62),(21.58,1.3,.85,.62)];S=sb(0,zb,L,HE).difference(luk)
    for c,b,a,h in ok+kr: S=S.difference(sb(c-a/2,b,c+a/2,b+h))
    dziura(T,E,N,S)
    R=.62;B=np.array(luk.exterior.coords)
    for a,b in zip(B[:-1],B[1:]): q(T,[a[0],0,a[1]],[b[0],0,b[1]],[b[0],R,b[1]],[a[0],R,a[1]]);q(T,[a[0],R,a[1]],[b[0],R,b[1]],[b[0],0,b[1]],[a[0],0,a[1]])
    dziura(T,(0,R),N,luk);dr=sb(9.15,-.1,X1-.02,2.05);gl=luk.intersection(sb(9.15,2.05,X1-.02,2.4));dziura('Drzwi_stare',(0,R),N,dr,.05);dziura('Czern',(0,R),N,gl,.05)
    for x in np.arange(9.15,X1,.155): bx('Drewno_ciemne',x-.006,x+.006,R-.062,R-.05,-.1,2.05)
    bx('Drewno_ciemne',9.75,9.79,R-.07,R-.05,-.1,2.05);bx('Drewno_ciemne',9.1,X1,R-.09,R-.04,2.03,2.13);bx('Metal_ciemny',9.66,9.72,R-.1,R-.06,.9,1.1)
    bx('Cegla_ruda',X0+.02,9.05,.02,R,-.5,.36);bx('Beton_stary',X0+.02,9.05,.0,R,.36,.42);bx('Beton_stary',X0-.1,X1+.1,-.5,R,-.6,-.1)
    def kwatera(c,b,a,h,n=4,br=0):
        x0,x1=c-a/2,c+a/2;r=.12
        for p,s in (((x0,0),(x0,r)),((x1,r),(x1,0))): q(T,[*p,b],[*s,b],[*s,b+h],[*p,b+h])
        q(T,[x0,0,b],[x1,0,b],[x1,r,b],[x0,r,b]);q(T,[x0,r,b+h],[x1,r,b+h],[x1,0,b+h],[x0,0,b+h]);q('Szyba',[x0,r,b],[x1,r,b],[x1,r,b+h],[x0,r,b+h])
        for x in (x0+.03,c-.035,c+.035,x1-.03): bx('Ramy_stare',x-.03,x+.03,r-.05,r,b,b+h)
        for k in range(n+1): z=b+.02+(h-.04)*k/n;bx('Ramy_stare',x0,x1,r-.045,r,z-.02,z+.02)
        for a_ in ((x0-.07,x0,b-.07,b+h+.07),(x1,x1+.07,b-.07,b+h+.07),(x0,x1,b-.07,b),(x0,x1,b+h,b+h+.07)): bx('Ramy_stare',a_[0],a_[1],-.02,.01,a_[2],a_[3])
    for o in ok: kwatera(*o)
    for z0,z1 in ((1.15,1.6),(.55,.82)): hull('Deski_ciemne',[[x,y,z+k] for x,z in ((16.45,z0),(17.2,z1)) for y in (-.07,-.03) for k in (-.07,.07)])       # zabite deskami
    for c,b,a,h in kr:
        x0,x1=c-a/2,c+a/2;r=.3;q('Czern',[x0,r,b],[x1,r,b],[x1,r,b+h],[x0,r,b+h])
        for p,s in (((x0,0),(x0,r)),((x1,r),(x1,0))): q(T,[*p,b],[*s,b],[*s,b+h],[*p,b+h])
        q(T,[x0,0,b],[x1,0,b],[x1,r,b],[x0,r,b]);q(T,[x0,r,b+h],[x1,r,b+h],[x1,0,b+h],[x0,0,b+h])
        for k in range(1,6): x=x0+a*k/6;cyl('Rdza',[x,.12,b],[x,.12,b+h],.013,5)
        for z in (b+.2,b+.42): cyl('Rdza',[x0,.12,z],[x1,.12,z],.013,5)
    # odpadnięty tynk, zacieki
    r_=lambda P,mt,k: dziura(mt,E,N,Polygon(P).buffer(.05),k)
    r_([(11.55,3.1),(13.6,3.1),(13.45,2.75),(12.9,2.62),(12.3,2.75),(11.6,2.72)],'Tynk_glina',.008);r_([(14.1,3.1),(14.75,3.1),(14.7,2.85),(14.15,2.88)],'Cegla_ruda',.008);r_([(.05,3.1),(1.15,3.1),(.95,2.8),(.5,2.5),(.35,1.9),(.1,1.6)],'Tynk_glina',.008);r_([(.05,1.2),(.4,1.1),(.3,.5),(.05,.4)],'Tynk_glina',.008)
    for _ in range(46):
        x,z=rng.uniform(.3,L-.3),rng.choice([rng.uniform(-.5,.35),rng.uniform(2.6,3.05)]);a,b=rng.uniform(.15,.6),rng.uniform(.06,.2);P=Polygon([(x+a*np.cos(t)*rng.uniform(.6,1),z+b*np.sin(t)*rng.uniform(.6,1)) for t in np.linspace(0,6.28,11)[:-1]]).buffer(0)
        P=P.intersection(S)
        if not P.is_empty: dziura('Tynk_stary2',E,N,P,.004)
    # gwiazda SB i bazgroły (własne)
    cx,cz,r1=20.35,.72,.62;st=[(cx+r*np.sin(np.pi*i/5),cz+r*np.cos(np.pi*i/5)) for i in range(10) for r in ((r1 if i%2==0 else r1*.45),)]
    for _ in range(95):
        a=rng.uniform(0,6.28);k=rng.uniform(.5,1.0);x,z=cx+np.cos(a)*k,cz+np.sin(a)*k*.85;P=Point(x,z).buffer(rng.uniform(.02,.065),3).intersection(S)
        if not P.is_empty and P.geom_type=='Polygon': dziura(['Farba_niebieska','Farba_fiolet','Farba_turkus'][int(rng.integers(3))],E,N,P,.010+.0004*(_%10))
    dziura('Farba_gwiazda',E,N,Polygon(st),.018);W=(E,N,(0,-1));ribbon('Farba_czarna',st+st[:1],.035,*W,.024)
    for i in range(0,10,2): ribbon('Farba_fiolet',[(cx,cz),st[i]],.018,*W,.022)
    napis('Farba_czarna','SB',.3,(cx,0,cz-.02),N,(0,-1),.028);napis('Farba_biala','SB',.25,(cx,0,cz-.02),N,(0,-1),.032)
    def bazgrol(m_,x,z,s,n,w_):
        P=[(x,z)]
        for i in range(n): P.append((x+(i+1)*s*.36+rng.uniform(-.04,.04),z+(s if i%2==0 else 0)*rng.uniform(.6,1.05)-(.1*s if i%3==2 else 0)))
        ribbon(m_,P,w_,*W,.012)
    for a in (('Farba_czarna',11.5,.75,.6,5,.028),('Farba_czarna',14.6,1.0,.32,6,.022),('Farba_turkus',17.6,.85,.36,7,.028),('Farba_turkus',22.15,.95,.3,6,.022),('Farba_szara',21.0,.45,.3,9,.02),('Farba_szara',22.2,.2,.28,5,.02)): bazgrol(*a)
    bx('Metal_ciemny',11.0,11.2,-.1,0,1.0,1.35);bx('Metal_ciemny',8.35,8.52,-.12,0,2.62,2.8);bx('Znak_czerwony',11.02,11.2,-.02,0,1.45,1.55)
    # --- szczyt północny: cegła
    K='Cegla_ruda';pr=[(0,zb),(D,zb),(D,HE),(m,HR),(0,HE)];op=[(.95,-.05,.95,2.0,'wneka0'),(5.35,1.15,.85,1.15,'wneka0'),(7.5,.0,2.35,2.1,'wneka0'),(3.8,3.35,1.0,1.4,'wneka0')];d.PAR=K
    w((L,0),(0,1),D,0,zb,op,K,prof=pr);U=((L,0),(0,1))
    PS=Polygon(pr).buffer(-.12)
    for c,b,a,h,_ in op: PS=PS.difference(sb(c-a/2-.1,b-.1,c+a/2+.1,b+h+.35))
    cegly((L,0),(0,1),(1,0),PS,rng,1500,['Cegla_ruda2','Cegla_ruda3','Cegla_ciemna'])
    for y0,y1,z0,z1 in ((.3,1.65,1.97,2.4),(4.8,5.95,2.3,2.5),(6.2,8.85,2.1,2.45)): bx('Beton_stary',L-.02,L+.03,y0,y1,z0,z1)
    def deski(y0,y1,z0,z1,mt,n,x=L-.06):
        for i in range(n): a,b=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n;bx(mt if rng.random()<.6 else mt+'2',x-.04,x+rng.uniform(0,.015),a+.006,b-.006,z0,z1)
    deski(.48,1.42,-.05,1.95,'Deski_siwe',7);deski(3.3,4.3,3.35,4.75,'Deski_siwe',6)
    for z in (3.6,4.4): bx('Deski_siwe2',L-.05,L-.01,3.32,4.28,z,z+.1)
    bx('Metal_ciemny',L-.04,L+.02,1.25,1.32,.9,1.05)
    q('Szyba',[L-.1,4.93,1.15],[L-.1,5.77,1.15],[L-.1,5.77,2.3],[L-.1,4.93,2.3])
    for y in (4.96,5.35,5.74): bx('Ramy_stare',L-.1,L-.03,y-.035,y+.035,1.15,2.3)
    for z in (1.18,1.8,2.27): bx('Ramy_stare',L-.1,L-.04,4.93,5.77,z-.03,z+.03)
    for y0,y1 in ((6.33,7.48),(7.52,8.67)):
        bx('Brama_sliwka',L-.1,L-.05,y0,y1,0,2.1);q('Szyba',[L-.045,y0+.14,1.2],[L-.045,y1-.14,1.2],[L-.045,y1-.14,1.85],[L-.045,y0+.14,1.85])
        for y in np.arange(y0+.14,y1,.29): bx('Brama_sliwka',L-.045,L-.035,y-.015,y+.015,1.2,1.85)
    for y,z in ((5.2,7.3),(3.85,6.5),(2.2,4.45),(7.85,4.5)): cyl('Czern',[L-.02,y,z],[L+.012,y,z],.11,9)
    # --- szczyt południowy: dół tynkowany, góra z cegły
    op=[(D-2.9,.55,.95,1.35,'okno1'),(D-5.6,.55,.95,1.35,'okno1'),(D-9.1,.55,.95,1.35,'okno1'),(D-5.0,4.1,.9,1.45,'wneka0'),(D-7.2,4.1,.85,1.45,'wneka0')]
    d.PAR=T;U=sb(0,zb,D,3.4);G_=Polygon(pr).difference(U)
    for c,b,a,h,_ in op: U=U.difference(sb(c-a/2,b,c+a/2,b+h));G_=G_.difference(sb(c-a/2,b,c+a/2,b+h))
    w((0,D),(0,-1),D,3.4,zb,op[:3],T,prof=list(Polygon(pr).intersection(sb(0,zb,D,3.4)).exterior.coords)[:-1]);dziura(K,(0,D),(0,-1),G_);cegly((0,D),(0,-1),(-1,0),G_.buffer(-.05),rng,900,['Cegla_ruda2','Cegla_ruda3','Cegla_ciemna'])
    for c,b,a,h,_ in op[3:]: y=D-c;q('Czern',[.25,y+a/2,b],[.25,y-a/2,b],[.25,y-a/2,b+h],[.25,y+a/2,b+h]);bx('Ramy_stare',.02,.08,y-.04,y+.04,b,b+h)
    for P in ([(D-.1,3.35),(D-1.3,3.35),(D-.9,2.6),(D-.15,1.9)],[(D-4.1,1.0),(D-4.8,.7),(D-4.4,.2)],[(1.2,.3),(1.9,.1),(1.5,-.3)]): dziura(K,(0,D),(0,-1),unary_union([Point(np.mean([a for a,_ in P])+rng.normal(0,.28),np.mean([b for _,b in P])+rng.normal(0,.24)).buffer(rng.uniform(.1,.26),2) for _ in range(9)]).intersection(sb(.02,-1.2,D-.02,3.4)),.006)
    # tył (zgadnięty)
    w((L,D),(-1,0),L,HE,zb,[(x,.6,.95,1.3,'okno1') for x in (4,9,14,19)],T)
    # --- dach
    OV=.5;tp=(HR-HE)/m;mt=['Dachowka_stara','Dachowka_stara2','Dachowka_stara3','Dachowka_mech'];a,b=-.35,L+.4;zE=HE-OV*tp*.55
    ub=lambda x,t:(x<-.05 and .12<t<.62 and rng.random()<.6) or (x<.4 and t<.1 and rng.random()<.7)          # wyłamane dachówki od południa
    polac(a,b,-OV,zE,m,HR,rng,mt,30,.32,brak=ub);polac(a,b,D+OV,zE,m,HR,rng,mt,30,.32)
    for x in np.arange(a,b,.42): cyl('Dachowka_stara2',[x,m,HR+.06],[min(b,x+.4),m,HR+.06],.11,7)
    for s,yE in ((-1,-OV),(1,D+OV)):
        hull('Deska_biala',[[x,y,z+k] for x in (b-.02,b+.05) for y,z in ((yE,zE),(m,HR)) for k in (-.12,.16)]);hull('Deski_ciemne',[[x,y,z+k] for x in (a-.04,a) for y,z in ((yE,zE),(m,HR)) for k in (-.12,.1)])
    for x in np.arange(.4,L,.95): bx('Drewno_ciemne',x-.06,x+.06,-OV+.03,0,zE-.02,zE+.1);bx('Drewno_ciemne',x-.06,x+.06,D,D+OV-.03,zE-.02,zE+.1)
    cyl('Miedz',[a,-OV-.06,zE+.0],[b+.1,-OV-.06,zE-.05],.07,8);cyl('Miedz',[L+.1,-OV-.06,zE-.1],[L-.12,-.1,zE-.55],.05,7);cyl('Miedz',[L-.12,-.1,zE-.55],[L-.12,-.1,.3],.05,8)
    for x in (5.0,13.25):
        bx('Cegla_ruda',x-.4,x+.4,m-.3,m+.3,HR-.5,HR+1.15);bx('Cegla_ruda2',x-.47,x+.47,m-.37,m+.37,HR+1.0,HR+1.15);bx('Cegla_ruda3',x-.4,x+.4,m-.3,m+.3,HR+1.15,HR+1.3);bx('Blacha_jasna',x-.5,x+.5,m-.5,m-.28,HR-.35,HR-.2)
    # --- lukarna z desek, otwarte drzwiczki i zasłona
    x0,x1,yf=12.75,14.35,.55;zr_=lambda y:HE+tp*y;z0=zr_(yf)+.05;ze=z0+1.55;zp=ze+.75;yt=lambda z:(z-HE)/tp
    c=(x0+x1)/2;F=Polygon([(x0,z0),(x1,z0),(x1,ze),(c,zp),(x0,ze)]).difference(sb(x0+.18,z0+.1,x1-.2,ze-.12));dziura('Deski_ciemne',(0,yf),N,F);dziura('Czern',(0,yf+.5),N,sb(x0,z0,x1,ze))
    for x,s in ((x0,1),(x1,-1)):
        Q=[[x,yf,z0],[x,yt(ze),ze],[x,yf,ze]];d.add('Deski_ciemne',Q);d.add('Deski_ciemne',Q[::-1])
    for s in (-1,1):
        e=c+s*(x1-x0)/2+s*.35;ze2=ze-.33;A=[[e,yf-.45,ze2],[c,yf-.45,zp+.05],[c,yt(zp)+.1,zp+.05],[e,yt(ze2)+.1,ze2]]
        for k,mt_ in ((.07,'Dachowka_stara'),(0,'Deski_ciemne')): B_=[[p[0],p[1],p[2]+k] for p in A];d.quad(mt_,*B_);d.quad(mt_,*B_[::-1])
        hull('Deski_ciemne',[[p[0],p[1]+o,p[2]+k] for p in A[:2] for o in (-.03,.03) for k in (-.08,.07)])
    for i in range(3): bx('Drewno',x1-.18-.62+i*.2,x1-.18-.43+i*.2,yf-.1,yf-.06,z0+.1,ze-.12)
    n=9
    for i in range(n):
        a_,b_=i/n,(i+1)/n;X=lambda t:x0+.2+t*.75;Z=lambda t:ze-.2-.75*(1-t)**.7;y=yf+.06+.04*(i%2);T_=[[X(a_),y,ze-.14],[X(a_),y,Z(a_)],[X(b_),y,Z(b_)],[X(b_),y,ze-.14]];d.quad('Zaslona' if i%2 else 'Zaslona2',*T_)
    hull('Blacha_jasna',[[x,y,z+k] for x in (x0-.15,x1+.1) for y,z in ((yf,z0+.06),(-.35,HE-tp*.35+.1)) for k in (.04,.07)])
    # --- otoczenie: stara furtka, chwasty, krzaki
    Zt=lambda x,y,h=0:[x,y,zr(x,y)+h]
    for x,y in ((5.0,-2.2),(6.3,-2.5),(7.0,-2.6)): cyl('Rdza',Zt(x,y,-.3),Zt(x,y,1.45),.04,6)
    d.skrzydlo(*Zt(5.0,-2.2),(1.3,-.3),(.1,1.),1.33)
    for h in (.2,.75,1.3): cyl('Farba_turkus2',Zt(5.0,-2.2,h),Zt(6.3,-2.5,h),.022,5)
    for x in np.linspace(5.0,6.3,9): y=-2.2-.23*(x-5);cyl('Farba_turkus2',Zt(x,y,.2),Zt(x,y,1.3),.01,4)
    d.stop()
    for _ in range(330):
        x=rng.uniform(-.5,L+.5);y=-rng.uniform(.1,1.3)**1.2;leaf(Zt(x,y,rng.uniform(.06,.2)),rng,rng.uniform(.12,.26),'Trawa_kepka' if rng.random()<.6 else 'Trawa_sucha',7,.08)
    for _ in range(130): x=L+rng.uniform(.1,.9);y=rng.uniform(0,D);leaf(Zt(x,y,.12),rng,.2,'Trawa_kepka',7,.08)
    d.FR=d.PAR='Drewno_ciemne';return d.G
KALUZA=[(-1.6,5.2),(-2.6,3.4),(-4.6,2.9),(-6.6,4.0),(-7.2,6.2),(-5.8,8.2),(-3.6,8.6),(-2.0,7.4)]
# --- nr 114: spalona stodoła za domem, widoczna od północy
Cp=np.array([32.1,-125.9])
def stodola(zr):
    """układ: x wzdłuż (na północny wschód), y w poprzek; zwęglona więźba na ceglanych filarach"""
    d.G={};bx,cyl=d.bx,d.cyl;rng=np.random.default_rng(114);L_,B_=8.4,5.6;Z='Zweglone';z=min(zr(0,0),zr(L_,B_),zr(L_,0),zr(0,B_));H=2.5;R=5.6
    for x in (.3,L_/2,L_-.3):
        for y in (.3,B_-.3): h=H*rng.uniform(.72,1.);bx('Cegla_ruda3',x-.26,x+.26,y-.26,y+.26,z-.8,z+h)
    for y in (.3,B_-.3):
        cyl(Z,[-.2,y,z+H],[L_+.2,y,z+H],.1,6)
        for x in (1.6,6.4): cyl(Z,[x,y,z-.2],[x,y,z+H],.08,6)
    n=10
    for i in range(n):
        x=-.1+(L_+.2)*i/(n-1);j=rng.uniform(-.06,.06)
        for a,b in ((-.25,1),(B_+.25,-1)):
            if i in (3,) and b==-1: cyl(Z,[x,a,z+H-.15],[x+.3,a+b*1.6,z+H+1.4],.06,5);continue
            cyl(Z,[x,a,z+H-.15],[x+j,B_/2+b*.12,z+R+.1],.06,5)
        if i%3==0: cyl(Z,[x,1.2,z+H+1.25],[x,B_-1.2,z+H+1.25],.06,5);cyl(Z,[x,.3,z+H],[x,B_-.3,z+H],.08,6);cyl(Z,[x,B_/2,z+H],[x,B_/2,z+R],.06,5)
    for y,h in ((1.2,1.25),(B_-1.2,1.25),(B_/2,3.1)): cyl(Z,[-.1,y,z+H+h],[L_+.1,y,z+H+h],.06,5)
    for a,b in ((0,2.4),(L_,6.0)): cyl(Z,[a,.3,z+H-1.4],[b,.3,z+H],.06,5);cyl(Z,[a,B_-.3,z+H-1.4],[b,B_-.3,z+H],.06,5)
    for _ in range(16): x,y=rng.uniform(.5,L_-.5),rng.uniform(.6,B_-.6);a=rng.uniform(0,3.1);l=rng.uniform(.5,1.4);cyl(Z,[x,y,zr(x,y)+.08],[x+np.cos(a)*l,y+np.sin(a)*l,zr(x,y)+rng.uniform(.08,.4)],.06,5)
    for _ in range(140): x,y=rng.uniform(-.6,L_+.6),rng.uniform(-.6,B_+.6);leaf([x,y,zr(x,y)+.15],rng,.25,'Trawa_kepka',7,.09)
    return d.G
