# wspólne klocki dla nowszych modeli
import numpy as np, trimesh, dom62 as d
from shapely.geometry import Polygon
from dom85 import leaf
def hull(m,P): d.add(m,trimesh.convex.convex_hull(np.array(P,float)).triangles)
def rama(Bp,e): e=np.array(e,float);e/=np.hypot(*e);n=np.array([-e[1],e[0]]);return np.array(Bp,float),e,n
def napis(m,s,h,org,u,n,k,grub=.0):
    """tekst na ścianie: org – środek (x,y,z), u – kierunek pisania (x,y), n – normalna"""
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp=TextPath((0,0),s,size=1,prop=FontProperties(family='DejaVu Sans',weight='bold'));P=[Polygon(q) for q in tp.to_polygons() if len(q)>3];g=None
    for q in sorted(P,key=lambda q:-q.area): g=q.buffer(0) if g is None else g.symmetric_difference(q.buffer(0))
    x0,y0,x1,y1=g.bounds;f=h/(y1-y0);o=np.array(org,float);u=np.array([*u,0.]);n=np.array([*n,0.])
    for q in getattr(g,'geoms',[g]):
        v,t=trimesh.creation.triangulate_polygon(q,engine='earcut');V=np.array([o+u*((a-(x0+x1)/2)*f)+n*k+[0,0,(b-(y0+y1)/2)*f] for a,b in v]);T=V[t];d.add(m,T);d.add(m,T[:,::-1])
    return (x1-x0)*f
@d.roslina('lisciaste')
def drzewo(zr,x,y,H,R,rng,m='Liscie_dom',st='Deski'):
    z=zr(x,y);d.cyl(st,[x,y,z-.3],[x,y,z+H*.7],.022*H,8)
    for j in range(9): a=j*.7+rng.uniform(-.3,.3);t=rng.uniform(.3,.62);d.cyl(st,[x,y,z+H*t],[x+np.cos(a)*R*.75,y+np.sin(a)*R*.75,z+H*min(.95,t+.22)],.007*H,5)
    for _ in range(int(42*R)):
        a,b=rng.uniform(0,6.28),rng.uniform(-1,1);r=rng.uniform(.55,1)**.6;s=np.sqrt(1-b*b);leaf([x+np.cos(a)*s*R*r,y+np.sin(a)*s*R*r,z+H*.66+b*r*H*.34],rng,.7,m,9,.22)
def polac(L0,L1,yE,zE,yR,zR,rng,mats,n=24,dx=.3,g=0,brak=None,y2=None):
    """połać z dachówek: x od L0 do L1, okap (yE,zE), kalenica (yR,zR); y2 – inny okap na końcu L1"""
    xs=np.linspace(L0,L1,max(2,int((L1-L0)/dx))+1)
    def P(x,t,k):
        e=yE if y2 is None else yE+(y2-yE)*(x-L0)/(L1-L0)
        return [x,e+(yR-e)*t,g+zE+(zR-zE)*t+k]
    f=yE<yR
    for i in range(n):
        t0,t1=i/n,(i+1)/n
        for j in range(len(xs)-1):
            if brak and brak(xs[j],t0): continue
            m=mats[0] if rng.random()<.72 else mats[1+int(rng.integers(len(mats)-1))]
            k=rng.uniform(0,.018);Q=[P(xs[j],t0,.10+k),P(xs[j+1],t0,.10+k),P(xs[j+1],t1,.06),P(xs[j],t1,.06)];d.quad(m,*(Q if f else Q[::-1]))
            F=[P(xs[j],t0,.03),P(xs[j+1],t0,.03),P(xs[j+1],t0,.10+k),P(xs[j],t0,.10+k)];d.quad(m,*(F if f else F[::-1]))
    Q=[P(L0,0,0),P(L1,0,0),P(L1,1,0),P(L0,1,0)];d.quad('Podbitka',*(Q[::-1] if f else Q))
