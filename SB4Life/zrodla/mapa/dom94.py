# Garaż / stodoła 94 (przy Grawerskiej 32): surowy tynk, pobielony szczyt, zardzewiałe wrota, łatany dach z papy. x wzdłuż ściany od Grawerskiej na południe, y w głąb (wschód).
import numpy as np, trimesh, dom62 as d, moduly as mo
from wsp import *
Bp,ex,ey=rama((32.3,-22.1),(3.8,-11.0));toW=lambda x,y:Bp+ex*x+ey*y
loc=lambda X,Y:((np.array([X,Y],float)-Bp)@ex,(np.array([X,Y],float)-Bp)@ey)
L,D,HE,HR=11.64,6.65,3.5,5.7
DROGA=[loc(*p) for p in ((15.6,-36.6),(19.0,-38.2),(31,-34.6),(34.9,-31.6),(33.6,-27.6),(29,-30.6),(17.4,-33.4))]
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(94);zb=-1.5;m=D/2;T='Tynk_garaz';f=lambda y:HE+(HR-HE)*(1-abs(y-m)/m);d.FR='PCV_biale';d.PAR='Krawez_braz'
    W0=6.1;W1=9.4
    w((0,0),(1,0),L,HE,zb,[(1.2,.95,.8,.9,'okno1'),(4.2,1.0,.95,.95,'okno1'),((W0+W1)/2,-.05,W1-W0,2.55,'wneka0')],T)
    pr=[(0,zb),(D,zb),(D,HE),(m,HR),(0,HE)];w((L,0),(0,1),D,0,zb,[(2.75,3.75,.55,.7,'okno1')],'Tynk_stary',prof=pr);w((0,D),(0,-1),D,0,zb,[(3.3,3.7,.6,.7,'okno1')],T,prof=pr);w((L,D),(-1,0),L,HE,zb,[(3,1.1,.9,.9,'okno1'),(8,1.1,.9,.9,'okno1')],T)
    # wrota: ocynkowana blacha w zardzewiałej ramie
    bx('Blacha_ocynk',W0,W1,.07,.1,-.02,2.5);cx=(W0+W1)/2
    for x in (W0+.05,cx-.05,cx+.05,W1-.05): bx('Rdza_jasna',x-.04,x+.04,.03,.08,-.02,2.5)
    for z in (.02,.88,1.78,2.46): bx('Rdza_jasna',W0,W1,.03,.08,z-.035,z+.035)
    for _ in range(70):
        x=rng.uniform(W0+.1,W1-.1);z=rng.choice([.1,.8,.95,1.7,1.85,2.38])+rng.normal(0,.09);a,b=rng.uniform(.03,.16),rng.uniform(.02,.06);P=Polygon([(x+a*np.cos(t)*rng.uniform(.6,1),z+b*np.sin(t)*rng.uniform(.6,1)) for t in np.linspace(0,6.28,8)[:-1]]).buffer(0);dziura('Rdza_jasna',(0,.068),(1,0),P,.004)
    bx('Metal_ciemny',cx-.2,cx-.12,.02,.04,1.05,1.25)
    # zacieki i ciemniejszy pas pod okapem
    S=Polygon([(0,-.7),(L,-.7),(L,HE-.02),(0,HE-.02)])
    for a,b in ((W0-.06,W1+.06),(.7,1.7),(3.6,4.8)): S=S.difference(Polygon([(a,-1 if a>5 else .8),(b,-1 if a>5 else .8),(b,2.62 if a>5 else 2.05),(a,2.62 if a>5 else 2.05)]))
    for _ in range(26):
        x=rng.uniform(.2,L-.2);z1=HE-.03;h=rng.uniform(.3,1.1);a=rng.uniform(.15,.55);P=Polygon([(x-a,z1),(x+a,z1),(x+a*.6,z1-h*.7),(x+a*.15,z1-h),(x-a*.5,z1-h*.6)]).intersection(S)
        if not P.is_empty: dziura('Tynk_garaz2',(0,0),(1,0),P,.003+.0002*(_%9))
    for _ in range(12):
        x,z=rng.uniform(.3,L-.3),rng.uniform(-.4,.9);P=Point_(x,z,rng).intersection(S)
        if not P.is_empty: dziura('Tynk_garaz3',(0,0),(1,0),P,.004)
    # dach z pasów papy
    OV=.6;tp=(HR-HE)/m;zE=HE-OV*tp*.75;a0,b0=-.5,L+.75
    for s,yE in ((-1,-OV),(1,D+OV)):
        P=lambda x,t,k:[x,yE+(m-yE)*t,zE+(HR-zE)*t+k]
        A=[P(a0,0,.08),P(b0,0,.08),P(b0,1,.08),P(a0,1,.08)];q('Papa_stara',*(A if s<0 else A[::-1]));A=[p-np.array([0,0,.08]) for p in map(np.array,A)];q('Deski_ciemne',*(A[::-1] if s<0 else A))
        for i in range(5):
            x=a0
            while x<b0:
                l=rng.uniform(1.4,2.8);x1=min(b0,x+l);t0,t1=i/5+rng.uniform(0,.01),(i+1)/5+.02;k=.095+.006*i+rng.uniform(0,.006);A=[P(x,t0,k),P(x1-.02,t0,k),P(x1-.02,min(t1,1),k),P(x,min(t1,1),k)];q(['Papa_stara','Papa_stara2','Papa_stara3'][int(rng.choice(3,p=[.5,.35,.15]))],*(A if s<0 else A[::-1]));x=x1
        for _ in range(9 if s<0 else 4): x=rng.uniform(.5,L-2);t=rng.uniform(.15,.9);l=rng.uniform(.6,2.4);A=[P(x,t,.14),P(x+l,t,.14),P(x+l,t+.022,.14),P(x,t+.022,.14)];q('Beton_jasny' if rng.random()<.4 else 'Rdza',*(A if s<0 else A[::-1]))
        for x in (a0,b0): hull('Deski_siwe2',[[x+e,y,z+k] for e in (-.02,.02) for y,z in ((yE,zE),(m,HR)) for k in (-.05,.11)])
        for t in (.06,.36,.66,.94): y=yE+(m-yE)*t;z=zE+(HR-zE)*t;bx('Deski_siwe2',L,b0-.05,y-.05,y+.05,z-.13,z-.01)
        cyl('Blacha_jasna',[a0,yE+s*.07,zE],[b0-.2,yE+s*.07,zE],.07,8)
    cyl('Papa_stara2',[a0,m,HR+.1],[b0,m,HR+.1],.08,6)
    for p in ((3.6,-1.5),): mo.postaw(zr,'Gruz',*p,(1,0))
    mo.ciag(zr,'Plot_101',[loc(*p) for p in ((13.2,-21.6),(17.0,-32.2))])
    bx('Antracyt',*(lambda p:(p[0]-.12,p[0]+.12,p[1]-.12,p[1]+.12))(loc(17.1,-32.5)),zr(*loc(17.1,-32.5))-.4,zr(*loc(17.1,-32.5))+1.6)
    for x in np.arange(6.0,9.6,.12): leaf([x,-.35,zr(x,-.35)+.05],rng,.12,'Trawa_kepka',4,.06)
    d.FR=d.PAR='Drewno_ciemne';return d.G
def Point_(x,z,rng): return Polygon([(x+rng.uniform(.2,.7)*np.cos(t),z+rng.uniform(.08,.3)*np.sin(t)) for t in np.linspace(0,6.28,10)[:-1]]).buffer(0)
DRZ=[('Hedge cypress',*toW(13.2+1.1*i,4.0+.5*i),2.6,1.2,'Żywotnik (tuja), żywopłot') for i in range(4)]
