# Dom 30 (Jana III Sobieskiego 311): pomarańczowy dom przy OSP, taras na wykuszu od ulicy, piętro z płaskim daszkiem, balkon od wschodu.
# x wzdłuż ściany od ulicy ze wschodu na zachód, y w głąb (południe). Wymiary z dopasowania zdjęcia do obrysu.
import numpy as np, trimesh, dom62 as d, moduly as mo
from wsp import *
from shapely.geometry import box as sb, Polygon as Po
Bp,ex,ey=rama((82.9,-231.1),(-9.9,-1.8));toW=lambda x,y:Bp+ex*x+ey*y
loc=lambda X,Y:((np.array([X,Y],float)-Bp)@ex,(np.array([X,Y],float)-Bp)@ey)
W,D=10.06,8.0;B0,B1,BY,TX=1.22,5.28,-2.35,6.4         # wykusz i koniec tarasu
OV=.5;ZE,ZK,YK,XK=6.5,8.05,4.05,1.5                   # okap górny, kalenica, początek kalenicy
NP=[(-.5,3.92),(.3,4.36),(1.2,5.16),(2.6,6.5),(4.05,8.05)]     # długa połać od ulicy, lekko wygięta
XD=3.3                                                # wschodni okap daszku dobudówki
PODJ=[loc(*p) for p in ((76.9,-220.6),(80.7,-219.8),(79.3,-224.6),(77.9,-228.4),(77.5,-231.6),(73.6,-232.3),(73.8,-229.0),(75.4,-225.2))]
zN=lambda y:float(np.interp(y,[p[0] for p in NP],[p[1] for p in NP]))
def pol(P,*H):
    """wielokąt P przycięty półpłaszczyznami a*x+b*y+c>=0"""
    for a,b,c in H:
        Q=[];n=len(P)
        for i in range(n):
            p,s=P[i],P[(i+1)%n];u,v=a*p[0]+b*p[1]+c,a*s[0]+b*s[1]+c
            if u>=0: Q.append(p)
            if u*v<0: t=u/(u-v);Q.append((p[0]+(s[0]-p[0])*t,p[1]+(s[1]-p[1])*t))
        P=Q
        if len(P)<3: return []
    return P
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(30);zb=-1.4;T='Tynk_30';d.FR=d.PAR='PCV_biale';K='Rynna_30'
    # --- ściany
    ks=[2.6,1.2,.3,0.]                                     # ściana wschodnia idzie od y=D do 0
    w((0,D),(0,-1),D,0,zb,[(1.4,3.98,1.5,2.1,'balkon'),(4.95,4.75,1.25,1.22,'okno'),(4.35,1.7,1.25,1.25,'okno'),(7.15,2.5,.78,.66,'okno1'),(6.55,1.2,.3,.6,'okno1'),(7.45,1.2,.3,.6,'okno1')],T,prof=[(0,zb),(D,zb)]+[(D-y,zN(y)-.12) for y in ks[::-1]]+[(0,ZE-.1)])
    bx('Metal_ciemny',-.012,.01,1.95,2.07,5.0,5.5)
    # od ulicy: parter i piętro z wyjściem na taras
    w((0,0),(1,0),B0,0,zb,[],T,prof=[(0,zb),(B0,zb),(B0,zN(0)-.12),(0,zN(0)-.12)])
    w((B1,0),(1,0),W-B1,3.8,zb,[(6.0-B1,1.0,.98,2.12,'drzwi'),(8.15-B1,1.5,.55,1.4,'okno1')],T)
    x0=XD+.4;w((x0,0),(1,0),W-x0,6.3,3.7,[(4.75-x0,3.86,.95,2.05,'balkon'),(7.85-x0,4.75,1.1,1.15,'okno')],T)
    dziura(T,(x0,4.0),(0,-1),Po([(4.0-y,zN(y)-.25) for y in (3.4,2.6,1.2,.3,0)]+[(4.0,6.35),(.9,6.75)]).buffer(0))
    # wykusz
    w((B0,0),(0,-1),-BY,3.75,zb,[(1.2,1.75,.5,1.2,'okno1')],T);w((B0,BY),(1,0),B1-B0,3.75,zb,[(2.95,1.6,.95,1.35,'okno')],T);w((B1,BY),(0,1),-BY,3.75,zb,[],T)
    bx('Plyta2',B0-.1,TX,BY-.1,.0,3.62,3.8);bx(K,B0-.13,TX+.03,BY-.14,BY-.08,3.6,3.84);bx(K,B0-.14,B0-.08,BY-.1,0,3.6,3.84);bx(K,TX-.02,TX+.04,BY-.1,0,3.6,3.84)
    bx(T,B0,B0+.16,BY,0,3.8,4.9);bx('Beton_jasny',B0-.03,B0+.19,BY-.03,0,4.9,4.94)
    for i in range(6): bx('Deski_30' if i%2 else 'Deski_30b',B0+.02,TX-.04,BY-.06,BY-.02,3.92+i*.17,4.08+i*.17)
    for x in np.linspace(B0+.2,TX-.1,5): bx('Deski_30b',x-.04,x+.04,BY-.02,BY+.05,3.8,4.93)
    for i in range(6): bx('Deski_30' if i%2 else 'Deski_30b',TX-.06,TX-.02,BY,-.02,3.92+i*.17,4.08+i*.17)
    bx('Metal_brazowy',TX-.14,TX-.04,BY+.02,BY+.12,zb,3.62)                         # słup pod tarasem
    # schody do drzwi
    for i in range(5): bx('Plyta',5.35,TX+.25,-1.15-.28*(4-i),.0,zb,.2+i*.19-.0)
    # taras: rura, donica z zielenią, choinka w donicy
    cyl('Metal_jasny',[2.55,-.35,3.8],[2.55,-.35,6.15],.1,10);cyl('Metal_jasny',[2.55,-.35,6.15],[2.55,-.35,6.28],.15,10);cyl('Metal_jasny',[2.55,-.35,4.5],[2.55,.45,4.5],.09,8)
    cyl(K,[B0+.1,.25,3.95],[B0+.1,.25,4.75],.3,14)
    for _ in range(90): leaf([B0+.1+rng.normal(0,.2),.25+rng.normal(0,.2),4.78+abs(rng.normal(0,.16))],rng,rng.uniform(.12,.24),['Liscie_zolte','Liscie_jasne'][int(rng.random()<.5)],5,.06)
    cyl('Kubel_braz',[5.9,-1.9,3.8],[5.9,-1.9,4.15],.2,10)
    for i in range(7): z=4.15+i*.22;hull('Swierk',[[5.9+np.cos(t)*(.42-.055*i),-1.9+np.sin(t)*(.42-.055*i),z] for t in np.linspace(0,6.28,9)[:-1]]+[[5.9,-1.9,z+.4]])
    # zachód i południe (zgadnięte)
    zD=lambda y:6.35+.3*(y+.5);zS=lambda y:ZK-(y-YK)*(ZK-ZE)/(D+OV-YK)
    w((W,0),(0,1),D,0,zb,[(2.2,4.75,1.2,1.25,'okno'),(5.6,4.75,1.2,1.25,'okno'),(2.2,1.7,1.2,1.25,'okno'),(5.6,1.7,1.2,1.25,'okno')],T,prof=[(0,zb),(D,zb),(D,zS(D)-.1),(YK,ZK-.12),(3.61,zD(3.61)-.1),(0,zD(0)-.12)])
    w((W,D),(-1,0),W,ZE+.05,zb,[(2.0,4.75,1.3,1.25,'okno'),(5.0,4.75,1.3,1.25,'okno'),(8.0,4.75,1.3,1.25,'okno'),(2.0,1.7,1.3,1.25,'okno'),(5.0,1.7,1.6,1.25,'okno'),(8.0,1.7,1.3,1.25,'okno')],T)
    # pas między piętrami i cokół
    bx('Tynk_30b',-.015,0,0,D,3.84,3.9);bx('Tynk_30b',0,W,D,D+.015,3.84,3.9);bx('Tynk_30b',W,W+.015,0,D,3.84,3.9)
    for a in ((-.03,0,0,D),(0,W,D,D+.03),(W,W+.03,0,D),(0,B0,-.03,0),(B1,W,-.03,0),(B0-.03,B0,BY,0),(B0-.03,B1+.03,BY-.03,BY),(B1,B1+.03,BY,0)): bx('Cokol_30',*a,zb,.45)
    # --- balkon od wschodu
    Y0,Y1,XB=5.45,D+.35,-1.25;bx('Plyta2',XB,0,Y0,Y1,3.74,3.9);bx(K,XB-.03,XB,Y0-.03,Y1,3.7,3.92);bx(K,XB,0,Y0-.03,Y0,3.7,3.92)
    for y in (Y0+.2,Y1-.6): hull(T,[[x,y+e,z] for x,z in ((0,3.74),(0,3.1),(XB+.15,3.74),(XB+.15,3.64)) for e in (0,.22)])
    def plotek(a,b):
        a,b=np.array(a),np.array(b);l=np.hypot(*(b-a));v=(b-a)/l;o=np.array([v[1],-v[0]]);k=round(l/.13)
        for i in range(k): p=a+v*l*(i+.5)/k;hull('Deski_30',[[*(p+v*s*.05+o*g),z] for s in (-1,1) for g in (0,.02) for z in (3.93,4.86)])
        for z in (4.05,4.72): hull('Deski_30b',[[*(p-o*g),z+c] for p in (a,b) for g in (0,.04) for c in (-.03,.03)])
        hull('Deski_30b',[[*(p+o*g),4.86+c] for p in (a,b) for g in (-.05,.05) for c in (0,.04)])
    plotek((-.02,Y0),(XB,Y0));plotek((XB,Y0),(XB,Y1));plotek((XB,Y1),(-.02,Y1))
    c=np.array([XB+.1,Y1-.35,5.35]);n=np.array([-.45,.8,.35]);n/=np.linalg.norm(n);u=np.cross(n,[0,0,1]);u/=np.linalg.norm(u);v_=np.cross(u,n);R_=[c+.4*(u*np.cos(t)+v_*np.sin(t))+n*.08 for t in np.linspace(0,2*np.pi,21)]
    for a,b in zip(R_[:-1],R_[1:]): d.add('Talerz_jasny',[c,a,b]);d.add('Talerz_jasny',[c,b,a])
    cyl('Metal',[XB+.1,Y1-.35,4.8],c,.02,5)
    # --- dach
    def polac(P,f,m,g=None,krok=.34):
        """P w rzucie, f(x,y) wysokość; pasy gontu co krok wzdłuż spadku (kierunek g)"""
        if len(P)<3: return
        g=np.array(g,float);s=[np.dot(p,g) for p in P];a=min(s);n=max(1,int(np.ceil((max(s)-a)/krok-1e-6)))
        for i in range(n):
            Q=pol(P,(g[0],g[1],-(a+i*krok)),(-g[0],-g[1],a+(i+1)*krok))
            if len(Q)<3: continue
            V=[[x,y,f(x,y)] for x,y in Q];mt=m[i%len(m)]
            for j in range(1,len(V)-1):
                t=[V[0],V[j],V[j+1]];nn=np.cross(np.subtract(t[1],t[0]),np.subtract(t[2],t[0]))
                if np.linalg.norm(nn)<1e-7: continue
                d.add(mt,t if nn[2]>0 else t[::-1]);b=[[x_,y_,f(x_,y_)-.15] for x_,y_,_ in t];d.add('Podbitka_30',b[::-1] if nn[2]>0 else b)
    XL,XP,YL,YP=-OV,W+.4,-OV,D+OV;CZ,CI=('Dach_30','Dach_30b'),('Dach_30n','Dach_30m')
    fE=lambda x,y:ZE+(x-XL)*(ZK-ZE)/(XK-XL);fS=lambda x,y:zS(y);DN=lambda x,y:6.35+.3*(y+.5);DE=lambda x,y:6.35+.5*(x-XD)
    polac([(XL,2.6),(XK,YK),(XL,YP)],fE,CZ,(1,0))
    polac([(XK,YK),(XP,YK),(XP,YP),(XL,YP)],fS,CZ,(0,-1))
    # daszek dobudówki: spad do ulicy i do wschodu; dalej wchodzi pod długą połać
    for (y0,z0),(y1,z1) in zip(NP[:-1],NP[1:]):
        k=(z1-z0)/(y1-y0);f=lambda x,y,k=k,y0=y0,z0=z0:z0+k*(y-y0);xl=XL if y1<=2.61 else None
        P=[(XL,y0),(XP,y0),(XP,y1),(XL,y1)] if xl is not None else [(XL,2.6),(XP,2.6),(XP,YK),(XK,YK)]
        a1=pol(P,(-1,0,XD+.4));polac(a1,f,CI,(0,1));P2=pol(P,(1,0,-XD-.4))
        polac(pol(P2,(-.5,k,z0-k*y0-6.35+.5*XD)),f,CI,(0,1));polac(pol(P2,(0,k-.3,z0-k*y0-6.5),(.5,-k,6.35-.5*XD-z0+k*y0)),f,CI,(0,1))
    DK=3.61
    polac(pol([(XD,YL),(XP,YL),(XP,DK),(XD,DK)],(.5,-.3,-.5*XD-.15)),DN,CI,(0,1))
    # wschodni spad daszku: od okapu do miejsca, gdzie wchodzi w połać
    for (y0,z0),(y1,z1) in zip(NP[:-1],NP[1:]):
        k=(z1-z0)/(y1-y0);polac(pol([(XD,y0),(XP,y0),(XP,y1),(XD,y1)],(-.5,.3,.5*XD+.15),(.5,-k,6.35-.5*XD-z0+k*y0)),DE,CI,(1,0))
    # obróbki: okapy, wiatrownice, naroża, kalenica
    def deska(a,b,h=.2,t=.03,m=K,dz=.05):
        a,b=np.array(a,float),np.array(b,float);v=(b-a)[:2];v/=np.hypot(*v);o=np.array([v[1],-v[0]]);hull(m,[[*(p[:2]+o*s*t),p[2]+z] for p in (a,b) for s in (-1,1) for z in (dz,dz-h)])
    for (y0,z0),(y1,z1) in zip(NP[:3],NP[1:4]): deska((XL,y0,z0),(XL,y1,z1),m='Obrobka_30')
    deska((XL,2.6,ZE),(XL,YP,ZE));deska((XL,YP,ZE),(XP,YP,ZE));deska((XP,YP,ZE),(XP,YK,ZK));deska((XP,YK,ZK),(XP,DK,DN(0,DK)));deska((XP,DK,DN(0,DK)),(XP,YL,6.35))
    deska((XP,YL,6.35),(XD,YL,6.35));yd=2.45;deska((XD,YL,6.35),(XD,yd,6.35));deska((XL,YL,NP[0][1]),(B0-.1,YL,NP[0][1]));deska((B0-.1,YL+.15,NP[0][1]+.06),(x0,YL+.15,NP[0][1]+.06),.12)
    def listwa(a,b,m='Obrobka_30'): a,b=np.array(a,float),np.array(b,float);v=b-a;o=np.cross(v,[0,0,1.]);o/=np.linalg.norm(o);hull(m,[p+o*s*.13+[0,0,h] for p in (a,b) for s,h in ((-1,-.02),(1,-.02),(-.6,.06),(.6,.06))])
    listwa((XL,2.6,ZE+.03),(XK,YK,ZK+.03));listwa((XL,YP,ZE+.03),(XK,YK,ZK+.03),K);listwa((XK,YK,ZK+.03),(XP,YK,ZK+.03),K)
    r=.075;cyl(K,[XL-.07,YL,3.86],[XL-.07,YL,3.86+.001*1],r,8)
    for a,b in (((XL,YL-.08,3.86),(B0-.1,YL-.08,3.86)),((XD,YL-.08,6.3),(XP,YL-.08,6.3)),((XL-.08,2.6,6.45),(XL-.08,YP,6.45)),((XL,YP+.08,6.45),(XP,YP+.08,6.45))): cyl(K,a,b,r,8)
    def rura(*P):
        for a,b in zip(P[:-1],P[1:]): cyl(K,a,b,.05,8)
    rura((-.1,YL-.08,3.82),(-.1,-.08,3.35),(-.1,-.08,-.1));rura((XL-.08,5.3,6.42),(-.09,5.3,5.95),(-.09,5.3,-.1));rura((B1+.08,BY-.12,3.65),(B1+.08,BY+.06,3.3),(B1+.08,BY+.06,-.1));rura((XP-.25,YL-.08,6.25),(W+.08,-.06,5.75),(W+.08,-.06,-.1))
    # okno dachowe
    for y0,y1,e,m in ((1.55,2.35,0,'Metal_ciemny'),(1.62,2.28,.02,'Szyba_jasna')): hull(m,[[x,y,zN(y)+h] for x in (2.35+e*2.5,3.0-e*2.5) for y in (y0,y1) for h in (.02,.1+e)])
    # kominy i maszty
    a=(4.0,5.15,3.05,3.7);bx(T,*a,6.6,9.2);bx('Sadza_30',a[0]-.006,a[1]+.006,a[2]-.006,a[3]+.006,8.5,9.2);bx('Beton_stary',a[0]-.08,a[1]+.08,a[2]-.08,a[3]+.08,9.2,9.3)
    for x,h in ((4.15,2.6),(5.0,1.9)): cyl('Metal',[x,3.38,9.3],[x,3.38,9.3+h],.022,6)
    for t in np.linspace(.9,1.8,6): cyl('Metal',[5.0-.25,3.38,9.3+t],[5.0+.25,3.38,9.3+t],.008,4)
    for x,y in ((7.4,1.5),(9.2,1.5)): z=DN(0,y);bx('Klinkier_ciemny',x-.38,x+.38,y-.25,y+.25,z-.1,z+.42);bx('Beton_stary',x-.42,x+.42,y-.29,y+.29,z+.42,z+.47);cyl('Metal_jasny',[x,y,z+.47],[x,y,z+1.05],.1,10)
    d.FR=d.PAR='Drewno_ciemne';return d.G
_t=lambda M_,x,y,h,w,o:(M_,*[float(v) for v in toW(x,y)],h,w,o,'030','Dom 30')
DRZ=[_t('Juniper',2.6,-5.4,3.6,3.0,'Jałowiec'),_t('Hazel',4.3,-4.3,2.2,1.7,'Krzew liściasty'),_t('Hazel',11.6,-3.6,2.6,2.4,'Krzew liściasty'),_t('Juniper',-.6,-4.6,1.9,2.2,'Jałowiec złoty'),_t('Bush',-3.0,-1.2,2.4,2.8,'Krzew liściasty'),_t('Juniper',-3.2,2.2,2.6,2.6,'Jałowiec'),_t('Bush',-3.4,5.6,2.5,2.8,'Krzew liściasty'),_t('Scrub',2.9,-8.0,1.0,1.0,'Róża')]
