# Róg Grawerskiej i Sobieskiego: ogrodzenia, słupy, znaki, pętla od zachodu. Układ świata (x wschód, y północ); położenia wyliczone z ośmiu zdjęć.
import numpy as np, trimesh, dom62 as d
from wsp import *
import moduly as mo
from shapely.ops import unary_union
Bp=np.zeros(2);ex=np.array([1.,0.]);ey=np.array([0.,1.])
CHODNIK=[(93.9,-200.4),(92.9,-203.1),(91.1,-205.6),(84,-207.3),(76,-209),(76,-211.3),(84,-209.8),(90,-208.6),(94.5,-207.2),(96.9,-205.4),(97.2,-203),(96.0,-200.5)]
WYSPA=[(105.6,-213.5),(106.6,-210.6),(108.5,-208.4),(111.4,-207.0),(115,-205.6),(118.5,-204.2),(121,-206.5),(121.8,-210.2),(120.5,-212.6),(118.3,-214),(116.6,-216.6),(116.8,-219.8),(114,-230),(100,-230),(100,-214)]
KLEPISKO=[[(106,-212.8),(107.1,-210.4),(109.1,-208.6),(112,-207.2),(118.5,-204.6),(120.3,-207.5),(120.8,-210),(119.4,-212.3),(116.5,-211.6),(113,-210.2),(110,-210.3),(107.5,-212.5)],[(109,-218.4),(111,-216.9),(115.9,-218.8),(117.0,-222.5),(115,-222.8),(110.5,-219.6)],[(94.5,-188),(96.4,-193),(98.2,-196.9),(99.6,-196.6),(98.0,-193.8),(96.6,-190.2),(95.6,-186)],[(81,-218.3),(83.5,-218.3),(84.5,-217.4),(81.5,-217.6)]]
ASFALT=[[(96.5,-210.5),(97.2,-213.5),(99.5,-215.6),(101.6,-217.8),(103.9,-220.8),(105.6,-226),(109.4,-226),(107.7,-219.6),(107.5,-217),(106.2,-213.6),(107.2,-210.4),(109.3,-208.2),(109,-206),(100,-206)],[(96.9,-195.5),(99.2,-198.2),(101.4,-200.1),(104.8,-201.4),(104.8,-204),(99,-204),(96,-198.5)]]
ZWIR=[[(72,-219.6),(80.5,-219.5),(84,-218.2),(90.6,-215.9),(95.1,-215.4),(97.4,-214.4),(102,-219.7),(105.4,-227),(107.2,-232),(108.6,-231),(105.6,-225),(103.9,-219.5),(98,-211.5),(90,-213),(72,-217)],[(107.3,-217),(109.2,-214.6),(109.6,-218.4),(111.4,-227),(109.2,-227)]]
WJAZD=[(75.8,-219.2),(81.0,-218.6),(83.2,-227.6),(78.6,-228.8)]
BEZ_CHODNIKA=[[(70,-230),(70,-213.6),(90.4,-213.6),(94.5,-214.2),(100,-211.8),(107,-211.8),(113,-209),(125,-209),(125,-230)],[(94.6,-197),(102.9,-197),(102.9,-206),(94.6,-206)],[(75.5,-207),(75.5,-212),(96.6,-207.8),(96.6,-199),(90,-199)]]
P86=[(93.7,-200.3),(91.6,-195.2),(89.2,-190),(87.2,-185),(85.9,-180),(85.0,-175.8)]
S86=[(91.0,-205.4),(88.2,-206.2),(76.5,-208.7),(66.0,-210.4)]
L_,A_,P_,PS_=(95.6,-204.9),(120.0,-192.4),(95.6,-216.9),(111.9,-214.6)
# gatunek z paczki, x, y, wysokość, szerokość, opis
DRZEWA=[('Locust',119.3,-211.2,13.5,12.5,'Wierzba'),('Plane',97.9,-193.5,16.5,13.5,'Wierzba'),('Plantation pine',110.3,-194.9,15,7.6,'Świerk pospolity'),('Plantation pine',114.2,-192.9,9,4.6,'Świerk pospolity'),
 ('Bush',118.2,-191.6,3,2.8,'Krzew liściasty'),('Sapling',104.6,-196.6,4.6,3,'Krzew liściasty'),('Hazel',102.2,-195.2,3.6,3.6,'Leszczyna'),('Bush',107.0,-194.8,3,3,'Krzew liściasty'),
 ('Walnut',104.8,-186.2,11,9,'Drzewo liściaste'),('Beech',100.6,-181.6,11.5,8,'Drzewo liściaste'),('Oak',101.2,-189.4,10,7.5,'Drzewo liściaste'),('Locust',100.2,-172.6,7.5,5.5,'Drzewo owocowe'),('Scrub',95.8,-176.5,2.2,3,'Krzew liściasty'),
 ('Plantation pine',88.3,-194.2,8.6,4.6,'Świerk'),('Juniper',89.6,-203.4,2.3,3.2,'Jałowiec złoty'),('Plantation pine',87.4,-201.9,2.7,1.9,'Świerk srebrny'),('Plantation pine',83.4,-204.1,10,4.6,'Świerk pospolity'),('Plantation pine',80.0,-205.0,8,4,'Świerk pospolity'),('Hedge cypress',77.0,-205.8,7,3.2,'Żywotnik (tuja)'),
 ('Plantation pine',101.9,-227.8,10.5,4.6,'Świerk pospolity'),('Plantation pine',103.2,-231.2,8.5,4.2,'Świerk srebrny'),('Plantation pine',104.6,-235.0,11,5,'Świerk pospolity'),('Plantation pine',106.2,-239.5,9.5,4.6,'Świerk pospolity'),('Black pine',107.4,-244.5,11,5.5,'Sosna'),
 ('Beech',115.2,-240.5,14,8.5,'Drzewo liściaste'),('Oak',117.6,-247.5,14.5,9,'Drzewo liściaste'),('Walnut',111.6,-249.3,13,8,'Drzewo liściaste'),
 ('Bush',98.0,-219.0,2.8,2.6,'Krzew liściasty'),('Juniper',84.2,-223.0,2.4,2.6,'Jałowiec złoty'),('Juniper',74.2,-223.6,2.6,2.8,'Jałowiec złoty'),('Plantation pine',71.5,-226.5,8.5,4.2,'Świerk pospolity'),('Scrub',113.0,-225.0,1.8,3.4,'Krzew liściasty'),('Scrub',112.8,-216.0,1.1,1.6,'Krzew liściasty'),
 ('Hazel',71.2,-136.2,2.6,2.4,'Krzew liściasty'),('Bush',73.4,-145.6,3.4,3.4,'Krzew liściasty'),('Sapling',72.0,-148.2,5.6,2.8,'Młode drzewo'),('Sapling',70.4,-150.6,6.2,2.4,'Młode drzewo'),('Fruit tree',69.6,-147.6,4.2,3.2,'Śliwa, białe kwiaty'),('Bush',51.6,-125.6,3.2,3.4,'Krzew liściasty'),('Bush',47.6,-126.8,2.8,3,'Krzew liściasty'),('Hazel',61.2,-126.4,2.2,1.6,'Krzew liściasty'),('Walnut',43.2,-134,8.5,7,'Drzewo liściaste')]
