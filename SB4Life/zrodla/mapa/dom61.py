# Dom 61 (Zapłocie Małe 129): kremowy dom z niesymetrycznym dachem z czerwonej blachy, wnęka z balkonem i łukiem.
# x wzdłuż szczytu od Zapłocia (z północnego wschodu na południowy zachód), y w głąb działki. Wymiary z dopasowania czterech zdjęć.
import numpy as np, trimesh, dom62 as d, moduly as mo
from wsp import *
from shapely.geometry import box as sb, Point
Bp,ex,ey=rama((56.7,37.),(48.1-60.7,22.2-27.3));toW=lambda x,y:Bp+ex*x+ey*y
W1,W,S,D=5.79,13.6,2.06,10.49;XR,HR,tp=5.75,7.1,.312      # szer. części z balkonem, cały szczyt, cofnięcie, głębokość; kalenica i spadek
def tor(P,w,o=0):
    """pas szerokości w wzdłuż łamanej, przesunięty w bok o o"""
    from shapely.geometry import LineString
    l=LineString(P);l=l.parallel_offset(abs(o),'left' if o>0 else 'right') if o else l
    return list(l.buffer(w/2,cap_style=2).exterior.coords)[:-1]
PODJ=[(9.4,-16.6),(10.0,-14.4),(11.5,-10),(13.2,-5),(14.9,0),(15.8,5),(16.1,10),(17.0,13.2)]
KOLEINY=[tor(PODJ,.85,.78),tor(PODJ,.85,-.78),tor(PODJ[:2],3.4)]
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(61);zb=-1.5;T='Tynk_61';R='Ramy_61';d.FR=d.PAR=R
    f=lambda x:HR-.18-tp*abs(x-XR)            # spód dachu
    V=lambda c,b,a,h:(c,b,a,h,'okno')
    BZ,B0,B1=2.93,.43,5.2                     # podłoga balkonu i światło wnęki
    # front z wnęką balkonu
    w((0,0),(1,0),W1,0,zb,[V(2.2,.88,1.33,1.5)],T,prof=[(0,zb),(W1,zb),(W1,f(W1)),(B1,f(B1)),(B1,BZ),(B0,BZ),(B0,f(B0)),(0,f(0))])
    # cofnięta część szczytu
    w((W1,S),(1,0),W-W1,0,zb,[V(7.33-W1,3.62,1.42,1.58),V(7.33-W1,.84,1.38,1.53)],T,prof=[(0,zb),(W-W1,zb),(W-W1,f(W)),(0,f(W1))])
    dziura(T,(W1,0),(0,1),sb(0,zb,S,f(W1)))
    # wnęka: filar, ściana z łukiem, podłoga, jaśniejsza ściana z oknem i drzwiami
    dziura(T,(B1,S),(0,-1),sb(0,BZ,S,f(B1)));luk=Point(.92,3.95).buffer(.42,24).union(sb(.5,3.3,1.34,3.95))
    dziura(T,(0,S),(0,-1),sb(0,zb,S,f(0)).difference(luk));dziura(T,(B0,0),(0,1),sb(0,BZ,S,f(B0)).difference(sb(0,0,0,0)).difference(__import__('shapely.affinity',fromlist=['x']).scale(luk,-1,1,origin=(S/2,0))))
    L=np.array(luk.exterior.coords)
    for a,b in zip(L[:-1],L[1:]): q(T,[0,S-a[0],a[1]],[B0,S-a[0],a[1]],[B0,S-b[0],b[1]],[0,S-b[0],b[1]]);q(T,[0,S-b[0],b[1]],[B0,S-b[0],b[1]],[B0,S-a[0],a[1]],[0,S-a[0],a[1]])
    q('Plyta_61',[B0,0,BZ],[B1,0,BZ],[B1,S,BZ],[B0,S,BZ]);bx('Plyta_61',B0,B1,-.05,.03,BZ-.05,BZ+.03)
    w((B0,S),(1,0),B1-B0,0,BZ,[(2.95-B0,3.75,1.2,1.32,'okno1'),(4.02-B0,BZ+.06,.94,2.08,'balkon')],'Tynk_61b',prof=[(0,BZ),(B1-B0,BZ),(B1-B0,f(B1)),(0,f(B0))])
    bx(R,2.92,2.98,S+.1,S+.16,3.75,5.07)
    for x in (2.05,4.75): bx('Metal_ciemny',x-.05,x+.05,S-.14,S,5.0,5.14)
    # balustrady z wycinanych desek
    def deska(p,v,z0,h,n,o):
        B=[(0,.072),(.25,.034),(.5,.072),(.75,.034),(1,.072)]
        for (a,k),(b,l) in zip(B[:-1],B[1:]): hull(n,[[*(p+v*s*e+o*g),z0+h*t] for t,e in ((a,k),(b,l)) for s in (-1,1) for g in (0,.022)])
    def balustrada(a,b,z0,h):
        a,b=np.array(a,float),np.array(b,float);l=np.hypot(*(b-a));v=(b-a)/l;o=np.array([v[1],-v[0]]);k=max(1,round(l/.15))
        for i in range(k): deska(a+v*l*(i+.5)/k,v,z0,h,'Deski_61',o)
        for z in (z0+h*.12,z0+h*.88): hull('Deski_61b',[[*(p-o*e),z+c] for p in (a,b) for e in (0,.04) for c in (-.04,.04)])
        hull('Deski_61b',[[*(p+o*e),z0+h+c] for p in (a,b) for e in (-.05,.06) for c in (0,.04)])
    balustrada((B0,.02),(B1,.02),BZ+.07,.98)
    bx('Deski_61b',3.33,3.45,.06,.18,BZ,f(3.4))
    # talerz na słupku
    c=np.array([3.8,-.02,5.58]);n=np.array([.12,-.95,.28]);n/=np.linalg.norm(n);u=np.cross(n,[0,0,1]);u/=np.linalg.norm(u);v_=np.cross(u,n);K=[c+.36*(u*np.cos(t)+v_*np.sin(t))+n*.07 for t in np.linspace(0,2*np.pi,25)]
    for a,b in zip(K[:-1],K[1:]): d.add('Talerz_61',[c,a,b]);d.add('Talerz_61',[c,b,a])
    cyl('Metal',[3.45,.12,5.5],c,.02,5);cyl('Metal',c-v_*.3+n*.04,c+n*.42-v_*.08,.012,5);bx('Metal_ciemny',*sum([[k-.04,k+.04] for k in c+n*.43-v_*.08],[]))
    # skrzynka, numer 129
    bx('PCV_biale',W1,W1+.07,.45,.93,1.04,1.78);bx('Metal_ciemny',W1+.07,W1+.078,.62,.76,1.52,1.62);napis('Metal_ciemny','129',.21,(12.97,S,2.74),(1,0),(0,-1),.015)
    # ściana od południowego zachodu (dwa okna nad dwoma)
    w((W,S),(0,1),D-S,f(W),zb,[(5.11-S,3.26,.92,.94,'okno1'),(8.87-S,3.22,.89,.95,'okno1'),(5.09-S,.86,1.86,1.62,'okno1'),(8.84-S,.9,.86,1.58,'okno1')],T)
    for y in (4.75,5.42): bx(R,W-.16,W-.1,y-.03,y+.03,.86,2.48)
    # tył i bok od północnego wschodu (częściowo zgadnięte)
    w((W,D),(-1,0),W,0,zb,[V(2.4,3.3,1.3,1.35),V(6.4,3.6,1.3,1.45),V(2.4,.9,1.4,1.5),V(6.4,.9,1.4,1.5),(9.6,.12,1.0,2.1,'drzwi')],T,prof=[(0,zb),(W,zb),(W,f(0)),(W-XR,f(XR)),(0,f(W))])
    w((0,D),(0,-1),D-S,f(0),zb,[V(1.7,.95,1.1,1.35),(5.7,.16,1.0,2.15,'balkon')],T)
    # cokół i opaska
    for a in ((-.02,W1+.02,-.02,0),(W1,W+.02,S-.02,S),(-.02,W+.02,D,D+.02)): bx('Beton_stary',*a,zb,.12)
    for a in ((-.02,0,0,D),(W,W+.02,S,D),(W1,W1+.02,0,S)): bx('Beton_stary',*a,zb,.12)
    # taras z płotkiem
    bx('Plyta_61',-1.35,0,.25,6.2,zb,.12);balustrada((-1.32,6.2),(-1.32,.28),.16,.95);balustrada((-1.32,.28),(-.05,.28),.16,.95)
    for p in ((-1.32,.28),(-1.32,3.2),(-1.32,6.2)): bx('Deski_61b',p[0]-.05,p[0]+.05,p[1]-.05,p[1]+.05,0,1.2)
    # --- dach: blacha z przetłoczeniami, ciemny spód i deski
    XL,XP,YT=-.75,14.42,D+.8;Z=lambda x:HR-tp*abs(x-XR)
    def polac_b(x0,x1,y0,y1):
        """połać od x0 do x1; przetłoczenia wzdłuż spadku co 20 cm"""
        n=max(1,round((y1-y0)/.2));u=(y1-y0)/n;PR=((0,0),(.62,0),(.74,.028),(.9,.028),(1,0))
        for i in range(n):
            for (a,k),(b,l) in zip(PR[:-1],PR[1:]): q('Blacha_61' if k==l==0 else 'Blacha_61b',*[[x,y0+(i+t)*u,Z(x)+h] for x,t,h in ((x0,a,k),(x1,a,k),(x1,b,l),(x0,b,l))])
        q('Podbitka_61',[x0,y1,Z(x0)-.16],[x1,y1,Z(x1)-.16],[x1,y0,Z(x1)-.16],[x0,y0,Z(x0)-.16])
    YF,YG=-.9,S-.55;polac_b(XL,XR,YF,YT);polac_b(XR,6.02,YF,YG);polac_b(XR,XP,YG,YT)
    def wiatr(x0,x1,y):
        hull('Deski_61b',[[x,y+e,Z(x)+h] for x in (x0,x1) for e in (-.025,.025) for h in (-.22,.045)])
    wiatr(XL,XR,YF);wiatr(XR,6.02,YF);wiatr(6.0,XP,YG);wiatr(XL,XR,YT);wiatr(XR,XP,YT)
    hull('Deski_61b',[[x,y,Z(6.02)+h] for x in (6.0,6.04) for y in (YF,YG) for h in (-.2,.03)])
    for x,y0 in ((XL,YF),(XP,YG)):
        hull('Deski_61b',[[x+e,y,Z(x)+h] for e in (-.02,.02) for y in (y0,YT) for h in (-.2,.0)]);s=-1 if x<0 else 1;cyl('Rynna_61',[x+s*.08,y0,Z(x)-.04],[x+s*.08,YT,Z(x)-.04],.075,8)
    hull('Blacha_61b',[[XR+a,y,HR+h] for y in (YF,YT) for a,h in ((-.2,-.035),(.2,-.035),(-.05,.06),(.05,.06))])
    for x,y0,y1 in ((.2,YF,0),(3.39,YF,.2),(5.5,YF,0),(8.6,YG,S),(13.35,YG,S),(3.4,D,YT),(8.6,D,YT),(13.3,D,YT),(.2,D,YT)): bx('Deski_61b',x-.06,x+.06,y0+.1,y1,Z(x)-.36,Z(x)-.17)
    for x in (2.2,4.4): hull('Deski_61b',[[x+e,y,Z(x)-.17-h] for e in (-.05,.05) for y in (0,S) for h in (0,.14)])
    # rury spustowe
    y=D-.12;cyl('Rynna_61',[XP+.06,y,Z(XP)-.1],[W+.1,y,Z(XP)-.62],.05,8);cyl('Rynna_61',[W+.1,y,Z(XP)-.62],[W+.1,y,3.0],.05,8);cyl('PCV_biale',[W+.1,y,3.0],[W+.1,y,-.1],.05,8)
    cyl('Rynna_61',[XL-.06,D-.2,Z(XL)-.1],[-.1,D-.2,Z(XL)-.5],.05,8);cyl('Rynna_61',[-.1,D-.2,Z(XL)-.5],[-.1,D-.2,-.1],.05,8)
    # komin z cegły, antena
    X0,X1,Y0,Y1=6.15,6.8,7.95,9.1;bx('Cegla_ruda2',X0,X1,Y0,Y1,HR-.6,7.62);bx('Cegla_ruda',X0-.05,X1+.05,Y0-.05,Y1+.05,7.62,7.74)
    for j in range(9): z=HR-.3+j*.1;bx('Fuga_muru',X0-.004,X1+.004,Y0-.004,Y1+.004,z,z+.01)
    for yy in (8.3,8.75): cyl('Metal',[6.47,yy,7.74],[6.47,yy,7.92],.06,8)
    a=[5.95,1.45];cyl('Metal',[*a,6.7],[*a,8.35],.022,6);A=np.array([*a,8.1]);v=np.array([-.75,-.66,-.0]);cyl('Metal',A-v*.2,A+v*1.35,.014,5)
    for t in np.linspace(.1,1.3,8): o=np.array([.66,-.75,0])*.16;cyl('Metal',A+v*t-o,A+v*t+o,.007,4)
    # --- ogród: kwietnik, szopka z tyłu
    G=lambda x,y,h=0:[x,y,zr(x,y)+h]
    for k in range(16):
        t=k*.39;p=(8.1+.95*np.cos(t)+rng.uniform(-.08,.08),.95+.42*np.sin(t));hull(['Kamien_jasny','Kamien_szary'][k%2],np.array(G(*p,.05))+rng.normal(0,1,(9,3))*[.09,.08,.06])
    for _ in range(170): p=(8.1+rng.normal(0,.42),.95+rng.normal(0,.2));leaf(G(*p,rng.uniform(.05,.32)),rng,rng.uniform(.10,.2),['Liscie_dom','Liscie_jasne','Kwiat_petunia','Liscie_zolte'][int(rng.choice(4,p=[.45,.2,.15,.2]))],5,.06)
    sx,sy=17.6,15.6;g=min(zr(sx+a,sy+b) for a in (0,2) for b in (0,2));h=lambda y:2.15-.12*(y-sy)
    for a in ((sx,sx+2,sy,sy+.05),(sx,sx+2,sy+1.95,sy+2),(sx,sx+.05,sy,sy+2),(sx+1.95,sx+2,sy,sy+2)): hull('Szopka_61',[[x,y,z] for x in a[:2] for y in a[2:] for z in (g-.3,g+h(y))])
    for k in range(1,9): bx('Szopka_61b',sx+k*.22-.008,sx+k*.22+.008,sy-.006,sy,g,g+2.12)
    bx('Szopka_61b',sx+1.1,sx+1.16,sy-.03,sy,g+.95,g+1.1);hull('Papa',[[x,y,g+h(y)+z] for x in (sx-.15,sx+2.15) for y in (sy-.25,sy+2.15) for z in (0,.06)])
    d.FR=d.PAR='Drewno_ciemne';return d.G
_t=lambda M_,x,y,h,w,o:(M_,*[float(v) for v in toW(x,y)],h,w,o,'061','Dom 61')
DRZ=[_t('Plantation pine',10.25,.95,3.7,2.3,'Świerk srebrny'),_t('Cypress',11.45,1.05,3.7,1.1,'Żywotnik (tuja)'),_t('Cypress',12.5,1.0,3.0,.85,'Żywotnik (tuja)'),_t('Scrub',4.0,-.45,1.1,.9,'Krzew ozdobny'),('Plantation pine',32.2,26.4,7.6,3.4,'Świerk pospolity','061','Dom 61')]
# żywopłot z krzewów po obu stronach wjazdu
_r=np.random.default_rng(161)
for a,b,n in (((1.6,-16.0),(7.0,-13.2),4),((14.9,-8.6),(25.4,-1.9),8)):
    for i in range(n):
        p=np.array(a)+(np.array(b)-a)*(i+.5)/n+_r.normal(0,.2,2);DRZ.append(_t(['Bush','Hazel','Bush'][i%3],*p,float(_r.uniform(2.0,2.7)),float(_r.uniform(2.0,2.6)),'Krzew liściasty (żywopłot)'))
