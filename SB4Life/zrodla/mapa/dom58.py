# Dom 58 (Kupiecka 10) według trzech zdjęć; tył (od zachodu) i niska część od południowego zachodu zgadnięte.
import numpy as np, dom62 as d, moduly as mo
from wsp import *
from kup_domy import U,pocz,siatka,skrzydlo,slupek,plaski,w_siatka
U58=U((94.9,-11.2),(93.3,-6.8))
_s=lambda *P:[np.array(U58.l(*p)) for p in P]
DR58=[('Podjazd_58','Pobocze',[tuple(p) for p in _s((98.6,9.2),(95.2,10.2),(91.0,7.6),(88.4,3.4),(92.4,2.4),(94.6,5.2),(97.2,5.8),(99.2,6.0))]),('Dojscie_58','Plac',[(1.2,-3.6),(2.6,-3.6),(3.2,-5.6),(11.4,-5.9),(15.6,-3.6),(15.6,-4.7),(11.6,-7.0),(2.4,-6.8)])]
def deski(a,b,z,h=1.1,m='Deski_58',G=None,wys=0.):
    """balustrada z pionowych desek na dwóch łatach"""
    a,b=np.array(a,float),np.array(b,float);l=np.hypot(*(b-a));v=(b-a)/l;n=np.array([v[1],-v[0]]);k=max(1,round(l/.135));Z=(lambda p:z) if G is None else (lambda p:G(p)[2]+wys)
    for e in (.18,.82): hull('Deski_58b',[[*(p-n*o),Z(p)+h*e+q] for p in (a,b) for o in (.0,.04) for q in (0,.08)])
    for i in range(k): p=a+v*l*(i+.5)/k;hull(m if i%4 else 'Deski_58b',[[*(p+v*x+n*o),Z(p)+q] for x in (-.052,.052) for o in (0,.022) for q in (.03,h+.02*(i%3))])
def kamien(G,p,rng,h=1.25,r=.2):
    """słupek z kamienia polnego z płaską czapką"""
    p=np.array(p,float);g=G(p)[2];hull('Kamien_spoina',[[p[0]+a*r*.94,p[1]+b*r*.94,g+z] for a in (-1,1) for b in (-1,1) for z in (-.4,h)])
    for i in range(int(h/.16)):
        for a,b in ((-1,-.5),(-1,.5),(1,-.5),(1,.5),(-.5,-1),(.5,-1),(-.5,1),(.5,1)): c=np.array([p[0]+a*r*.88,p[1]+b*r*.88,g+.09+i*.16]);hull(['Kamien_58','Kamien_58b','Kamien_jasny'][int(rng.integers(3))],c+rng.uniform(-1,1,(9,3))*[r*.5,r*.5,.075])
    hull('Beton_jasny',[[p[0]+a*(r+.05),p[1]+b*(r+.05),g+h+z] for a in (-1,1) for b in (-1,1) for z in (0,.07)])
def murek(G,a,b,rng,h=.42,kam=True):
    a,b=np.array(a,float),np.array(b,float);l=np.hypot(*(b-a));v=(b-a)/l;n=np.array([-v[1],v[0]]);k=max(1,round(l/1.2))
    for i in range(k):
        p,q=a+v*l*i/k,a+v*l*(i+1)/k;hull('Kamien_spoina' if kam else 'Beton_stary',[G(c+n*e,z) for c in (p,q) for e in (-.11,.11) for z in (-.3,h)])
    if kam:
        for _ in range(int(l*13)): c=np.array(G(a+v*rng.uniform(0,l)+n*rng.choice([-.1,0,.1]),0));c[2]+=rng.uniform(.06,h+.02);hull(['Kamien_58','Kamien_58b','Kamien_jasny'][int(rng.integers(3))],c+rng.uniform(-1,1,(9,3))*[.13,.13,.07])
