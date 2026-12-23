# Dom 69 (Grawerska 22): nieotynkowany pustak ceramiczny, czerwona dachówka, szczyty ścięte naczółkami, wykusz ze szczytem i łukowym oknem.
# x wzdłuż ściany zachodniej z północy na południe, y w głąb (wschód).
import numpy as np, trimesh, dom62 as d, moduly as mo
from wsp import *
from shapely.geometry import box as sb, Point
from shapely import affinity
Bp,ex,ey=rama((100.2,-121.2),(2.0,-9.8));toW=lambda x,y:Bp+ex*x+ey*y
loc=lambda X,Y:((np.array([X,Y],float)-Bp)@ex,(np.array([X,Y],float)-Bp)@ey)
L,D,HE,HR,ZH=10.0,11.43,3.1,8.5,6.75
WYK=[(2.96,0.),(4.19,-1.47),(6.23,-1.48),(7.26,0.)];WPN=[(0.,7.26),(-1.25,6.4),(-1.3,4.56),(0.,3.8)]
def pustaki(org,u,shp,rng,k=.006):
    """widoczne pustaki z jasną spoiną; mur pod spodem ma kolor spoiny"""
    x0,z0,x1,z1=shp.bounds;o=np.array([*org,0.]);u_=np.array([*u,0.]);n=np.array([u[1],-u[0],0.])*k
    for r in range(int(z0/.25)-1,int(z1/.25)+1):
        s=x0-(.19 if r%2 else 0)
        while s<x1:
            B=sb(s,r*.25,s+.362,r*.25+.232);s+=.38;m='Pustak' if rng.random()<.6 else 'Pustak%d'%rng.integers(2,4)
            if shp.contains(B): a,b,c,e=B.bounds;F=lambda p,z:o+u_*p+n+[0,0,z];d.quad(m,F(a,b),F(c,b),F(c,e),F(a,e))
            else:
                I=B.intersection(shp)
                if I.area>.004: dziura(m,org,u,I,k)
