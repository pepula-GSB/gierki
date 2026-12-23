# Dom Lucyny: x od Grawerskiej w głąb (wsch.), y na północ (ku Zapłociu). Szczyt z garażem przy x=0.
import numpy as np, trimesh, dom62 as d
Bp=np.array([13.5,-10.4]);ex=np.array([11.3,4.4]);ex/=np.hypot(*ex);ey=np.array([-ex[1],ex[0]]);toW=lambda x,y:Bp+ex*x+ey*y
L,Y1,YR,R,t=12.1,10.1,5.05,9.9,.5; WX0,WX1,WY=.4,7.0,11.65;HW=7.5
f=lambda y:R-abs(y-YR)*t
hy=lambda x:14.5+.44*x            # linia żywopłotu wzdłuż Zapłocia
KOSTKA=[(-6.6,.2),(-5.2,-.1),(0,.6),(0,6),(-5.2,5.4),(-6.6,5.0)]
hull=lambda m,P:d.add(m,trimesh.convex.convex_hull(np.array(P,float)).triangles)
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;d.FR='Drewno_ciemne';d.PAR='Drewno_ciemne';T='Tynk_brzosk';C='Tynk_kremowy2';zb=-1.6
    # szczyt od Grawerskiej (s od północy: s = Y - y)
    Yw=8.75;S=lambda y:Yw-y
    w((0,Yw),(0,-1),Yw,0,zb,[(S(2.68),.0,2.65,2.2,'wneka0'),(S(6.6),1.15,1.55,1.15,'okno'),(S(6.5),3.7,1.65,1.3,'okno'),(S(6.2),6.55,1.15,1.2,'okno1'),(S(2.95),6.6,1.35,1.25,'okno1')],T,prof=[(0,zb),(Yw,zb),(Yw,f(0)),(Yw-YR,R),(0,f(Yw))])
    o=.018
    for a,b,z0,z1 in ((0,5.25,2.78,5.75),(7.75,Yw,2.78,5.6),(0,1.33,zb,2.62),(4.03,5.3,zb,2.62),(7.8,Yw,zb,2.62)): bx(C,-o,0,a,b,z0,z1)
    bx(C,-o,0,1.33,4.03,2.22,2.62);bx(C,-.05,0,0,Yw,2.62,2.76)
    bx('Drzwi_rdzawe',.05,.1,1.35,4.0,.0,2.2)
    for i in range(18): y=1.4+i*.15;bx('Drewno_ciemne',.04,.052,y,y+.012,.02,2.18)
    # boki i tył głównej bryły
    w((0,0),(1,0),L,f(0),zb,[(3.2,2.8,1.0,2.15,'balkon'),(6.2,3.7,1.5,1.35,'okno'),(9.8,3.7,1.5,1.35,'okno'),(4.0,.9,1.5,1.2,'okno'),(9.0,.9,1.5,1.2,'okno')],T)
    w((L,0),(0,1),Y1,0,zb,[(3.0,3.7,1.5,1.35,'okno'),(7.2,3.7,1.5,1.35,'okno'),(5.05,6.6,1.4,1.25,'okno'),(3.0,.95,1.4,1.2,'okno')],T,prof=[(0,zb),(Y1,zb),(Y1,f(Y1)),(YR,R),(0,f(0))])
    w((L,Y1),(-1,0),L-WX1,f(Y1),zb,[],C); bx(T,WX1,L,Y1,Y1+.05,2.95,3.08)
    w((WX0+.05,Yw),(-1,0),WX0+.05,f(Yw)+.0,zb,[],T)
    # skrzydło od Zapłocia
    w((WX0,WY),(0,-1),WY-8.6,HW,zb,[(WY-10.35,.15,1.0,2.1,'drzwi')],T);w((WX1,WY),(-1,0),WX1-WX0,HW,zb,[(WX1-1.95,4.35,1.25,1.4,'okno'),(WX1-1.95,1.1,1.2,1.2,'okno')],T);w((WX1,Y1),(0,1),WY-Y1,HW,zb,[],T)
    bx('Beton',WX0-1.3,WX0,9.6,11.1,-.8,.12)
    # dach główny
    th=.17;x0,x1=-1.15,L+.9
    for s in (-1,1):
        ye=YR+s*(YR+.95);A=[[x0,ye,f(ye)],[x1,ye,f(ye)],[x1,YR,R],[x0,YR,R]];A=A if s<0 else A[::-1];U=[[*p[:2],p[2]+th] for p in A]
        q('Dachowka_grafit',*U);q('Podbitka_ciemna',*A[::-1])
        for i in range(4): q('Grafit',A[i],A[(i+1)%4],U[(i+1)%4],U[i])
        for xx in (x0,x1): hull('Grafit',[[xx+k,y,f(y)+z] for y in (ye,YR) for k in (-.03,.02) for z in (-.16,.13)])
        for y in (YR+s*1.9,YR+s*4.6): bx('Drewno_ciemne',x0+.1,0,y-.09,y+.09,f(y)-.27,f(y)-.06)
        a=x0 if s<0 else WX1+.9; cyl('Grafit',[a,ye+s*.05,f(ye)+.05],[x1,ye+s*.05,f(ye)+.05],.07,8)
    cyl('Dachowka_grafit',[x0,YR,R+th],[x1,YR,R+th],.1,8)
    # dach skrzydła (koperta wchodząca w połać główną)
    ov=.9;tp=.5;a,b,y2=WX0-ov,WX1+ov,WY+ov;h=(b-a)/2;xm=(a+b)/2;ze=HW-ov*tp*.55;zt=ze+h*tp;y0=YR+(R-zt)/t-.1;ye=YR+(R-ze)/t-.15
    r0=[xm,y2-h,zt];r1=[xm,y0,zt];c=[[a,y2,ze],[b,y2,ze],[b,ye,ze],[a,ye,ze]]
    up=lambda P:[[*p[:2],p[2]+th] for p in P]
    for P in ([c[1],c[0],r0],[c[0],c[3],r1,r0],[c[2],c[1],r0,r1]):
        U=up(P); (d.add('Dachowka_grafit',U) if len(P)==3 else q('Dachowka_grafit',*U))
    q('Podbitka_ciemna',c[0],c[1],c[2],c[3])
    for p,r in ((c[0],c[1]),(c[3],c[0]),(c[1],c[2])): P=[p,r];hull('Grafit',[[*v[:2],v[2]+z] for v in P for z in (-.03,th+.0)]+[[v[0]*(1)+.001,v[1]+.001,v[2]+.05] for v in P]);cyl('Grafit',[*p[:2],p[2]+.1],[*r[:2],r[2]+.1],.075,8)
    for p in (c[0],c[1]): cyl('Dachowka_grafit',up([p])[0],up([r0])[0],.085,6)
    cyl('Dachowka_grafit',up([r0])[0],up([r1])[0],.085,6)
    # rynny pionowe
    for x,y,xe,yt,z in ((WX0-.08,WY-.25,a,WY-.25,ze),(WX1+.08,WY-.1,b,WY-.1,ze),(-.08,.1,-.08,-.9,f(-.95)),(L-.15,Y1+.1,L-.15,Y1+.95,f(Y1+.95))): cyl('Grafit',[x,y,-.6],[x,y,z-.75],.055,8);cyl('Grafit',[x,y,z-.75],[xe,yt,z+.05],.055,8)
    # daszek nad wejściem
    ya,yb,ym=8.85,11.85,10.35;xa,xb=-1.15,WX0;z0,z1=2.35,3.55
    for yy in (ya,yb):
        A=[[xa,yy,z0],[xb,yy,z0],[xb,ym,z1],[xa,ym,z1]];A=A if yy<ym else A[::-1];U=up(A);q('Dachowka_ciemny_braz',*U);q('Podbitka_ciemna',*A[::-1])
        for i in range(4): q('Grafit',A[i],A[(i+1)%4],U[(i+1)%4],U[i])
        hull('Grafit',[[xa+k,y,zz+v] for y,zz in ((yy,z0),(ym,z1)) for k in (-.04,.01) for v in (-.1,.14)])
        yk=ya+.45 if yy<ym else yb-.45; cyl('Drewno_ciemne',[xb,yk,1.5],[xa+.25,yk,z0+.35],.06,6);cyl('Drewno_ciemne',[xb,yk,z0+.35],[xa,yk,z0+.35],.06,6)
    # kominy, talerz, okna dachowe, klimatyzator
    for x,y,s1,s2,tz in ((10.6,5.5,.8,.6,10.85),(7.4,7.5,.55,.75,10.7),(6.6,7.0,.5,.5,10.0)): bx('Cegla_ciemna',x-s1/2,x+s1/2,y-s2/2,y+s2/2,f(y)-.2,tz);bx('Grafit',x-s1/2-.07,x+s1/2+.07,y-s2/2-.07,y+s2/2+.07,tz,tz+.08);cyl('Metal_ciemny',[x,y,tz],[x,y,tz+.25],.08,8)
    for x in (8.6,9.6):
        P=lambda a_,b_,k:[a_,b_,f(b_)+th+k]; q('Metal_ciemny',P(x,8.4,.03),P(x,7.2,.03),P(x+.8,7.2,.03),P(x+.8,8.4,.03));q('Szyba',P(x+.07,8.32,.05),P(x+.07,7.28,.05),P(x+.73,7.28,.05),P(x+.73,8.32,.05))
    cc=np.array([4.2,5.0,R+.75]);nd=np.array([-.5,-.8,.35]);nd/=np.linalg.norm(nd);e1=np.cross(nd,[0,0,1]);e1/=np.linalg.norm(e1);e2=np.cross(e1,nd);rg=lambda r,i,k:cc+nd*k+(e1*np.cos(i*np.pi/8)+e2*np.sin(i*np.pi/8))*r
    for i in range(16): k=[cc-nd*.07,rg(.4,i,.03),rg(.4,i+1,.03)];d.add('Grafit',k);d.add('Grafit',k[::-1])
    cyl('Metal_ciemny',[4.2,5.05,R],cc,.03,6)
    bx('PCV_biale',-.5,-.12,4.15,5.05,7.85,8.5);[cyl('Metal',[-.505,4.5+.0*i,8.18],[-.51,4.5,8.18],.1+.08*i,14) for i in (2,)];bx('Metal_ciemny',-.5,0,4.2,4.26,7.78,7.85);bx('Metal_ciemny',-.5,0,4.94,5.0,7.78,7.85);cyl('PCV_biale',[-.03,4.3,7.85],[-.03,4.3,5.8],.025,5);cyl('PCV_biale',[-.04,4.3,5.8],[-.04,.2,5.8],.025,5)
    # balkon od południa, kosz do koszykówki
    bx('Beton',1.2,5.0,-1.6,0,2.55,2.75)
    for z in (.15,.45,.75,1.05): bx('Metal_ciemny',1.2,5.0,-1.6,-1.55,2.75+z,2.81+z);bx('Metal_ciemny',1.2,1.25,-1.6,0,2.75+z,2.81+z);bx('Metal_ciemny',4.95,5.0,-1.6,0,2.75+z,2.81+z)
    for x in (1.2,2.4,3.6,4.95): bx('Metal_ciemny',x,x+.05,-1.6,-1.55,2.75,3.86)
    z=zr(10.2,Y1+1);bx('Szklo_kosz',9.55,10.85,Y1+.3,Y1+.33,z+2.9,z+3.75);bx('Metal_ciemny',9.5,9.55,Y1+.28,Y1+.35,z+2.85,z+3.8);bx('Metal_ciemny',10.85,10.9,Y1+.28,Y1+.35,z+2.85,z+3.8);[bx('Metal_ciemny',9.5,10.9,Y1+.28,Y1+.35,z+h,z+h+.05) for h in (2.85,3.75)];[bx('Metal_ciemny',x,x+.05,Y1,Y1+.3,z+3.2,z+3.25) for x in (9.8,10.5)]
    P=[np.array([10.2+.23*np.cos(u),Y1+.6+.23*np.sin(u),z+3.05]) for u in np.linspace(0,2*np.pi,15)];[cyl('Drzwi_pomar',a_,b_,.015,5) for a_,b_ in zip(P[:-1],P[1:])];[cyl('PCV_biale',p,p*[1,1,1]+(np.array([10.2,Y1+.6,z+2.6])-p)*[.4,.4,1],.006,3) for p in P[:-1:2]]
    carport(zr);site(zr)
    d.FR=d.PAR='Drewno_ciemne';return d.G