def cegly(org,u,n,shp,rng,N,mats,k=.006):
    """pojedyncze jaśniejsze i ciemniejsze cegły na ścianie; shp – obszar (s,z)"""
    from shapely.geometry import box as _b
    x0,y0,x1,y1=shp.bounds;o=np.array([*org,0.]);u=np.array([*u,0.]);n_=np.array([*n,0.]);F=lambda s,z:o+u*s+n_*k+np.array([0,0,z])
    for _ in range(N):
        r=int(rng.uniform(y0,y1)/.077);s=(int(rng.uniform(x0,x1)/.26)+(r%2)*.5)*.26;z=r*.077
        if not shp.contains(_b(s,z,s+.25,z+.067)): continue
        Q=[F(s,z),F(s+.25,z),F(s+.25,z+.067),F(s,z+.067)];d.quad(mats[int(rng.integers(len(mats)))],*Q)
def dziura(m,org,u,shp,k=0):
    """dowolny płaski kształt (s,z) na pionowej ścianie, normalna = prawa strona kierunku u"""
    o=np.array([*org,0.]);u=np.array([*u,0.]);n=np.array([u[1],-u[0],0.])
    for q in getattr(shp,'geoms',[shp]):
        if q.geom_type!='Polygon' or q.area<1e-4: continue
        v,f=trimesh.creation.triangulate_polygon(q,engine='earcut');T=np.array([[o+u*v[i][0]+n*k+[0,0,v[i][1]] for i in t] for t in f]);c=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])@n;T[c<0]=T[c<0][:,::-1];d.add(m,T)

def pol(P,*H):
    """wielokąt P przycięty półpłaszczyznami a*x+b*y+c>=0"""
    for a,b,c in H:
        Q=[];n=len(P)
        for i in range(n):
            p,s=P[i],P[(i+1)%n];u,v=a*p[0]+b*p[1]+c,a*s[0]+b*s[1]+c
            if u>=0: Q.append(p)
            if u*v<0: t=u/(u-v);Q.append((p[0]+(s[0]-p[0])*t,p[1]+(s[1]-p[1])*t))
        P=Q
        if len(P)<3: return []
    return P
def gont(P,f,m,g,krok=.34,st=.03,spod='Podbitka_ciemna',gr=.14):
    """połać o rzucie P i wysokości f(x,y); rzędy co krok w kierunku g (w górę spadku), każdy z progiem st"""
    if len(P)<3: return
    g=np.array(g,float);s=[np.dot(p,g) for p in P];a=min(s);n=max(1,int(np.ceil((max(s)-a)/krok-1e-6)))
    for i in range(n):
        lo=a+i*krok;Q=pol(P,(g[0],g[1],-lo),(-g[0],-g[1],lo+krok))
        if len(Q)<3: continue
        h=lambda p:f(*p)+st*(1-(np.dot(p,g)-lo)/krok);V=[[*p,h(p)] for p in Q];mt=m[i%len(m)]
        for j in range(1,len(V)-1):
            t=[V[0],V[j],V[j+1]];nn=np.cross(np.subtract(t[1],t[0]),np.subtract(t[2],t[0]))
            if np.linalg.norm(nn)<1e-7: continue
            d.add(mt,t if nn[2]>0 else t[::-1]);b=[[x,y,f(x,y)-gr] for x,y,_ in t];d.add(spod,b[::-1] if nn[2]>0 else b)
        if st:
            for p,r in zip(Q,Q[1:]+Q[:1]):
                if abs(np.dot(p,g)-lo)<1e-6 and abs(np.dot(r,g)-lo)<1e-6: A=[[*p,f(*p)-.01],[*r,f(*r)-.01],[*r,f(*r)+st],[*p,f(*p)+st]];d.quad(mt,*A);d.quad(mt,*A[::-1])
def deska(a,b,m,h=.2,t=.03,dz=.05):
    """obróbka wzdłuż krawędzi dachu od a do b"""
    a,b=np.array(a,float),np.array(b,float);v=(b-a)[:2];v=v/np.hypot(*v);o=np.array([v[1],-v[0]]);hull(m,[[*(p[:2]+o*s*t),p[2]+z] for p in (a,b) for s in (-1,1) for z in (dz,dz-h)])
def listwa(a,b,m,w=.13):
    """gąsior na kalenicy albo narożu"""
    a,b=np.array(a,float),np.array(b,float);v=b-a;o=np.cross(v,[0,0,1.]);o/=np.linalg.norm(o);hull(m,[p+o*s*w+[0,0,h] for p in (a,b) for s,h in ((-1,-.02),(1,-.02),(-.5,.08),(.5,.08))])
