# Dom 86 + garaż 125 (jeden budynek, Sobieskiego 310): biały siding, czerwony dach z blachy. x wzdłuż Grawerskiej na północ, y w głąb.
import numpy as np, trimesh, dom62 as d
from wsp import *
from shapely.geometry import box as sb
Bp,ex,ey=rama((85.7,-199.4),(-2.2,11.3));toW=lambda x,y:Bp+ex*x+ey*y
L,D,HE,HR=11.5,9.4,3.9,8.35
GX0,GX1,GY0,GY1,GE,GR=L,21.3,2.95,12.1,2.85,5.2
PODJAZD=[(11.6,2.95),(21.3,2.95),(21.3,-3.9),(13.3,-3.9),(13.0,.6),(11.6,.6)];OPASKA=[(-.9,-.8),(11.5,-.8),(11.5,0),(0,0),(0,9.4),(-.9,9.4)]
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(86);g=0.;zb=-1.7;T='Siding';m=D/2;d.FR='Ramy_braz';d.PAR='Ramy_braz';tp=(HR-HE)/m
    f=lambda y:HE+tp*(m-abs(y-m));pr=[(0,zb),(D,zb),(D,HE),(m,HR),(0,HE)]
    w((0,0),(1,0),L,HE,zb,[(5.85,1.45,1.05,1.45,'okno1'),(8.9,1.45,1.1,1.45,'okno1')],T)
    w((L,0),(0,1),D,0,zb,[(2.35,4.75,.85,1.25,'okno1'),(4.9,4.45,.9,2.0,'drzwi')],T,prof=pr)
    w((0,D),(0,-1),D,0,zb,[(c,b,1.1,1.5,'okno1') for c in (3.2,6.3) for b in (1.4,4.75)],T,prof=pr)
    w((L,D),(-1,0),L,HE,zb,[(3,1.45,1.1,1.4,'okno1'),(7.5,1.45,1.1,1.4,'okno1')],T)
    # listwy sidingu
    def listwy(o,u,n,S,h=.2):
        x0,z0,x1,z1=S.bounds
        for z in np.arange(z0+h,z1,h):
            I=S.intersection(sb(x0-1,z-.012,x1+1,z+.012))
            for p in getattr(I,'geoms',[I]):
                if p.geom_type!='Polygon' or p.area<.002: continue
                a,_,b,_=p.bounds;o_=np.array([*o,0.]);u_=np.array([*u,0.]);n_=np.array([*n,0.])*.004;A,B=o_+u_*a+n_,o_+u_*b+n_;d.quad('Siding_cien',A+[0,0,z-.011],B+[0,0,z-.011],B+[0,0,z+.011],A+[0,0,z+.011])
    def bez(S,op):
        for c,b,a,h in op: S=S.difference(sb(c-a/2-.07,b-.07,c+a/2+.07,b+h+.03))
        return S
    P=Polygon([(a,max(b,.6)) for a,b in pr])
    listwy((0,0),(1,0),(0,-1),bez(sb(0,.6,L,HE),[(5.85,1.45,1.05,1.45),(8.9,1.45,1.1,1.45)]));listwy((L,0),(0,1),(1,0),bez(P,[(2.35,4.75,.85,1.25),(4.9,4.45,.9,2.0)]).difference(sb(2.9,0,D,GE+.2)))
    listwy((0,D),(0,-1),(-1,0),bez(P,[(c,b,1.1,1.5) for c in (3.2,6.3) for b in (1.4,4.75)]));listwy((L,D),(-1,0),(0,1),bez(sb(0,.6,L,HE),[(3,1.45,1.1,1.4),(7.5,1.45,1.1,1.4)]))
    # cokół z klinkieru, narożniki
    for a in ((-.03,L+.03,-.03,.0),(-.03,0,0,D),(L,L+.03,0,2.95),(0,L,D,D+.03)): bx('Klinkier',*a,zb,.6)
    for k in range(-3,6):
        z=k*.1+.05;bx('Klinkier_fuga',0,L,-.034,-.029,z,z+.012);bx('Klinkier_fuga',-.034,-.029,0,D,z,z+.012)
    for x,y in ((0,0),(L,0),(0,D)): bx('Siding_bialy',x-.06,x+.06,y-.06,y+.06,.6,HE)
    # --- dach z czerwonej blachy
    OV=.65;a,b=-.95,L+.65
    def blacha(P0,P1,P2,P3,n,mt='Blacha_czerw',h=.035):
        """połać falista: P0-P1 okap, P3-P2 góra"""
        P0,P1,P2,P3=[np.array(p,float) for p in (P0,P1,P2,P3)];N=np.cross(P1-P0,P3-P0);N/=np.linalg.norm(N);N=N if N[2]>0 else -N
        for i in range(n):
            s0,s1=i/n,(i+1)/n;A,B=P0+(P1-P0)*s0,P0+(P1-P0)*s1;C,E_=P3+(P2-P3)*s1,P3+(P2-P3)*s0;M_,K=(A+B)/2,(C+E_)/2;c=mt if rng.random()>.2 else mt+'2'
            for t in ((A,M_,K,E_,0,h),(M_,B,C,K,h,0)):
                Q=[t[0]+N*t[4],t[1]+N*t[5],t[2]+N*t[5],t[3]+N*t[4]]
                if np.linalg.norm(Q[2]-Q[3])<1e-6: T_=[Q[0],Q[1],Q[2]];nn=np.cross(Q[1]-Q[0],Q[2]-Q[0]);d.add(c,T_ if nn[2]>0 else T_[::-1]);continue
                nn=np.cross(Q[1]-Q[0],Q[3]-Q[0]);d.quad(c,*(Q if nn[2]>0 else Q[::-1]))
        Q=[P0-N*.06,P1-N*.06,P2-N*.06,P3-N*.06];nn=np.cross(Q[1]-Q[0],Q[2]-Q[0]);Q=Q if nn[2]<0 else Q[::-1];d.quad('Ramy_braz',*Q)
    zo=HE-OV*tp+.12;R_=HR+.12
    blacha([a,-OV,zo],[b,-OV,zo],[b,m,R_],[a,m,R_],62);blacha([a,D+OV,zo],[b,D+OV,zo],[b,m,R_],[a,m,R_],62);cyl('Blacha_czerw2',[a,m,R_+.02],[b,m,R_+.02],.1,8)
    for x in (a,b):
        for y0 in (-OV,D+OV): hull('Ramy_braz',[[x+s,y,z+k] for s in (-.03,.03) for y,z in ((y0,zo),(m,R_)) for k in (-.2,.05)])
    for y in (-OV-.06,D+OV+.06): cyl('Blacha_czerw2',[a,y,zo-.03],[b,y,zo-.03],.07,8)
    cyl('Siding_bialy',[L-.12,-.08,zo-.3],[L-.12,-.08,.1],.045,7)
    bx('Klinkier_jasny',5.6,6.75,m-.1,m+.65,HR-.6,HR+1.05);bx('Klinkier',5.5,6.85,m-.2,m+.75,HR+1.05,HR+1.16);bx('Metal_ciemny',6.3,6.5,m+.1,m+.3,HR+1.16,HR+1.35)
    # lukarna
    x0,x1,yf=3.6,7.2,.75;c=(x0+x1)/2;z0=f(yf)+.1;ze=6.15;zp=7.75;Fr=Polygon([(x0,z0),(x1,z0),(x1,ze),(c,zp),(x0,ze)]);ok=(c+.15,4.75,1.0,1.5)
    w((0,yf),(1,0),L,0,0,[(*ok,'okno1')],T,prof=list(Fr.exterior.coords)[:-1]);listwy((0,yf),(1,0),(0,-1),bez(Fr,[ok]))
    yt=lambda z:(z-HE)/tp
    for x,s in ((x0,0),(x1,1)): Q=[[x,yf,z0],[x,yt(ze),ze],[x,yf,ze]];d.add(T,Q);d.add(T,Q[::-1])
    for s in (-1,1):
        e=c+s*((x1-x0)/2+.5);z_=ze-.5*(zp-ze)/((x1-x0)/2);A=[[c,yf-.75,zp+.08],[e,yf-.75,z_+.08],[e,yt(z_)+.1,z_+.08],[c,min(m,yt(zp)+.1),zp+.08]]
        for i in range(10):
            t0,t1=i/10,(i+1)/10;l=lambda p,r,t:[p[j]+(r[j]-p[j])*t for j in range(3)];Q=[l(A[0],A[3],t0),l(A[1],A[2],t0),l(A[1],A[2],t1),l(A[0],A[3],t1)];k=.03*(i%2)
            Q=[[p[0],p[1],p[2]+k] for p in Q];mt='Blacha_czerw' if i%3 else 'Blacha_czerw2';d.quad(mt,*Q);d.quad(mt,*Q[::-1])
        hull('Ramy_braz',[[p[0],p[1]+o,p[2]+k] for p in A[:2] for o in (-.03,.03) for k in (-.22,.03)]);q('Ramy_braz',*[[p[0],p[1],p[2]-.05] for p in A]);q('Ramy_braz',*[[p[0],p[1],p[2]-.05] for p in A[::-1]])
    # okna dachowe
    for xc,y0,y1 in ((1.9,1.15,1.95),(8.5,1.25,2.3),(8.5,2.9,3.7)):
        N=np.array([0,-tp,1]);N/=np.linalg.norm(N);B=lambda x,y,k:np.array([x,y,f(y)+.12])+N*k;hull('Ramy_braz',[B(x,y,k) for x in (xc-.45,xc+.45) for y in (y0,y1) for k in (0,.12)]);hull('Szyba',[B(x,y,k) for x in (xc-.36,xc+.36) for y in (y0+.07,y1-.07) for k in (.1,.135)])
    # --- garaż
    op=[(12.15-L,.12,.95,2.05,'drzwi'),(13.35-L,1.15,.95,1.3,'okno1'),(15.65-L,-.12,2.6,2.4,'wneka0'),(18.95-L,-.12,2.65,2.4,'wneka0')]
    w((GX0,GY0),(1,0),GX1-GX0,GE,zb,op,T);w((GX1,GY0),(0,1),GY1-GY0,GE,zb,[(5,1.0,1.1,1.0,'okno1')],T);w((GX1,GY1),(-1,0),GX1-GX0,GE,zb,[(3,1.1,1.1,1.2,'okno1')],T);w((L,GY1),(0,-1),GY1-D,GE,zb,[],T)
    listwy((GX0,GY0),(1,0),(0,-1),bez(sb(0,0,GX1-GX0,GE),[o[:4] for o in op]));listwy((GX1,GY0),(0,1),(1,0),bez(sb(0,0,GY1-GY0,GE),[(5,1.0,1.1,1.0)]))
    for xc,ww in ((15.65,2.6),(18.95,2.65)):
        bx('Brama_garaz',xc-ww/2,xc+ww/2,GY0+.1,GY0+.14,-.12,2.28)
        for x in np.arange(xc-ww/2+.1,xc+ww/2,.1): bx('Ramy_braz',x-.005,x+.005,GY0+.092,GY0+.1,-.12,2.28)
        bx('Metal',xc-.04,xc+.04,GY0+.06,GY0+.1,.95,1.0)
    cyl('Szyba',[12.15,GY0+.11,1.6],[12.15,GY0+.09,1.6],.16,14);bx('Siding_bialy',GX1-.1,GX1+.03,GY0-.03,GY0+.1,zb,GE)
    ym=(GY0+GY1)/2;o=.65;gx0,gx1=L-.0,GX1+o;hx=gx1-(ym-GY0+o)*.62;zE=GE-.12
    blacha([gx0,GY0-o,zE],[gx1,GY0-o,zE],[hx,ym,GR],[gx0,ym,GR],50);blacha([gx0,GY1+o,zE],[gx1,GY1+o,zE],[hx,ym,GR],[gx0,ym,GR],50);blacha([gx1,GY0-o,zE],[gx1,GY1+o,zE],[hx,ym,GR],[hx,ym,GR],44)
    for p,s in (((gx0,ym,GR),(hx,ym,GR)),((gx1,GY0-o,zE),(hx,ym,GR)),((gx1,GY1+o,zE),(hx,ym,GR))): cyl('Blacha_czerw2',p,s,.08,7)
    cyl('Blacha_czerw2',[gx0,GY0-o-.05,zE-.03],[gx1,GY0-o-.05,zE-.03],.07,8);cyl('Blacha_czerw2',[gx1+.05,GY0-o,zE-.03],[gx1+.05,GY1+o,zE-.03],.07,8)
    bx('Ramy_braz',gx0,gx1,GY0-o-.02,GY0-o+.03,zE-.14,zE);q('Ramy_braz',[gx0,GY0,zE-.1],[gx1,GY0,zE-.1],[gx1,GY0-o,zE-.1],[gx0,GY0-o,zE-.1])
    # pergola nad tarasem
    zt_=6.55
    for x in (L+.3,15.1):
        for y in (4.3,8.9): bx('Ramy_braz',x-.07,x+.07,y-.07,y+.07,3.6,zt_)
    for y in (4.1,6.6,9.1): bx('Ramy_braz',L+.02,15.6,y-.05,y+.05,zt_,zt_+.16)
    for x in np.arange(L+.2,15.6,.36): bx('Ramy_braz',x-.03,x+.03,3.7,9.5,zt_+.16,zt_+.27)
    for y in np.arange(3.9,9.5,.45): bx('Ramy_braz',L+.1,15.6,y-.02,y+.02,zt_+.27,zt_+.31)
    # schody
    for k,e in enumerate((0,.35,.7)): bx('Beton_plama',11.55,13.0+e,GY0-1.5-e,GY0,zb,.1-.15*k)
    # skrzynka, lampa kulista
    bx('Skrzynka_br',7.35,7.95,-.3,0,.35,1.15);x,y=7.0,-2.0;cyl('Metal_ciemny',[x,y,zr(x,y)-.1],[x,y,zr(x,y)+.75],.025,6);b_=trimesh.creation.icosphere(subdivisions=2,radius=.17);d.add('Szklo_kosz',(b_.vertices+[x,y,zr(x,y)+.9])[b_.faces])
    d.FR=d.PAR='Drewno_ciemne';return d.G
