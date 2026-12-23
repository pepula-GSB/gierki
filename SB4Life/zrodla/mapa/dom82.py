# Dom 82: żółty, z pomarańczową dachówką. x wzdłuż Sobieskiego na wschód, y w głąb; (20.2,0) = narożnik od strony sklepu.
import numpy as np, trimesh, dom62 as d
from wsp import *
Bp,ex,ey=rama((109.6,-188.5),(19.0,6.9));toW=lambda x,y:Bp+ex*x+ey*y
L,D,HE,HR=20.2,8.9,2.3,7.0
DROGA=[(21.4,-9),(25.2,-9),(24.6,0),(24.4,14),(21.6,14),(21.5,0)]
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(82);g=zr(20,0)+.02;zb=g-1.6;T='Tynk_zolty';d.FR='PCV_biale';d.PAR='Drewno_rude';m=D/2
    w((0,0),(1,0),L,g+HE,zb,[(7.2,g-.15,.95,2.05,'wneka0'),(11.95,g+.62,1.2,1.25,'okno1'),(3.2,g+.55,1.0,1.15,'okno1')],T);bx('Drewno_schody',6.75,7.65,.1,.16,g-.15,g+1.9)
    pr=[(0,zb),(D,zb),(D,g+HE),(m,g+HR),(0,g+HE)]
    w((L,0),(0,1),D,0,zb,[(4.95,g+3.2,1.3,1.6,'okno'),(1.85,g+1.05,.55,.5,'okno1'),(6.55,g+.65,.65,.95,'okno1')],T,prof=pr);w((0,D),(0,-1),D,0,zb,[(4.45,g+3.2,1.2,1.4,'okno')],T,prof=pr);w((L,D),(-1,0),L-10.7,g+HE,zb,[(3.1,g-.1,.95,1.95,'drzwi'),(7.6,g+.75,1.0,1.1,'okno1')],T)
    # dobudówka od północy wg zdjęcia od tyłu: ten sam okap, łagodniejszy dach
    w((10.7,D),(0,1),3.5,g+HE,zb,[],T);w((10.7,D+3.5),(-1,0),11.2,g+HE,zb,[(1.5,g-.1,.95,1.95,'drzwi'),(5.2,g+.75,1.3,.95,'okno1'),(8.6,g+.75,1.0,.95,'okno1')],T);w((-.5,D+3.5),(0,-1),4.2,g+HE,zb,[],T)
    BR=['Dachowka_rudobraz','Dachowka_rudobraz2','Dachowka_rudobraz3'];yE,zE=D+3.95,HE-.12
    polac(-.45,8.2,yE,zE,m,HR,rng,BR,30,.3,g);R0,E0,E1=[8.2,m,g+HR+.07],[8.2,yE,g+zE+.1],[11.0,yE,g+zE+.1];C0=[12.6,D+.45,g+HE-.45*(HR-HE)/m+.1]
    for T_ in ([R0,E0,E1],[R0,E1,C0]): T_=np.array(T_);nn=np.cross(T_[1]-T_[0],T_[2]-T_[0]);T_=T_ if nn[2]>0 else T_[::-1];d.add(BR[0],T_);d.add('Podbitka',T_[::-1]-[0,0,.06])
    bx('Beton_plama2',6.6,9.6,D+3.5,D+4.4,zb,g-.1);hull('Znak_bialy',[[15.4+x,D+.12+.22*(h<1),g+h] for x in (-.75,.75) for h in (-.1,1.35)]+[[15.4+x,D+.05,g+h] for x in (-.75,.75) for h in (-.1,1.35)])
    # ceglane filarki w kratkę
    for a,b in ((15.6,16.2),(19.6,20.24)):
        bx('Fuga',a,b,-.05,0,zb,g+HE)
        for j in range(int((HE+.6)/.1)):
            for i in range(4):
                u=a+.02+(i-(j%2)*.5)*.16;u0,u1=max(a+.01,u),min(b-.01,u+.145)
                if u1-u0>.03: bx('Cegla_czarna',u0,u1,-.085,-.03,g-.6+j*.1,g-.6+j*.1+.082)
    # dach z dachówki
    OV=.45;sl=(HR-HE)/m;n=24;rows=np.linspace(0,1,n+1)
    for s in (-1,1):
        P=lambda x,t,k:[x,m+s*(m+OV)*(1-t),g+HE-sl*OV+(HR-HE+sl*OV)*t+k]
        for i in range(n):
            t0,t1=rows[i],rows[i+1];xs=np.linspace(-.45,L+.45,71)
            for j in range(70):
                x0,x1=xs[j],xs[j+1];xm=(x0+x1)/2;c=('Dachowka_pom' if rng.random()>(.5 if 7<xm<13 and t0>.25 else .12) else 'Dachowka_pom2') if s<0 else BR[int(rng.integers(3))]
                for u,v,ku,kv in ((x0,xm,.1,.17),(xm,x1,.17,.1)): Q=[P(u,t0,ku+.03),P(v,t0,kv+.03),P(v,t1,kv),P(u,t1,ku)];d.quad(c,*(Q if s<0 else Q[::-1]))
        A=[P(-.45,0,.08),P(L+.45,0,.08),P(L+.45,1,.08),P(-.45,1,.08)];d.quad('Podbitka',*(A[::-1] if s<0 else A));d.quad('Podbitka',*(A if s<0 else A[::-1]))
        for x in (-.47,L+.47): hull('Blacha',[P(x+a,t,k) for a in (-.02,.02) for t in (0,1) for k in (-.1,.2)])
        e=P(0,0,0);cyl('Rynna',[-.45,e[1]+s*.07,e[2]+.03],[L+.45,e[1]+s*.07,e[2]+.03],.07,8)
    cyl('Dachowka_pom2',[-.45,m,g+HR+.12],[L+.45,m,g+HR+.12],.14,8)
    for x,c in ((4.1,'Tynk_szary'),(8.5,'Cegla')):
        bx(c,x-.38,x+.38,m-.3,m+.3,g+HR-.6,g+HR+1.45);bx('Beton_stary',x-.45,x+.45,m-.37,m+.37,g+HR+1.45,g+HR+1.55)
        for i in (-.33,.33):
            for j in (-.25,.25): bx(c,x+i-.06,x+i+.06,m+j-.05,m+j+.05,g+HR+1.55,g+HR+1.85)
        bx('Beton_stary',x-.46,x+.46,m-.38,m+.38,g+HR+1.85,g+HR+1.93)
    cyl('Metal_ciemny',[13.2,m-.6,g+HR-.7],[13.2,m-.6,g+HR+1.0],.03,6);cyl('Metal_ciemny',[12.9,m-.6,g+HR+.8],[13.5,m-.6,g+HR+.8],.02,5)
    # ogródek: siatka, słupki, kwiaty, brama
    F=[(1,-4.7),(12.8,-4.75),(20.45,-3.9),(21.05,-.35)]
    for a,b in zip(F[:-1],F[1:]):
        a,b=np.array(a,float),np.array(b,float);N=max(1,int(round(np.hypot(*(b-a))/2.5)))
        for i in range(N):
            u,v=a+(b-a)*i/N,a+(b-a)*(i+1)/N;zu,zv=zr(*u),zr(*v)
            q('Siatka',[*u,zu],[*v,zv],[*v,zv+1.25],[*u,zu+1.25])
    x,y=21.1,-.2;z=zr(x,y);bx('Zielony_jasny2',x-.14,x+.14,y-.14,y+.14,z-.3,z+1.5);bx('Zielony_jasny2',x-.18,x+.18,y-.18,y+.18,z+1.5,z+1.6)
    A,B_=np.array([21.05,0.]),np.array([20.75,2.4]);d.skrzydlo(*A,z,B_-A,(1,.05),2.42);d.siatka_brama([*A,z+.1],[*B_,z+.1],[*B_,z+1.75],[*A,z+1.75])
    for a,b in (((0,.1),(1,.1)),((0,1.75),(1,1.75)),((0,.1),(0,1.75)),((1,.1),(1,1.75)),((0,.1),(1,1.75))): cyl('Rdza',[*(A+(B_-A)*a[0]),z+a[1]],[*(A+(B_-A)*b[0]),z+b[1]],.025,6)
    d.stop()
    for i in range(330):
        x=rng.uniform(3,20.3);y=rng.uniform(-4.3,-.8);z=zr(x,y);h=rng.uniform(.2,.75);leaf([x,y,z+h*.6],rng,.2,'Trawa_kepka' if i%2 else 'Liscie_dom',7,.09)
        if i%2==0: leaf([x,y,z+h+.1],rng,.14,['Kwiaty_zolte','Znak_czerwony','Wiata_zolta','Kwiaty_zolte'][i//2%4],4,.05)
    d.FR=d.PAR='Drewno_ciemne';return d.G