DRZEWA+=[('Cypress',96.2-1.62*i,-218.75-.33*i,7.2+.5*np.sin(i*1.9),2.3,'Żywotnik (tuja)') for i in range(8)]+[('Cypress',98.5+.55*i,-221.0-1.75*i,7.6+.5*np.cos(i*2.3),2.3,'Żywotnik (tuja)') for i in range(3)]+[('Cypress',73.2-1.6*i,-223.3-.2*i,7.4,2.3,'Żywotnik (tuja)') for i in range(3)]+[('Cypress',86.8+1.9*i,-226.5-1.2*i,6.2,1.9,'Żywotnik (tuja)') for i in range(4)]
def linia(P,s):
    """punkty co około s metrów wzdłuż łamanej"""
    o=[np.array(P[0],float)]
    for a,b in zip(P[:-1],P[1:]):
        a,b=np.array(a,float),np.array(b,float);n=max(1,round(np.hypot(*(b-a))/s));o+=[a+(b-a)*(i+1)/n for i in range(n)]
    return o
def build(zr):
    d.G={};cyl,bx,q=d.cyl,d.bx,d.quad;rng=np.random.default_rng(310);Z=lambda x,y,h=0:[float(x),float(y),zr(float(x),float(y))+h]
    # --- płot domu 86: słupki z czapką, murek, sztachety
    mo.ciag(zr,'Plot_86',S86[::-1]+[(92.7,-203.0)]+P86)
    # --- siatki
    def siatka(P,s,h,pn=0.):
        Q=linia(P,s)
        for a,b in zip(Q[:-1],Q[1:]):
            q('Siatka',Z(*a),Z(*b),Z(*b,h),Z(*a,h))
            for _ in range(int(pn*np.hypot(*(b-a)))):
                t=rng.random();c=a+(b-a)*t+rng.normal(0,.07,2);leaf(Z(*c,rng.uniform(.1,h+.1)),rng,.22,'Pnacze' if rng.random()<.5 else 'Liscie_dom',5,.07)
    siatka([(95.2,-178),(96.0,-186),(97.9,-191.8),(99.4,-194.6),(101.3,-197.0),(104.6,-198.1),(107.9,-196.6),(111.9,-194.6),(112.1,-192.7)],2.9,1.45,pn=3)
    siatka([(81.9,-220.0),(88.5,-218.6),(95.2,-217.4),(97.0,-217.3)],3.0,1.5,24);siatka([(97.0,-217.3),(99.6,-223.3),(102.2,-228.5),(105.5,-238),(109.0,-249)],3.0,1.5,13);siatka([(75.6,-221.5),(66,-223.2)],3.0,1.5,12)
    # brama domu 30: ceglane filary, skrzydła odsunięte
    for x,y in ((81.5,-220.15),(76.0,-221.4)):
        v=np.array([.975,.22]);n=np.array([-.22,.975]);z=zr(x,y);c=np.array([x,y])
        hull('Cegla_filar',[[*(c+v*i*.24+n*j*.24),z+k] for i in (-1,1) for j in (-1,1) for k in (-.5,1.75)]);hull('Cegla_ciemna',[[*(c+v*i*.29+n*j*.29),z+k] for i in (-1,1) for j in (-1,1) for k in (1.75,1.86)])
        for k in range(20): z0=z+k*.088;hull('Cegla_ruda3',[[*(c+v*i*.243+n*j*.243),z0+e] for i in (-1,1) for j in (-1,1) for e in (0,.012)])
    for a,b in (((81.2,-220.5),(82.0,-222.8)),((76.4,-221.7),(77.1,-224.0))):
        a,b=np.array(a),np.array(b);_o=np.array((76.4,-221.7) if a[0]>80 else (81.2,-220.5));d.skrzydlo(*Z(*a),b-a,_o-a,np.hypot(*(b-a)),zamk=False)
        for h in (.15,.85,1.5): cyl('Metal_ciemny',Z(*a,h),Z(*b,h),.022,5)
        for t in np.linspace(0,1,15): cyl('Metal_ciemny',Z(*(a+(b-a)*t),.15),Z(*(a+(b-a)*t),1.5),.011,4)
        d.stop()
    # --- słupy i przewody
    def beton(p,H,ku):
        mo.postaw(zr,'Slup_lampa',*p,np.array(ku)/np.hypot(*ku),1.,H/8.6);return zr(*p)+H
    def drewno(p,H,m='Deski_ciemne',hak=1):
        mo.postaw(zr,'Slup_drewniany',*p,(.6,.8),1.,H/8.2);return zr(*p)+H
    zL=beton(L_,8.6,(.75,-.66));zA=beton(A_,8.2,(.35,-.94));zP=drewno(P_,7.6);zS=drewno(PS_,8.2)
    x,y=L_
    for h,s in ((3.9,.0),(4.5,.18)): hull('Metal_ciemny',[[x+.2+a,y+s+b,zr(x,y)+h+c] for a in (-.07,.07) for b in (-.1,.1) for c in (0,.34)])
    def drut(a,za,b,zb,zw=.5,r=.014):
        a,b=np.array(a,float),np.array(b,float);T=np.linspace(0,1,13);E=[[*(a+(b-a)*t),za+(zb-za)*t-4*zw*t*(1-t)] for t in T]
        for u,v in zip(E[:-1],E[1:]): cyl('Czern',u,v,r,4)
    for h in (.2,.55,.9): drut(L_,zL-h,A_,zA-h,.55)
    drut(L_,zL-.35,P_,zP-.15,.3,.018);drut(P_,zP-.3,PS_,zS-.3,.45);drut(L_,zL-.6,PS_,zS-.15,.4);drut(L_,zL-.8,(81.0,-200.6),zr(85,-200)+7.2,.25,.018)
    # --- znaki
    def znak(x,y,h,az,ksz,r=.4,pochyl=(0,0),H=None):
        """az – kierunek, w który patrzy tarcza (stopnie od północy)"""
        a=np.radians(az);n=np.array([np.sin(a),np.cos(a),0]);u=np.array([-n[1],n[0],0]);z=zr(x,y);H=H or h+.35;T=np.array([pochyl[0],pochyl[1],0]);B=np.array([x,y,z]);cyl('Metal_jasny',B-[0,0,.4],B+[0,0,H]+T*H,.03,8)
        c=B+[0,0,h]+T*h+n*.045;F=lambda P,k,m:hull(m,[c+u*i+np.array([0,0,j])+n*e for i,j in P for e in (k,k+.012)]);K=lambda R,nn=28,o=0:[(R*np.cos(t+o),R*np.sin(t+o)) for t in np.linspace(0,2*np.pi,nn+1)[:-1]]
        if ksz=='lustro':
            F(K(r),-.06,'Trafo_szary');F(K(r),0,'Znak_bialy')
            for t in np.linspace(0,2*np.pi,25)[:-1]:
                if int(round(t/(2*np.pi)*24))%2==0: F([(R*np.cos(t+o),R*np.sin(t+o)) for R in (r*.87,r*.99) for o in (-.13,.13)],.006,'Znak_czerwony')
            F(K(r*.86),.012,'Lustro')
        if ksz=='stop': F(K(r,8,np.pi/8),0,'Znak_bialy');F(K(r*.93,8,np.pi/8),.006,'Znak_czerwony');napis('Znak_bialy','STOP',.2,c,u[:2],n[:2],.022)
        if ksz=='kolo': F(K(r),0,'Znak_czerwony');F(K(r*.8),.006,'Znak_bialy')
        if ksz=='uwaga':
            tr=lambda R:[(0,R),(-R*.9,-R*.55),(R*.9,-R*.55)];F(tr(r),0,'Znak_czerwony');F(tr(r*.8),.006,'Znak_zolty');F([(-.035,.2),(.035,.2),(-.02,-.02),(.02,-.02)],.014,'Farba_czarna');F([(a_*.03,-.1+b_*.03) for a_ in (-1,1) for b_ in (-1,1)],.014,'Farba_czarna')
            F([(a_*.36,-.47+b_*.1) for a_ in (-1,1) for b_ in (-1,1)],0,'Znak_zolty');napis('Farba_czarna','PIESI',.11,c+[0,0,-.47],u[:2],n[:2],.016)
        if ksz=='przejscie':
            F([(a_*r,b_*r) for a_ in (-1,1) for b_ in (-1,1)],0,'Znak_niebieski');F([(0,r*.78),(-r*.85,-r*.7),(r*.85,-r*.7)],.006,'Znak_bialy')
            for P in (K(.05,10),): F([(i,j+.1) for i,j in P],.014,'Farba_czarna')
            for a_,b_ in (((0,.05),(0,-.1)),((0,-.1),(-.1,-.24)),((0,-.1),(.1,-.24)),((0,.02),(-.1,-.05)),((0,.02),(.1,-.04))): v=np.array(b_)-a_;v=v/np.hypot(*v);w_=np.array([-v[1],v[0]])*.02;F([tuple(np.array(p)+s*w_) for p in (a_,b_) for s in (-1,1)],.014,'Farba_czarna')
            for i in (-.16,-.05,.06,.17): F([(i-.03,-.27),(i+.03,-.27),(i-.03,-.235),(i+.03,-.235)],.014,'Farba_czarna')
    znak(98.3,-215.4,2.55,318,'lustro',.42,(-.05,.03),2.5);znak(109.6,-217.5,2.35,165,'stop',.42);znak(111.3,-211.0,2.35,258,'uwaga',.42);znak(94.4,-207.35,2.3,70,'przejscie',.34);znak(101.2,-198.75,2.35,185,'kolo',.33)
    # hydrant
    x,y=110.3,-212.7;z=zr(x,y);cyl('Hydrant',[x,y,z-.1],[x,y,z+.75],.075,12);cyl('Hydrant',[x,y,z+.75],[x,y,z+.95],.11,12);cyl('Hydrant',[x,y,z+.95],[x,y,z+1.03],.06,10);cyl('Hydrant',[x-.17,y,z+.84],[x+.17,y,z+.84],.05,10);cyl('Hydrant',[x,y,z+.02],[x,y,z+.08],.12,12)
    # baner na płocie (własny, bez prawdziwej reklamy)
    a,b=np.array([105.0,-198.35]),np.array([107.95,-197.0]);v=(b-a)/np.hypot(*(b-a));n=np.array([v[1],-v[0]]);l=np.hypot(*(b-a));W=lambda s,k,h:[*(a+v*s+n*k),zr(*(a+v*s))+h]
    hull('Baner_bialy',[W(s,k,h) for s in (0,l) for k in (.06,.08) for h in (.55,1.6)]);hull('Baner',[W(s,k,h) for s in (0,l) for k in (.08,.085) for h in (.55,.72)]);hull('Baner',[W(s,k,h) for s in (l*.66,l) for k in (.08,.085) for h in (.6,1.6)])
    for s in (-.06,l+.06): cyl('Deski_ciemne',W(s,.03,-.3),W(s,.03,1.75),.05,6)
    c=W(l*.33,0,1.12);napis('Deski_ciemne','MIEJSCE NA',.15,[c[0],c[1],c[2]+.14],v,n,.09);napis('Deski_ciemne','REKLAMĘ',.2,[c[0],c[1],c[2]-.12],v,n,.09)
    # studzienki, krawężniki wyspy i chodnika
    def kraw(P,s=.9,w_=.13,h=.17):
        Q=linia(P,s)
        for a,b in zip(Q[:-1],Q[1:]):
            v=(b-a)/np.hypot(*(b-a));n=np.array([-v[1],v[0]])*w_;b=b-v*.015;hull('Beton_jasny',[Z(*(p+n*j),k) for p in (a,b) for j in (0,1) for k in (-.2,h)])
    kraw([(105.9,-214.4),(106.9,-212.0),(108.9,-210.35),(111.6,-208.95),(115,-207.3),(118.8,-205.5)]);kraw([(76.5,-211.0),(84,-209.75),(90,-208.5),(94.5,-207.05),(96.6,-205.5),(97.0,-203.4),(96.1,-200.6)])
    x,y=108.4,-212.3
    # wysoka trawa przy płotach i na poboczach
    def trawa(P,N,r,m=('Trawa_kepka','Liscie_jasne'),hs=(.16,.34)):
        Q=linia(P,1.)
        for _ in range(N): i=int(rng.integers(len(Q)));c=Q[i]+rng.normal(0,r,2);leaf(Z(*c,rng.uniform(.08,.22)),rng,rng.uniform(*hs),m[int(rng.random()<.35)],7,.08)
    trawa([(82.5,-219.1),(95,-216.5),(98.8,-217.6)],330,.35);trawa([(99,-218.5),(101.6,-224),(104.5,-230),(108.5,-241)],620,.75);trawa([(102.5,-198.8),(105,-199.0),(112,-195.7)],260,.4);trawa([(94.6,-201),(92.6,-196.2),(90.2,-191),(88.3,-186)],150,.2);trawa([(109.5,-214.5),(113.5,-214.5),(114,-212.8)],420,1.1);trawa([(112.5,-219.8),(113.5,-227)],260,1.1);trawa([(98.8,-196.0),(101.5,-198.6)],130,.3)
    return d.G
