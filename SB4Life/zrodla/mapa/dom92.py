# Garaż Bastuli (nr 92), studnia, zielona brama od Grawerskiej. Układ jak dom62.
import numpy as np, trimesh, dom62 as d
from dom143 import spruce
X0,X1,Y0,Y1=.35,5.32,19.55,26.65
def build(zr):
    d.G={}; w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl; T='Tynk_bialy'; g=zr(2.8,19.2); Lx,Ly=X1-X0,Y1-Y0; HE,HW=g+4.9,g+3.95; zb=g-1.6; f=lambda x:HW+(HE-HW)*(x-X0)/Lx
    d.FR=d.PAR='Drewno_rude'
    w((X0,Y0),(1,0),Lx,0,zb,[(2.35,g+.02,2.25,2.15,'wneka0')],T,prof=[(0,zb),(Lx,zb),(Lx,HE),(0,HW)])
    w((X1,Y0),(0,1),Ly,HE,zb,[(2.27,g+3.1,1.1,1.56,'otwor'),(2.47,g+1.54,1.28,.86,'okno1'),(6.2,g+1.5,.6,.75,'otwor')],T)
    w((X1,Y1),(-1,0),Lx,0,zb,[],T,prof=[(0,zb),(Lx,zb),(Lx,HW),(0,HE)]); w((X0,Y1),(0,-1),Ly,HW,zb,[(3.5,g+1.6,.8,.7,'okno1')],T)
    rng=np.random.default_rng(1)
    # klapa na stryszek, podziały okna
    for i in range(6): y=Y0+1.73+i*.18; bx('Drewno_rude',X1-.09,X1-.055,y,y+.172,g+3.1,g+4.45)
    for y in (Y0+2.25,Y0+2.68): bx('Drewno_rude',X1-.15,X1-.08,y-.025,y+.025,g+1.54,g+2.4)
    # brama dwuskrzydłowa z desek
    a,b=X0+2.35-1.1,X0+2.35+1.1
    for i in range(16): x=a+(b-a)*i/16; bx('Deski_szare',x,x+2.2/16-.01,Y0+.05,Y0+.085+rng.uniform(0,.01),g+.03,g+2.15)
    for z in (.35,1.75):
        for u,v in ((a,a+1.05),(b-1.05,b)): bx('Drewno_ciemne',u,v,Y0+.03,Y0+.06,g+z,g+z+.12)
    bx('Metal_ciemny',(a+b)/2-.08,(a+b)/2+.08,Y0,Y0+.05,g+1.05,g+1.15)
    # dach z falistej blachy
    x0,x1,y0,y1=X0-.55,X1+.4,Y0-.45,Y1+.4;n=34
    for i in range(n):
        ya,yb=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n;ym=(ya+yb)/2
        for p,r,u,v in ((ya,ym,0,.05),(ym,yb,.05,0)): q('Blacha',[x0,p,f(x0)+.12+u],[x1,p,f(x1)+.12+u],[x1,r,f(x1)+.12+v],[x0,r,f(x0)+.12+v])
    A=[[x0,y0,f(x0)],[x1,y0,f(x1)],[x1,y1,f(x1)],[x0,y1,f(x0)]];U=[[*p[:2],p[2]+.13] for p in A];q('Drewno_ciemne',*A[::-1])
    for i in range(4): q('Drewno_ciemne',A[i],A[(i+1)%4],U[(i+1)%4],U[i])
    # drabina na ścianie
    for z in (.56,1.16): bx('Deski_szare',X1+.06,X1+.12,Y0+.3,Y0+4.75,g+z,g+z+.08)
    for i in range(13): y=Y0+.45+i*.345; bx('Deski_szare',X1+.07,X1+.11,y,y+.045,g+.6,g+1.2)
    # siatka przed ścianą
    cx=X1+1.7;ys=np.arange(Y0+.8,Y1,2.2)
    for p,r in zip(ys[:-1],ys[1:]): zp,z_=zr(cx,p),zr(cx,r); q('Siatka',[cx,p,zp],[cx,r,z_],[cx,r,z_+1.1],[cx,p,zp+1.1])
    # studnia
    x,y=7.4,15.6;z=zr(x,y); cyl('Beton_stary',[x,y,z-.5],[x,y,z+.85],.62,18); cyl('Beton_stary',[x,y,z+.85],[x,y,z+.93],.68,18)
    for s in (-.5,.5): bx('Zielony_jasny',x-.04,x+.04,y+s-.04,y+s+.04,z+.9,z+1.4)
    h0,h1=z+.95,z+1.72
    for s in (-1,1):
        P=[[x+s*.95,y-.85,h0],[x+s*.95,y+.85,h0],[x,y+.85,h1],[x,y-.85,h1]]; P=P if s>0 else P[::-1]; q('Zielony_jasny',*P); q('Zielony_jasny',*[[a_,b_,c_-.04] for a_,b_,c_ in P[::-1]])
        for k in range(1,8): yy=y-.85+k*.2125; cyl('Zielony',[x+s*.95,yy,h0+.005],[x,yy,h1+.005],.009,4)
    for yy in (y-.83,y+.83):
        t=[[x-.93,yy,h0],[x+.93,yy,h0],[x,yy,h1-.02]]; d.add('Zielony_jasny',t); d.add('Zielony_jasny',t[::-1])
    cyl('Metal',[x,y-.6,z+1.2],[x,y+.6,z+1.2],.05,8)
    gate(zr)
    spruce(zr,12.2,14.7,3.8,1.25,np.random.default_rng(6),'Swierk_jasny',.05)
    from dom85 import leaf
    rng=np.random.default_rng(23)
    for tx,ty,h,m,k in ((12.7,17.8,3.4,'Kwiaty_biale',5),(7.8,21.6,4.6,'Kwiaty_biale',14),(8.4,25.4,4.2,'Kwiaty_biale',12)):
        z=zr(tx,ty);d.start('owocowe',tx,ty,z);b0=np.array([tx,ty,z-.2]);k0=b0+[0,0,1.3];cyl('Deski',b0,k0,.07,7)
        for j in range(9):
            a_=j*.7+rng.uniform(-.2,.2);l=rng.uniform(1.0,1.9);e=k0+[np.cos(a_)*l,np.sin(a_)*l,(h-1.2)*rng.uniform(.5,1)];cyl('Deski',k0,e,.026,5)
            for u in (.35,.55,.75,.95):
                v=k0+(e-k0)*u;e2=v+[rng.uniform(-.6,.6),rng.uniform(-.6,.6),rng.uniform(0,.6)];cyl('Deski',v,e2,.01,4);leaf(e2,rng,.42,m,k*2,.08);leaf((v+e2)/2,rng,.36,m,k*2,.075)
    d.stop();d.FR=d.PAR='Drewno_ciemne'
    return d.G
