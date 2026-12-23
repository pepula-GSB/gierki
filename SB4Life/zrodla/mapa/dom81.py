# Dom Bubunia od Grawerskiej: x od północy (dobudówka) na południe, y w głąb; garaż w osobnym układzie
import numpy as np, dom62 as d
from dom85 import leaf
Bp=np.array([-26.8,104.9]);ex=np.array([4.0,-12.2]);ex/=np.hypot(*ex);ey=np.array([-ex[1],ex[0]])
toW=lambda x,y:Bp+ex*x+ey*y
W0,W,Dp=2.0,12.84,9.77
def build(zr):
    d.G={};w,bx,cyl,quad=d.wall,d.bx,d.cyl,d.quad;T='Tynk_bialy';d.FR=d.PAR='Drewno_rude';zb=-1.6;H,He=5.5,3.95
    w((W0,0),(1,0),W-W0,H,zb,[(3.72-W0+0,3.67,1.2,1.27,'okno'),(7.52-W0+.0,3.67,1.12,1.27,'okno')] if 0 else [(1.7+0,3.67,1.2,1.27,'okno'),(5.55,3.67,1.12,1.27,'okno'),(5.5,.1,.95,2.05,'drzwi')],T)
    w((W,0),(0,1),Dp,H,zb,[(2.6,.95,1.3,1.35,'okno'),(6.9,.95,1.3,1.35,'okno'),(2.6,3.67,1.3,1.27,'okno'),(6.9,3.67,1.3,1.27,'okno')],T)
    w((W,Dp),(-1,0),W-W0,H,zb,[(2.5,.95,1.3,1.35,'okno'),(7.5,.95,1.3,1.35,'okno'),(2.5,3.67,1.3,1.27,'okno'),(7.5,3.67,1.3,1.27,'okno')],T)
    w((W0,Dp),(0,-1),Dp,H,zb,[(2.2,3.67,.9,1.2,'okno'),(2.2,.35,.75,.5,'lufcik')],T)
    w((0,.0),(1,0),W0,He,zb,[],T); w((W0,3.4),(-1,0),W0,He,zb,[(1.0,.95,.9,2.0,'drzwi')],T); w((0,3.4),(0,-1),3.4,He,zb,[(1.8,1.65,.95,1.25,'okno')],T)
    bx('Papa_szara',-.12,W0,-.12,3.5,He,He+.1); bx('Tynk_listwa',0,10.0,-.05,0,2.36,2.44); bx('Beton',-.03,W+.03,-.03,.0,zb,.15)
    # dach: niski, dwuspadowy, kalenica równolegle do Grawerskiej
    x0,x1,y0,y1=W0-.45,W+.55,-.5,Dp+.5;ym=Dp/2;t=np.tan(np.radians(9));z0=H+.02;zr_=z0+(ym-y0)*t
    for a,b in ((y0,ym),(y1,ym)):
        A=[[x0,a,z0],[x1,a,z0],[x1,b,zr_],[x0,b,zr_]];
        if a>b: A=A[::-1]
        U=[[*p[:2],p[2]+.16] for p in A];quad('Dachowka',*U);quad('Drewno_ciemne',*A[::-1])
        for i in range(4): quad('Drewno_ciemne',A[i],A[(i+1)%4],U[(i+1)%4],U[i])
    for x in (W0,W):
        v=[[x,0,H-.01],[x,Dp,H-.01],[x,ym,zr_]];d.add(T,v);d.add(T,v[::-1])
    cyl('Metal_brazowy',[x0,y0-.05,z0+.08],[x1,y0-.05,z0+.08],.065,8)
    for x,s in ((W0+.45,-.35),(W-.15,.1)): cyl('Metal_brazowy',[x,-.07,-.5],[x,-.07,H-.5],.05,8);cyl('Metal_brazowy',[x,-.07,H-.5],[x+s,y0-.03,H+.05],.05,8)
    cyl('Metal',[5.0,ym,zr_],[5.0,ym,zr_+.9],.07,8); cyl('Metal',[5.0,ym,zr_+.9],[5.0,ym,zr_+.95],.13,8); bx('Tynk_komin',4.4,5.5,ym-.35,ym+.25,zr_-.2,zr_+.4); bx('Metal_ciemny',4.3,5.6,ym-.42,ym+.32,zr_+.4,zr_+.48); cyl('Metal',[5.3,ym,zr_+.4],[5.3,ym,zr_+1.5],.08,8); cyl('Metal_ciemny',[4.5,ym,zr_+.4],[4.5,ym,zr_+.95],.1,8)
    # wejście z boku dobudówki: schodki i daszek
    bx('Beton',.35,1.7,3.4,4.3,-1.2,.93)
    for i in range(5): bx('Beton',.35,1.7,4.3+i*.28,4.6+i*.28,-1.2,.93-(i+1)*.17)
    A=[[.2,3.4,3.35],[1.9,3.4,3.35],[1.9,4.3,3.05],[.2,4.3,3.05]]; quad('Drewno_rude',*A[::-1]); quad('Drewno_rude',*A)
    # biały płotek, kubły, jałowce
    ys=np.arange(1.2,5.3,.13)
    for y in ys: z=zr(-2.2,y);bx('PCV_biale',-2.22,-2.2+.02,y,y+.03,z,z+1.45)
    for h in (.25,1.2): z=zr(-2.2,3);bx('PCV_biale',-2.23,-2.17,1.2,5.3,z+h,z+h+.05)
    import moduly as mo
    for kx,ky in ((-3.0,-2.3),(-3.8,-2.2)): mo.postaw(zr,'Kubel_niebieski',kx,ky)
    for kx,ky,rr in ((-2.9,.2,1.0),(3.6,-2.0,.85)): d.blob(kx,ky,zr(kx,ky)+1.0,rr,1.35)
    # antena na dobudówce
    cyl('Metal',[1.0,1.0,He],[1.0,1.0,He+1.1],.02,6);cyl('Metal',[.35,.9,He+.95],[1.35,1.1,He+1.05],.015,5)
    for i in range(6): x=.4+i*.17;cyl('Metal',[x,.75,He+.97],[x,1.2,He+.97],.007,4)
    # ganek z daszkiem
    a,b,c,yy=5.95+.15,8.95,7.5,-1.5
    for (xa,za),(xb,zb_) in (((a-.1,2.32),(c,2.95)),((c,2.95),(b+.1,2.32))):
        A=[[xa,yy,za],[xb,yy,zb_],[xb,0,zb_],[xa,0,za]];U=[[*p[:2],p[2]+.1] for p in A];quad('Dachowka',*U);quad('Drewno_ciemne',*A[::-1])
        for i in range(4): quad('Drewno_ciemne',A[i],A[(i+1)%4],U[(i+1)%4],U[i])
    v=[[a,yy+.05,2.3],[b,yy+.05,2.3],[c,yy+.05,2.9]];d.add('Drewno_ciemne',v);d.add('Drewno_ciemne',v[::-1])
    for x in (a,b-.12): bx('Drewno_ciemne',x,x+.12,yy+.05,yy+.17,min(zr(x,yy),0)-.2,2.35)
    bx('Beton',a,b,yy,0,-1.2,.08)
    # drzwi morskie na wierzch skrzydła
    bx('Drzwi_morskie',W0+5.5-.41,W0+5.5+.41,.1,.128,.16,2.08)
    # skrzynka, płot z matą
    z=zr(1.6,-.3);bx('Skrzynka',1.75,2.3,-.35,-.05,z+.9,z+1.25);bx('Metal_ciemny',2.0,2.05,-.22,-.17,z-.2,z+.9)
    P=[(x,-3.1) for x in np.linspace(-1.2,14.2,6)]
    for (xa,y),(xb,_) in zip(P[:-1],P[1:]):
        za,zb_=zr(xa,y),zr(xb,y);quad('Siatka',[xa,y-.03,za],[xb,y-.03,zb_],[xb,y-.03,zb_+1.55],[xa,y-.03,za+1.55])
        M=[[xa,y,za+.03],[xb,y,zb_+.03],[xb,y,zb_+1.5],[xa,y,za+1.5]];quad('Mata',*M);quad('Mata',*M[::-1])
    # kwitnąca brzoskwinia i jabłoń
    rng=np.random.default_rng(5)
    for tx,ty,h,m,n in ((5.6,-1.75,3.4,'Kwiaty',7),(11.6,-1.9,4.0,'Liscie_dom',6)):
        z=zr(tx,ty);d.start('owocowe',tx,ty,z);b=np.array([tx,ty,z-.2]);k=b+[0,0,1.1];cyl('Deski',b,k,.07,7)
        for j in range(8):
            q=j*.785+rng.uniform(-.2,.2);l=rng.uniform(1.0,1.7);e=k+[np.cos(q)*l,np.sin(q)*l*.6,(h-1)*rng.uniform(.55,1)];cyl('Deski',k,e,.03,5)
            for u in (.35,.55,.75,.95):
                v=k+(e-k)*u;f=v+[rng.uniform(-.6,.6),rng.uniform(-.4,.4),rng.uniform(0,.6)];cyl('Deski',v,f,.01,4);leaf(f,rng,.38,m,n+4,.085);leaf((v+f)/2,rng,.32,m,n,.075)
    d.stop()
    return d.G
