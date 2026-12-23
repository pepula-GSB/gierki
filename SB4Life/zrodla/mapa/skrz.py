# Detale skrzyżowania w układzie świata (x wschód, y północ), środek = skrzyżowanie
import numpy as np, trimesh, dom62 as d, dom143 as p
Bp=np.zeros(2);ex=np.array([1.,0.]);ey=np.array([0.,1.])
KC=np.array([1.97,-5.7]);KU=np.array([.945,.328])
_W=np.array([(3.45,-5.3),(3.2,-4.15),(2.95,-3.3),(2.72,-2.2),(2.6,-1),(2.45,.2),(2.35,1.3),(2.6,2.1),(3.3,2.7),(4.4,2.95)]) # wewnętrzny brzeg łaty
_Z=np.array([(4.35,-5.3),(4.0,-4.15),(3.75,-3.3),(3.45,-2.2),(3.3,-1),(3.2,.2),(3.35,1.1),(3.75,1.7),(4.5,2.1),(5.3,2.35)]) # granica z trawą
def _rag(L,a,sd):
    r=np.random.default_rng(sd);o=[]
    for p0,p1 in zip(L[:-1],L[1:]):
        for t in np.arange(0,1,.2): o.append(p0+(p1-p0)*t+r.uniform(-a,a,2))
    return [tuple(q) for q in o+[L[-1]]]
_z=_rag(_Z,.05,5)
LATA=_rag(_W,.09,4)+_z[::-1]
TRAWA=_z+[(7.5,1.2),(7.5,-5.2),(4.6,-5.2)]
from shapely.geometry import LineString
KRATKA=LineString([KC-KU*2.17,KC+KU*2.17]).buffer(.3,cap_style=2)
def build(zr,zd):
    d.G={};rng=np.random.default_rng(3);R=.07
    C=KC;u=KU.copy();u/=np.hypot(*u);n=np.array([-u[1],u[0]]);Lh=2.05
    P=lambda t,o,h:[*(C+u*t+n*o),zd(*(C+u*t+n*o))+h]
    def slab(m,t0,t1,o0,o1,h0,h1):
        k=max(1,int(np.ceil((t1-t0)/.2)))
        for q in range(k): _slab(m,t0+(t1-t0)*q/k,t0+(t1-t0)*(q+1)/k,o0,o1,h0,h1)
    def _slab(m,t0,t1,o0,o1,h0,h1): d.add(m,trimesh.convex.convex_hull(np.array([P(t,o,h) for t in (t0,t1) for o in (o0,o1) for h in (h0,h1)])).triangles)
    # betonowa opaska z poszarpanym brzegiem
    ts=np.linspace(-Lh-.12,Lh+.12,15)
    for a,b in zip(ts[:-1],ts[1:]):
        for s in (-1,1): e=.17+rng.uniform(.06,.16);slab('Beton_jasny',a,b,*sorted((s*.17,s*e)),-.1,.03)
    for s in (-1,1): slab('Beton_jasny',*sorted((s*Lh,s*(Lh+.12))),-.17,.17,-.1,.03)
    # koryto, rama, ruszt w czterech częściach
    slab('Zeliwo_dno',-Lh,Lh,-.165,.165,-.1,.004)
    for s in (-1,1): slab('Zeliwo',-Lh,Lh,*sorted((s*.17,s*.14)),-.1,.036)
    for k in range(5): t=-Lh+k*Lh/2;slab('Zeliwo',t-.022,t+.022,-.17,.17,-.1,.036)
    N=26
    for k in range(4):
        a=-Lh+k*Lh/2+.03;b=a+Lh/2-.06
        for i in range(N): t=a+(b-a)*(i+.5)/N;slab('Zeliwo_rdza' if k==3 else 'Zeliwo',t-.0095,t+.0095,-.15,.15,-.02,.03)
        slab('Zeliwo',a,b,-.012,.012,-.02,.03)
    # studzienki
    for x,y in ((1.85,2.3),(-2.02,1.9)):
        z=zd(x,y)+.015;d.cyl('Beton_jasny',[x,y,z-.1],[x,y,z+.012],.42,20);d.cyl('Zeliwo',[x,y,z-.1],[x,y,z+.02],.33,20)
        for k in (-.2,-.1,0,.1,.2): l=np.sqrt(.29**2-k*k);d.bx('Zeliwo_rdza',x-l,x+l,y+k-.014,y+k+.014,z+.018,z+.027)
    # lustro drogowe
    x,y=-4.7,4.1;z=zr(x,y);f=np.array([-2.5-x,16.-y]);f/=np.hypot(*f);t=np.array([-f[1],f[0]])
    d.cyl('Metal',[x,y,z-.4],[x,y,z+3.75],.038,8)
    def oct_(m,w,h,k0,k1,c=3.35):
        Q=[(w,h*.55),(w*.7,h),(-w*.7,h),(-w,h*.55),(-w,-h*.55),(-w*.7,-h),(w*.7,-h),(w,-h*.55)];d.add(m,trimesh.convex.convex_hull(np.array([[*(np.array([x,y])+t*a+f*k),z+c+b] for a,b in Q for k in (k0,k1)])).triangles)
    oct_('Znak_bialy',.46,.36,.04,.09);oct_('Lustro',.36,.27,.09,.12)
    F_=lambda a,b,k:[*(np.array([x,y])+t*a+f*k),z+3.35+b]
    for a0,a1,b0,b1 in [(-.40+i_*.16,-.32+i_*.16,s_*.315-.04,s_*.315+.04) for i_ in range(6) for s_ in (-1,1)]+[(s_*.41-.04,s_*.41+.04,-.22+i_*.16,-.14+i_*.16) for i_ in range(3) for s_ in (-1,1)]: d.add('Znak_czerwony',trimesh.convex.convex_hull(np.array([F_(a,b,k) for a in (a0,a1) for b in (b0,b1) for k in (.088,.096)])).triangles)
    # bujna zieleń i kamienie na poboczu
    from dom85 import leaf
    for cx,cy,r in ((5.05,-2.0,.55),(5.35,-3.3,.45),(5.2,-.6,.4)):
        z=zr(cx,cy)
        for _ in range(60):
            a=rng.uniform(0,6.28);l=rng.uniform(.25,1)*r;w=np.array([-np.sin(a),np.cos(a),0])*.035;b=np.array([cx+np.cos(a)*l*.35,cy+np.sin(a)*l*.35,z]);m=b+[np.cos(a)*l*.5,np.sin(a)*l*.5,.38];e=b+[np.cos(a)*l,np.sin(a)*l,.3]
            for T in ([b,m-w,m+w],[m-w,e,m+w]): d.add('Liscie_jasne',T);d.add('Liscie_jasne',T[::-1])
    for cx,cy in ((4.75,-3.9),(4.85,-4.6),(4.6,.9),(5.6,-4.4),(5.3,.4),(5.0,-5.3)): p.blobm('Kamien_jasny',cx,cy,zr(cx,cy)+.06,rng.uniform(.12,.2),.65,rng)
    return d.G
