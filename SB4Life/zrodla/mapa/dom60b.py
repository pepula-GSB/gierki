# Podwórko Kamyka od Kupieckiej: płyty przed bramą, dwa pasy płyt, plac z deskami, huśtawka. Układ świata (x wschód, y północ).
import numpy as np, dom62 as d, moduly as mo
from wsp import *
Bp,ex,ey=np.zeros(2),np.array([1.,0.]),np.array([0.,1.])
A,B=np.array([23.1,106.2]),np.array([25.7,109.4])            # słupki bramy
T0,T1=np.array([23.2,108.4]),np.array([7.4,110.0])           # oś podjazdu
ZWIR=[(31.6,107.4),(27.6,111.4),(25.6,109.6),(22.9,109.9),(7.6,111.5),(7.0,108.6),(22.2,106.9),(23.2,106.3),(29.6,101.6),(35.4,103.4)]
PLAC=[(8.2,108.9),(7.6,111.2),(2.4,110.0),(-2.4,108.6),(-5.6,107.2),(-5.0,103.6),(1.0,104.2),(4.4,105.2),(4.6,108.2)]
def build(zr):
    d.G={};q,cyl,bx=d.quad,d.cyl,d.bx;rng=np.random.default_rng(60);Z=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h]
    def plyta(P,h=.14,m=None): hull(m or ('Plyta' if rng.random()<.6 else 'Plyta2'),[Z(p,k) for p in P for k in (-.1,h+rng.uniform(-.008,.008))])
    u=(T1-T0)/np.hypot(*(T1-T0));v=np.array([-u[1],u[0]]);l=np.hypot(*(T1-T0))
    # dwa pasy płyt z trawą w środku
    for s in (-.82,.82):
        t=.9
        while t<l: e=min(l,t+1.22);plyta([T0+u*a+v*(s+b) for a in (t+.02,e-.02) for b in (-.37,.37)]);t+=1.24
    for _ in range(420): c=T0+u*rng.uniform(.9,l)+v*rng.normal(0,.2);leaf(Z(c,.09),rng,rng.uniform(.08,.17),'Trawa_kepka',5,.05)
    # płyty w bramie i wachlarz płyt od ulicy
    w=(B-A);n=5
    for i in range(n):
        a,b=A+w*(i/n+.01),A+w*((i+1)/n-.01);plyta([a,b,a+u*1.15,b+u*1.15]);plyta([a,b,a-u*.35,b-u*.35],m='Plyta2')
    C0,C1=np.array([28.6,101.9]),np.array([28.9,111.0])
    for i in range(6):
        f=lambda P,S,t:P+(S-P)*t;a,b=i/6+.006,(i+1)/6-.006;plyta([f(A,B,a)-u*.4,f(A,B,b)-u*.4,f(C0,C1,b),f(C0,C1,a)])
    for _ in range(40): t=rng.uniform(0,1);c=A+w*t-u*rng.uniform(.5,4);hull('Rysa',[[c[0]+a,c[1]+b,Z(c,.147)[2]+k] for a,b in ((-.03,0),(.03,.01),(0,.04)) for k in (0,.003)])
    # brama: dwa pełne skrzydła z pionowych listew, otwarte do środka
    for P,k in ((A,.10),(B,-.06)):
        z=zr(*P);cyl('Brama_59',[*P,z-.5],[*P,z+1.65],.05,8);dr=u*np.cos(k)+v*np.sin(k);L=2.0;nn=np.array([-dr[1],dr[0]]);X=lambda s,h,o=0:[*(P+dr*s+nn*o),z+h]
        _o=B if P is A else A;d.skrzydlo(*P,z,dr,_o-P,L,zamk=False)
        for h in (.25,1.45): hull('Brama_59',[X(s,h+e,o) for s in (.08,L) for e in (-.025,.025) for o in (-.02,.02)])
        for i in range(15): s=.1+(L-.12)*i/14;hull('Brama_59',[X(s+e,h,o) for e in (-.05,.05) for h in (.1,1.6) for o in (.02,.035)])
        d.stop()
    cyl('Brama_59',Z(A-v*.0+(A-B)/4*.0+[.55,-.75],-.1),Z(A,1.3),.035,6)
    # siatki wzdłuż Kupieckiej
    for P,S in ((A+[.35,-.45],np.array([39.4,92.6])),(B+[-.1,.35],np.array([13.6,130.4]))):
        n=round(np.hypot(*(S-P))/2.7)
        for i in range(n): a,b=P+(S-P)*i/n,P+(S-P)*(i+1)/n;q('Siatka',Z(a),Z(b),Z(b,1.4),Z(a,1.4))
    # plac: deski, stół, grill
    for x,y,k,g in ((1.6,106.6,5,.2),(-1.6,105.0,4,-.1),(3.6,106.9,2,.5)):
        c=np.array([x,y]);e=np.array([np.cos(g),np.sin(g)]);f=np.array([-e[1],e[0]]);z=zr(x,y)
        for r in range(k):
            for j in range(5): o=rng.uniform(-.12,.12);hull('Deski' if rng.random()<.6 else 'Deski_szare',[[*(c+e*(a+o)+f*(j*.2+b)),z+.08+r*.07+h] for a in (-1.3,1.3) for b in (0,.17) for h in (0,.055)])
    for j in range(9): z=zr(-.2,107.6);hull('Deski_szare' if j%2 else 'Deski',[[-1.2+j*.2+a,107.5+b+.35*h,z+.06+1.25*h] for a in (0,.17) for b in (0,.05) for h in (0,1)])
    c=np.array([4.2,107.8]);z=zr(*c)
    bx('Deski_szare',c[0]-.8,c[0]+.8,c[1]-.35,c[1]+.35,z+.72,z+.77)
    for i in (-.7,.7):
        for j in (-.28,.28): cyl('Metal',[c[0]+i,c[1]+j,z],[c[0]+i,c[1]+j,z+.72],.02,5)
    c=np.array([6.0,111.3]);z=zr(*c);cyl('Metal_ciemny',[*c,z+.55],[*c,z+.8],.24,12)
    for k in range(3): a=k*2.1;cyl('Metal_ciemny',[c[0]+.28*np.cos(a),c[1]+.28*np.sin(a),z],[c[0]+.14*np.cos(a),c[1]+.14*np.sin(a),z+.6],.014,5)
    # huśtawka
    c=np.array([13.6,103.2]);z=zr(*c);m='Husta_60'
    for i in (-1.1,1.1):
        for j in (-.75,.75): cyl(m,[c[0]+j,c[1]+i,z-.1],[c[0]+j*.12,c[1]+i,z+2.1],.03,6)
    cyl(m,[c[0],c[1]-1.15,z+2.1],[c[0],c[1]+1.15,z+2.1],.03,6)
    for i in (-.25,.25): cyl('Metal',[c[0],c[1]+i,z+2.1],[c[0],c[1]+i,z+.5],.008,4)
    bx('Deski',c[0]-.12,c[0]+.12,c[1]-.3,c[1]+.3,z+.47,z+.51)
    for p,s in (((17.0,110.9),.4),((10.2,112.2),.42)): mo.postaw(zr,'Krzew_zloty',*p,(1,0),s,s)
    for p in ((21.3,106.0),(20.6,111.0)): z=zr(*p);cyl('Beton_stary',[p[0]-.2,p[1],z+.14],[p[0]+.2,p[1],z+.14],.15,10)
    return d.G
_t=lambda M_,x,y,h,w,o:(M_,x,y,h,w,o,'060b','Podwórko Kamyka')
DRZ=[_t('Plantation pine',19.2,112.0,5.6,3.8,'Sosna'),_t('Plantation pine',15.6,113.2,4.6,3.4,'Sosna'),_t('Hornbeam',10.6,104.4,5.4,4.4,'Czereśnia'),_t('Hornbeam',-8.6,108.6,4.8,4.4,'Jabłoń'),_t('Hazel',-9.6,104.4,4.4,4.4,'Jabłoń'),_t('Hazel',9.6,102.0,3.2,3.4,'Krzew liściasty'),_t('Bush',15.4,113.4,2.6,2.8,'Krzew liściasty')]
