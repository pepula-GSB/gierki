# Dom Matewa: x wzdłuż szczytu z balkonem (zach.->wsch.), y w głąb (na północ). Grawerska po zachodniej stronie.
import numpy as np, trimesh, dom62 as d
from dom143 import spruce
Bp=np.array([-16.3,70.3]);ex=np.array([6.8,2.2]);ex/=np.hypot(*ex);ey=np.array([-ex[1],ex[0]])
W,Dp=7.15,10.4; toW=lambda x,y:Bp+ex*x+ey*y
FP=[toW(*p) for p in ((0,0),(W,0),(W,Dp),(0,Dp))]
YARD=[(-5.3,-15),(-2,-15),(4,-13),(9.5,-9.5),(9.5,-6),(4,-7.5),(-2,-10.7),(-5.3,-10.5)]
FX=lambda y:-2.35-.05*(y+10.6)
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;d.FR=d.PAR='Drewno_ciemne';T='Tynk_krem';zb=-1.4;R=7.05;t=.84;h=W/2;f=lambda x:R-abs(x-h)*t
    gab=[(0,zb),(W,zb),(W,f(W)),(h,R),(0,f(0))]
    w((0,0),(1,0),W,0,zb,[(2.45,.85,1.55,1.35,'okno'),(4.75,.85,1.5,1.35,'okno'),(2.7,2.78,1.3,2.06,'okno'),(4.7,2.78,1.27,2.06,'okno')],T,prof=gab)
    w((W,Dp),(-1,0),W,0,zb,[(2.0,.9,1.4,1.35,'okno'),(5.1,.9,1.4,1.35,'okno'),(3.57,3.6,1.5,1.3,'okno')],T,prof=gab)
    w((W,0),(0,1),Dp,f(W),zb,[(2.6,.9,1.5,1.35,'okno'),(7.4,.9,1.5,1.35,'okno')],T)
    w((0,Dp),(0,-1),Dp,f(0),zb,[(Dp-3.0,.1,1.0,2.1,'drzwi'),(Dp-7.6,1.1,1.0,1.1,'okno1')],T)
    # okładzina kamienna przy wejściu
    for a,b in ((1.2,2.48),(3.52,5.4)): bx('Kamien',-.045,0,a,b,-.4,2.5)
    bx('Kamien',-.045,0,2.48,3.52,2.2,2.5)
    # dach: okapy boczne .85, szczytowe 1.0
    y0,y1=-1.0,Dp+.9;th=.17
    for s in (-1,1):
        xe=h+s*(h+.85);A=[[xe,y0,f(xe)],[h,y0,R],[h,y1,R],[xe,y1,f(xe)]];A=A if s<0 else A[::-1];U=[[*p[:2],p[2]+th] for p in A]
        q('Dachowka_cz',*U);q('Podbitka',*A[::-1])
        for i in range(4): q('Drewno_szare',A[i],A[(i+1)%4],U[(i+1)%4],U[i])
        for yy,o in ((y0,-.03),(y1,.0)): d.add('Drewno_szare',trimesh.convex.convex_hull(np.array([[x,yy+o+k,f(x)+z] for x in (xe,h) for k in (0,.035) for z in (-.14,.1)])).triangles)
        cyl('Metal_brazowy',[xe-.0+s*.06,y0,f(xe)+.06],[xe+s*.06,y1,f(xe)+.06],.06,8)
        for yy in (-.5,): bx('Drewno_szare',*sorted((h+s*h,h+s*(h+.75))),yy-.08,yy+.08,f(W)-.22,f(W)-.05)
    cyl('Dachowka_cz',[h,y0,R+th],[h,y1,R+th],.1,8)
    cyl('Dachowka_cz',[h,y0+.05,R+th],[h,y0+.05,R+th+.38],.05,7); v=d.ico.vertices*.11; d.add('Dachowka_cz',(v+[h,y0+.05,R+th+.42])[d.ico.faces]); cyl('Dachowka_cz',[h,y0+.05,R+th+.5],[h,y0+.05,R+th+.66],.025,6)
    # komin, okno dachowe
    bx('Cegla_dach',.9,1.9,6.6,7.3,f(.9)-.1,6.75);bx('Beton',.82,1.98,6.52,7.38,6.75,6.84);cyl('Metal_ciemny',[1.4,6.95,6.84],[1.4,6.95,7.2],.1,8);cyl('Metal_ciemny',[1.4,6.95,7.2],[1.4,6.95,7.25],.18,8)
    P=lambda x,y,o:[x,y,f(x)+th+o]
    for a,b,o,m in ((.75,1.75,.03,'Metal_ciemny'),(.83,1.67,.05,'Szyba')): e=0 if m!='Szyba' else .08; q(m,P(a,4.6+e,o),P(b,4.6+e,o),P(b,5.4-e,o),P(a,5.4-e,o))
    # balkon na ceglanych słupach
    a,b,yb=1.5,6.15,-1.45;F=2.72
    bx('Beton',a,b,yb,0,F-.2,F);bx('Cegla_plot',a-.03,b+.03,yb-.03,yb+.05,F-.22,F+.02);bx('Cegla_plot',a-.03,a+.05,yb,0,F-.22,F+.02);bx('Cegla_plot',b-.05,b+.03,yb,0,F-.22,F+.02)
    for x in (a+.1,b-.42): bx('Cegla_plot',x,x+.32,yb+.05,yb+.37,zb,F-.2)
    for z in (.1,.38,.66,.94): bx('Drewno_balkon',a,b,yb,yb+.04,F+z,F+z+.12);bx('Drewno_balkon',a,a+.04,yb,0,F+z,F+z+.12);bx('Drewno_balkon',b-.04,b,yb,0,F+z,F+z+.12)
    for x in np.linspace(a,b-.08,5): bx('Drewno_balkon',x,x+.08,yb+.04,yb+.12,F,F+1.06)
    # ganek od Grawerskiej: daszek czterospadowy
    ya,yc,xp=1.1,6.0,-2.0;ze,zt=2.2,3.2
    c=[[xp,ya-.1,ze],[xp,yc,ze],[0,yc,ze],[0,ya-.1,ze]];r0,r1=[-.02,ya+1.5,zt],[-.02,yc-1.5,zt]
    q('Dachowka_ciemna',c[1],c[0],r0,r1);d.add('Dachowka_ciemna',[c[0],c[3],r0]);d.add('Dachowka_ciemna',[c[2],c[1],r1]);q('Podbitka',c[0],c[1],c[2],c[3]);q('Podbitka',c[3],c[2],c[1],c[0])
    for p,r in ((c[0],c[1]),(c[0],c[3]),(c[1],c[2])): cyl('Metal_brazowy',p,r,.05,6)
    for y in (ya+.1,yc-.35): bx(T,xp+.1,xp+.36,y,y+.26,zb,ze)
    bx('Beton',xp,0,ya,yc,zb,.06)
    # talerz, zieleń
    cc=np.array([.42,-.4,2.5]);nd=np.array([-.2,-.9,.35]);nd/=np.linalg.norm(nd);e1=np.cross(nd,[0,0,1]);e1/=np.linalg.norm(e1);e2=np.cross(e1,nd);rg=lambda r,i,o:cc+nd*o+(e1*np.cos(i*np.pi/10)+e2*np.sin(i*np.pi/10))*r
    for i in range(20):
        for (ra,oa),(rb,ob) in [((0,-.07),(.22,-.05)),((.22,-.05),(.43,.03))]: k=[rg(ra,i,oa),rg(rb,i,ob),rg(rb,i+1,ob),rg(ra,i+1,oa)];q('Talerz_jasny',*k);q('Talerz_jasny',*k[::-1])
    cyl('Metal',cc-nd*.06,[.42,0,2.35],.025,6);cyl('Metal',cc-e2*.38,cc+nd*.42,.012,5)
    from dom85 import leaf
    rng=np.random.default_rng(9)
    for x,y,r,s in ((.9,-2.6,.95,1.1),(-.3,-2.2,.6,1.0),(5.0,-2.8,.95,.95)):
        z=zr(x,y);d.start('krzak',x,y,z);v=d.ico.vertices*(1+.16*np.sin(d.ico.vertices@rng.normal(0,6,3)))[:,None]*[r,r,r*s];d.add('Liscie_zolte',(v+[x,y,z+r*.75])[d.ico.faces])
        for _ in range(70): n=rng.normal(0,1,3);n/=np.linalg.norm(n);n[2]=abs(n[2]); leaf(np.array([x,y,z+r*.75])+n*r,rng,.22,'Liscie_zolte',4,.09)
    d.stop();spruce(zr,-1.1,9.4,7.4,1.5,rng,'Swierk_rdzawy',.03);spruce(zr,-.9,12.3,6.2,1.4,rng,'Swierk_jasny',.05)
    fence(zr,rng)
    return d.G
