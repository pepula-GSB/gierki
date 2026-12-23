# Remiza OSP Stare Bielsko (nr 6) i plac z wiatą (pętla) wg zdjęć. x wzdłuż frontu na wschód, y ku ul. Sobieskiego.
import numpy as np, trimesh, dom62 as d
from wsp import *
from shapely.geometry import LineString
Bp,ex,ey=rama((117.1,-219.5),(11.6,3.6));toW=lambda x,y:Bp+ex*x+ey*y
PLAC=[(-7.5,18),(-7.5,5),(-2,-.6),(0,-.6),(0,-4.5),(34.5,-4.5),(34.9,3.2),(33.6,4.4),(33.6,16.4),(35.5,18),(45,26),(45,30)]
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;d.FR=d.PAR='Ramy_osp';T,J,C='Tynk_osp','Tynk_osp2','Cegla_osp';rng=np.random.default_rng(6)
    g=zr(24,-1)+.06;H=8.9;S=3.35;zb=g-1.6
    W=lambda c,b,ww,h,k='okno1':(c,g+b,ww,h,k)
    def attic(x0,x1,y0,y1,h):
        bx('Papa',x0+.2,x1-.2,y0+.2,y1-.2,h-.5,h-.42)
        for a in ((x0-.04,x1+.04,y0-.04,y0+.22),(x0-.04,x1+.04,y1-.22,y1+.04),(x0-.04,x0+.22,y0,y1),(x1-.22,x1+.04,y0,y1)): bx('Metal_brazowy',*a,h,h+.06)
        for a,b,s in (((x0+.2,y0+.2),(x1-.2,y0+.2),1),((x1-.2,y0+.2),(x1-.2,y1-.2),1),((x1-.2,y1-.2),(x0+.2,y1-.2),1),((x0+.2,y1-.2),(x0+.2,y0+.2),1)): q(T,[*b,h-.5],[*a,h-.5],[*a,h],[*b,h]);q(T,[*a,h-.5],[*b,h-.5],[*b,h],[*a,h])
    # --- skrzydło garażowe
    X0,X1,YF=19.5,31.6,-1.95;xs=(29.4,27.15,25.05,22.85,20.85);top=g+H
    w((X1,YF),(-1,0),X1-X0,top,g+S,[W(X1-x,5.1,.85,1.3) for x in xs],T)
    w((X1,-14.5),(0,1),14.5+YF,top,g+S,[W(3,5.1,.85,1.3),W(7,5.1,.85,1.3)],T);w((X0,YF),(0,-1),2.35,top,g+S,[W(1.2,5.1,.7,1.3)],T)
    q(T,[X0,YF,g+S],[X1,YF,g+S],[X1,-3.4,g+S],[X0,-3.4,g+S]);q(T,[X0,-3.4,g+S],[X1,-3.4,g+S],[X1,YF,g+S],[X0,YF,g+S])
    w((X1,-3.4),(-1,0),X1-X0,g+S,zb,[(X1-25.8,g+.02,2.85,2.8,'wneka0'),(X1-21.8,g+.02,2.7,2.8,'wneka0'),(X1-29.4,g+.02,1.6,2.95,'wneka0')],J);w((X1,-14.5),(0,1),11.1,g+S,zb,[],T);bx(C,X1-.02,X1+.05,-14.5,-3.4,zb,g+.95)
    for a,b in ((30.2,31.6),(27.25,28.6),(23.15,24.35),(19.5,20.4)): bx(C,a,b,-3.43,-3.34,zb,g+.95)
    for c,ww in ((25.8,2.85),(21.8,2.7)):
        bx('Brama_osp',c-ww/2,c+ww/2,-3.56,-3.5,g,g+2.82)
        for k in range(1,6): bx('Metal_ciemny',c-ww/2,c+ww/2,-3.5,-3.485,g+k*.47-.012,g+k*.47+.012)
        for k in (-1,0,1): bx('Szyba',c+k*.82-.28,c+k*.82+.28,-3.5,-3.47,g+1.28,g+1.5)
    bx('Szyba',28.62,30.18,-3.55,-3.5,g,g+2.95)
    for a,b,e,f in ((28.6,30.2,2.88,2.95),(28.6,30.2,1.98,2.1),(28.6,28.7,0,2.95),(30.1,30.2,0,2.95),(29.35,29.45,0,2.0),(28.6,30.2,0,.12)): bx('Ramy_osp',a,b,-3.5,-3.44,g+e,g+f)
    for a,b in ((30.85,31.6),(27.5,28.2),(19.5,20.5)): bx(C,a,b,-2.75,YF-.0,zb,g+S)
    attic(X0,X1,-14.5,YF,top)
    # --- część środkowa (jasna)
    Yc=-4.3;Hm=g+9.1
    up=[W(19.5-x,4.9,1.15,1.7) for x in (17.6,15.65,13.6,11.6)];lo=[W(19.5-x,2.15,1.15,1.35) for x in (17.6,15.6,13.6,11.6)]+[W(19.5-x,2.15,.75,1.35) for x in (10.0,8.7,7.5)]+[(19.5-5.9,g+1.42,1.0,2.1,'drzwi')]
    w((19.5,Yc),(-1,0),16.9,Hm,zb,[o for o in up+lo]+[W(19.5-x,.25,1.1,.6) for x in (14.3,12.0)]+[(19.5-3.2+.0,g+9.5,.1,.1,'wneka0')][:0],J)
    for a,b in ((14.9,19.5),(12.6,13.7),(6.6,11.4)): bx(C,a,b,Yc-.02,Yc+.05,zb,g+1.0)
    bx(C,11.4,14.9,Yc-.02,Yc+.05,zb,g+.24);bx(C,11.4,14.9,Yc-.02,Yc+.05,g+.86,g+1.0)
    w((2.6,Yc),(-1,0),2.6,Hm,zb,[W(.55,0.02,1.0,1.95,'drzwi'),W(.55,2.65,.9,.4)],T)
    # bok od Grawerskiej wg zdjęcia, tył zgadnięty
    w((0,Yc),(0,-1),3.95,Hm,zb,[W(1.0,6.4,.85,.55),W(1.05,2.95,.8,.6),W(1.05,1.75,.8,.6)],T);w((0,-8.25),(1,0),2.6,Hm,zb,[],T);w((2.6,-8.25),(0,-1),7.9,Hm,zb,[],'Tynk_szary2');bx(C,-.05,0,-8.25,Yc,zb,g+1.2);bx(C,2.55,2.6,-16.15,-8.25,zb,g+.95);bx(T,-.02,2.6,-8.27,-6.25,Hm-.1,Hm+.45);bx('Metal_brazowy',-.06,2.64,-8.31,-6.21,Hm+.45,Hm+.52);cyl('Metal_ciemny',[-.08,-6.15,g+.1],[-.08,-6.15,Hm],.06,8);bx('Znak_zolty',2.3,2.55,-9.3,-8.7,g+.5,g+1.25)
    w((2.6,-16.15),(1,0),26.4,Hm,zb,[W(x,b,1.15,1.5) for x in (2.5,5.5,8.5,11.5,14.5,17.5,20.5,23.5) for b in (2.1,5.0)],J);w((29,-16.15),(0,1),1.65,Hm,zb,[],J);w((29,-14.5),(1,0),2.6,top,zb,[],T)
    q('Papa',[2.6,-16.1,Hm-.35],[29,-16.1,Hm-.35],[29,Yc,Hm-.35],[2.6,Yc,Hm-.35]);q('Papa',[0,-8.2,Hm-.35],[2.6,-8.2,Hm-.35],[2.6,Yc,Hm-.35],[0,Yc,Hm-.35]);bx('Metal_brazowy',9.5,19.5,Yc-.2,Yc+.05,Hm,Hm+.06);bx('Metal_brazowy',2.55,29,-16.2,-15.95,Hm,Hm+.06)
    for k in ((2.6,29,-16.15,-15.95),(2.6,2.8,-16.1,-8.3),(9.5,19.5,Yc-.2,Yc-.01),(28.8,29,-16.1,-14.5)): bx(J,*k,Hm-.45,Hm-.005)
    # --- skrzydło wejściowe na słupach
    s3=g+3.6;w((9.5,0),(-1,0),9.5,Hm,s3,[W(9.5-4.1,5.5,2.75,1.8,'okno')],T);w((9.5,Yc),(0,1),-Yc,Hm,s3,[W(.75,5.85,.7,.6),W(2.75,5.95,.75,.6)],T);w((0,0),(0,-1),-Yc,Hm,s3,[W(3.1,6.4,.9,.55)],T)
    q(T,[0,Yc,s3],[9.5,Yc,s3],[9.5,0,s3],[0,0,s3]);q(T,[0,0,s3],[9.5,0,s3],[9.5,Yc,s3],[0,Yc,s3]);attic(0,9.5,Yc,0,Hm)
    for a in ((8.8,9.5,-.75,0),(.05,.9,-.75,0),(8.9,9.5,-4.3,-3.6)): bx(C,*a,zb,s3)
    for k in range(8): bx('Beton',3.2+k*.25,5.2,Yc,-2.5,zb,g+.18*(k+1))
    bx('Beton',5.2,6.8,Yc,-2.5,zb,g+1.44)
    for x,z in ((3.3,.2),(4.25,.85),(5.2,1.44),(6.75,1.44)): cyl('Metal',[x,-2.55,g+z],[x,-2.55,g+z+1],.02,6)
    for a,b in (((3.3,.2),(5.2,1.44)),((5.2,1.44),(6.75,1.44))):
        for h in (.5,1): cyl('Metal',[a[0],-2.55,g+a[1]+h],[b[0],-2.55,g+b[1]+h],.02,6)
    # --- wieżyczka, syrena, kominki
    bx(C,27.2,29.1,-7.2,-5,top-.5,g+11.7);bx('Metal_ciemny',27.1,29.2,-7.3,-4.9,g+11.7,g+11.8);bx(C,29.1,30.5,-7.2,-5,top-.5,top+.35);bx('Metal_brazowy',29.1,30.65,-7.35,-4.85,g+11.2,g+11.34)
    for y in (-7.1,-5.1): cyl(C,[30.42,y,top],[30.42,y,g+11.2],.05,6)
    bx('Szyba',28.3,28.8,-5.02,-4.97,top+.9,top+2.1)
    for x,h in ((26.9,11.3),(26.4,10.9)): cyl('Metal',[x,-5.3,top-.5],[x,-5.3,g+h],.1,8);cyl('Metal',[x,-5.3,g+h],[x,-5.3,g+h+.12],.17,8)
    x,y=18.1,-5.2;cyl('Syrena',[x,y,Hm-.4],[x,y,Hm+.65],.07,8);cyl('Syrena',[x,y,Hm+.25],[x,y,Hm+.5],.16,10);cyl('Syrena',[x,y,Hm+.62],[x,y,Hm+.78],.2,12);cyl('Syrena',[x,y,Hm+.78],[x,y,Hm+.9],.42,14);cyl('Syrena',[x,y,Hm+.9],[x,y,Hm+.98],.25,12)
    petla(zr,rng)
    d.FR=d.PAR='Drewno_ciemne';return d.G