def carport(zr):
    g=zr(15,7);z=g+2.75
    d.bx('Drewno_rude',12.2,18.0,3.9,10.6,z,z+.22);d.bx('Dach_papa_braz',12.25,17.95,3.95,10.55,z+.22,z+.27)
    for x in (12.75,17.4):
        for y in (4.5,9.9):
            zz=zr(x,y);d.bx('Drewno_rude',x-.07,x+.07,y-.07,y+.07,zz-.3,z)
            for sx,sy in ((1 if x<15 else -1,0),(0,1 if y<7 else -1)): d.cyl('Drewno_rude',[x,y,z-.9],[x+sx*.85,y+sy*.85,z],.05,5)
def site(zr):
    from dom85 import leaf
    bx,cyl,q=d.bx,d.cyl,d.quad;rng=np.random.default_rng(31)
    # żywopłot: przycięta bryła + liście
    xs=np.arange(-3.2,10.61,.6)
    for a,b in zip(xs[:-1],xs[1:]):
        P=[]
        for x in (a,b+.02):
            z=zr(x,hy(x))
            for k,h in ((-.55,-.2),(.55,-.2),(-.6,1.1),(.6,1.1),(-.5,1.68),(.5,1.68)): P.append([x-.4*k+rng.uniform(-.03,.03),hy(x)+.91*k,z+h+rng.uniform(-.03,.03)])
        hull('Zywoplot',P)
        for _ in range(34):
            u=rng.uniform(a,b);k=rng.choice([-.6,.6]) if rng.random()<.6 else rng.uniform(-.5,.5);h=rng.uniform(.1,1.6) if abs(k)==.6 else 1.68
            leaf([u-.4*k,hy(u)+.91*k,zr(u,hy(u))+h+.05],rng,.1,'Zywoplot_jasny',3,.07)
    # gabiony z narożnikiem
    GP=[(-3.5,hy(-3.5)),(-5.15,11.2),(-5.2,7.75)]
    for (xa,ya),(xb,yb) in zip(GP[:-1],GP[1:]):
        v=np.array([xb-xa,yb-ya]);l=np.hypot(*v);v/=l;n=np.array([-v[1],v[0]]);g=min(zr(xa,ya),zr(xb,yb))
        hull('Gabion',[[*(np.array([xa,ya])+v*(s*l)+n*k),g+h] for s in (0,1) for k in (-.22,.22) for h in (-.4,1.55)])
        N=int(l/.16)
        for i in range(N):
            for j in range(9):
                for k in (-1,1):
                    c=np.array([xa,ya])+v*((i+.5+rng.uniform(-.25,.25))*l/N)+n*k*.22;r=rng.uniform(.07,.11);V=d.ico.vertices[::1]
                    hull('Kamien_jasny' if rng.random()<.45 else 'Kamien_szary',np.column_stack([c[0]+rng.uniform(-r,r,7),c[1]+rng.uniform(-r,r,7),np.full(7,g+.1+j*.165)+rng.uniform(-r,r,7)]))
        for h in np.arange(.02,1.6,.2):
            for k in (-.3,.3): p=np.array([xa,ya])+n*k;cyl('Metal',[*p,g+h],[*(p+v*l),g+h],.006,3)
        for s in np.arange(0,l+.01,.25):
            for k in (-.3,.3): p=np.array([xa,ya])+v*s+n*k;cyl('Metal',[*p,g-.1],[*p,g+1.57],.006,3)
    z=zr(-5.3,8.5);bx('Skrzynka_szara',-5.62,-5.42,8.3,8.68,z+.95,z+1.3)
    # czarny płot i brama od Grawerskiej
    X=-5.2
    def pk(a,b,h=1.5):
        n=int((b-a)/.19)
        for i in range(n): y=a+(b-a)*(i+.5)/n;z=zr(X,y);bx('Grafit',X-.012,X+.012,y-.055,y+.055,z+.08,z+h)
        for k in (.35,1.2): cyl('Grafit',[X+.03,a,zr(X,a)+k],[X+.03,b,zr(X,b)+k],.022,5)
    PP=[7.6,6.2,.2,-1.0,-3.6,-6.2,-8.8]
    for y in PP: z=zr(X,y);bx('Grafit',X-.06,X+.06,y-.06,y+.06,z-.4,z+1.62)
    for a,b in zip(PP[1:],PP[:-1]):
        if (b,a)==(6.2,.2): d.skrzydlo(X,b,zr(X,b),(0,-1),(.16,-5.9),6.,'suw')
        elif b in (7.6,.2): d.skrzydlo(X,b,zr(X,b),(0,-1),(1,0),b-a)
        pk(a+.08,b-.08);d.stop()
    # brama i kubły od Zapłocia
    XX=[11.2,12.5,15.6,18.4];Y=lambda x:hy(x)+.1
    for x in XX: z=zr(x,Y(x));bx('Drewno_ciemne',x-.07,x+.07,Y(x)-.07,Y(x)+.07,z-.4,z+1.6)
    for a,b in zip(XX[:-1],XX[1:]):
      for a,b,h_,o_ in (((a,b,a,b),) if b!=15.6 else ((a,(a+b)/2,a,b),((a+b)/2,b,b,a))):
        if a<15: d.skrzydlo(h_,Y(h_),zr(h_,Y(h_)),(o_-h_,Y(o_)-Y(h_)),(.1,-1),b-a)
        n=int((b-a)/.17)
        for i in range(n): x=a+.1+(b-a-.2)*(i+.5)/n;z=zr(x,Y(x));hull('Sztachety',[[x+u,Y(x)+u*.44+k,z+h] for u in (-.05,.05) for k in (-.012,.012) for h in (.08,1.42)]+[[x,Y(x),z+1.5]])
        for k in (.35,1.15): cyl('Drewno_ciemne',[a,Y(a)-.04,zr(a,Y(a))+k],[b,Y(b)-.04,zr(b,Y(b))+k],.03,5)
        d.stop()
    for x,m in ((11.0,'Kubel_niebieski'),(12.0,'Kubel_braz'),(13.0,'Kubel_niebieski')):
        y=Y(x)-1.3;z=zr(x,y);bx(m,x-.28,x+.28,y-.3,y+.3,z+.05,z+.98);bx(m,x-.31,x+.31,y-.34,y+.34,z+.98,z+1.06);bx('PCV_biale',x-.13,x+.13,y+.3,y+.305,z+.55,z+.78)
    # magnolia i krzewy przy wejściu
    for tx,ty,h,m,k in ((-2.9,9.2,2.6,'Kwiaty',16),(-3.2,6.6,2.5,'Liscie_jasne',16),(-3.4,-3.0,2.2,'Liscie_jasne',14)):
        z=zr(tx,ty);d.start('krzew',tx,ty,z);b0=np.array([tx,ty,z-.1])
        for j in range(9):
            a_=j*.7+rng.uniform(-.2,.2);l=rng.uniform(.5,1.15);e=b0+[np.cos(a_)*l,np.sin(a_)*l,h*rng.uniform(.6,1)];cyl('Deski',b0,e,.018,4)
            for u in (.4,.6,.8,1.0): leaf(b0+(e-b0)*u,rng,.36,m,k,.085)
    d.stop()
