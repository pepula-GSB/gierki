# Grawerska 43: dom 2, budynek 118 i wspólny wjazd. Ściany niewidoczne na zdjęciach zgadnięte.
import numpy as np, dom62 as d, moduly as mo
from wsp import *
from kup_domy import U,pocz,siatka,skrzydlo,slupek
from kup3 import fala
U2=U((-39.1,76.3),(-45.2,94.5));U118=U((-50.3,49.3),(-56.6,47.1));SW=U((0,0),(1,0))
DR2=[('Wjazd_2','Pobocze',[(-21.6,62.4),(-20.3,57.6),(-23.4,57.0),(-30.2,55.6),(-35.6,56.8),(-36.4,61.2),(-31.8,63.2),(-24.8,62.4)]),('Plac_2','Pobocze',[(-30.0,79.4),(-30.8,73.6),(-34.2,72.4),(-35.6,76.6),(-33.6,79.8)]),('Sciezka_2','Plac',[(-34.8,60.2),(-36.0,59.8),(-38.2,70.8),(-37.6,78.6),(-36.6,82.6),(-35.6,82.2),(-36.6,78.4),(-37.2,70.8)]),('Opaska_2','Plyta_szara',[(-39.2,96.0),(-44.6,97.8),(-56.2,94.0),(-55.6,92.0),(-45.4,95.3),(-40.6,87.6),(-38.6,88.2),(-40.2,92.4)])]
def d2(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(2);T='Tynk_2';C='Cokol_2';zb=-1.6;XN=19.2;X0=5.9;D=10.84;yk=5.2;ZE,ZK=3.9,8.85;d.FR=d.PAR='PCV_biale';M=('Dach_2','Dach_2b');O='Czarny_2'
    yz=9.0;zz=4.3
    def fm(y): return ZE+(ZK-ZE)*y/yk if y<=yk else ZK-(ZK-zz)*(y-yk)/(yz-yk) if y<=yz else zz-.82*(y-yz)
    ZW=fm(D);XS=3.525;ZS=8.0;fs=lambda y:ZS-(ZS-ZE)*abs(y-XS)/XS;xc=9.5;hw=3.6;ZC=8.15;fc=lambda x:ZC-(ZC-ZE)*abs(x-xc)/hw
    # ściana wschodnia: bramy garażowe, szczyt z gankiem, część południowa
    w((0,0),(1,0),X0,ZE,zb,[(2.9,.95,1.2,1.7,'okno')],T);bx('Roleta_2',2.3,3.5,.02,.08,.95,2.65)
    pr=[(0,zb),(7.2,zb),(7.2,ZE),(3.6,ZC-.06),(0,ZE)];w((X0,-1.0),(1,0),7.2,0,zb,[(1.5,1.2,.95,1.4,'okno'),(3.6,.15,1.0,2.15,'drzwi'),(5.6,1.2,1.1,1.45,'okno'),(2.95,4.35,.95,1.5,'okno'),(4.25,4.35,.95,1.5,'okno')],T,prof=pr)
    for a,z in ((1.5,1.2),(4.25,4.35)): bx('Roleta_2',X0+a-.47,X0+a+.47,-.98,-.93,z+.5*(z<2),z+1.45)
    bx('Drzwi_2',X0+3.1,X0+4.1,-.98,-.9,.15,2.3)
    w((X0,0),(0,-1),1.0,ZE,zb,[],T);w((X0+7.2,-1.0),(0,1),1.0,ZE,zb,[],T)
    w((13.1,0),(1,0),XN-13.1,ZE,zb,[(1.55,.25,2.1,2.25,'otwor'),(4.3,.25,2.4,2.25,'otwor')],T)
    for x0,x1 in ((13.6,15.7),(16.2,18.6)): bx('Brama_2',x0,x1,.1,.16,.2,2.5);[bx('Roleta_2',x0,x1,.085,.11,z,z+.02) for z in np.arange(.42,2.45,.21)]
    for x in (13.35,15.95,18.9): bx('Tynk_2b',x-.12,x+.12,-.05,0,zb,ZE)
    # szczyty
    w((XN,0),(0,1),D,0,zb,[(2.0,1.15,.95,1.45,'okno'),(4.6,1.15,.95,1.45,'okno'),(7.6,-.35,.8,2.0,'drzwi'),(3.6,4.5,.95,1.45,'okno'),(5.3,4.5,.95,1.45,'okno')],T,prof=[(0,zb),(D,zb),(D,ZW),(yz,zz-.06),(yk,ZK-.07),(0,ZE)])
    for y in (3.6,5.3): bx('Roleta_2',XN-.08,XN-.02,y-.47,y+.47,4.5,5.95)
    for y,z in ((2.0,1.15),(4.6,1.15),(3.6,4.5),(5.3,4.5)): [bx('Tynk_2b',XN,XN+.04,y+s*.62-.12,y+s*.62+.12,z-.12,z+1.6) for s in (-1,1)];bx('Tynk_2b',XN,XN+.04,y-.74,y+.74,z+1.46,z+1.62)
    bx('Drzwi_2',XN-.06,XN+.02,7.2,8.0,-.35,1.65)
    w((X0,D),(0,-1),D,0,zb,[],T,prof=[(0,zb),(D,zb),(D,ZE),(D-yk,ZK-.07),(D-yz,zz-.06),(0,ZW)])
    w((0,7.05),(0,-1),7.05,0,zb,[(2.4,.9,1.1,1.5,'okno'),(4.0,.9,1.1,1.5,'okno'),(3.5,4.6,1.0,1.3,'okno')],T,prof=[(0,zb),(7.05,zb),(7.05,ZE),(7.05-XS,ZS-.07),(0,ZE)]);bx('Tynk_2b',-.22,0,1.0,5.8,2.62,2.78)
    w((X0,7.05),(-1,0),X0,ZE,zb,[(3.0,.1,1.8,2.2,'balkon')],T);w((XN,D),(-1,0),XN-X0,ZW,zb,[],T)
    for a in ((-.02,X0,-.02,0),(X0-.02,X0+7.22,-1.02,-1.0),(13.1,XN+.02,-.02,0),(XN,XN+.02,0,7.18),(XN,XN+.02,8.02,D),(X0,XN,D,D+.02),(-.02,0,0,7.05),(0,X0,7.05,7.07)): bx(C,*a,zb,.22 if a[0]==13.1 else .72)
    # dachy
    o=.6
    gont([(X0-.1,-o),(XN+o+.2,-o),(XN+o+.2,yk),(X0-.1,yk)],lambda x,y:ZE+(ZK-ZE)*y/yk+.06,M,(0,1),.33,.03);gont([(X0-.1,yk),(XN+o+.2,yk),(XN+o+.2,yz),(X0-.1,yz)],lambda x,y:fm(y)+.06,M,(0,-1),.33,.03);gont([(X0-.1,yz),(XN+o+.2,yz),(XN+o+.2,D+.9),(X0-.1,D+.9)],lambda x,y:fm(y)+.06,M,(0,-1),.33,.03)
    gont([(-o-.2,-o),(X0,-o),(X0,XS),(-o-.2,XS)],lambda x,y:fs(y)+.06,M,(0,1),.33,.03);gont([(-o-.2,XS),(X0,XS),(X0,7.05+o),(-o-.2,7.05+o)],lambda x,y:fs(y)+.06,M,(0,-1),.33,.03)
    ym=lambda x:(fc(x)-ZE)/(ZK-ZE)*yk+.02
    for s in (-1,1): e=xc+s*(hw+.45);gont([(e,-1.9),(xc,-1.9),(xc,ym(xc)),(e,ym(e))],lambda x,y:fc(x)+.07,M,(-s,0),.33,.03);deska((e,-1.9,fc(e)+.08),(xc,-1.9,ZC+.08),O,.24,.04);deska((e,-1.9,fc(e)+.07),(e,-.55,fc(e)+.07),O,.18);listwa((e,ym(e),fc(e)+.07),(xc,ym(xc),ZC+.07),'Dach_2b',.05)
    listwa((xc,-1.9,ZC+.12),(xc,ym(xc),ZC+.12),'Dach_2');listwa((X0-.1,yk,ZK+.11),(XN+o+.2,yk,ZK+.11),'Dach_2');listwa((-o-.2,XS,ZS+.11),(X0+.4,XS,ZS+.11),'Dach_2')
    x=XN+o+.2
    for a,b in (((-o),yk),(yk,yz),(yz,D+.9)): deska((x,a,fm(a)+.08),(x,b,fm(b)+.08),O,.26,.04)
    for a,b in ((-o,XS),(XS,7.05+o)): deska((-o-.2,a,fs(a)+.08),(-o-.2,b,fs(b)+.08),O,.26,.04)
    deska((X0-.1,yk,ZK+.08),(X0-.1,D+.9,fm(D+.9)+.08),O,.2)
    for x0,x1,y,z in ((13.3,XN+.8,-o-.08,fm(-o)),(-.8,X0-.2,-o-.08,fs(-o)),(X0,XN+.8,D+.98,fm(D+.9)),(-.8,X0,7.73,fs(7.65))): cyl(O,[x0,y,z],[x1,y,z],.075,8)
    for p in (((XN+.1,-.65,3.3),(XN+.1,-.1,2.9)),((XN+.1,-.1,2.9),(XN+.1,-.1,-.9)),((-.1,-.1,3.4),(-.1,-.1,-.2)),((XN+.1,D+.1,1.8),(XN+.1,D+.1,-1.2))): cyl(O,*p,.055,8)
    for x in (15.0,17.6,2.0,3.7):
        F=(lambda y:fm(y)) if x>6 else fs
        for m,e,h in ((O,0,.1),('Szyba_jasna',.08,.13)): hull(m,[[x+a,y,F(y)+k] for a in (-.4+e,.4-e) for y in (1.5+e,2.55-e) for k in (.04,h+.03)])
    for x in (14.2,16.6): cyl(O,[x,4.7,fm(4.7)],[x,4.7,fm(4.7)+.5],.08,8)
    bx('Komin_2',6.6,7.7,4.4,5.1,ZK-1.0,ZK+.8);bx('Beton_stary',6.5,7.8,4.3,5.2,ZK+.8,ZK+.9);cyl('Metal',[6.9,4.75,ZK+.9],[6.9,4.75,ZK+1.5],.12,8);cyl('Metal',[7.4,4.75,ZK+.9],[7.4,4.75,ZK+1.4],.1,8)
    # ganek: daszek namiotowy na słupach, schodki
    bx('Beton_jasny',8.0,11.5,-3.6,-1.0,zb,.12);bx('Beton_jasny',8.4,11.1,-3.95,-3.6,zb,-.06)
    for x in (8.25,11.2): cyl('Grafit_jasny',[x,-3.2,.1],[x,-3.2,2.5],.13,10)
    P=[(7.6,-3.9),(11.9,-3.9),(11.9,-1.0),(7.6,-1.0)];I=[(8.9,-2.2),(10.6,-2.2),(10.6,-1.0),(8.9,-1.0)];hull('Daszek_2',[[*p,z] for p in P for z in (2.48,2.56)]+[[x,y,3.15] for x,y in ((8.7,-2.3),(10.8,-2.3),(10.8,-1.),(8.7,-1.))]);hull('Daszek_2b',[[*p,z] for p in P for z in (2.42,2.5)]);hull('Daszek_2',[[x,y,3.1] for x,y in ((8.7,-2.3),(10.8,-2.3),(10.8,-1.),(8.7,-1.))]+[[9.3,-1.0,3.5],[10.2,-1.0,3.5],[9.3,-1.5,3.5],[10.2,-1.5,3.5]])
    for _ in range(240): x,y=(rng.uniform(13.5,20.5),rng.uniform(-1.4,-.15)) if rng.random()<.55 else (rng.uniform(19.4,20.8),rng.uniform(-1,9));hull(['Kamien_jasny','Beton_jasny','Cegla_ruda'][int(rng.choice(3,p=[.5,.35,.15]))],np.array(G((x,y),.05))+rng.normal(0,.07,(6,3)))
    cyl('Beton_jasny',G((20.0,-.9),-.1),G((20.0,-.9),1.15),.26,14)
    # ogrodzenie wzdłuż Grawerskiej, skrzynki
    S=lambda *P:[U2.l(*p) for p in P];X=lambda y,k:(-20.8-.336*(y-55.3)-k,y)
    siatka(G,S(X(64.2,2.6),X(82,2.6),X(101.5,2.6)),h=1.2);a=S(X(99.6,4.2))[0];g=G(a)[2];bx('Trafo_jasny',a[0]-.25,a[0]+.25,a[1]-.2,a[1]+.2,g-.2,g+1.55);b=a+np.array([-1.0,0]);bx('Zolta_skrz',b[0]-.35,b[0]+.35,b[1]-.25,b[1]+.25,g+.75,g+1.5);[cyl('Metal_ciemny',[b[0]+i,b[1]+j,g-.1],[b[0]+i,b[1]+j,g+.75],.025,5) for i in (-.28,.28) for j in (-.2,.2)]
    c=S((-57,66))[0];g=G(c)[2];hull('Ziemia_kopiec',[[c[0]+r*2.6*np.cos(t),c[1]+r*1.7*np.sin(t),g+h] for r,h in ((1,-.1),(.6,.75),(.2,1.15)) for t in np.linspace(0,6.28,15)[:-1]])
    for _ in range(90): t,r=rng.uniform(0,6.28),rng.random();leaf([c[0]+r*2.5*np.cos(t),c[1]+r*1.6*np.sin(t),g+1.15*(1-r)+.1],rng,.22,['Trawa_kepka','Trawa_sucha'][int(rng.integers(2))],6,.05)
    d.FR=d.PAR='Drewno_ciemne';return d.G
def d118(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(118);L,D=6.67,5.2;c=L/2;ZE,ZK=1.7,6.4;zb=-1.1;f=lambda x:ZK-(ZK-ZE)*abs(x-c)/c;T='Tynk_118';pr=[(0,zb),(L,zb),(L,ZE),(c,ZK-.06),(0,ZE)]
    w((0,0),(1,0),L,0,zb,[(c-.2,3.7,.55,1.2,'okno1')],T,prof=pr);w((L,0),(0,1),D,ZE,zb,[(2.5,.2,.9,.8,'okno1')],T);w((L,D),(-1,0),L,0,zb,[(c,.0,2.4,2.2,'otwor')],T,prof=pr);w((0,D),(0,-1),D,ZE,zb,[(2.6,.0,.95,1.65,'drzwi')],'Deski_118');bx('Deski_118',c-1.2,c+1.2,D-.06,D+.02,0,2.2)
    bx('Tynk_niebb',c-.4,c+1.6,-.02,0,-.25,.35);bx('Czern',c+.5,c+1.1,-.03,-.0,-.15,.2);cyl('Metal_ciemny',[c-1.6,-.04,2.9],[c-.6,-.04,2.9],.02,5);cyl('Metal_ciemny',[c-1.3,-.04,2.9],[c-1.3,-.04,3.4],.02,5)
    for x0,x1 in ((-.35,c),(c,L+.35)): fala((x0,x1,-.35,D+.35),lambda x,y:f(x)+.04,'Dach_118','Dach_118b',1,.33,.03)
    listwa((c,-.35,ZK+.09),(c,D+.35,ZK+.09),'Dach_118',.15)
    for y in (-.35,D+.35):
        for x in (-.35,L+.35): deska((x,y,f(x)+.06),(c,y,ZK+.06),'Grafit',.22,.04)
    # szklarnia na zachód od szczytu
    X,Y,W,H_=L+.8,-4.6,4.2,3.2;g=min(zr(X,Y),zr(X+W,Y+H_));ym=Y+H_/2;k=lambda y:1.75+.75*(1-abs(y-ym)/(H_/2))
    for x in np.linspace(X,X+W,6):
        for y in (Y,Y+H_): cyl('Metal_jasny',[x,y,g-.1],[x,y,g+1.75],.025,5);cyl('Metal_jasny',[x,y,g+1.75],[x,ym,g+2.5],.02,5)
    for z in (.5,1.2,1.75): [cyl('Metal_jasny',[X,y,g+z],[X+W,y,g+z],.018,5) for y in (Y,Y+H_)];[cyl('Metal_jasny',[x,Y,g+z],[x,Y+H_,g+z],.018,5) for x in (X,X+W)]
    cyl('Metal_jasny',[X,ym,g+2.5],[X+W,ym,g+2.5],.025,5)
    for i in range(5):
        x0=X+W*i/5+.03;x1=x0+W/5-.06
        for y in (Y,Y+H_): rng.random()<.75 and bx('Szklarnia',x0,x1,y-.005,y+.005,g+.05,g+1.72)
        for y in (Y,Y+H_): rng.random()<.8 and hull('Szklarnia',[[x,yy,g+k(yy)+h] for x in (x0,x1) for yy in (y,ym) for h in (0,.01)])
    for _ in range(130): x,y=rng.uniform(X+.2,X+W-.2),rng.uniform(Y+.2,Y+H_-.2);leaf([x,y,g+rng.uniform(.05,.9)],rng,.2,['Liscie_jasne','Liscie_dom'][int(rng.integers(2))],6,.06)
    d.FR=d.PAR='Drewno_ciemne';return d.G
def wjazd2(zr):
    """wspólna brama domów 2 i 118: zielona, promienie w wachlarz; słup, siatka"""
    d.G={};rng=np.random.default_rng(43);G=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h];cyl=d.cyl
    X=lambda y,k=2.4:np.array([-20.8-.336*(y-55.3)-k,y]);a,b,c=X(61.9),X(57.2),X(55.8);v=(b-a)/np.hypot(*(b-a));n=np.array([v[1],-v[0]]);n=n if n[0]<0 else -n;m='Brama_43'
    def w_wach(F,w,dol,h):
        o=[(w/2,dol,h-dol-.05,0,np.pi)] if w>1.6 else [(w/2,dol+.1,w/2-.06,0,np.pi)]
        for x,z,r,t0,t1 in o:
            for t in np.linspace(t0+.08,t1-.08,15):
                l=min(r,(w/2-.06)/max(abs(np.cos(t)),.01));cyl(m,F(x,z),F(x+l*np.cos(t),z+l*np.sin(t)),.008,4)
            for rr in (.35,.62): P=[F(x+rr*r*np.cos(t),z+rr*r*np.sin(t)) for t in np.linspace(t0,t1,11)];[cyl(m,p,q,.008,4) for p,q in zip(P[:-1],P[1:])]
        for x in np.arange(.14,w-.08,.14): x<w*.18 or x>w*.82 or w<1.6 and 0 or None;(x<w*.2 or x>w*.8) and cyl(m,F(x,dol),F(x,h),.007,4)
    for p in (a,b,c): slupek(G,p,m,1.65,.06)
    l=np.hypot(*(b-a))/2-.07;skrzydlo(G,a+v*.07,v,n,l,w_wach,m,1.5,.32);skrzydlo(G,b-v*.07,-v,n,l,w_wach,m,1.5,.32);skrzydlo(G,c-v*.07,-v,n,np.hypot(*(c-b))-.14,w_wach,m,1.5,.32)
    g=G(a+v*.3)[2];p=a+v*3.6-n*.07;hull('Trafo_jasny',[[*(p+v*e-n*f_),g+z] for e in (-.11,.11) for f_ in (0,.1) for z in (1.0,1.4)]);q=a+v*3.1-n*.05;hull('Talerz_jasny',[[*(q+v*e-n*f_),g+z] for e in (-.17,.17) for f_ in (0,.015) for z in (1.22,1.46)]);napis('Grafit','43',.17,(*(q-n*.018),g+1.34),tuple(v) if -v[0]*n[1]+v[1]*n[0]<0 else tuple(-v),tuple(-n),.004)
    mo.postaw(zr,'Slup_beton',*[float(t) for t in X(63.6,1.9)],(.3,.95));siatka(G,[a-v*.1,X(64.2,2.6)],h=1.2);siatka(G,[c+v*.1,X(44.5)],h=1.2)
    for i in range(26): p=X(rng.uniform(63.8,68),rng.uniform(.3,1.5));hull('Kamien_jasny',np.array(G(p,.06))+rng.normal(0,.13,(7,3)))
    return d.G
_r=np.random.default_rng(243)
_t=lambda g,op:(lambda M_,x,y,h,w,o:(M_,float(x),float(y),float(h),float(w),o,g,op));a=_t('002','Dom 2 i 118')
DRZ=[a('Plantation pine',-27.0,66.2,8.8,5.6,'Świerk srebrny'),a('Plantation pine',-28.8,69.6,8.0,5.0,'Świerk srebrny'),a('Plantation pine',-23.8,53.4,9.6,5.6,'Świerk srebrny'),a('Plantation pine',-24.6,49.6,8.6,4.8,'Świerk pospolity'),a('Walnut',-23.0,46.4,5.2,5.2,'Jabłoń')]+[a(['Hazel','Hornbeam','Walnut'][i%3],-29.5-i*3.1,51.6+_r.normal(0,.7)-.25*i,_r.uniform(4.6,6.6),_r.uniform(4.6,5.6),['Leszczyna','Drzewo liściaste','Drzewo owocowe'][i%3]) for i in range(6)]+[a('Plantation pine',-38.4,53.4,8.4,4.2,'Świerk pospolity')]
DRZ+=[a('Pine',-66,62,9.5,8.0,'Sosna zwyczajna'),a('Pine',-69.5,57,9.0,7.5,'Sosna zwyczajna'),a('Hazel',-56,74.5,3.0,3.4,'Krzew liściasty'),a('Hazel',-60,72,2.6,3.2,'Krzew liściasty'),a('Hazel',-64.5,78,2.4,3.0,'Krzew liściasty')]+[a('Plantation pine',-41.5+_r.normal(0,.5)-i*2.4,70.0-i*.8,_r.uniform(1.2,1.8),1.0,'Młody świerk') for i in range(0)]