CHODNIK=[(34.6,17.0),(32.0,16.9),(30.4,16.2),(29.9,14.6),(30.0,8.5),(30.6,5.6),(31.5,4.4),(32.6,4.2),(33.6,5.6),(33.6,16.0)]
PAS=[(-5.5,11.0),(13.5,13.1),(31.2,15.1),(31.2,15.8),(13.5,13.8),(-5.5,11.7)]          # jasny betonowy pas wzdłuż ulicy
def petla(zr,rng):
    """plac przed remizą jak na zdjęciach: popękany asfalt, krzywy chodnik z płyt, pomarańczowa wiata przy murze"""
    bx,cyl=d.bx,d.cyl;H=lambda x,y,h=0:[x,y,zr(x,y)+h]
    # krzywy chodnik z płyt i krawężnik
    C=Polygon(CHODNIK);inn=C.buffer(-.14);a_=.04
    R_=np.array([[np.cos(a_),-np.sin(a_)],[np.sin(a_),np.cos(a_)]])
    for i in range(-2,12):
        for j in range(-7,17):
            c=np.array([29.6,7.0])+R_@np.array([i*.52+(j%2)*.26,j*.72]);k=rng.uniform(-.03,.03);M=np.array([[np.cos(k),-np.sin(k)],[np.sin(k),np.cos(k)]])
            q=Polygon([c+M@np.array(p) for p in ((0,0),(.49,0),(.49,.69),(0,.69))]).intersection(inn)
            if q.is_empty or q.geom_type!='Polygon' or q.area<.04: continue
            P=np.array(q.exterior.coords)[:-1];t=rng.uniform(.10,.135,2);m='Plyta' if rng.random()<.6 else 'Plyta2'
            hull(m,[H(x,y,h) for x,y in P for h in (-.05,t[0])])
            if rng.random()<.16: leaf(H(*(P[0]),.15),rng,.1,'Trawa_kepka',5,.05)
    E_=np.array(C.exterior.coords)
    for u,v in zip(E_[:7],E_[1:8]):
        n=max(1,int(np.hypot(*(v-u))/.8))
        for i in range(n):
            a,b=u+(v-u)*i/n,u+(v-u)*(i+1)/n;w=(v-u)/np.hypot(*(v-u));m=np.array([-w[1],w[0]])*.14*(1 if True else -1);c=.14+rng.uniform(-.012,.012);b=b-w*.015
            hull('Beton_jasny',[H(*(p+q),h) for p in (a,b) for q in (0*m,m) for h in (-.2,c)])
            if rng.random()<.4: leaf(H(*((a+b)/2-m*.6),.04),rng,.08,'Trawa_kepka',5,.04)
    # wiata: słupki proste z tyłu, ukośne z przodu, dach z blachy, dwie czerwone ławki
    X,Y0,Y1=33.35,7.7,12.2;Y=[Y0+.35,(Y0+Y1)/2,Y1-.35];P=lambda o,y,h:[X-o,y,zr(X,y)+.1+h]
    for y in Y:
        cyl('Wiata_zolta',P(0,y,-.2),P(0,y,2.25),.045,8);cyl('Wiata_zolta',P(.12,y-.1,-.1),P(1.0,y-.1,2.42),.04,8);cyl('Wiata_zolta',P(-.45,y,2.17),P(1.75,y,2.52),.045,8)
    for o,h in ((-.4,2.2),(.3,2.32),(1.0,2.43),(1.7,2.54)): cyl('Wiata_zolta',P(o,Y0-.25,h+.03),P(o,Y1+.25,h+.03),.035,6)
    n=34
    for i in range(n):
        a,b=Y0-.3+(Y1-Y0+.6)*i/n,Y0-.3+(Y1-Y0+.6)*(i+1)/n;e=.016*(i%2);hull('Wiata_dach',[P(o,y,h+k) for o,h in ((-.5,2.23),(1.85,2.62)) for y,k0 in ((a,e),(b,.016-e)) for k in (k0,k0+.015)])
    for a,b in ((Y[0]+.08,Y[1]-.08),(Y[1]+.08,Y[2]-.08)):
        for k in range(4): hull('Lawka',[P(.18+k*.12+q,y,.46+h) for y in (a,b) for q in (0,.1) for h in (0,.035)])
        for k in range(3): hull('Lawka',[P(.13-k*.03+q,y,.6+k*.14+h) for y in (a,b) for q in (0,.03) for h in (0,.1)])
        for y in (a+.12,b-.12): cyl('Wiata_zolta',P(0,y,.43),P(.65,y,.43),.02,6);cyl('Wiata_zolta',P(.6,y,-.1),P(.6,y,.43),.02,6)
    y=Y[1];hull('PCV_biale',[P(o,y+q,h) for o in (.05,.07) for q in (-.12,.12) for h in (1.45,1.85)])
    x,y=33.1,Y0-.35;z=zr(x,y)+.12;bx('Kosz_zolty',x-.2,x+.2,y-.17,y+.17,z+.12,z+.82);bx('Znak_czerwony',x-.23,x+.23,y-.2,y+.2,z+.82,z+1.02);cyl('Znak_czerwony',[x+.25,y,z-.2],[x+.25,y,z+1.0],.05,8)
    # pojemnik na śmieci, słup, studzienka
    x,y=33.9,1.5;z=zr(x,y)+.05;hull('Pojemnik',[[x+a*s,y+b*s,z+h] for h,s in ((.2,.86),(1.05,1.0)) for a in (-.5,.5) for b in (-.62,.62)]);hull('Pojemnik',[[x+a,y+b,z+h] for a,h in ((-.55,1.05),(.55,1.05),(-.35,1.24),(.35,1.24)) for b in (-.66,.66)])
    for a in (-.4,.4):
        for b in (-.5,.5): cyl('Metal_ciemny',[x+a,y+b-.04,z+.08],[x+a,y+b+.04,z+.08],.09,8)
    x,y=37.6,16.2;z=zr(x,y);cyl('Deski_ciemne',[x,y,z-.4],[x,y,z+8.2],.13,9);cyl('Skrzynka',[x,y,z+1.6],[x,y,z+1.9],.14,9)
    x,y=28.3,10.2;z=zr(x,y)+.05;cyl('Zeliwo',[x,y,z-.2],[x,y,z+.005],.33,18)
    # spękany asfalt
    from shapely.geometry import Point
    OBS=Polygon([(-5,13.5),(-5,6),(0,.6),(9.6,-3.6),(19,-3.6),(19.4,-1),(33.2,-1),(32.8,3.6),(30.4,4.6),(29.5,8),(29.4,14.6),(13.5,12.8)])
    def rysa(p,k,l,g):
        p=np.array(p,float);L=[p]
        for _ in range(int(l/.45)): k+=rng.uniform(-.5,.5);p=p+[np.cos(k)*.45,np.sin(k)*.45];L.append(p)
        for a,b in zip(L[:-1],L[1:]):
            pt=Point(*b)
            if not OBS.contains(pt) or C.distance(pt)<.25: break
            v=(b-a)/np.hypot(*(b-a));n=np.array([-v[1],v[0]])*g*rng.uniform(.6,1.3);d.quad('Rysa',H(*(a-n),.08),H(*(b-n),.08),H(*(b+n),.08),H(*(a+n),.08))
        return L
    for x,y,k in ((3,9,.2),(9,10.5,-.3),(14,7,.4),(19,10.5,0),(23,6,.3),(6,4,.1),(12,2.5,0),(27,4,1.2),(17,2,-.2)):
        L=rysa((x,y),k,rng.uniform(4,9),.022)
        for p in L[2::3]: rysa(p,k+rng.choice([-1.4,1.4]),rng.uniform(1,3),.016)
    for cx,cy in ((20.5,8.2),(25,9.6),(10.5,8.0)):          # siatka drobnych pęknięć
        for _ in range(26): rysa((cx+rng.normal(0,1.2),cy+rng.normal(0,.7)),rng.uniform(0,6.28),rng.uniform(.6,1.5),.013)
    # zieleń za wiatą i wielkie drzewa przy ulicy
    for x,y,r in ((34.9,9.6,.7),(35.0,8.4,.55),(34.9,14.4,.8),(35.4,16.0,.9),(36.8,14.8,1.1)):
        z=zr(x,y);d.start('krzak',x,y,z)
        for _ in range(60): q=rng.normal(0,1,3);q/=np.linalg.norm(q);q[2]=abs(q[2]);leaf(np.array([x,y,z+.1])+q*r*[.6,1,1.5],rng,.25,'Liscie_dom' if rng.random()<.6 else 'Liscie_jasne',5,.1)
        d.stop()
    for x,y,h,R in ((43.0,16.9,14,4.2),(48.5,17.4,15,4.4),(54.5,18.6,14,4.0),(46.5,13.0,11,3.4)): drzewo(zr,x,y,h,R,rng)