def plach(Lf,Rf,n,rng,dx=.3,M=('Dachowka_69','Dachowka_69b','Dachowka_69c')):
    """połać z dachówek między krawędziami Lf(t) i Rf(t), t od okapu do kalenicy"""
    for i in range(n):
        t0,t1=i/n,(i+1)/n;A,B,C,E=[np.array(p,float) for p in (Lf(t0),Rf(t0),Rf(t1),Lf(t1))];k=max(1,round(np.hypot(*(B-A)[:2])/dx))
        for j in range(k):
            a,b,c,e=A+(B-A)*j/k,A+(B-A)*(j+1)/k,E+(C-E)*(j+1)/k,E+(C-E)*j/k;m=M[0] if rng.random()<.65 else M[1+int(rng.integers(2))];u=[0,0,.085+rng.uniform(0,.012)];v=[0,0,.05]
            Q=[a+u,b+u,c+v,e+v];nn=np.cross(Q[1]-Q[0],(Q[2]+Q[3])/2-Q[0]);Q=Q if nn[2]>0 else Q[::-1]
            S_=[a,b,c,e];d.quad('Podbitka_69',*(S_[::-1] if nn[2]>0 and Q[0] is not None and np.cross(b-a,(c+e)/2-a)[2]>0 else S_));d.quad(m,*Q);d.quad(m,a,b,b+u,a+u);d.quad(m,b,a,a+u,b+u)
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(69);zb=-1.5;m=D/2;S='Spoina';tp=(HR-HE)/m;f=lambda y:HE+tp*(m-abs(y-m));d.FR='PCV_biale';d.PAR='Beton_stary'
    def sciana(o,u,l,h,op,pr=None):
        w(o,u,l,h,zb,op,S,prof=pr);A=Polygon(pr) if pr else sb(0,zb,l,h);A=A.intersection(sb(0,.3,l,99))
        for c,b,a,hh,_ in op: A=A.difference(sb(c-a/2-.02,b-.02,c+a/2+.02,b+hh+.02));
        for c,b,a,hh,_ in op: dziura('Beton_stary',o,u,sb(c-a/2-.2,b+hh+.03,c+a/2+.2,b+hh+.22),.004);A=A.difference(sb(c-a/2-.2,b+hh+.03,c+a/2+.2,b+hh+.22))
        pustaki(o,u,A,rng);dziura('Beton_stary',o,u,sb(0,zb,l,.3),.012)
    W=lambda c,b,a,h:(c,b,a,h,'okno1')
    def skos(a,b,h,op): a,b=np.array(a),np.array(b);l=np.hypot(*(b-a));sciana(a,(b-a)/l,l,h,[W(l/2,.95,.8,1.55)] if op else [])
    # zachód z wykuszem
    sciana((0,0),(1,0),2.96,HE,[W(1.45,1.1,1.1,1.4)]);sciana((7.26,0),(1,0),L-7.26,HE,[W(1.4,1.1,1.1,1.4)])
    for a,b in zip(WYK[:-1],WYK[1:]): skos(a,b,HE-.3,True)
    # szczyty
    y1=(ZH-HE)/tp;pr=[(0,zb),(D,zb),(D,HE),(D-y1,ZH),(y1,ZH),(0,HE)]
    sciana((L,0),(0,1),D,0,[(2.2,.35,1.5,2.15,'okno1'),W(5.0,1.1,1.2,1.4),(8.4,.35,1.0,2.15,'drzwi'),(4.5,3.75,1.2,2.2,'okno1'),(7.1,3.75,1.2,2.2,'okno1')],pr)
    sciana((0,D),(0,-1),D,0,[(1.7,1.1,1.2,1.4,'okno1'),(9.4,.35,1.0,2.15,'drzwi'),(4.6,3.5,1.15,2.2,'okno1'),(7.0,3.5,1.15,2.2,'okno1')],pr);sciana((L,D),(-1,0),L,HE,[W(2,1.1,1.2,1.4),W(5,1.1,1.2,1.4),W(8,1.1,1.2,1.4)])
    for x,s in ((0,-1),(L,1)):
        for y in ((D-4.6,D-7.0) if x==0 else (4.5,7.1)): b=3.5 if x==0 else 3.75;bx('PCV_biale',*sorted((x-s*.13,x-s*.05)),y-.04,y+.04,b,b+2.2)
    # wykusz od północy z balkonem na górze
    for a,b in zip(WPN[:-1],WPN[1:]): skos(a,b,3.1,True)
    P=np.array(WPN);hull('Beton_stary',[[x-.12*(x<-.1),y,z] for x,y in P for z in (3.1,3.35)]);bx('Beton_stary',-1.2,0,3.2,7.9,3.2,3.36);R=[(0,3.25),(-1.15,3.25),(-1.45,4.4),(-1.45,6.6),(-1.15,7.85),(0,7.85)]
    for a,b in zip(R[:-1],R[1:]):
        a,b=np.array(a),np.array(b);n=max(1,round(np.hypot(*(b-a))/.14))
        for h in (.1,1.0): cyl('Metal_ciemny',[*a,3.36+h],[*b,3.36+h],.02,5)
        for i in range(n+1): c=a+(b-a)*i/n;cyl('Metal_ciemny',[*c,3.3],[*c,4.36],.009,4)
    # --- dach główny: okapy wysunięte, końce ścięte
    OV=.75;GX=.7;zE=HE-OV*tp;xe=lambda t:max(0,(zE+(HR-zE)*t-ZH+GX*0))*.62
    for s in (0,1):
        Y=lambda t:(-OV+(m+OV)*t) if s==0 else (D+OV-(m+OV)*t);Z=lambda t:zE+(HR-zE)*t
        plach(lambda t:[-GX+xe(t),Y(t),Z(t)],lambda t:[L+GX-xe(t),Y(t),Z(t)],24,rng)
    th=(ZH-zE)/(HR-zE);yh=-OV+(m+OV)*th;xr=xe(1)
    for s in (-1,1):
        X=lambda t:(-GX+xr*t) if s<0 else (L+GX-xr*t);plach(lambda t:[X(t),yh+(m-yh)*t,ZH+(HR-ZH)*t],lambda t:[X(t),D-yh-(m-yh)*t,ZH+(HR-ZH)*t],7,rng)
        x=-GX if s<0 else L+GX
        for y0,y2 in ((-OV,yh),(D+OV,D-yh)): hull('Podbitka_69',[[x+e,y,z+k] for e in (-.03,.03) for y,z in ((y0,zE),(y2,ZH)) for k in (-.18,.07)]);cyl('Dachowka_69c',[x,y2,ZH+.07],[X(1),m,HR+.07],.1,7)
        bx('Podbitka_69',x-.03,x+.03,yh,D-yh,ZH-.16,ZH+.05)
    cyl('Dachowka_69c',[-GX+xr,m,HR+.08],[L+GX-xr,m,HR+.08],.12,8)
    for y in (-OV-.07,D+OV+.07):
        for x0,x1 in (((-GX,2.3),(8.0,L+GX)) if y<0 else ((-GX,L+GX),)): cyl('Metal_brazowy',[x0,y,zE],[x1,y,zE],.07,8)
    cyl('Metal_brazowy',[2.5,-.12,HE-.4],[2.5,-.12,.1],.045,7);cyl('Metal_brazowy',[L-.15,-.12,HE-.4],[L-.15,-.12,.1],.045,7)
    # --- poprzeczny szczyt nad wykuszem
    c,b=5.15,2.75;ze=2.72;yf=-1.5;tg=1.0;zk=ze+(b+.45)*tg;x0,x1=c-b+.35,c+b-.35;zw=ze+.35
    luk=sb(c-.6,3.35,c+.6,3.95).union(Point(c,3.95).buffer(.6,24));Pr=Polygon([(x0,2.65),(x1,2.65),(x1,ze+(c+b+.45-x1)*tg-.1),(c,zk-.1),(x0,ze+(x0-c+b+.45)*tg-.1)])
    dziura(S,(0,yf),(1,0),Pr.difference(luk));pustaki((0,yf),(1,0),Pr.difference(luk.buffer(.12)),rng);dziura('PCV_biale',(0,yf+.08),(1,0),luk);G_=luk.buffer(-.08);G_=G_.difference(sb(c-.03,0,c+.03,9)).difference(sb(0,3.9,9,3.96));dziura('Szyba',(0,yf+.08),(1,0),G_,.01)
    yv=lambda z:(z-HE)/tp
    q('Podbitka_69',[x0,yf,2.66],[x0,0,2.66],[x1,0,2.66],[x1,yf,2.66])
    for x,s in ((x0,-1),(x1,1)):
        z2=ze+(b+.45-abs(x-c))*tg;Q=[[x,yf,2.65],[x,max(.1,yv(z2)),2.65],[x,max(.1,yv(z2)),z2],[x,yf,z2-.1]];q(S,*Q);q(S,*Q[::-1]);Pk=Polygon([(0,2.65),(1.45,2.65),(1.45,z2-.1),(0,z2-.1)]);pustaki((x,yf) if s>0 else (x,yf+1.45),(0,1) if s>0 else (0,-1),Pk,rng)
    for s in (-1,1):
        X=lambda t:c+s*(b+.45)*(1-t);Z=lambda t:ze+(b+.45)*tg*t;plach(lambda t:[X(t),yf-.6,Z(t)],lambda t:[X(t),max(-OV,yv(Z(t)))+.15,Z(t)],13,rng)
        hull('Podbitka_69',[[x,yf-.6+e,z+k] for e in (-.03,.03) for x,z in ((X(0),Z(0)),(X(1),Z(1))) for k in (-.18,.07)]);cyl('Metal_brazowy',[X(0)+s*.06,yf-.6,ze],[X(0)+s*.06,-OV,ze],.06,7)
    cyl('Dachowka_69c',[c,yf-.6,zk+.07],[c,yv(zk)+.1,zk+.07],.1,7)
    # komin i okno dachowe
    bx('Cegla_ruda2',2.9,3.75,3.9,5.1,f(3.9)-.4,HR+1.05);bx('Cegla_ruda',2.83,3.82,3.83,5.17,HR+1.05,HR+1.2);bx('Metal',3.2,3.45,4.2,4.5,HR+1.2,HR+1.45)
    for k in range(14): z=HR-1.1+k*.155;bx('Fuga_muru',2.895,3.755,3.895,5.105,z,z+.012)
    N=np.array([0,-tp,1]);N/=np.linalg.norm(N);B=lambda x,y,k:np.array([x,y,f(y)+.05])+N*k;hull('Metal_ciemny',[B(x,y,k) for x in (1.0,1.9) for y in (2.2,3.1) for k in (0,.14)]);hull('Szyba_jasna',[B(x,y,k) for x in (1.08,1.82) for y in (2.27,3.03) for k in (.1,.155)])
    # ścieżka z płyt od wjazdu do domu, lilie
    a,b=np.array(loc(80.5,-127.6)),np.array((-1.6,-.9));n=int(np.hypot(*(b-a))/.62)
    for i in range(n): p=a+(b-a)*(i+.5)/n+[.0,.05*np.sin(i*2.1)];u=(b-a)/np.hypot(*(b-a));v=np.array([-u[1],u[0]]);hull('Plyta' if i%3 else 'Plyta2',[[*(p+u*s+v*t),zr(*(p+u*s+v*t))+h] for s in (-.27,.27) for t in (-.24,.24) for h in (-.05,.05)])
    for _ in range(170): c_=np.array([rng.normal(-3.2,.7),rng.normal(-6.5,1.5)]);k=rng.random();leaf([*c_,zr(*c_)+(.6 if k<.3 else .25)],rng,.16 if k<.3 else .34,'Kwiat_lilia' if k<.3 else 'Trawa_kepka',6,.07)
    d.FR=d.PAR='Drewno_ciemne';return d.G
_t=lambda M_,x,y,h,w,o:(M_,x,y,h,w,o,'069','Dom 69')
DRZ=[_t('Hazel',92.6,-121.5,4.6,4.2,'Jabłoń'),_t('Hornbeam',91.0,-128.8,5.0,4.4,'Jabłoń'),_t('Hazel',95.4,-131.6,4.2,4.2,'Jabłoń'),_t('Bush',98.2,-133.8,2.8,3.0,'Krzew liściasty'),_t('Hornbeam',88.0,-133.0,4.8,4.2,'Jabłoń'),_t('Hazel',96.4,-117.4,4.4,3.8,'Jabłoń'),
 _t('Black pine',104.6,-137.4,10.5,5.6,'Sosna'),_t('Plantation pine',100.2,-139.8,7.5,4.0,'Świerk pospolity'),_t('Oak',110.4,-138.5,15,10,'Drzewo liściaste'),_t('Beech',116.2,-133.4,14,9.5,'Drzewo liściaste'),_t('Locust',113.5,-144.5,13,9,'Drzewo liściaste')]
