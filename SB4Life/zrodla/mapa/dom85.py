# Dom Maryśki (połówka bliźniaka). Ten sam układ co dom143, ale x od -8.84 (Grawerska) do 0 (Pepula)
import numpy as np, trimesh, dom62 as d, dom143 as p
from dom143 import Bp,ex,ey,toW,pt
W=8.84;Dp=11.54; yr,zr_=4.3,8.1; aS,aN,aG=.64,.428,.449
ro=lambda y:zr_-(aS*(yr-y) if y<yr else aN*(y-yr))          # główny dach
rg=lambda y:zr_-aG*(yr-y)                                   # podniesiony dach od Zapłocia
def build(zr):
    d.G={}; w,cyl=d.wall,d.cyl
    X=lambda x:x-W
    bx=lambda m,x0,x1,*r:d.bx(m,X(x0),X(x1),*r)
    q=lambda m,*pts:d.quad(m,*[[X(a),b,c] for a,b,c in pts])
    d.FR='Drewno_rude';d.PAR='Drewno_rude';zb=-1.6;T='Tynk_bialy';S='Tynk_szary';DX=.85
    # front (Zapłocie): ściana pełna + podniesiona część, wnęka tarasu po prawej
    w((X(0),0),(1,0),4.6,0,zb,[(2.31,1.97,1.72,1.36,'okno'),(2.27,4.7,1.73,1.08,'okno')],T,prof=[(0,zb),(4.6,zb),(4.6,rg(0)-.05),(DX,rg(0)-.05),(DX,ro(0)),(0,ro(0))])
    w((X(4.6),0),(1,0),W-4.6,0,3.5,[(6.03-4.6,4.7,1.73,1.08,'okno')],T,prof=[(0,3.5),(W-4.6,3.5),(W-4.6,rg(0)-.05),(0,rg(0)-.05)])
    w((X(4.6),0),(1,0),W-4.6,pt,zb,[],T)
    w((X(4.6),1.6),(1,0),W-4.6,3.5,pt,[(1.1,pt+.05,.95,2.1,'balkon'),(2.9,pt+.9,1.6,1.3,'okno')],T); w((X(W),1.6),(0,-1),1.6,3.5,pt,[],T); w((X(4.6),0),(0,1),1.6,3.5,pt,[],T)
    q(T,(4.6,1.6,3.5),(W,1.6,3.5),(W,0,3.5),(4.6,0,3.5)); bx('Beton',4.6,W,-.08,1.6,pt-.14,pt)
    bx('Drewno_rude',4.55,W,-.12,.0,3.28,3.62)
    for z in (pt+.25,pt+.6,pt+.95): bx('Drewno_rude',4.6,W,-.05,-.01,z,z+.1)
    # szczyt od Grawerskiej (s liczone od północy)
    w((X(0),Dp),(0,-1),Dp,0,zb,[(2.93,1.97,.75,1.2,'okno1'),(3.0,4.7,.62,1.12,'okno1'),(6.9,1.97,1.0,1.4,'okno1'),(6.85,4.7,1.3,1.35,'okno'),(.75,.1,.6,.45,'lufcik')],S,prof=[(0,zb),(Dp,zb),(Dp,ro(0)),(Dp-yr,zr_),(0,ro(Dp))])
    # szczyt nad dachem Pepuli
    w((X(W),0),(0,1),Dp,0,zb,[],S,prof=[(0,zb),(Dp,zb),(Dp,ro(Dp)),(yr,zr_),(0,rg(0)-.05)])
    # policzek podniesienia
    d.add(T,[[X(DX),0,ro(0)],[X(DX),yr,zr_],[X(DX),0,rg(0)-.05]])
    # północ (od strony Matewa): drzwi na piętrze, schody, lukarna
    N=2.95;s=lambda x:W-x
    w((X(W),Dp),(-1,0),W,0,zb,[(s(6.6),2.1,1.6,1.4,'okno'),(s(6.2),.15,2.4,.75,'lufcik'),(s(.68),N,.9,1.95,'drzwi'),(s(2.0),4.0,.6,.75,'okno1')],S,prof=[(0,zb),(W,zb),(W,ro(Dp)),(0,ro(Dp))])
    # lukarna z wnęką
    a,b,y0=5.2,8.6,7.6; zt=6.62
    for x,sg in ((a,-1),(b,1)):
        t=[[X(x),Dp,ro(Dp)],[X(x),Dp,zt],[X(x),y0,ro(y0)+.05]]; d.add(S,t);d.add(S,t[::-1])
    w((X(b),Dp),(-1,0),b-a,0,5,[(1.7,5.42,2.7,.98,'wneka')],S,prof=[(0,5.0),(b-a,5.0),(b-a,zt),(0,zt)])
    q('Dachowka',(a-.25,Dp+.75,zt-.02),(b+.2,Dp+.75,zt-.02),(b+.2,y0-.6,ro(y0-.6)+.16),(a-.25,y0-.6,ro(y0-.6)+.16)) if 0 else None
    def roof(x0,x1,ya,yb,f,th=.2,o=.02):
        A=[(x0,ya,f(ya)+o),(x1,ya,f(ya)+o),(x1,yb,f(yb)+o),(x0,yb,f(yb)+o)]; U=[(u,v,z+th) for u,v,z in A]
        if ya>yb: A=A[::-1];U=U[::-1]
        q('Dachowka',*U); q('Drewno_ciemne',*A[::-1])
        for i in range(4): j=(i+1)%4; q('Drewno_ciemne',A[i],A[j],U[j],U[i])
    roof(-.75,DX+.02,-.8,yr,ro); roof(.5,W+.12,-.65,yr,rg,.2,.04); roof(-.75,W+.12,yr,Dp+.85,ro)
    zl=lambda y:zt+(ro(y0-1)+.12-zt)*(Dp-y)/(Dp-y0+1); roof(a-.3,b+.22,y0-1,Dp+.8,zl,.14)
    cyl('Dachowka',[X(-.75),yr,zr_+.22],[X(W+.12),yr,zr_+.22],.09,8)
    for y in (-.55,1.3,3.2,yr,6.2,8.4,Dp+.5): z=(ro(y))-.16; bx('Drewno_ciemne',-.68,0,y-.07,y+.07,z-.02,z+.16)
    # rynny
    for x0,x1,y,z in ((-.75,DX,-.86,ro(-.8)+.12),(.5,W+.1,-.71,rg(-.65)+.14),(-.75,a-.3,Dp+.91,ro(Dp+.85)+.12)): cyl('Rynna',[X(x0),y,z],[X(x1),y,z],.065,8)
    for x,y0_,yw in ((-.06,-.86,.15),(-.06,Dp+.91,Dp-.12)):
        z=ro(yw)-.25; cyl('Rynna',[X(x-.05),yw,-.6],[X(x-.05),yw,z-.4],.05,8); cyl('Rynna',[X(x-.05),yw,z-.4],[X(x-.05),y0_,ro(y0_)+.1],.05,8)
    # kominy
    for x0,x1,y0_,y1,zt_ in ((1.9,3.3,3.0,3.75,9.0),(3.45,3.95,3.0,3.6,9.0),(5.3,5.85,5.0,5.6,9.05)): bx('Tynk_komin',x0,x1,y0_,y1,6.8,zt_); bx('Beton',x0-.08,x1+.08,y0_-.08,y1+.08,zt_,zt_+.1)
    # koło od wozu i lampa
    c=np.array([X(4.15),-.07,5.14])
    for i in range(20):
        f=lambda t,r:c+[r*np.cos(t),0,r*np.sin(t)]; t=i*np.pi/10; cyl('Drewno_ciemne',f(t,.34),f(t+np.pi/10,.34),.035,6)
        if i%2==0: cyl('Drewno_ciemne',c,f(t,.34),.015,5)
    cyl('Drewno_ciemne',c+[0,-.05,0],c+[0,.05,0],.07,8); bx('Metal_ciemny',.76,.9,-.18,0,2.95,3.2)
    # schody i podest od podwórka
    m='Drewno_schody';ya,yb=Dp+.02,Dp+1.35
    bx(m,-.05,2.45,ya,yb,N-.12,N-.02)
    for x in (.0,2.33):
        for y in (yb-.12,): z=zr(X(x),y); bx(m,x,x+.12,y,y+.12,z-.3,N+1.05)
    cyl(m,[X(.06),yb-.06,N-1.0],[X(.9),yb-.06,N-.12],.05,6);cyl(m,[X(2.39),yb-.06,N-1.0],[X(1.55),yb-.06,N-.12],.05,6)
    zg=zr(X(5.9),yb);n=15
    for i in range(n): x=2.45+i*.24; z=N-.06-(i+1)*(N-.06-zg)/(n+1); bx(m,x,x+.28,ya+.3,yb-.02,z-.045,z)
    xe=2.45+n*.24
    for y in (ya+.3,yb-.05):
        for dz,r in ((-.22,.07),(.45,.035),(.7,.035),(.95,.045)): cyl(m,[X(2.45),y,N+dz],[X(xe),y,zg+.15+dz],r,6)
        for t in (0.02,.5,1): x=2.45+(xe-2.45)*t; z=N+(zg+.15-N)*t; bx(m,x-.05,x+.05,y-.05,y+.05,z-.3-(.1 if t==1 else 0),z+1.0)
    for z in (N+.25,N+.5,N+.75,N+.97): bx(m,-.05,2.45,yb-.07,yb-.03,z-.05,z+.05); bx(m,-.05,-.01,ya,yb,z-.05,z+.05)
    # żywopłot z tui od Grawerskiej
    rng=np.random.default_rng(8)
    for y in np.arange(-3.6,9.6,.8):
        x=X(-2.3)+rng.uniform(-.1,.1); z=zr(x,y); d.blob(x,y,z+.85,rng.uniform(.72,.85),1.75)
    # brzozy przed domem
    for bxx,by,h,ln in ((2.5,-15.5,12,.6),(3.5,-15.5,11,1.2),(-11.1,-6.6,8.5,-1.2)):
        z=zr(bxx,by);d.start('brzoza',bxx,by,z);pr=np.array([bxx,by,z-.3])
        for k in range(8):
            nx=np.array([bxx+ln*((k+1)/8)**1.4*.9+rng.uniform(-.07,.07),by+rng.uniform(-.08,.08),z+h*(k+1)/8]); cyl('Brzoza',pr,nx,.19*(1-k/8.6),9)
            if k>1:
                for j in range(3):
                    t=rng.uniform(0,6.28);l=rng.uniform(1.2,2.6)*(1.1-k/10);e=nx+[np.cos(t)*l,np.sin(t)*l,l*.35];cyl('Brzoza',nx,e,.045*(1-k/10),5)
                    for _ in range(4): v=nx+(e-nx)*rng.uniform(.4,1.05);cyl('Brzoza',v,v+[rng.uniform(-.4,.4),rng.uniform(-.4,.4),-rng.uniform(.5,1.2)],.008,3); leaf(v,rng,.55,'Liscie_jasne',12,.1)
            pr=nx
    d.stop()
    # narożnik skrzyżowania: świerki, znak, słupek
    for a in ((-7.3,-17.4,7.6,1.75),(-10.3,-14.7,3.4,1.0)): p.spruce(zr,*a,rng,'Swierk_jasny',.06)
    x,y=-11.45,-26.1;z=zr(x,y);n=np.array([-4.6,-7.]);n/=np.hypot(*n);t=np.array([-n[1],n[0]])
    cyl('Metal',[x,y,z-.3],[x,y,z+3.0],.03,8)
    def tab(m,a0,a1,h0,h1,k0,k1):
        P=np.array([[x+t[0]*a+n[0]*k,y+t[1]*a+n[1]*k,z+h] for a in (a0,a1) for h in (h0,h1) for k in (k0,k1)]);H=trimesh.convex.convex_hull(P);d.add(m,H.vertices[H.faces])
    tab('Metal',-.3,.3,2.38,2.98,.03,.05);tab('PCV_biale',-.3,.3,2.38,2.98,.05,.07);tab('Znak_niebieski',-.27,.27,2.41,2.95,.07,.1);tab('PCV_biale',-.055,.055,2.46,2.74,.1,.13);tab('Znak_czerwony',-.18,.18,2.72,2.85,.1,.135)
    x,y=-10.2,-24.6;z=zr(x,y);cyl('Deski',[x,y,z-.3],[x+.06,y,z+2.3],.1,8)
    d.PAR=d.FR='Drewno_ciemne'
    return d.G
def leaf(v,rng,r,m='Liscie_dom',n=9,s=.11):
    for _ in range(n):
        o=np.array(v)+rng.normal(0,r*.5,3)-[0,0,r*.4];a=rng.normal(0,1,3);a/=np.linalg.norm(a);b=np.cross(a,rng.normal(0,1,3));b/=np.linalg.norm(b);t=[o-a*s,o+b*s*.6,o+a*s];d.add(m,t);d.add(m,t[::-1])