def mur(zr):
    """długi niski budynek z płaskim dachem i murem w graffiti (nr 97 i 121)"""
    d.G={};bx,q,cyl=d.bx,d.quad,d.cyl;rng=np.random.default_rng(97);d.FR='Drewno_ciemne'
    from dom18 import ribbon,arc
    g=min(zr(36,12),zr(35,-4));top=zr(35.5,2)+2.95
    A=[(35.8,12.8),(35.75,6.3),(34.3,-27.1),(40.9,-27.3),(40.6,6.1),(42.4,6.1),(42.6,12.5)]
    Pm=trimesh.creation.extrude_polygon(Polygon(A),1.,engine='earcut').triangles.copy();Pm[:,:,2]=np.where(Pm[:,:,2]>.5,top,g-1.2);d.add('Beton_mur',Pm)
    Pd=trimesh.creation.extrude_polygon(Polygon(A).buffer(.22,join_style=2),1.,engine='earcut').triangles.copy();Pd[:,:,2]=np.where(Pd[:,:,2]>.5,top+.12,top);d.add('Papa_szara',Pd)
    X=lambda y:35.75+(y-6.3)*(.05/6.5 if y>6.3 else 1.45/33.4)
    for a,b in zip([12.95,6.3],[6.3,-27.2]): d.quad('Blacha_jasna',[X(a)-.25,a,top-.04],[X(b)-.25,b,top-.04],[X(b)-.25,b,top+.16],[X(a)-.25,a,top+.16]);d.quad('Blacha_jasna',[X(a)-.25,a,top+.16],[X(b)-.25,b,top+.16],[X(b)-.25,b,top-.04],[X(a)-.25,a,top-.04])
    # dalsza część z cegły, pilastry, łaty tynku
    for a,b in ((-27,-9.2),): hull('Cegla_jasna',[[X(y)-o,y,z] for y in (a,b) for o in (0,.05) for z in (g-1,top-.05)])
    for y in np.arange(-26,12.6,3.2): hull('Beton_stary' if y>-9 else 'Cegla_ciemna',[[X(yy)-o,yy,z] for yy in (y-.18,y+.18) for o in (0,.1) for z in (g-1,top-.05)])
    for _ in range(34):
        y=rng.uniform(-8.5,12);z=rng.uniform(.5,2.5);w,h=rng.uniform(.2,.9),rng.uniform(.15,.5);n=16;P=[[X(y)-.03,y+np.cos(t)*w*rng.uniform(.9,1),zr(35,y)+z+np.sin(t)*h*rng.uniform(.9,1)] for t in np.linspace(0,6.28,n+1)[:-1]]
        mp='Beton_plama2' if rng.random()<.7 else 'Beton_plama'
        for i in range(1,n-1): t=[P[0],P[i],P[i+1]];d.add(mp,t);d.add(mp,t[::-1])
    # okienko, rynna, komin
    z=zr(35,9.3);hull('Ramy_osp',[[X(9.3)-o,9.3+k,z+h] for o in (0,.06) for k in (-.5,.5) for h in (1.35,2.1)]);hull('Szyba',[[X(9.3)-o,9.3+k,z+h] for o in (.05,.085) for k in (-.42,.42) for h in (1.43,2.02)])
    for y in (12.3,-8.9): cyl('Blacha_jasna',[X(y)-.14,y,zr(35,y)-.1],[X(y)-.14,y,top],.05,8)
    bx('Cegla_ciemna',38.6,39.2,9.3,9.9,top,top+.7);bx('Beton_stary',38.5,39.3,9.2,10.0,top+.7,top+.8)
    # bazgroły (własne)
    k=0
    for y0,m,r in ((7.0,'Farba_fiolet',.5),(5.2,'Farba_czarna',.42),(2.6,'Farba_czarna',.6),(.2,'Znak_czerwony',.62),(-2.0,'Farba_turkus',.5),(-4.6,'Znak_czerwony',.7),(-7.2,'Farba_czarna',.5),(-11.5,'Farba_fiolet',.6),(-15,'Farba_turkus',.6)):
        W=((X(y0),y0),(0,-1),(-1,0));z=zr(35,y0)+1.25;off=.11 if y0<-9 else .06
        for c in range(3):
            o=(c-1)*r*1.15;ribbon(m,[(o+np.cos(t)*r*.55*(1+.25*np.sin(3*t+k)),z+np.sin(t)*r*(.85+.2*np.cos(2*t+c))) for t in np.linspace(.4,5.6,15)],.085,*W,off)
        ribbon('Farba_biala' if k%2 else m,[(o*r,z-.75*r+.12*(i%2)) for i,o in enumerate(np.linspace(-1.8,1.8,9))],.05,*W,off+.03);k+=1
    # chwasty przy murze
    for _ in range(60): y=rng.uniform(-20,10);leaf([X(y)-.35+rng.normal(0,.12),y,zr(X(y),y)+.16],rng,.2,'Trawa_kepka',7,.08)
    d.FR='Drewno_ciemne';return d.G
