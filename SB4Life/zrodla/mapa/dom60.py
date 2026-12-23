# Dom Kamyka: ściana od Grawerskiej (y=0), x z północy na południe, y w głąb ku Zapłociu
import numpy as np, dom62 as d
from dom143 import spruce
Bp=np.array([-4.4,121.2]);ex=np.array([.3083,-.9513]);ey=np.array([.9513,.3083]);toW=lambda x,y:Bp+ex*x+ey*y
W,Dp=11.36,9.1;FP=[toW(*p) for p in ((0,0),(W,0),(W,Dp),(0,Dp))]
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;T='Tynk_popiel';C='Tynk_cokol';zb=-1.5;M=2.1;XS=2.35;H1,H2=7.55,8.0
    d.FR=d.PAR='Grafit'
    w((0,0),(1,0),W,0,M,[(4.9,6.0,1.6,1.4,'okno'),(5.08,3.0,1.1,1.25,'okno1')],T,prof=[(0,M),(W,M),(W,H2),(XS,H2),(XS,H1),(0,H1)])
    w((0,0),(1,0),W,M,zb,[(5.4,.75,.5,1.0,'lufcik'),(8.62,1.0,1.36,.75,'okno'),(10.3,.25,.45,1.5,'lufcik')],C)
    w((W,0),(0,1),Dp,H2,M,[(2.2,2.2,.95,2.15,'balkon'),(5.6,3.0,1.6,1.4,'okno'),(2.4,6.0,1.5,1.4,'okno'),(6.4,6.0,1.5,1.4,'okno')],T);w((W,0),(0,1),Dp,M,zb,[(6.6,.9,1.3,.75,'okno')],C)
    w((W,Dp),(-1,0),W,0,M,[(5.6,3.0,1.6,1.4,'okno'),(9.2,3.0,1.3,1.4,'okno'),(5.6,6.0,1.6,1.4,'okno'),(9.2,6.0,1.3,1.4,'okno')],T,prof=[(0,M),(W,M),(W,H1),(W-XS,H1),(W-XS,H2),(0,H2)]);w((W,Dp),(-1,0),W,M,zb,[(5.6,.0,1.0,2.05,'drzwi'),(2.6,1.0,1.3,.75,'okno')],C)
    w((0,Dp),(0,-1),Dp,H1,M,[(4.5,6.0,1.4,1.35,'okno'),(4.5,3.0,1.4,1.35,'okno')],T);w((0,Dp),(0,-1),Dp,M,zb,[],C)
    bx(T,XS,XS+.02,0,Dp,H1-.1,H2)
    bx('Tynk_listwa',-.03,W+.03,-.04,.0,M-.07,M+.03)
    # dwa poziomy dachu
    for x0,x1,z in ((-.35,XS+.05,H1),(XS-.3,W+.6,H2)): bx('Drewno_ciemne',x0,x1,-.45,Dp+.45,z,z+.1);bx('Papa_szara',x0+.03,x1-.03,-.42,Dp+.42,z+.1,z+.17);bx('Grafit',x0-.02,x1+.02,-.47,-.43,z+.04,z+.2)
    cyl('Miedz',[W-.35,-.09,-.4],[W-.35,-.09,H2-.6],.055,8);cyl('Miedz',[W-.35,-.09,H2-.6],[W+.2,-.42,H2+.02],.055,8)
    for x,y,a,b,h in ((1.0,2.6,.85,.6,.55),(6.6,4.6,1.2,.6,.6)): z=(H1 if x<XS else H2)+.1;bx('Cegla_plot',x-a/2,x+a/2,y-b/2,y+b/2,z,z+h);bx('Cegla_dach',x-a/2-.06,x+a/2+.06,y-b/2-.06,y+b/2+.06,z+h,z+h+.08)
    cyl('Metal_ciemny',[1.2,2.6,H1+.7],[1.2,2.6,H1+1.15],.09,8);cyl('Metal',[7.4,4.6,H2],[7.4,4.6,H2+1.9],.02,6)
    for k,l in ((1.8,.3),(1.6,.4),(1.4,.45)): cyl('Metal',[7.4,4.6-l,H2+k],[7.4,4.6+l,H2+k],.01,4)
    # balkon od południa
    bx('Beton',W,W+1.15,.5,4.3,M-.05,M+.1);bx('Cegla_dach',W+.0,W+1.18,.47,4.33,M-.12,M-.03)
    for a,b in (((W+1.12,.53),(W+1.12,4.27)),((W,.53),(W+1.12,.53)),((W,4.27),(W+1.12,4.27))):
        for z in (.35,1.05): cyl('Rdza',[*a,M+z],[*b,M+z],.025,6)
        n=int(np.hypot(b[0]-a[0],b[1]-a[1])/.13)
        for i in range(n+1): p=[a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n];cyl('Rdza',[*p,M+.1],[*p,M+1.05],.01,4)
    # deski pod ścianą, drzewa
    rng=np.random.default_rng(4);z=zr(8.8,-1.9)
    for k in range(4):
        for j in range(5): bx('Deski_szare',7.6+rng.uniform(-.15,.15),9.4+rng.uniform(-.2,.3),-2.4+j*.2,-2.23+j*.2,z+.12+k*.11,z+.21+k*.11)
    for x in (7.8,9.0): bx('Deski_szare',x,x+.1,-2.45,-1.4,z-.1,z+.12)
    spruce(zr,-4.5,9.5,9.0,2.0,rng,'Swierk_jasny',.06)
    for x,y,h in ((15.5,4.5,6.4),(17.2,6.0,5.8),(15.8,7.6,6.0)):
        z=zr(x,y);d.start('tuja',x,y,z);v=d.ico.vertices*(1+.1*np.sin(d.ico.vertices@rng.normal(0,9,3)))[:,None]*[1.15,1.15,h/2];v[:,:2]*=(1.12-.42*(v[:,2:]/(h/2)));d.add('Liscie_dom',(v+[x,y,z+h/2-.1])[d.ico.faces])
    d.stop();d.FR=d.PAR='Drewno_ciemne';return d.G