# garaż nr 145
gB=np.array([-21.0,115.8]);_c=np.array([[-21.0,115.8],[-15.7,117.3],[-14.6,113.4],[-19.9,111.9]])
gx=(_c[3]-_c[0]);gL=np.hypot(*gx);gx=gx/gL;gy=np.array([-gx[1],gx[0]]);gD=5.5
gW=lambda x,y:gB+gx*x+gy*y
def garage(zr):
    """przód z bramą i kratą z winoroślą, wyższy tył z dachem skośnym (niżej od północy)"""
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;T='Tynk_cokol';P='Tynk_roz';zb=-1.2;F=1.5;HF=2.9;HN,HS=3.3,3.95;f=lambda x:HN+(HS-HN)*x/gL
    w((0,0),(1,0),gL,HF,zb,[(1.75,0.0,2.75,2.25,'wneka0')],T)
    w((gL,0),(0,1),F,HF,zb,[],T);w((0,F),(0,-1),F,HF,zb,[],T)
    w((0,F),(1,0),gL,0,HF-.2,[],P,prof=[(0,HF-.2),(gL,HF-.2),(gL,HS),(0,HN)])
    w((gL,F),(0,1),gD-F,HS,zb,[(2.0,1.4,.8,.6,'lufcik')],P);w((0,gD),(0,-1),gD-F,HN,zb,[],P);w((gL,gD),(-1,0),gL,0,zb,[],P,prof=[(0,zb),(gL,zb),(gL,HN),(0,HS)])
    a,b=1.75-1.375,1.75+1.375;bx('Brama_braz',a,b,.06,.11,.0,2.25)
    for i in range(21): x=a+(b-a)*i/20;bx('Drewno_ciemne',x-.005,x+.005,.05,.062,.02,2.23)
    bx('Metal',(a+b)/2-.06,(a+b)/2+.06,.03,.06,.95,1.0)
    # dachy
    bx('Rdza',-.2,gL+.25,-.35,F+.05,HF,HF+.08);bx('Papa',-.18,gL+.23,-.33,F+.03,HF+.08,HF+.11)
    x0,x1,y0,y1=-.6,gL+.2,F-.3,gD+.3;A=[[x0,y0,f(x0)],[x1,y0,f(x1)],[x1,y1,f(x1)],[x0,y1,f(x0)]];U=[[*p[:2],p[2]+.12] for p in A];q('Dach_mech',*U);q('Drewno_ciemne',*A[::-1])
    for i in range(4): q('Rdza',A[i],A[(i+1)%4],U[(i+1)%4],U[i])
    # krata i stara winorośl
    rng=np.random.default_rng(12)
    for x in (gL+.35,gL+1.15): z=zr(x,-.9);cyl('Deski_szare',[x,-.9,z-.2],[x,-.9,2.6],.05,6)
    z=zr(gL+.9,-.9);cyl('Zielony',[gL+.85,-1.0,z-.2],[gL+.85,-1.0,2.9],.025,6)
    for y in (-.95,-.55,-.15): cyl('Deski_szare',[-.2,y,2.5],[gL+1.2,y,2.55],.03,5)
    for _ in range(46):
        p=np.array([rng.uniform(-.2,gL+1.1),rng.uniform(-1.05,.0),rng.uniform(2.48,2.72)]);n_=p+[rng.uniform(-.9,.9),rng.uniform(-.3,.3),rng.uniform(-.1,.12)];cyl('Galezie',p,n_,rng.uniform(.01,.022),4)
    for _ in range(40):
        x=rng.uniform(gL+.2,gL+1.25);y=rng.uniform(-1.1,-.55);z=zr(x,y);p=np.array([x,y,z]);m=p+[rng.uniform(-.15,.15),rng.uniform(-.1,.1),1.3];cyl('Galezie',p,m,.02,4);cyl('Galezie',m,[x+rng.uniform(-.4,.2),y+rng.uniform(-.1,.1),rng.uniform(2.0,2.65)],.014,4)
    c=np.array([gL+.2,-1.12,1.95]);S=[c+[.17*np.sin(k*np.pi/5)*(1 if k%2==0 else .45),0,.17*np.cos(k*np.pi/5)*(1 if k%2==0 else .45)] for k in range(10)]
    for k in range(10): t=[c,S[k],S[(k+1)%10]];d.add('Znak_czerwony',t);d.add('Znak_czerwony',t[::-1])
    bx('Beton',-.1,gL+.1,-1.3,0,-.8,.03)
    return d.G
