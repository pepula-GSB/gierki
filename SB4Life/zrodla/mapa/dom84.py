# Stodoła 84 (przy Zapłociu Małym 139): tynk, szczyty z desek, dach z eternitu w karo. x wzdłuż ściany od Grawerskiej na północ, y w głąb.
import numpy as np, trimesh, dom62 as d, moduly as mo
from wsp import *
Bp,ex,ey=rama((22.7,-90.3),(-4.9,11.1));toW=lambda x,y:Bp+ex*x+ey*y
loc=lambda X,Y:((np.array([X,Y],float)-Bp)@ex,(np.array([X,Y],float)-Bp)@ey)
_d=np.array([.505,-.863]);_n=np.array([-.863,-.505]);dr=lambda t,o:loc(*(np.array([27.1,-61.8])+_d*t+_n*o))       # t metrów Grawerską na południe, o od osi na zachód
L,D,HE,HR=12.13,5.9,2.75,5.35
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(84);zb=-1.5;m=D/2;T='Tynk_stodola';d.FR='Deski_ciemne';d.PAR=T;f=lambda y:HE+(HR-HE)*(1-abs(y-m)/m)
    op=[(4.3,1.15,.85,.6,'wneka0'),(6.2,.0,1.0,2.0,'wneka0'),(6.75,2.3,.75,.4,'wneka0'),(9.9,1.25,.6,.5,'wneka0')];w((0,0),(1,0),L,HE,zb,op,T)
    for c,b,a,h,_ in op: q('Czern',[c-a/2,.22,b],[c+a/2,.22,b],[c+a/2,.22,b+h],[c-a/2,.22,b+h])
    for c,b,a,h,_ in (op[0],op[3]):
        for x in (c-a/2+.03,c,c+a/2-.03): bx('Deski_siwe',x-.025,x+.025,.08,.12,b,b+h)
    for a,b in ((5.66,5.72),(6.68,6.74)): bx('Deski_siwe2',a,b,.02,.12,-.05,2.05)
    bx('Deski_siwe2',5.66,6.74,.02,.12,1.98,2.06)
    w((L,D),(-1,0),L,HE,zb,[(3,1.2,.8,.6,'okno1'),(8.4,0,2.4,2.3,'wneka0')],T)
    for i in range(14): x=L-8.4-1.2+i*.172;bx('Deski_siwe' if i%3 else 'Deski_siwe2',x,x+.165,D-.1,D-.05,.02,2.28)
    # szczyty: dół tynk (od południa pobielony), góra z pionowych desek
    for x,u,o,mt in ((0.,(0,-1),D,'Tynk_stary'),(L,(0,1),0.,'Tynk_stodola2')):
        w((x,o),u,D,HE-.1,zb,[(2.9,.0,1.0,1.95,'drzwi')] if x else [(1.5,1.2,.7,.6,'okno1')],mt);s=-1 if x==0 else 1;N=30
        for i in range(N):
            a,b=D*i/N,D*(i+1)/N;c=(a+b)/2;k=rng.uniform(0,.02);top=min(f(a),f(b))-.03
            if x==0 and i in (8,9,21): top-=rng.uniform(.2,.7)
            if top>HE-.15: bx('Deski_stodola' if rng.random()<.6 else 'Deski_stodola2',*sorted((x+s*.0,x+s*(.03+k))),a+.006,b-.006,HE-.28+rng.uniform(-.05,.05),top)
        q('Czern',*([[x+s*-.01,0,HE-.2],[x+s*-.01,D,HE-.2],[x+s*-.01,m,HR-.1],[x+s*-.01,m,HR-.1]][::(1 if x else -1)]))
    # plamy i odpadnięty tynk
    for _ in range(15):
        x,z=rng.uniform(.4,L-.4),rng.uniform(-.3,2.6);P=Polygon([(x+rng.uniform(.2,.7)*np.cos(t),z+rng.uniform(.1,.32)*np.sin(t)) for t in np.linspace(0,6.28,11)[:-1]]).buffer(0)
        for c,b,a,h,_ in op: P=P.difference(Polygon([(c-a/2-.06,b-.06),(c+a/2+.06,b-.06),(c+a/2+.06,b+h+.06),(c-a/2-.06,b+h+.06)]))
        P=P.intersection(Polygon([(.02,-.6),(L-.02,-.6),(L-.02,HE-.05),(.02,HE-.05)]))
        if not P.is_empty: dziura(['Tynk_glina2','Tynk_stodola3'][int(rng.random()<.6)],(0,0),(1,0),P,.004)
    # dach
    OV=.45;tp=(HR-HE)/m;zE=HE-OV*tp*.8
    for yE in (-OV,D+OV):
        A=[[-.4,yE,zE+.12],[L+.4,yE,zE+.12],[L+.4,m,HR+.12],[-.4,m,HR+.12]]
        if yE>0: A=A[::-1]
        q('Eternit',*A);q('Deski_siwe2',*[[p[0],p[1],p[2]-.1] for p in A[::-1]])
        for x in (-.4,L+.4): hull('Deski_siwe2',[[x+s,y,z+k] for s in (-.02,.02) for y,z in ((yE,zE),(m,HR)) for k in (-.05,.12)])
        bx('Deski_siwe2',-.4,L+.4,yE-.02,yE+.02,zE+.0,zE+.12)
        for x in np.arange(.1,L,1.1): hull('Deski_siwe2',[[x+s,y,z+k] for s in (-.05,.05) for y,z in ((yE+np.sign(m-yE)*.05,zE+.02),(0 if yE<0 else D,HE-.02)) for k in (-.1,.0)])
    cyl('Beton_stary',[-.4,m,HR+.13],[L+.4,m,HR+.13],.1,8)
    # graty pod ścianą: drabina, blachy, deski
    g=zr(3,-.5)
    for z in (1.0,1.35): cyl('Deski_siwe',[1.5,-.09,g+z],[4.9,-.09,g+z+.05],.03,5)
    for x in np.arange(1.7,4.9,.35): cyl('Deski_siwe',[x,-.09,g+1.0],[x,-.09,g+1.38],.02,5)
    for x,a,m_ in ((1.6,.35,'Rdza'),(2.3,.3,'Deski_stodola'),(3.0,.4,'Rdza'),(7.6,.3,'Deski_siwe'),(8.3,.35,'Deski_stodola2')): z=zr(x,-.5);hull(m_,[[x+e,-.08-k*.55,z+h] for e in (-a,a) for k,h in ((0,.95),(1,0),(1.06,0),(.06,.97))])
    bx('Kubel_niebieski',10.4,10.95,-.75,-.2,zr(10.6,-.5),zr(10.6,-.5)+.8)
    # wóz, bele, rozrzucone siano (kopiowane moduły)
    mo.postaw(zr,'Woz',6.6,-5.2,(.45,-.9));mo.postaw(zr,'Bela',-1.0,-3.0,(1,0));mo.postaw(zr,'Bela',-1.9,-4.1,(.7,.7));mo.postaw(zr,'Bela',-.6,-4.5,(.2,1),.92,.92)
    for cx,cy,r,n in ((5.2,-5.8,2.3,330),(6.4,-7.2,1.6,150),(-1,-3.6,1.6,90)):
        for _ in range(n): c=np.array([cx,cy])+rng.normal(0,r*.55,2);leaf([*c,zr(*c)+rng.uniform(.03,.10)],rng,rng.uniform(.18,.4),'Siano' if rng.random()<.6 else 'Siano2',4,.03)
    # siatka przy Grawerskiej i rdzewiejąca brama
    Z=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h]
    for a0,a1 in ((19.5,28.4),(33.4,45.)):
        k=max(1,round((a1-a0)/3))
        for i in range(k): a,b=dr(a1-(a1-a0)*i/k,4.6),dr(a1-(a1-a0)*(i+1)/k,4.6);q('Siatka',Z(a),Z(b),Z(b,1.5),Z(a,1.5))
    for a,b in ((dr(28.4,4.6),dr(29.9,6.6)),(dr(33.4,4.6),dr(30.95,4.75))):
        a,b=np.array(a),np.array(b);_o=np.array(dr(33.4,4.6) if abs(a-np.array(dr(28.4,4.6))).max()<.01 else dr(28.4,4.6));_1=abs(a-np.array(dr(28.4,4.6))).max()<.01;d.skrzydlo(*Z(a),b-a,_o-a if _1 else np.array(dr(29.9,6.6))-np.array(dr(28.4,4.6)),np.hypot(*(b-a)),zamk=not _1);d.siatka_brama(Z(a,.15),Z(b,.15),Z(b,1.55),Z(a,1.45))
        for p,h in ((a,1.6),(b,1.6),((a+b)/2,1.55)): cyl('Rdza',Z(p,.05),Z(p,h),.028,6)
        for h in (.15,1.5): cyl('Rdza',Z(a,h),Z(b,h+.06*(h>1)),.022,6)
        cyl('Rdza',Z(a,.15),Z(b,1.5),.015,5);d.stop()
    d.FR=d.PAR='Drewno_ciemne';return d.G
DRZ=[('Walnut',*toW(9.2,-7.4),8.5,8,'Orzech włoski'),('Walnut',*toW(-3.4,-8.2),7.5,6.5,'Orzech włoski'),('Fruit tree',*toW(14.2,-3.2),5,4.4,'Czereśnia, białe kwiaty'),('Bush',*toW(-3.5,-1.5),2.6,2.8,'Krzew liściasty'),('Scrub',*toW(13.6,-6.6),1.6,3,'Krzew liściasty')]