GX=14.0
def gate(zr):
    """furtka z łukiem (od południa) + dwa skrzydła, wzdłuż Grawerskiej (x stałe)"""
    cyl,bx=d.cyl,d.bx;C='Zielony'
    Y=[8.45,9.6,11.4,13.2]
    def post(y,h,r=.05): z=zr(GX,y); bx(C,GX-r,GX+r,y-r,y+r,z-.4,z+h)
    def path(P,r):
        for p,q in zip(P[:-1],P[1:]): cyl(C,p,q,r,6)
    def leafy(a,b,n):
        z=(zr(GX,a)+zr(GX,b))/2;a+=.08;b-=.08;top=1.38;L=b-a
        bx(C,GX-.01,GX+.01,a,b,z+.07,z+.36)
        for h in (.07,.36,top): bx(C,GX-.022,GX+.022,a,b,z+h-.022,z+h+.022)
        for i in range(n+1): y=a+L*i/n; bx(C,GX-.022,GX+.022,y-.022,y+.022,z+.06,z+top)
        d.quad('Siatka_zielona',[GX-.02,a,z+.36],[GX-.02,b,z+.36],[GX-.02,b,z+top],[GX-.02,a,z+top])
        for i in range(n):
            y0=a+L*i/n;w_=L/n;m=y0+w_/2;X=GX+.012
            for s in (-.028,.028): cyl(C,[X,m+s,z+.36],[X,m+s,z+.62],.008,5);cyl(C,[X,m+s,z+.82],[X,m+s,z+top],.008,5)
            path([np.array([X,m+.1*np.cos(t),z+.72+.1*np.sin(t)]) for t in np.linspace(0,2*np.pi,15)],.011)
            path([np.array([X,m-.09*np.cos(t)*1.,z+top-.2+.12*np.sin(t)]) for t in np.linspace(0,np.pi,9)],.008)
            # podniesiona rurka na górze
            path([np.array([GX,y,z+h]) for y,h in ((y0+w_*.06,top),(y0+w_*.16,top+.1),(y0+w_*.84,top+.1),(y0+w_*.94,top))],.016)
            path([np.array([GX,y,z+h]) for y,h in ((y0+w_*.2,top+.1),(y0+w_*.28,top+.16),(y0+w_*.72,top+.16),(y0+w_*.8,top+.1))],.012)
        return z
    for y,h in zip((Y[0],Y[1],Y[3]),(1.45,1.45,1.6)): post(y,h)
    z=(zr(GX,Y[0])+zr(GX,Y[1]))/2;c=(Y[0]+Y[1])/2
    d.skrzydlo(GX,Y[0],z,(0,1),(-1,0),1.15);leafy(Y[0],Y[1],1);bx(C,GX+.03,GX+.15,c-.17,c+.17,z+.86,z+1.28); bx('Metal_ciemny',GX+.15,GX+.153,c-.1,c+.1,z+1.18,z+1.2); bx(C,GX-.04,GX+.05,Y[1]-.2,Y[1]-.08,z+.85,z+1.05);d.stop()
    z2=zr(GX,Y[1]);d.skrzydlo(GX,Y[1],z2,(0,1),(-1,0),1.8);leafy(Y[1],Y[2],2);bx('Tabliczka',GX+.03,GX+.035,Y[1]+.2,Y[1]+.5,z2+1.12,z2+1.27);cyl(C,[GX-.03,Y[2]-.1,z2+.4],[GX-.03,Y[2]-.85,z2+1.3],.014,5);d.stop()
    d.skrzydlo(GX,Y[3],zr(GX,Y[3]),(0,-1),(-1,0),1.8);leafy(Y[2],Y[3],2);d.stop()
    # łuk nad furtką
    c,R=(Y[0]+Y[1])/2,(Y[1]-Y[0])/2; path([np.array([GX,c-R*np.cos(t),z+1.43+R*np.sin(t)*1.0]) for t in np.linspace(0,np.pi,19)],.032)
    # skrzynka, zamek, tabliczka (bez napisu), zastrzał
    for x,y in ((14.5,7.0),(14.55,7.85)):
        z=zr(x,y); bx('Kubel_niebieski',x,x+.6,y,y+.62,z+.05,z+.98); bx('Kubel_niebieski',x-.03,x+.63,y-.04,y+.66,z+.98,z+1.06); bx('PCV_biale',x+.6,x+.605,y+.16,y+.46,z+.55,z+.8); cyl('Metal_ciemny',[x-.02,y+.05,z+.1],[x-.02,y+.57,z+.1],.1,10)