def fence(zr,rng):
    bx=d.bx
    PY=[-10.6,-8.5,-6.3,-4.1,-1.9,.3,2.0,3.1,5.4,7.7,10.0]
    for y in PY:
        x=FX(y);z=zr(x,y);bx('Cegla_plot',x-.19,x+.19,y-.19,y+.19,z-.5,z+1.58);k=.24;b=[[x-k,y-k,z+1.58],[x+k,y-k,z+1.58],[x+k,y+k,z+1.58],[x-k,y+k,z+1.58]];tp=[x,y,z+1.74]
        for i in range(4): d.add('Dachowka_ciemna',[b[i],b[(i+1)%4],tp])
        d.quad('Dachowka_ciemna',*b[::-1])
    def pick(m,a,b,h0,h1,wd,gap,ox=0,rnd=False):
        n=int((b-a)/(wd+gap));st=(b-a)/n
        for i in range(n):
            y=a+st*(i+.5);x=FX(y)+ox;z=zr(x,y);H=z+h1+rng.uniform(-.01,.01)
            pr=[(y-wd/2,z+h0),(y+wd/2,z+h0),(y+wd/2,H-.04),(y+wd*.25,H),(y-wd*.25,H),(y-wd/2,H-.04)];d.add(m,trimesh.convex.convex_hull(np.array([[x+o,u,v] for u,v in pr for o in (-.012,.012)])).triangles)
    for a,b in zip(PY[:-1],PY[1:]):
        wk=(a==2.0);ym=(a+b)/2;x=FX(ym);z=min(zr(FX(a),a),zr(FX(b),b))
        if not wk: d.add('Cegla_plot',trimesh.convex.convex_hull(np.array([[FX(y)+o,y,zr(FX(y),y)+h] for y in (a,b) for o in (-.1,.1) for h in (-.4,.42)])).triangles)
        if wk: d.skrzydlo(FX(a+.2),a+.2,zr(FX(a+.2),a+.2),(FX(b)-FX(a),b-a),(1,0),b-a-.4)
        pick('Sztachety_rude',a+.2,b-.2,.08 if wk else .46,1.38,.1,.025)
        _a,_b=(a+.2,b-.2) if wk else (a,b)
        for h in (.62,1.2): d.cyl('Drewno_ciemne',[FX(_a)+.03,_a,zr(FX(_a),_a)+h],[FX(_b)+.03,_b,zr(FX(_b),_b)+h],.022,5)
        d.stop()
    # brama przesuwna z czarną ramą i przeciwwagą
    a,b=-15.4,-10.75;d.skrzydlo(FX(a)+.3,a,zr(FX(a)+.3,a),(FX(b)-FX(a),b-a),(FX(b-.1+4.55)-FX(b-.1),4.55),4.65,'suw');pick('Sztachety_rude',a,b,.12,1.42,.11,.07,.3)
    X=lambda y:FX(y)+.33;Z=lambda y,h:zr(X(y),y)+h;B=lambda y,h:[X(y)+.03,y,Z(y,h)]
    for p,q_ in (((a,.1),(-9.0,.1)),((a,1.2),(b,1.2)),((b,1.25),(-9.0,.15)),((a,.1),(a,1.3)),((b,.1),(b,1.3))): d.cyl('Metal_ciemny',B(*p),B(*q_),.045,6)
    d.stop()
    y=-15.7;x=FX(y);z=zr(x,y);bx('Cegla_plot',x-.19,x+.19,y-.19,y+.19,z-.5,z+1.58);bx('Dachowka_ciemna',x-.24,x+.24,y-.24,y+.24,z+1.58,z+1.66)