def d58(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(58);T='Tynk_58';zb=-1.6;L,D=9.33,9.0;H=6.9;d.FR=d.PAR='PCV_biale';YS=7.66
    # ściana od Kupieckiej
    w((0,0),(1,0),L,H,zb,[(1.8,1.45,1.4,1.45,'okno'),(3.15,1.75,.55,1.1,'okno1'),(4.1,.62,.95,2.1,'drzwi'),(1.8,4.3,1.35,1.35,'okno'),(5.5,3.62,1.6,2.0,'balkon'),(1.9,6.12,1.05,.42,'okno1'),(7.3,6.12,1.05,.42,'okno1')],T)
    bx('Drzwi_58',3.62,4.58,-.02,.07,.6,2.74)
    for x0,x1,z0,z1 in ((2.5,2.58,1.4,2.95),(3.42,3.49,1.7,2.9),(2.82,2.88,1.7,2.9)): hull('Cegla_ruda',[[x,y,z] for x in (x0,x1) for y in (-.006,0) for z in (z0,z1)])
    for x in (1.9,7.3): bx('Szyba_mleczna',x-.5,x+.5,.02,.05,6.13,6.53);[bx('Deski_58',x-.52+i*.26,x-.49+i*.26,-.01,.05,6.12,6.54) for i in range(5)]
    for x,z,a,b in ((3.5,4.9,.28,.75),(4.5,6.0,1.0,.07),(6.6,5.6,.5,.1),(.9,3.4,.5,.2),(2.9,3.3,.4,.16)): hull('Tynk_58b',[[x+a*np.cos(t)*(1+.12*np.sin(3*t)),-e,z+b*np.sin(t)*(1+.1*np.cos(2*t))] for t in np.linspace(0,6.28,23)[:-1] for e in (.002,.005)])
    # południe: balkon i schody przy zachodnim końcu
    w((0,YS),(0,-1),YS,H,zb,[(1.1,1.0,.95,2.05,'drzwi'),(2.7,1.45,1.2,1.35,'okno'),(6.0,1.45,1.35,1.45,'okno'),(2.5,3.6,.95,2.05,'balkon'),(6.0,4.3,1.35,1.35,'okno'),(2.3,6.12,1.0,.42,'okno1'),(6.0,6.12,1.0,.42,'okno1'),(6.0,-.15,.8,.45,'okno1')],T)
    w((L,D),(-1,0),5.73,H,zb,[(1.8,1.45,1.3,1.4,'okno'),(1.8,4.3,1.3,1.35,'okno'),(4.2,4.3,1.3,1.35,'okno')],T);w((3.6,D),(0,-1),D-YS,H,zb,[],T);w((3.6,YS),(-1,0),3.6,H,2.6,[(1.8,4.3,1.3,1.35,'okno')],T);w((L,0),(0,1),.85,H,zb,[],T);w((L,8.1),(0,1),D-8.1,H,zb,[],T);bx(T,L-.3,L,.8,8.2,6.0,H)
    for z,y0,y1 in ((3.55,3.9,6.6),(.95,4.6,7.5)):
        bx('Beton_stary',-1.15,0,y0,y1,z-.14,z);R=[(0,y0),(-1.12,y0),(-1.12,y1),(0,y1)]
        for a,b in zip(R[:-1],R[1:]):
            a,b=np.array(a),np.array(b);n=max(2,round(np.hypot(*(b-a))/.16))
            for e in (.1,.95): cyl('Metal_ciemny',[*a,z+e],[*b,z+e],.016,5)
            if z>2 or a[1]!=y0 or b[1]!=y0: [cyl('Metal_ciemny',[*(a+(b-a)*i/n),z],[*(a+(b-a)*i/n),z+.95],.008,4) for i in range(n+1)]
    for y in (4.0,6.5): cyl('Metal_ciemny',[-1.1,y,-.8],[-1.1,y,3.42],.035,6)
    for i in range(6): bx('Beton_stary',-1.1,-.05,4.6-.3*(i+1),4.6-.3*i,zb,.95-.17*(i+1))
    # dobudówka z tarasem; ukośny róg płyty
    x0,x1,y0=4.74,8.98,-2.5;hull('Tynk_58c',[[x,y,z] for x in (x0,x0+.02) for y in (y0,0) for z in (zb,3.35)]);w((x0,y0),(1,0),x1-x0,3.35,zb,[(2.0,1.05,1.6,1.85,'okno')],'Tynk_58c');w((x1,y0),(0,1),-y0,3.35,zb,[(1.2,1.4,.9,1.1,'okno1')],'Tynk_58c');bx('Skrzynka_jasna',8.0,8.6,y0-.2,y0,2.55,2.9)
    P=[(2.75,0),(2.75,-.95),(4.6,-2.75),(9.2,-2.75),(9.2,0)];hull('Beton_jasny',[[*p,z] for p in P for z in (3.35,3.58)]);hull('Beton_stary',[[p[0],p[1],z] for p in P for z in (3.34,3.36)])
    for a,b in zip(P[:-1],P[1:]): deski(a,b,3.58,1.12)
    cyl('Metal_ciemny',[9.1,-2.65,3.35],[10.9,-3.2,G((10.9,-3.2))[2]],.06,7)
    # schody do wejścia, biała poręcz
    bx('Beton_stary',3.3,4.72,-1.25,0,zb,.6)
    for i in range(5): bx('Beton_stary',3.3-.3*(i+1),3.3-.3*i,-1.25,0,zb,.6-.17*(i+1))
    for a,b in (((4.7,-1.22,1.5),(3.3,-1.22,1.5)),((3.3,-1.22,1.5),(1.75,-1.22,.62)),((4.7,-1.22,.7),(3.3,-1.22,.7)),((3.3,-1.22,.7),(1.75,-1.22,-.18))): cyl('PCV_biale',a,b,.02,6)
    for i in range(17): x=4.7-i*.184;k=0 if x>3.3 else (3.3-x)*.568;cyl('PCV_biale',[x,-1.22,.7-k],[x,-1.22,1.5-k],.011,5)
    # dobudówka z pustaków od północy
    B='Bloczki';X1=12.7;Y0,Y1=.8,8.12;HN=6.25;w((L,Y0),(1,0),X1-L,HN,zb,[(.62,.35,1.0,2.15,'drzwi'),(.55,4.35,.75,1.3,'okno1'),(2.15,3.35,.95,2.15,'okno1')],B);bx('Czern',L+.12,L+1.12,Y0+.0,Y0+.06,.35,2.5)
    w((X1,Y0),(0,1),Y1-Y0,HN,zb,[(5.1,-.95,.75,.65,'okno1')],B);w((X1,Y1),(-1,0),X1-L,HN,zb,[(1.6,3.9,1.2,1.3,'okno')],B)
    for a in ((L,X1+.015,Y0-.015,Y0),(X1,X1+.015,Y0,Y1)): bx('Beton_stary',*a,zb,-.15);bx('Beton_jasny',*a,2.95,3.12)
    hull('Cegla_ruda',[[L+x,Y0-.012,z] for x in (1.62,2.68) for z in (5.5,5.62)]+[[L+x,Y0,z] for x in (1.62,2.68) for z in (5.5,5.62)]);hull('Tynk_58b',[[X1+e,y,z] for e in (0,.012) for y in (4.6,6.0) for z in (1.0,2.9)])
    plaski((L-.05,X1+.35,Y0-.35,Y1+.35),lambda x,y:HN+.02-.03*(y-Y0),'Papa',.14,'Metal');deska((L,Y0-.36,HN+.16),(X1+.36,Y0-.36,HN+.16),'Dach_red79',.15,.03);cyl('Metal',[X1+.2,Y1+.2,HN-.2],[X1+.08,Y1-.1,HN-.6],.05,7);cyl('Metal',[X1+.08,Y1-.1,HN-.6],[X1+.08,Y1-.1,-1.0],.05,7);cyl('Metal_ciemny',[X1+.05,Y1-.2,.9],[X1+1.9,Y1+.2,G((X1+1.9,Y1+.2))[2]],.05,6)
    bx('Beton_stary',L+.05,L+1.7,-.45,Y0,zb,.33)
    for i in range(6): bx('Plyta',L+1.7+.3*i,L+2.0+.3*i,-.45,Y0,zb,.33-.17*(i+1))
    # niska część od południowego zachodu z drewnianym gankiem
    xa,xb,ya,yb=-1.78,3.62,7.67,15.85;w((xb,yb),(-1,0),xb-xa,2.7,zb,[(2.6,1.0,1.3,1.1,'okno')],T);w((xa,yb),(0,-1),yb-ya,2.7,zb,[(3.0,.95,1.2,1.1,'okno'),(6.6,.25,.95,2.05,'drzwi')],T);w((xb,D),(0,1),yb-D,2.7,zb,[(3.2,1.0,1.1,1.1,'okno')],T);w((xa,ya),(1,0),-xa,2.7,zb,[],'Tynk_58c');bx('Drewno_rude',xa-.03,xa+.03,8.77,9.73,.25,2.3)
    f=lambda x,y:2.72+.16*(x-xa);hull('Papa',[[x,y,f(x,y)+h] for x in (xa-.45,xb+.2) for y in (ya-.0,yb+.4) for h in (0,.13)]);hull('Papa',[[x,y,f(x,y)+h] for x in (xa-.45,-.02) for y in (ya-.45,ya) for h in (0,.13)]);[deska((*p,f(*p)+.12),(*r,f(*r)+.12),'Drewno_ciemne',.2) for p,r in (((xa-.45,ya-.45),(xa-.45,yb+.4)),((xa-.45,yb+.4),(xb+.2,yb+.4)),((xb+.2,D),(xb+.2,yb+.4)),((xa-.45,ya-.45),(-.02,ya-.45)))]
    for i in range(3): bx('Plyta',xa-.35*(3-i),xa,8.4,10.1,zb,-.3+.17*i+.02)
    # dach czterospadowy, kominy
    o=.6;z0=H+.02;zk=H+1.05;X=(-o,L+o);Y=(-o,D+o);r=(L+2*o)/2;c=L/2;ym=(Y[0]+Y[1])/2
    for Q,fz,g in (([(X[0],Y[0]),(X[1],Y[0]),(c,ym)],lambda x,y:z0+(y-Y[0])/(ym-Y[0])*(zk-z0),(0,1)),([(X[1],Y[0]),(X[1],Y[1]),(c,ym)],lambda x,y:z0+(X[1]-x)/r*(zk-z0),(-1,0)),([(X[1],Y[1]),(X[0],Y[1]),(c,ym)],lambda x,y:z0+(Y[1]-y)/(ym-Y[0])*(zk-z0),(0,-1)),([(X[0],Y[1]),(X[0],Y[0]),(c,ym)],lambda x,y:z0+(x-X[0])/r*(zk-z0),(1,0))): gont(Q,fz,('Dach_58','Dach_58b'),g,.5,.012,'Podbitka_58',.1)
    K=[(X[0],Y[0]),(X[1],Y[0]),(X[1],Y[1]),(X[0],Y[1])]
    for a,b in zip(K,K[1:]+K[:1]): deska((*a,z0-.02),(*b,z0-.02),'Drewno_58',.16);a_,b_=np.array(a)*1.,np.array(b)*1.;n=np.array([(b_-a_)[1],-(b_-a_)[0]])/np.hypot(*(b_-a_))*.07;cyl('Metal',[*(a_+n),z0],[*(b_+n),z0],.07,8);listwa((*a,z0+.02),(c,ym,zk+.02),'Dach_58b',.07)
    cyl('Cegla_ruda',[-.12,-.12,z0-.3],[-.12,-.12,-.2],.055,8)
    for x,y,s in ((1.9,3.4,1),(7.4,2.6,1),(2.2,6.4,0)):
        bx('Cegla_ruda' if s else 'Beton_stary',x,x+.75,y,y+.5,H+.3,H+1.65);bx('Beton_stary',x-.06,x+.81,y-.06,y+.56,H+1.65,H+1.73)
        for i in range(2): cyl('Metal',[x+.2+i*.35,y+.25,H+1.73],[x+.2+i*.35,y+.25,H+2.1+.15*i],.07,7)
    cyl('Metal',[6.9,3.2,H+.6],[6.9,3.2,H+2.6],.018,5);[cyl('Metal',[6.6,3.2,H+2.0+i*.13],[7.2,3.2,H+2.0+i*.13],.007,4) for i in range(4)]
    # ogrodzenie od Kupieckiej: brama i furtka w zardzewiałych ramach, deski na murku, dalej kamienne słupki
    A,B_,F0,F1=_s((95.35,9.7),(96.6,6.36),(96.95,5.43),(97.35,4.36));v=(B_-A)/np.hypot(*(B_-A));n=np.array([-v[1],v[0]]);n=n if n@(np.array([6,4])-A)>0 else -n;m='Brama_16'
    for p in (A,B_,F0,F1): slupek(G,p,m,1.5,.045)
    l=np.hypot(*(B_-A))/2-.06;skrzydlo(G,A+v*.05,v,n,l,w_siatka,m,1.35,.08);skrzydlo(G,B_-v*.05,n+.25*v,-v,l,w_siatka,m,1.35,.08);skrzydlo(G,F0+v*.05,n+.3*v,v,np.hypot(*(F1-F0))-.1,w_siatka,m,1.4,.08);siatka(G,[B_,F0],h=1.3)
    g=G(F1)[2];hull('Skrzynka_cz',[[*(F1-v*.02-n*o+v*e),g+z] for o in (.05,.16) for e in (-.13,.13) for z in (1.05,1.42)])
    p0,p1,p2,p3=_s((97.45,4.1),(99.5,-1.4),(104.1,-12.8),(90.2,-18.05));murek(G,p0,p1,rng,.3,False);deski(p0,p1,0,.95,'Deski_58',G,.3)
    N=5;Q=[p1+(p2-p1)*i/(N-1) for i in range(N)]
    for p in Q: kamien(G,p,rng)
    for a,b in zip(Q[:-1],Q[1:]): murek(G,a,b,rng,.38,False)
    murek(G,p2,p3,rng,.42)
    for i in range(130): t=rng.random();leaf(G(p2+(p3-p2)*t+np.array([.75,0])*0+np.array([.6*(p1-p2)[0]/np.hypot(*(p1-p2)),.6*(p1-p2)[1]/np.hypot(*(p1-p2))])+rng.normal(0,.16,2),rng.uniform(.05,.6)),rng,rng.uniform(.14,.3),['Liscie_jasne','Liscie_dom'][i%2],6,.05)
    g=G(p2)[2];hull('Znak_czerwony',[[p2[0]+a,p2[1]+b,g+z] for a in (-.24,.24) for b in (-.24,.24) for z in (1.1,1.2)])
    d.FR=d.PAR='Drewno_ciemne';return d.G
_r=np.random.default_rng(580);_t=lambda M_,x,y,h,w,o:(M_,float(x),float(y),float(h),float(w),o,'058','Dom 58')
DRZ=[_t('Plantation pine',99.2,-12.0,6.0,3.2,'Świerk pospolity'),_t('Juniper',100.4,-8.4,3.2,5.0,'Kosodrzewina'),_t('Juniper',101.6,-11.0,2.0,3.4,'Jałowiec płożący'),_t('Plantation pine',99.6,-4.6,7.4,3.8,'Świerk pospolity'),_t('Plantation pine',98.0,-1.6,6.4,3.4,'Świerk pospolity'),_t('Plantation pine',96.6,1.6,5.4,2.8,'Świerk pospolity'),_t('Willow' if False else 'Hazel',96.4,4.0,4.6,3.6,'Wierzba mandżurska'),_t('Bush',94.0,2.4,1.7,1.8,'Krzew liściasty'),_t('Walnut',80.5,6.5,9.0,8.5,'Orzech włoski'),_t('Walnut',74.5,3.0,8.0,7.5,'Orzech włoski'),_t('Fruit tree',86.5,14.0,4.6,4.8,'Czereśnia'),_t('Plantation pine',93.6,-19.4,7.6,3.8,'Świerk pospolity')]
