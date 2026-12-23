# Dom 71 (Grawerska 24): kremowy tynk, ciemna dachówka, zadaszony ganek i garaż od zachodu. x wzdłuż ściany zachodniej z północy na południe, y w głąb (wschód).
import numpy as np, trimesh, dom62 as d, moduly as mo
from wsp import *
Bp,ex,ey=rama((84.4,-103.6),(4.0,-10.4));toW=lambda x,y:Bp+ex*x+ey*y
loc=lambda X,Y:((np.array([X,Y],float)-Bp)@ex,(np.array([X,Y],float)-Bp)@ey)
L,D,HE,HR=11.14,8.3,3.72,7.5
DROGA=[(76.5,-128.4),(80.0,-129.4),(83.4,-125.6),(86.6,-121.2),(90.6,-117.2),(97.2,-114.6),(96.2,-111.5),(88.6,-114.3),(87.0,-110.2),(84.4,-110.6),(83.4,-116),(80.3,-121.4),(76.6,-125.2)]
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(71);zb=-1.5;m=D/2;T='Tynk_71';tp=(HR-HE)/m;f=lambda y:HE+tp*(m-abs(y-m));R='Ramy_71';d.FR=d.PAR=R
    G0,G1=8.3,10.7;W=lambda c,b,a,h:(c,b,a,h,'okno1')
    w((0,0),(1,0),L,HE,zb,[W(1.9,1.0,1.5,1.35),(5.2,.1,1.0,2.05,'drzwi'),W(6.6,1.1,.9,1.2),((G0+G1)/2,-.05,G1-G0,2.15,'wneka0')],T)
    pr=[(0,zb),(D,zb),(D,HE),(m,HR),(0,HE)]
    w((L,0),(0,1),D,0,zb,[W(2.9,1.05,.95,1.3),W(2.7,3.95,.95,1.35),W(5.6,3.95,.95,1.35)],T,prof=pr);w((0,D),(0,-1),D,0,zb,[W(2.4,1.0,1.4,1.35),W(5.9,1.0,1.4,1.35),W(4.15,3.95,1.5,1.35)],T,prof=pr);w((L,D),(-1,0),L,HE,zb,[W(2,1.0,1.4,1.35),W(5,1.0,1.4,1.35),W(8.5,1.0,1.4,1.35)],T)
    for a in ((-.015,L+.015,-.015,0),(-.015,L+.015,D,D+.015)): bx('Tynk_71b',*a,zb,.18)
    for x0,x1 in ((-.015,0),(L,L+.015)): bx('Tynk_71b',x0,x1,0,D,zb,.18)
    # garaż: gładka brązowa brama
    bx('Brama_71',G0,G1,.1,.15,-.1,2.12)
    for k in range(1,5): z=-.05+k*.43;bx(R,G0,G1,.094,.101,z,z+.012)
    for a in ((G0-.05,G0+.02,0,2.15),(G1-.02,G1+.05,0,2.15),(G0-.05,G1+.05,2.08,2.17)): bx('Brama_71',a[0],a[1],-.02,.1,a[2],a[3])
    # ganek: murek z jasnej cegły, słupy, podłoga
    X0,X1,YG=4.3,7.35,-1.75;bx('Beton_stary',X0,X1,YG,0,zb,.1)
    for a in ((X0+.05,X1,YG,YG+.22),(X1-.22,X1,YG,-.9)):
        bx('Cegla_71',*a,.1,.95);bx('Beton_stary',a[0]-.04,a[1]+.04,a[2]-.04,a[3]+.04,.95,1.0)
        for k in range(1,11): z=.1+k*.077;bx('Cegla_71b',a[0]-.004,a[1]+.004,a[2]-.004,a[3]+.004,z,z+.01)
    for x in (X0+.16,(X0+X1)/2,X1-.12): bx(R,x-.08,x+.08,YG+.03,YG+.19,1.0,2.55)
    bx(R,X0-.1,X1+.05,YG+.02,YG+.2,2.4,2.58)
    for _ in range(320): x=rng.uniform(X0+.15,X1);leaf([x,YG+rng.uniform(-.12,.2),1.02+rng.uniform(0,.22)],rng,rng.uniform(.10,.2),'Liscie_jasne' if rng.random()<.4 else 'Liscie_dom',5,.06)
    for _ in range(110): a=rng.uniform(0,6.28);b=rng.uniform(0,.2);leaf([X1+.22+b*np.cos(a),YG+.35+b*np.sin(a),1.82+rng.uniform(-.2,.14)],rng,.12,'Kwiat_petunia' if rng.random()<.6 else 'Liscie_dom',5,.06)
    cyl('Metal_ciemny',[X1+.22,YG+.35,1.95],[X1+.22,YG+.35,2.5],.008,4)
    # daszek: głębszy nad gankiem, płytszy nad garażem
    M=['Dachowka_71','Dachowka_71b','Dachowka_71c'];zT,k=3.0,.27
    for a,b,y0 in ((X0-.45,X1+.35,-2.15),(X1+.35,L+.05,-1.2)):
        z0=zT+k*y0;polac(a,b,y0,z0,0,zT,rng,M,7 if y0<-2 else 4,.26);bx(R,a,b,y0-.03,y0+.02,z0-.13,z0+.05);cyl('Metal_ciemny',[a,y0-.08,z0+.0],[b,y0-.08,z0+.0],.055,8)
        for x in (a,b): hull(R,[[x+e,y,z+h] for e in (-.02,.02) for y,z in ((y0,z0),(0,zT)) for h in (-.12,.06)])
        for x in np.arange(a+.3,b,.75): hull(R,[[x+e,y,z+h] for e in (-.04,.04) for y,z in ((y0+.05,z0),(0,zT)) for h in (-.12,-.01)])
    for p,s in (((L-.1,-.05,1.5),(L-.1,-1.05,zT-.4)),((L-.1,-.04,1.35),(L-.1,-.04,3.0)),((L-.1,-.04,zT-.42),(L-.1,-1.1,zT-.42))): cyl(R,list(p),list(s),.06,6)
    # dach główny
    OV=.5;zE=HE-OV*tp;a,b=-.75,L+.95
    polac(a,b,-OV,zE,m,HR,rng,M,20,.28);polac(a,b,D+OV,zE,m,HR,rng,M,20,.28)
    for x in np.arange(a,b,.4): cyl('Dachowka_71b',[x,m,HR+.07],[min(b,x+.38),m,HR+.07],.11,7)
    for x in (a,b):
        for y0 in (-OV,D+OV): hull(R,[[x+e,y,z+h] for e in (-.03,.03) for y,z in ((y0,zE),(m,HR)) for h in (-.2,.1)])
    for y in (-OV-.07,D+OV+.07): cyl('Metal_ciemny',[a,y,zE+.02],[b,y,zE+.02],.075,8)
    for y in (-.25,m,D+.25): bx(R,L,b-.05,y-.07,y+.07,f(min(max(y,0),D))-.32,f(min(max(y,0),D))-.14)
    cyl('Metal_ciemny',[L-.05,-OV-.05,zE],[L-.05,-.07,zE-.35],.045,7);cyl('Metal_ciemny',[L-.05,-.07,zE-.35],[L-.05,-.07,3.2],.045,7)
    # komin, okno dachowe, wywietrzniki, antena
    bx('Cegla_ruda2',5.0,5.75,m-.95,m-.2,f(m-.95)-.3,HR+.85);bx('Cegla_ruda',4.94,5.81,m-1.01,m-.14,HR+.85,HR+.97);cyl('Metal',[5.15,m-.6,HR+.97],[5.15,m-.6,HR+1.25],.07,8)
    for j in range(8): z=HR-.35+j*.155;bx('Fuga_muru',4.995,5.755,m-.955,m-.195,z,z+.012)
    N=np.array([0,-tp,1]);N/=np.linalg.norm(N);B=lambda x,y,h:np.array([x,y,f(y)+.04])+N*h;hull('Metal_ciemny',[B(x,y,h) for x in (6.1,6.95) for y in (.95,1.75) for h in (0,.16)]);hull('Szyba_jasna',[B(x,y,h) for x in (6.18,6.87) for y in (1.02,1.68) for h in (.1,.175)])
    for x in (7.6,10.2): p=B(x,m-.55,.05);bx('Dachowka_71b',x-.1,x+.1,m-.65,m-.4,p[2],p[2]+.22)
    x,z=L+.5,5.75;cyl('Metal',[L,.95,4.55],[L+1.2,.95,4.6],.018,5)
    for j in range(5): cyl('Metal',[L+.55+j*.15,.7,4.6],[L+.55+j*.15,1.2,4.6],.008,4)
    bx('Siding_bialy',L,L+.16,.75,1.1,.95,1.6);bx('Metal_jasny',L+.16,L+.17,.8,1.05,1.25,1.5)
    # podwórko: siatka na podmurówce, kubeł, słupki bramy, deski przy ścianie
    Z=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h];A,E_=np.array(loc(76.9,-123.6)),np.array(loc(82.9,-113.2));n=4;u=(E_-A)/np.hypot(*(E_-A));v=np.array([-u[1],u[0]])
    for i in range(n):
        p,s=A+(E_-A)*i/n,A+(E_-A)*(i+1)/n;q('Siatka',Z(p,.05),Z(s,.05),Z(s,1.5),Z(p,1.5));hull('Beton_jasny',[Z(c+v*e,h) for c in (p,s) for e in (-.07,.07) for h in (-.35,.1)])
    mo.postaw(zr,'Kubel_niebieski',*loc(83.5,-112.6),(.4,-.9))
    for c in ((76.6,-124.3),(83.9,-126.2)): p=loc(*c);bx('Zielony_71',p[0]-.06,p[0]+.06,p[1]-.06,p[1]+.06,Z(p)[2]-.4,Z(p)[2]+1.7)
    for j in range(6): p=np.array([L+1.2+.28*j,5.2+rng.uniform(-.3,.3)]);hull('Deski_siwe' if j%2 else 'Beton_jasny',[Z(p+[e,s],h) for e in (-.1,.1) for s in (-1.1,1.1) for h in (.0,.1)])
    for _ in range(120): c=A+(E_-A)*rng.uniform(0,1)+v*rng.normal(.0,.2);leaf(Z(c,.1),rng,rng.uniform(.15,.3),'Trawa_kepka',5,.07)
    d.FR=d.PAR='Drewno_ciemne';return d.G
_t=lambda M_,x,y,h,w,o:(M_,x,y,h,w,o,'071','Dom 71')
DRZ=[_t('Hornbeam',79.4,-112.2,7.0,5.6,'Czereśnia'),_t('Hazel',77.4,-116.4,3.4,3.4,'Krzew liściasty'),_t('Bush',81.4,-108.8,2.6,2.8,'Krzew liściasty'),_t('Locust',101.0,-113.4,7.5,7.5,'Wierzba'),_t('Hornbeam',102.2,-107.4,6.5,5.5,'Drzewo liściaste')]+[_t('Hedge cypress',85.0+1.15*i,-125.2+1.2*i,2.3,1.5,'Żywotnik (tuja), żywopłot') for i in range(4)]
