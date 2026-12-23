# Budynek 91 u Bastuli: układ jak dom62; brama na podjazd (wschód), góra z ciemnych desek, dach pulpitowy opadający na zachód
import numpy as np, dom62 as d
X0,X1,Y0,Y1=-12.8,-8.55,-3.95,5.1; HE,HW,WL=3.75,2.55,2.15
def build(zr):
    d.G={}; w,bx,q=d.wall,d.bx,d.quad; T='Tynk_bialy';zb=-1.6;Lx,Ly=X1-X0,Y1-Y0;f=lambda x:HW+(HE-HW)*(x-X0)/Lx
    w((X1,Y0),(0,1),Ly,WL,zb,[(6.9,1.0,.9,.7,'okno1')],T)
    w((X0,Y0),(1,0),Lx,WL,zb,[],T); w((X1,Y1),(-1,0),Lx,WL,zb,[],T); w((X0,Y1),(0,-1),Ly,HW,zb,[(3,1.2,.8,.7,'okno1')],T)
    rng=np.random.default_rng(2)
    n=int(Ly/.16)                                   # deski od podjazdu
    for i in range(n): a=Y0+Ly*i/n; bx('Deski_ciemne',X1-.02,X1+.02+rng.uniform(0,.015),a,a+Ly/n-.012,WL-.06,HE-.02)
    bx('Drewno_ciemne',X1-.06,X1-.02,Y0,Y1,WL-.05,HE-.02)
    n=int(Lx/.16)
    for yy,s in ((Y0,-1),(Y1,1)):
        for i in range(n): a=X0+Lx*i/n; h=f(a)-.02; bx('Deski_ciemne',a,a+Lx/n-.012,*sorted((yy,yy+s*.03)),WL-.06,max(h,WL+.02))
    # brama
    a,b=-3.1,-.3; bx('Drewno_rude',X1-.02,X1+.045,a,b,-.1,2.02)
    for i in range(15): y=a+(b-a)*i/14; bx('Drewno_ciemne',X1+.04,X1+.055,y-.008,y+.008,-.1,2.02)
    for z in (.3,1.65): bx('Drewno_ciemne',X1+.045,X1+.075,a,b,z,z+.12)
    bx('Metal_ciemny',X1+.05,X1+.1,-1.78,-1.62,.95,1.1); bx('Beton',X1,X1+1.2,a-.1,b+.1,-.6,.0)
    # dach
    x0,x1,y0,y1=X0-.35,X1+.45,Y0-.35,Y1+.3; A=[[x0,y0,f(x0)],[x1,y0,f(x1)],[x1,y1,f(x1)],[x0,y1,f(x0)]]; U=[[*p[:2],p[2]+.12] for p in A]
    q('Papa_szara',*U); q('Drewno_ciemne',*A[::-1])
    for i in range(4): q('Drewno_ciemne',A[i],A[(i+1)%4],U[(i+1)%4],U[i])
    # palety za płotem
    for k,(px,py,h) in enumerate(((-8.9,-8.2,11),(-8.7,-6.8,8),(-10.3,-8.0,13))):
        z=zr(px,py)
        for lv in range(h):
            b_=z+lv*.15;dx=rng.uniform(-.05,.05)
            for j in range(7): bx('Deski',px+dx,px+1.2+dx,py+j*.117,py+.08+j*.117,b_+.12,b_+.142)
            for j in (0,.36,.72): bx('Deski',px+dx,px+1.2+dx,py+j,py+.1+j,b_,b_+.12)
    return d.G
def corner(zr):
    """narożnik przy skrzyżowaniu: słup z podporą, krzak, drzewo"""
    from dom85 import leaf
    rng=np.random.default_rng(17); G=d.G; d.G={}
    import trimesh
    def pole(p,q,r0,r1):
        p,q=np.array(p),np.array(q); P=np.array([c+[s*r,t*r*.8,0] for c,r in ((p,r0),(q,r1)) for s in (-1,1) for t in (-1,1)]); H=trimesh.convex.convex_hull(P); d.add('Beton',H.vertices[H.faces])
    z=zr(13.7,-4.3); pole([13.7,-4.3,z-.6],[13.7,-4.3,z+9.6],.17,.1); z2=zr(13.2,-7.9); pole([13.2,-7.9,z2-.6],[13.65,-4.65,z+8.8],.17,.11)
    d.bx('Metal_ciemny',12.9,14.5,-4.37,-4.27,z+9.05,z+9.15)
    for s in (-.7,0,.7): d.bx('PCV_biale',13.66+s,13.74+s,-4.36,-4.28,z+9.15,z+9.32)
    x,y=11.2,-8.7; z=zr(x,y); d.start('krzak',x,y,z)
    for a,b,c,r in ((0,0,1.35,1.25),(-.9,.2,1.1,.95),(.9,-.1,1.1,.95),(.1,.5,2.1,.95),(-.3,-.6,1.0,1.0)): from_=np.array([x+a,y+b,z+c]); v=d.ico.vertices*(1+.2*np.sin(d.ico.vertices@rng.normal(0,6,3)))[:,None]*r; d.add('Liscie_jasne',(v+from_)[d.ico.faces])
    for _ in range(330):
        n=rng.normal(0,1,3);n/=np.linalg.norm(n);n[2]=abs(n[2])-.25; leaf(np.array([x,y,z+1.35])+n*[1.95,1.6,1.65],rng,.35,'Liscie_jasne' if rng.random()<.7 else 'Liscie_dom',5,.13)
    d.stop(); x,y=15.0,-1.4; z=zr(x,y); d.start('lisciaste',x,y,z); pr=np.array([x,y,z-.3])
    for k in range(4): nx=np.array([x+.1*np.sin(k),y,z+1.4*(k+1)]); d.cyl('Deski',pr,nx,.13-.02*k,7); pr=nx
    for k in range(16):
        q=k*2.4;h=rng.uniform(2.0,6.6);R=1.7*np.sin(np.clip((7.4-h)/5.8,0,1)*np.pi*.75)+.2; c=np.array([x+np.cos(q)*R*.75,y+np.sin(q)*R*.75,z+h]); r=rng.uniform(.6,.9); d.cyl('Deski',[x,y,c[2]-.6],c,.03,4)
        v=d.ico.vertices*(1+.2*np.sin(d.ico.vertices@rng.normal(0,6,3)))[:,None]*r; d.add('Liscie_dom',(v+c)[d.ico.faces])
        for _ in range(16): n=rng.normal(0,1,3);n/=np.linalg.norm(n); leaf(c+n*r*1.1,rng,.3,'Liscie_jasne',4,.12)
    d.stop(); C=d.G; d.G=G; return C
SKARPA=[(8.2,-10.6),(13.6,-9.6),(15.4,-7.6),(15.3,-3.2),(13.4,-3.0),(12.4,-6.2),(9.0,-7.6)]
