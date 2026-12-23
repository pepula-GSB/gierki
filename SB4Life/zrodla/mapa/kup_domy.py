# Domy przy Kupieckiej: 17, 70, 67, 66, 64, działka po 26 i 136 oraz „rondo” (trawiasta wysepka). Według zdjęć; ściany niewidoczne na zdjęciach zgadnięte.
import numpy as np, dom62 as d, moduly as mo
from wsp import *
class U:
    """układ domu: x wzdłuż ściany (patrząc z zewnątrz w prawo), y w głąb"""
    def __init__(s,B,E): s.B,s.ex,s.ey=rama(B,(E[0]-B[0],E[1]-B[1]))
    def W(s,x,y): return s.B+s.ex*x+s.ey*y
    def l(s,X,Y): p=np.array([X,Y],float)-s.B;return np.array([p@s.ex,p@s.ey])
U17=U((180.3,-103.9),(183.6,-112.5));U70=U((151.3,-123.8),(146.6,-114.8));U67=U((137.0,-100.1),(133.3,-91.9));U66=U((131.7,-69.9),(116.5,-33.4));U64=U((101.4,-36.9),(97.9,-28.3));SW=U((0,0),(1,0))
def pocz(zr):
    d.G={};return d.wall,d.bx,d.quad,d.cyl,(lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h])
def siatka(G,P,m='Metal_ciemny',h=1.3):
    for a,b in zip(P[:-1],P[1:]):
        a,b=np.array(a,float),np.array(b,float);k=max(1,round(np.hypot(*(b-a))/2.6))
        for i in range(k): p,s=a+(b-a)*i/k,a+(b-a)*(i+1)/k;d.quad('Siatka',G(p,.05),G(s,.05),G(s,h),G(p,h))
def skrzydlo(G,p,kier,zam,w,wz,m='Brama_17',h=1.45,dol=.4,zamk=True):
    """skrzydło bramy: zawias p, kierunek narysowany i drugi, wypełnienie wz(F,w,dol,h)"""
    p=np.array(p,float);v=np.array(kier,float)/np.hypot(*kier);n=np.array([-v[1],v[0]]);g=G(p);d.skrzydlo(*g,tuple(v*w),tuple(zam),w,zamk=zamk);F=lambda a,z,k=0.:[*(p+v*a+n*k),g[2]+z]
    for z in (.08,dol,h): hull(m,[F(a,z+e,k) for a in (0,w) for e in (-.022,.022) for k in (-.018,.018)])
    for a in (.025,w-.025): hull(m,[F(a+e,z,k) for e in (-.025,.025) for z in (.06,h+.02) for k in (-.02,.02)])
    if dol>.15: hull(m,[F(a,z,k) for a in (.03,w-.03) for z in (.1,dol) for k in (-.006,.006)])
    wz(F,w,dol,h);d.stop()
def w_siatka(F,w,dol,h): d.siatka_brama(F(.04,dol+.02),F(w-.04,dol+.02),F(w-.04,h-.02),F(.04,h-.02));[d.cyl('Brama_67',F(w*t,dol),F(w*t,h),.015,5) for t in (.33,.62)]
def w_zolte(F,w,dol,h):
    """żółte pręty z pętlami"""
    k=max(4,round(w/.17))
    for i in range(1,k):
        a=w*i/k;c=i%4;t=h-.03 if c in (0,2) else h-.25-.12*(c==3);d.cyl('Zolta_17',F(a,dol+.02+.1*(c==2)),F(a,t),.011,5)
        if c==1 and i+1<k: d.cyl('Zolta_17',F(a,h-.25),F(a+w/k*.9,h-.25),.011,5)
    for z in (dol+.12,h-.1): d.cyl('Zolta_17',F(.04,z),F(w-.04,z),.009,5)
def w_romby(F,w,dol,h):
    m='Brama_26'
    for a in np.arange(.08,w-.02,.11): hull(m,[F(a+x,h+.05+z) for x,z in ((-.05,0),(.05,0),(0,.055),(0,-.055))]+[F(a,h+.05,.006),F(a,h+.05,-.006)])
    n=max(1,round(w/1.2))
    for i in range(n):
        a0,a1=w*i/n+.07,w*(i+1)/n-.07;c=(a0+a1)/2;z0,z1=dol+.08,h-.06;zc=(z0+z1)/2
        for p,q in (((a0,z0),(a1,z1)),((a0,z1),(a1,z0)),((c,z0),(c,z1)),((a0,zc),(a1,zc)),((a0,z0),(a0,z1)),((a1,z0),(a1,z1)),((a0,z1),(a1,z1)),((a0,z0),(a1,z0))): d.cyl(m,F(*p),F(*q),.007,4)
        for x,z,r in ((c,zc,.09),(c-.2,zc,.06),(c+.2,zc,.06),(c,zc+.26,.06),(c,zc-.26,.06)): hull(m,[F(x+e*r,z+f*r,k) for e,f in ((-1,0),(1,0),(0,1.15),(0,-1.15)) for k in (-.008,.008)])
        if i: d.cyl(m,F(w*i/n,dol),F(w*i/n,h),.02,5)
def slupek(G,p,m,h=1.65,r=.05): g=G(p);d.bx(m,g[0]-r,g[0]+r,g[1]-r,g[1]+r,g[2]-.4,g[2]+h)
def balk(x0,x1,y0,z,m='Metal_brazowy',d1=None,h=1.0,boki=(1,1)):
    """balkon: płyta od ściany (y=0) do y0<0 i balustrada z prętów"""
    d.bx('Beton_stary',x0,x1,y0,0,z-.16,z);d.bx('Obrobka_17',x0-.04,x1+.04,y0-.05,y0,z-.14,z+.03)
    S=[((x0,y0),(x1,y0))]+([((x0,0),(x0,y0))] if boki[0] else [])+([((x1,y0),(x1,0))] if boki[1] else [])
    for a,b in S:
        a,b=np.array(a),np.array(b);l=np.hypot(*(b-a));k=max(2,round(l/.12))
        for t in (.08,h): d.cyl(m,[*a,z+t],[*b,z+t],.018,5)
        for i in range(k+1): p=a+(b-a)*i/k;d.cyl(m,[*p,z+.08],[*p,z+h],.009,4)
        if d1:
            for i in range(0,k-1,5): p,r=a+(b-a)*(i+.3)/k,a+(b-a)*(i+2)/k;[d.cyl(d1,[*p,z+.35+e],[*r,z+.6+e],.012,4) for e in (0,.12)]
def plaski(P,z,m='Papa',g=.16,ob='Obrobka_17',k=.06):
    """płaski dach: P prostokąt (x0,x1,y0,y1), z(x,y) spód"""
    x0,x1,y0,y1=P;C=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)];hull(m,[[x,y,z(x,y)+h] for x,y in C for h in (0,g)])
    for a,b in zip(C,C[1:]+C[:1]): deska((*a,z(*a)+g),(*b,z(*b)+g),ob,g+.06,k/2)
# ---------------------------------------------------------------- 17
DR17=[('Plac_17z','Pobocze',[(-5.8,-14),(1.0,-13.6),(1.2,-8.5),(2.4,-4),(2.6,0),(-4,0),(-6.5,-4)]),('Plac_17k','Kostka',[(1.7,-11.2),(6.0,-11.2),(6.6,-5),(7.6,-.2),(4.7,-.2),(3.4,-5)]),('Plac_17s','Plac',[(6.4,-11.2),(7.4,-11.2),(8.9,-5.5),(10.6,-.5),(10.8,7),(9.8,7),(9.6,-.2),(8.0,-5)])]
def d17(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(17);T='Tynk_17';zb=-1.4;L,D=9.21,8.1;H=8.05;d.FR=d.PAR='PCV_biale'
    Oz=[(3.0,2.75,1.35,1.4,'okno'),(3.0,5.75,1.35,1.55,'okno'),(5.05,2.05,.85,2.15,'balkon'),(6.6,2.75,2.0,1.45,'okno'),(5.05,5.05,.85,2.3,'balkon'),(6.65,5.75,2.1,1.6,'okno')]
    w((0,0),(1,0),L,H,zb,Oz,T);bx('Tynk_17b',4.0,8.95,-.012,0,1.95,H)                       # ciemniejsze zacieki przy balkonach są pod oknami, więc tylko tło
    d.G['Tynk_17b'].pop()
    for _ in range(26):
        x,z=rng.uniform(.5,8.8),rng.uniform(1.8,7.6);a,b=rng.uniform(.15,.4),rng.uniform(.2,.6);t=np.linspace(0,6.28,23)[:-1];o_=rng.uniform(0,6,3);R=1+.13*np.sin(2*t+o_[0])+.09*np.sin(3*t+o_[1])
        if all(not(abs(x-o[0])<o[2]/2+a+.12 and o[1]-b-.1<z<o[1]+o[3]+b+.1) for o in Oz): hull('Tynk_17b',[[x+a*r*np.cos(q_),-e,z+b*r*np.sin(q_)] for e in (.002,.005) for r,q_ in zip(R,t)])
    w((L,0),(0,1),D,H,zb,[(2.2,2.75,1.35,1.4,'okno'),(2.2,5.75,1.35,1.5,'okno'),(5.6,2.75,1.35,1.4,'okno'),(5.6,5.75,1.35,1.5,'okno')],T);w((L,D),(-1,0),L,H,zb,[(2,2.75,1.35,1.4,'okno'),(2,5.75,1.35,1.5,'okno'),(6.5,2.75,1.35,1.4,'okno'),(6.5,5.75,1.35,1.5,'okno')],T);w((0,D),(0,-1),D,H,zb,[(3.5,5.75,1.1,1.4,'okno')],T)
    bx('Beton_stary',-.03,3.9,-.03,0,zb,1.45);bx('Beton_stary',3.9,L+.03,-.03,0,zb,.1);bx('Beton_stary',L,L+.03,0,D,zb,1.45);bx('Beton_stary',-.03,0,0,D,zb,1.45)
    c=loc=U17.l(191.6,-103.0);bx(T,-2.4,0,c[1]-2.2,c[1]+1.6,zb,6.9);bx('Papa',-2.7,.1,c[1]-2.5,c[1]+1.9,6.9,7.08)              # klatka schodowa od północy
    balk(3.95,8.95,-1.2,1.95,d1='Zolta_17');balk(3.95,8.95,-1.2,4.95,d1='Zolta_17');hull('Beton_stary',[[x,y,z] for x in (3.95,8.95) for y,z in ((-1.2,4.79),(0,4.79),(0,4.6))])
    # garaż pod domem z murkami, wrota drewniane
    bx('Czern',4.75,7.35,-.05,0,-.3,1.72)
    for a,b in ((4.8,6.04),(6.07,7.3)):
        bx('Deski_17',a,b,-.1,-.05,-.3,1.7)
        for x in np.arange(a+.1,b,.12): bx('Deski_ciemne',x-.006,x+.006,-.106,-.05,-.3,1.7)
    for x in (4.45,7.4): hull('Beton_mur',[[x+a,y,z] for a in (0,.24) for y,z in ((0,-1),(0,1.35),(-2.6,-1),(-2.6,.35),(-1.0,1.2))])
    for x,y,mt,n in ((3.7,-.9,'Kwiat_lilia',110),(8.4,-1.0,'Liscie_jasne',110)):
        g=zr(x,y)
        for _ in range(n): leaf([x+rng.normal(0,.28),y+rng.normal(0,.28),g+abs(rng.normal(.35,.28))],rng,rng.uniform(.14,.34),[mt,'Liscie_jasne','Liscie_dom'][int(rng.choice(3,p=[.25,.45,.3]))],7,.05)
    for x in np.arange(4.6,8.2,.62): bx('Kubel_braz',x,x+.5,-1.14,-.96,2.0,2.14);[leaf([x+rng.uniform(0,.5),-1.05,2.2+rng.uniform(0,.1)],rng,.13,['Liscie_dom','Kwiat_petunia'][int(rng.random()<.35)],5,.05) for _ in range(7)]
    bx('Tabliczka',4.0,4.25,-.2,-.02,3.1,3.35)
    plaski((-.55,L+.55,-.6,D+.6),lambda x,y:H-.03*y+.06)
    for x in (3.4,5.2): cyl('Metal',[x,4,H],[x,4,H+1.1],.02,5);[cyl('Metal',[x-.16,4,H+.5+i*.12],[x+.16,4,H+.5+i*.12],.007,4) for i in range(5)]
    bx('Klinkier_ciemny',4.4,5.0,4.6,5.2,H-.1,H+.7)
    # blaszany garaż z boku
    X0,X1,Y0,Y1=-3.75,-.12,-.75,5.2;z=lambda x:float(np.interp(x,[X0-.35,-1.35,.45],[2.45,2.98,2.5]))
    for a,b in (((X0,Y1),(X0,Y0)),((X0,Y0),(-2.75,Y0)),((-.45,Y0),(X1,Y0)),((X1,Y0),(X1,Y1)),((X1,Y1),(X0,Y1))):
        a,b=np.array(a),np.array(b);l=np.hypot(*(b-a));v=(b-a)/l;n=np.array([v[1],-v[0]]);k=max(1,round(l/.2))
        for i in range(k):
            p,r=a+v*l*i/k,a+v*l*(i+1)/k;m_=(p+r)/2+n*.03;[d.quad('Blacha_17',*s) for s in (([*p,zb],[*m_,zb],[*m_,z(m_[0])],[*p,z(p[0])]),([*m_,zb],[*r,zb],[*r,z(r[0])],[*m_,z(m_[0])]))]
    bx('Blacha_17',-2.75,-.45,Y0,Y0+.06,2.25,2.9);bx('Brama_17r',-2.75,-.45,Y0+.03,Y0+.08,-.2,2.25);[bx('Brama_17',-2.75,-.45,Y0+.022,Y0+.05,h,h+.02) for h in np.arange(-.1,2.2,.12)];[bx('Obw_17',x-.04,x+.04,Y0-.04,Y0+.05,zb,2.3) for x in (-2.78,-.42)]
    for x0,x1 in ((X0-.35,-1.35),(-1.35,.45)): hull('Papa',[[x,y,z(x)+h] for x in (x0,x1) for y in (Y0-.4,Y1+.3) for h in (0,.06)]);deska((x0,Y0-.4,z(x0)+.05),(x1,Y0-.4,z(x1)+.05),'Obw_17',.2,.03)
    for x in (X0-.35,.45): deska((x,Y0-.4,z(x)+.04),(x,Y1+.3,z(x)+.04),'Obw_17',.14)
    for a,b in (((.45,Y0-.42,2.45),(-.02,Y0-.42,2.1)),((-.02,Y0-.42,2.1),(-.02,Y0-.1,1.9)),((-.02,Y0-.1,1.9),(-.02,Y0-.1,-.2))): cyl('Obw_17',a,b,.05,8)
    # opał i płyty przy płocie, płot z desek, bramy
    g=zr(-6.4,-3.5)
    for _ in range(150): a,r=rng.uniform(0,6.28),rng.uniform(0,1)**.7;hull('Wegiel',np.array([-6.5+1.5*r*np.cos(a),-3.6+1.1*r*np.sin(a),g+.75*(1-r)])+rng.normal(0,.1,(7,3)))
    for i,(x,y,m) in enumerate(((-5.9,-4.95,'Deska_biala'),(-4.75,-4.8,'Deska_biala'),(-6.9,-5.1,'Deski_siwe'))): hull(m,[[x+a,y+e,g+h] for a in (0,1.05) for e,h in ((0,-.1),(.05,-.1),(.22,.95),(.27,.95))])
    for i in range(34): x=-8.3+i*0.0;y=-11+i*.42;p=G((x+.05*np.sin(i),y));hull('Deski_siwe' if i%3 else 'Deski_siwe2',[[p[0]+e,p[1]+a,p[2]+h] for e in (0,.025) for a in (0,.36) for h in (-.1,1.25+.08*np.sin(i*2.1))])
    Y=-11.6
    for x in (1.35,6.05,7.35): slupek(G,(x,Y),'Brama_17',1.6,.055)
    skrzydlo(G,(1.42,Y),(1,0),(0,2.25),2.27,w_zolte);skrzydlo(G,(5.98,Y),(-1,0),(0,2.25),2.27,w_zolte);skrzydlo(G,(7.28,Y),(-1,0),(0,1.15),1.15,w_zolte)
    p=G((6.9,Y));bx('Drzwi_rdzawe',6.55,6.85,Y-.12,Y-.05,p[2]+1.0,p[2]+1.38);cyl('Zolta_17',[6.92,Y-.1,p[2]+1.3],[7.3,Y-.1,p[2]+1.3],.07,10);napis('Zolta_17','21',.16,(6.7,Y-.12,p[2]+1.25),(1,0),(0,-1),.006)
    slupek(G,(-4.4,-13.2),'Metal_brazowy',1.6);skrzydlo(G,(-4.4,-13.2),(-.9,2.4),(5.4,1.4),2.6,w_siatka,'Metal_brazowy',1.4,.1,False)
    siatka(G,[(7.4,Y),(20,Y+.6)]);siatka(G,[(-4.6,-13.4),(-8.2,-11.2)])
    bx('Beton_stary',1.2,7.5,Y-.12,Y+.12,zr(4,Y)-.4,zr(4,Y)+.04)
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- 70
DR70=[('Podjazd_70','Pobocze',[(3.8,-19.4),(8.4,-19.4),(5.4,-12.5),(.6,-6.5),(-2.2,-2),(-2.8,6),(-6.2,6.5),(-5.6,-3),(-1.8,-9),(2.6,-15)]),('Chodnik_70','Plac',[(9.3,-18.6),(10.3,-18.4),(13.4,-6),(13.6,3.6),(12.7,3.6),(12.4,-5.6)])]
def d70(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(70);T='Tynk_70';zb=-1.2;L,D=10.15,9.6;H=6.15;d.FR=d.PAR='PCV_biale'
    O=[(2.35,1.25,1.75,1.35,'okno'),(6.85,1.25,1.25,1.35,'okno'),(2.35,4.05,1.75,1.4,'okno'),(6.85,4.05,1.25,1.4,'okno')]
    w((0,0),(1,0),L,H,zb,O,T);w((L,0),(0,1),D,H,zb,[(2.0,4.05,1.0,1.3,'okno1')],T);w((L,D),(-1,0),L,H,zb,[(2.0,1.25,1.4,1.35,'okno'),(2.0,4.05,1.4,1.4,'okno')],T);w((0,D),(0,-1),D,H,zb,[(2.4,1.25,1.5,1.35,'okno'),(2.4,4.05,1.5,1.4,'okno'),(6.8,1.25,1.5,1.35,'okno'),(6.8,4.05,1.5,1.4,'okno')],T)
    bx('Tynk_70b',-.025,L+.025,-.025,0,zb,.35);plaski((-.45,L+.5,-.55,D+.5),lambda x,y:H+.012*x+.02,'Papa',.17,'Okap_70')
    # część z wejściem, cofnięta; piętro lekko wysunięte
    y0,y1,x1=4.07,8.05,12.72;w((L,y0),(1,0),x1-L,3.35,zb,[(.62,.12,.95,2.1,'drzwi')],'Tynk_70c');bx('Drzwi_70',L+.17,L+1.07,y0-.02,y0+.06,.12,2.2);w((x1,y0),(0,1),y1-y0,3.35,zb,[],'Tynk_70c');w((x1,y1),(-1,0),x1-L,5.5,zb,[],T)
    w((L,y0-.28),(1,0),x1+.25-L,5.5,3.35,[(.95,4.05,1.35,1.2,'okno')],T);w((x1+.25,y0-.28),(0,1),y1-y0+.28,5.5,3.35,[(2.1,4.05,1.3,1.2,'okno')],T);bx('Okap_70',L,x1+.28,y0-.31,y1,3.27,3.36);plaski((L-.02,x1+.75,y0-.75,y1+.4),lambda x,y:5.5-.02*(x-L),'Papa',.15,'Okap_70')
    for i in range(3): bx('Plyta',L+.05,L+1.4,y0-.3*(3-i),y0,zb,.0+i*.05)
    w((6.0,D),(0,1),1.0,H,zb,[],T);bx(T,4.0,8.2,D,D+2.7,zb,3.2);plaski((3.7,8.5,D,D+3.0),lambda x,y:3.2,'Papa',.14,'Okap_70')
    cyl('Okap_70',[.12,-.5,H+.02],[.12,-.07,H-.45],.05,8);cyl('Okap_70',[.12,-.07,H-.45],[.12,-.07,0],.05,8);cyl('Okap_70',[x1+.7,y0-.7,5.45],[x1+.3,y0-.25,5.0],.045,8)
    c=np.array([4.6,2.0,H+.75]);n=np.array([-.2,-.95,.25]);n/=np.linalg.norm(n);uu=np.cross(n,[0,0,1]);uu/=np.linalg.norm(uu);v_=np.cross(uu,n);R=[c+.4*(uu*np.cos(t)+v_*np.sin(t))+n*.08 for t in np.linspace(0,2*np.pi,19)]
    for a,b in zip(R[:-1],R[1:]): d.add('Grafit',[c,a,b]);d.add('Grafit',[c,b,a])
    cyl('Metal',[4.7,2.1,H+.1],[4.7,2.1,H+1.9],.025,6);[cyl('Metal',[4.5,2.1,H+1.2+i*.12],[4.9,2.1,H+1.2+i*.12],.008,4) for i in range(5)];bx('Klinkier',6.5,7.1,5.0,5.6,H,H+.9)
    # brama wjazdowa (dwa skrzydła, otwarte do środka), furtka ze skrzynką
    Y=-19.3
    for x in (3.7,8.5,9.75): slupek(G,(x,Y),'Brama_67',1.7,.055)
    skrzydlo(G,(3.78,Y),(.15,2.3),(2.3,0),2.33,w_siatka,'Brama_67',1.5,.42,False);skrzydlo(G,(8.42,Y),(.25,2.3),(-2.3,0),2.33,w_siatka,'Brama_67',1.5,.42,False);skrzydlo(G,(9.68,Y),(-1,0),(0,1.1),1.1,w_siatka,'Brama_67',1.5,.42)
    g=G((9.1,Y));bx('Skrzynka_br',8.95,9.2,Y-.12,Y-.03,g[2]+.95,g[2]+1.35);cyl('Skrzynka_br',[8.85,Y-.1,g[2]+.85],[9.25,Y-.1,g[2]+.85],.045,8)
    siatka(G,[(9.85,Y),(17.5,-18.6),(25.0,-17.2)]);siatka(G,[(3.6,Y),(-3.5,-20.6)])
    for _ in range(55): hull(['Kamien_jasny','Beton_jasny'][int(rng.random()<.5)],np.array(G((11.9+rng.normal(0,.7),-15.5+rng.normal(0,.5)),abs(rng.normal(.1,.16))))+rng.normal(0,.1,(7,3)))
    mo.postaw(zr,'Slup_drewniany',25.8,-18.2,(.3,.95),1.,1.);g=G((25.8,-18.2));bx('Beton_jasny',25.55,26.05,-18.5,-18.28,g[2]-.3,g[2]+1.15)
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- 67
DR67=[('Podjazd_67a','Plac',[(.75,-21.8),(1.55,-21.8),(1.55,-.1),(.75,-.1)]),('Podjazd_67b','Plac',[(2.55,-21.8),(3.4,-21.8),(3.4,-.1),(2.55,-.1)]),('Chodnik_67','Plac',[(12.4,-22.2),(13.3,-22.0),(11.0,-10),(10.2,-2.0),(8.6,-1.0),(3.4,-1.0),(3.4,-1.7),(8.5,-1.8),(9.6,-3.2),(10.2,-10.5)])]
def d67(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(67);T='Tynk_67';zb=-1.2;L,D=9.0,8.95;ZE,ZK=7.0,8.75;YK=D/2;f=lambda y:ZE+(ZK-ZE)*(1-abs(y-YK)/YK);d.FR=d.PAR='Okno_67';P=1.25
    w((0,0),(1,0),L,ZE,zb,[(2.0,2.35,1.15,1.4,'okno'),(6.1,2.35,1.25,1.45,'okno'),(2.0,5.15,1.15,1.35,'okno'),(6.1,5.15,1.25,1.4,'okno')],T)
    gp=[(0,zb),(D,zb),(D,ZE),(YK,ZK-.05),(0,ZE)]
    w((0,D),(0,-1),D,0,zb,[(2.5,2.35,1.15,1.4,'okno'),(6.4,2.35,1.15,1.4,'okno'),(2.5,5.15,1.15,1.35,'okno'),(6.4,5.15,1.15,1.35,'okno'),(YK,7.45,.7,.75,'okno1')],T,prof=gp);w((L,0),(0,1),D,0,zb,[(2.55,1.3,1.25,2.15,'drzwi'),(2.4,4.15,.95,2.1,'balkon'),(1.2,3.1,.35,.6,'okno1')],T,prof=gp)
    w((L,D),(-1,0),L,ZE,zb,[(2.0,2.35,1.2,1.4,'okno'),(6.5,2.35,1.2,1.4,'okno'),(2.0,5.15,1.2,1.35,'okno'),(6.5,5.15,1.2,1.35,'okno')],T)
    bx('Dach_67',L,L+.02,.02,D-.02,6.2,ZE+.02);hull('Dach_67',[[L+e,y,z] for e in (0,.02) for y,z in ((.1,ZE),(D-.1,ZE),(YK,ZK-.1))])
    for a in ((-.03,L+.03,-.03,0),(-.03,0,0,D),(0,L,D,D+.03),(L,L+.03,0,D)): bx('Cokol_67',*a,zb,P)
    # garaż w przyziemiu i skrzynka
    bx('Drzwi_rdzawe',.75,3.45,-.06,-.02,-.35,1.15);bx('Metal_ciemny',2.09,2.11,-.066,-.02,-.35,1.15);[bx('Metal_brazowy',x-.008,x+.008,-.066,-.02,-.35,1.15) for x in np.arange(.9,3.4,.18)];bx('Czern',5.6,6.3,-.04,-.02,.35,.8)
    cyl('Metal_brazowy',[4.4,-.3,-.3],[4.4,-.3,1.2],.04,6);bx('Skrzynka_br',4.2,4.6,-.45,-.15,1.15,1.6);napis('Metal_ciemny','20',.2,(8.6,0,4.25),(1,0),(0,-1),.008)
    # skrzydło od północy
    x1,y0=L+2.25,4.05;w((L,y0),(1,0),x1-L,6.75,zb,[(1.15,2.3,.42,1.45,'okno1'),(1.15,5.0,.42,1.45,'okno1')],T);fw=lambda y:6.75+1.45*(1-abs(y-6.5)/2.45)
    w((x1,y0),(0,1),D-y0,0,zb,[(2.45,2.35,1.15,1.4,'okno'),(2.45,5.1,1.15,1.35,'okno')],T,prof=[(0,zb),(D-y0,zb),(D-y0,6.75),(2.45,8.15),(0,6.75)]);w((x1,D),(-1,0),x1-L,6.75,zb,[],T);bx('Cokol_67',L,x1+.03,y0-.03,y0,zb,P);bx('Cokol_67',x1,x1+.03,y0,D,zb,P);bx('Beton_mur',x1-.6,x1+.035,y0-.035,y0,zb,P)
    for s in (0,1):
        A=[(L-.3,y0-.45),(x1+.5,y0-.45),(x1+.5,6.5),(L-.3,6.5)] if s==0 else [(L-.3,6.5),(x1+.5,6.5),(x1+.5,D+.45),(L-.3,D+.45)];gont(A,lambda x,y:fw(y)+.1,('Dach_67t','Dach_67u'),(0,1-2*s),.33,.03,'Podbitka_ciemna');e=A[0][1] if s==0 else D+.45;deska((x1+.5,e,fw(e)+.1),(x1+.5,6.5,8.3),'Dach_67',.2);deska((L,e,fw(e)+.1),(x1+.5,e,fw(e)+.1),'Dach_67',.17)
    listwa((L,6.5,8.33),(x1+.5,6.5,8.33),'Dach_67t')
    for s in (0,1):
        A=[(-.6,-.6),(L+.35,-.6),(L+.35,YK),(-.6,YK)] if s==0 else [(-.6,YK),(L+.35,YK),(L+.35,D+.6),(-.6,D+.6)];gont(A,lambda x,y:f(y)+.06,('Dach_67','Dach_67b'),(0,1-2*s),.35,.025,'Podbitka_ciemna');e=-.6 if s==0 else D+.6;deska((-.6,e,f(e)+.06),(L+.35,e,f(e)+.06),'Dach_67',.2)
        for x in (-.6,L+.35): deska((x,e,f(e)+.06),(x,YK,ZK+.06),'Dach_67',.2)
        cyl('Metal_brazowy',[-.6,e+(-.08 if s==0 else .08),f(e)],[L+.35,e+(-.08 if s==0 else .08),f(e)],.065,8)
    listwa((-.6,YK,ZK+.09),(L+.35,YK,ZK+.09),'Dach_67')
    # balkon nad wejściem z daszkiem i schody
    X1,Y0,Y1=L+1.55,.12,3.95;bx('Beton_mur',L,X1,Y0,Y1,3.95,4.12)
    for x,y in ((X1-.06,Y0+.06),(X1-.06,Y1-.06),(X1-.06,(Y0+Y1)/2)): bx('Drewno_67',x-.055,x+.055,y-.055,y+.055,4.1,6.3)
    bx('Drewno_67',L,L+.1,Y0,Y0+.1,4.1,6.3)
    for a,b in (((L,Y0+.05),(X1-.05,Y0+.05)),((X1-.05,Y0+.05),(X1-.05,Y1-.05))):
        a,b=np.array(a),np.array(b);k=round(np.hypot(*(b-a))/.14)
        for i in range(k+1): p=a+(b-a)*i/k;bx('Drewno_67',p[0]-.035,p[0]+.035,p[1]-.035,p[1]+.035,4.2,5.05)
        for h in (4.25,4.98): hull('Drewno_67',[[p[0]+i*.04,p[1]+j*.04,h+e] for p in (a,b) for i in (-1,1) for j in (-1,1) for e in (0,.06)])
    hull('Dach_67',[[L,Y0-.3,6.95],[L,Y1,6.95],[X1+.35,Y0-.3,6.25],[X1+.35,Y1,6.25],[L,Y0-.3,6.87],[L,Y1,6.87],[X1+.35,Y0-.3,6.17],[X1+.35,Y1,6.17],[L,(Y0+Y1)/2,7.15]]);cyl('Metal_brazowy',[X1-.1,Y0+.1,-.4],[X1-.1,Y0+.1,3.95],.045,8)
    for i in range(7): bx('Plyta',L,L+1.4,1.5-.29*(6-i)+.4,3.4,zb,-.0+i*.19)
    hull('Cegla_ruda3',[[x,y,z] for x in (L+1.4,L+1.55) for y,z in ((.3,-.6),(.3,.9),(1.9,2.1),(3.4,2.1),(3.4,-.6))]);cyl('Metal_brazowy',[x1-.0+.05,y0-.06,6.6],[x1+.05,y0-.06,-.2],.05,8)
    bx('Klinkier',3.9,4.75,3.7,4.3,f(4.0)-.3,9.35);bx('Beton_stary',3.85,4.8,3.65,4.35,9.35,9.43);cyl('Metal',[L-.3,YK,ZK],[L-.3,YK,ZK+1.3],.02,5);[cyl('Metal',[L-.3,YK-.25,ZK+.7+i*.12],[L-.3,YK+.25,ZK+.7+i*.12],.007,4) for i in range(5)]
    # brama, furtka, siatka, drabina pod czereśnią
    Y=-22.0
    for x in (-.35,4.55,12.35,13.4): slupek(G,(x,Y),'Brama_67',1.65,.055)
    skrzydlo(G,(-.28,Y),(1,0),(0,2.35),2.37,w_siatka,'Brama_67',1.5,.45);skrzydlo(G,(4.48,Y),(-1,0),(0,2.35),2.37,w_siatka,'Brama_67',1.5,.45);skrzydlo(G,(12.42,Y),(1,0),(0,.95),.92,w_siatka,'Brama_67',1.5,.45)
    siatka(G,[(4.65,Y),(12.3,Y)]);siatka(G,[(13.5,Y),(24,Y+.6)]);siatka(G,[(-.45,Y),(-8.0,Y+.2)]);mo.postaw(zr,'Slup_beton',-4.6,Y-.7,(1,0))
    a,b=np.array(G((-.4,-13.2))),np.array(G((-.1,-12.4),2.9))
    for s in (-.2,.2): cyl('Metal_jasny',a+[s,0,0],b+[s*.8,0,0],.02,5)
    for t in np.linspace(.08,.95,9): p=a+(b-a)*t;cyl('Metal_jasny',p-[.19,0,0],p+[.19,0,0],.014,5)
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- działka po 26 i 136
def p26(zr):
    d.G={};bx,q,cyl=d.bx,d.quad,d.cyl;rng=np.random.default_rng(26);G=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h]
    A=np.array([181.6,-134.2]);u=np.array([176.9-179.5,-129.3+138.8]);u/=np.hypot(*u);n=np.array([u[1],-u[0]]);P=lambda s,k=0.:A+u*s+n*k       # s na północ wzdłuż drogi, k w głąb działki
    for s,h in ((0,1.75),(4.75,1.7),(5.95,1.7)): slupek(G,P(s),'Brama_26',h,.06)
    skrzydlo(G,P(.07),u,n*2.3,2.28,w_romby,'Brama_26',1.42,.3);skrzydlo(G,P(4.68),-u,n*2.3,2.28,w_romby,'Brama_26',1.42,.3);skrzydlo(G,P(5.88),-u,n*1.1,1.06,w_romby,'Brama_26',1.42,.3)
    cyl('Brama_26',G(P(0),1.0),G(P(-1.0,.5),-.1),.035,6);cyl('Metal_ciemny',G(P(5.95),1.5),G(P(7.6,.2),1.9),.02,5)
    siatka(G,[P(0),P(-5.5,.2)]);siatka(G,[P(6.05),P(17.5,.3)])
    # stara studnia z pokrywą i stos drewna
    c=P(5.5,17.);g=G(c)[2];hull('Beton_stary',[[c[0]+.62*np.cos(t),c[1]+.62*np.sin(t),g+h] for t in np.linspace(0,6.28,15)[:-1] for h in (-.2,.72)]);hull('Plyta2',[[c[0]+a,c[1]+b,g+h] for a in (-.75,.75) for b in (-.7,.7) for h in (.72,.82)])
    for i in range(34): r=i%9;z_=i//9;p=P(8.2+r*.24+.12*(z_%2)+rng.normal(0,.03),17.2+rng.normal(0,.08));t=n*rng.uniform(.4,.55);z=G(p)[2]+.1+z_*.2;cyl(['Kora','Drewno_ciete2','Deski_siwe'][i%3],[*(p-t),z],[*(p+t),z],.1,8)
    for _ in range(420): p=P(rng.uniform(-6,18),rng.uniform(-1.2,.6));leaf(G(p,rng.uniform(.06,.3)),rng,rng.uniform(.16,.36),['Trawa_kepka','Liscie_jasne','Liscie_dom'][int(rng.integers(3))],7,.08)
    return d.G
_A=np.array([181.6,-134.2]);_u=np.array([-2.6,9.5]);_u/=np.hypot(*_u);_n=np.array([_u[1],-_u[0]]);P26=lambda s,k:_A+_u*s+_n*k
DR26=[('Wjazd_26','Pobocze',[(181.0,-135.2),(179.8,-128.2),(178.2,-128.6),(179.6,-135.6)])]
# ---------------------------------------------------------------- 66
DR66=[]
def d66(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(66);T='Tynk_66';zb=-1.9;L,D=39.54,10.0;ZE=3.35;k_=.97;ZK=ZE+k_*(D/2);f=lambda y:ZK-k_*abs(y-D/2);d.FR=d.PAR='Okno_66';X=lambda p:(p-105)/40.6
    O=[(X(395),2.45,1.3,.85,'otwor'),(X(392),1.35,1.0,.6,'okno1'),(X(780),.95,1.95,1.05,'okno'),(X(1220),1.85,1.0,1.1,'okno'),(X(1282),1.85,1.0,1.1,'okno'),(X(1400),2.05,.95,.75,'okno1'),(X(1460),1.05,1.0,2.0,'drzwi'),(X(1595),1.8,1.7,1.15,'okno')]
    w((0,0),(1,0),L,ZE,zb,O,T);bx('Deski_66',O[0][0]-.65,O[0][0]+.65,-.02,.04,2.45,3.3);bx('Drzwi_rdzawe',O[6][0]-.5,O[6][0]+.5,-.01,.05,1.05,3.05)
    hull('Cegla_66',[[x,y,z] for x in (X(667),X(895)) for y in (-.012,0) for z in (zb,.95)]);[hull('Cegla_66',[[x,y,z] for x in s for y in (-.012,0) for z in (.95,ZE)]) for s in ((X(667),O[2][0]-1.0),(O[2][0]+1.0,X(895)))];hull('Cegla_66',[[x,y,z] for x in (O[2][0]-1.0,O[2][0]+1.0) for y in (-.012,0) for z in (2.02,ZE)])
    for a,b in ((X(485),X(667)),(X(895),X(1058)),(X(1080),X(1165))):                # wielkie wrota z desek
        bx('Deski_66',a,b,-.07,0,-1.2,3.2);bx('Deski_66b',(a+b)/2-.02,(a+b)/2+.02,-.085,0,-1.2,3.2)
        for x in np.arange(a+.18,b,.2): bx('Deski_66b',x-.008,x+.008,-.078,0,-1.2,3.2)
        for z in (.2,2.3): bx('Deski_66b',a,b,-.1,-.07,z,z+.14)
    for x in (X(1338),X(1497),L-.25): bx('Tynk_66b',x-.25,x+.25,-.1,0,zb,ZE)
    for _ in range(30): x,z=rng.uniform(.3,8),rng.uniform(-1.2,1.1);a,b=rng.uniform(.3,1.1),rng.uniform(.2,.6);hull(['Beton_plama','Tynk_stary2'][int(rng.random()<.5)],[[x+a*np.cos(t),-e,z+b*np.sin(t)] for e in (.002,.005) for t in np.linspace(0,6.28,9)[:-1]])
    bx('Beton_stary',0,L,-.04,0,zb,-.75);bx('Beton_stary',X(1165),L,-.04,0,zb,1.0)
    # szczyt południowy biały, północny: biały dół z pilastrami i deski z falistym brzegiem
    w((0,D),(0,-1),D,0,zb,[(2.2,1.6,.35,.5,'okno1'),(4.4,1.6,.35,.5,'okno1'),(6.6,1.6,.35,.5,'okno1')],T,prof=[(0,zb),(D,zb),(D,ZE),(D/2,ZK-.06),(0,ZE)]);w((L,0),(0,1),D,0,zb,[],T,prof=[(0,zb),(D,zb),(D,ZE),(D/2,ZK-.06),(0,ZE)])
    for y in (.3,2.0,5.2,8.3,9.7): bx('Tynk_66b',L,L+.09,y-.22,y+.22,zb,3.2)
    hull('Deski_66b',[[L+e,y,z] for e in (.06,.1) for y,z in ((.05,3.12),(D-.05,3.12),(D-.05,ZE),(.05,ZE),(D/2,ZK-.1))])
    for i in range(56): y=D*i/56;s=D/56;a=3.12-.07*(i%2);hull('Deski_66' if i%3 else 'Deski_66b',[[L+e,y+t,z] for e in (.1,.135) for t in (0,s*.96) for z in (a,max(a+.1,min(f(y),f(y+s))-.02))])
    bx('Deski_66b',L+.13,L+.16,4.2,5.6,4.0,5.3);bx('Skrzynka_szara',L+.14,L+.3,3.3,3.85,3.5,4.1)
    w((L,D),(-1,0),L,ZE,zb,[(c,1.2,1.2,.9,'okno1') for c in (4,9,15,21,27)],T)
    def blacha(P,g,n0,n1,m='Dach_66',ob='Dach_66b',ax=0):
        """połać z blachy trapezowej: P prostokąt (x0,x1,y0,y1) ze spadkiem wzdłuż osi ax==0 -> y"""
        x0,x1,y0,y1=P;C=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)];V=[[x,y,g(x,y)] for x,y in C];hull(m,[[a,b,c+h] for a,b,c in V for h in (0,.05)]);l=(x1-x0) if ax==0 else (y1-y0);k=round(l/.42)
        for i in range(k+1):
            t=l*i/k
            R_=[(x0+t,y0),(x0+t,y1)] if ax==0 else [(x0,y0+t),(x1,y0+t)];hull(ob,[[x+(e if ax==0 else 0),y+(0 if ax==0 else e),g(x,y)+h] for x,y in R_ for e,h in ((-.05,.04),(.05,.04),(-.025,.085),(.025,.085))])
    for y0,y1 in ((-.65,D/2),(D/2,D+.65)): blacha((-.45,L+.75,y0,y1),lambda x,y:f(y)+.06,0,0)
    for x in (-.45,L+.75):
        m='Tynk_bialy' if x<0 else 'Dach_66b'
        for y0,y1 in ((-.65,D/2),(D+.65,D/2)): deska((x,y0,f(y0)+.1),(x,y1,ZK+.1),m,.24)
    for y,s in ((-.65,-1),(D+.65,1)): deska((-.45,y,f(y)+.08),(L+.75,y,f(y)+.08),'Grafit',.18);cyl('Grafit',[-.45,y+s*.08,f(y)+.02],[L+.75,y+s*.08,f(y)+.02],.075,8)
    listwa((-.45,D/2,ZK+.14),(L+.75,D/2,ZK+.14),'Dach_66b',.2)
    for a,b in (((L+.2,-.73,2.7),(L-.4,-.5,2.35)),((L-.4,-.5,2.35),(L-.4,-.3,2.0)),((L-.4,-.3,2.0),(L-.4,-.3,.5))): cyl('Blacha_szara',a,b,.08,10)
    for x in (12.6,27.): cyl('Metal_ciemny',[x,D/2,ZK],[x,D/2,ZK+4.2],.025,6)
    # skrzydło południowe i zachodnie podwórza (kształt z obrysu, szczegóły zgadnięte)
    S=5.25;Y2=29.5;Y3=37.2;Zs=3.1;Zr=5.0;g=lambda x,y:Zr-(Zr-Zs)*abs(x-S/2)/(S/2)
    w((0,Y2),(0,-1),Y2-D,Zs,zb,[(c,1.1,1.0,.8,'okno1') for c in (3,8,13,17)],T);w((S,D),(0,1),Y2-D,Zs,zb,[(4,.0,2.8,2.7,'otwor'),(11,1.1,1.0,.8,'okno1'),(16,1.1,1.0,.8,'okno1')],'Tynk_66c');bx('Deski_66',S-.02,S+.05,D+2.6,D+5.4,-1.,2.7)
    for a,b in ((-.45,S/2),(S/2,S+.45)): blacha((a,b,D-.1,Y2+.1),lambda x,y:g(x,y)+.06,0,0,'Dach_czerw66','Dach_66b',1)
    Lw=31.2;ZW=3.0;ZR=ZW+.9*(Y3-Y2)/2;h_=lambda x,y:ZR-.9*abs(y-(Y2+Y3)/2);c=Y3-Y2
    w((S,Y2),(1,0),Lw-S,ZW,zb,[(5,1.0,.9,.9,'okno1'),(10,1.0,.9,.9,'okno1'),(15.5,1.0,.9,.9,'okno1'),(19,.9,1.0,2.0,'drzwi'),(23,1.0,.9,.9,'okno1')],'Tynk_66c');w((Lw,Y2),(0,1),c,0,zb,[(c/2,3.6,.9,1.0,'okno1')],'Tynk_66',prof=[(0,zb),(c,zb),(c,ZW),(c/2,ZR-.06),(0,ZW)]);w((0,Y3),(0,-1),c,0,zb,[],'Tynk_66',prof=[(0,zb),(c,zb),(c,ZW),(c/2,ZR-.06),(0,ZW)]);w((Lw,Y3),(-1,0),Lw,ZW,zb,[(x,1.0,.9,.9,'okno1') for x in (4,10,16,22,28)],'Tynk_66')
    for y0,y1 in ((Y2-.5,(Y2+Y3)/2),((Y2+Y3)/2,Y3+.5)): blacha((-.4,Lw+.5,y0,y1),lambda x,y:h_(x,y)+.06,0,0,'Dach_brudny66','Dach_66b')
    for x in (-.4,Lw+.5):
        for y0 in (Y2-.5,Y3+.5): deska((x,y0,h_(x,y0)+.1),(x,(Y2+Y3)/2,ZR+.1),'Dach_66b',.2)
    bx('Klinkier',Lw-2.2,Lw-1.5,(Y2+Y3)/2-.9,(Y2+Y3)/2-.2,ZR-1.2,ZR+1.1);bx('Klinkier_jasny',Lw-2.26,Lw-1.44,(Y2+Y3)/2-.96,(Y2+Y3)/2-.14,ZR+1.1,ZR+1.18)
    # kłody przy ścianie, skrzynia, płot łąki
    for i in range(7): z=zr(15.,-1.1)+.12+.2*(i//4);y=-.75-.27*(i%4)-.13*(i//4);cyl('Kora_szara',[13.6+rng.uniform(0,.4),y,z],[17.6+rng.uniform(0,.5),y,z],.12,8)
    z=zr(20.6,-.8);bx('Deski_siwe',20.1,21.2,-1.2,-.5,z-.1,z+.85)
    mo.postaw(zr,'Slup_beton',-3.4,-7.6,(1,0));mo.postaw(zr,'Slup_drewniany',-2.2,-11.4,(1,0));mo.postaw(zr,'Slup_drewniany',L+1.2,7.8,(0,1));p=G((L+1.2,7.8));cyl('Metal',[L+1.2,7.8,p[2]+6.2],[L+1.5,7.2,p[2]+6.5],.03,6);hull('Talerz_jasny',[[L+1.5+a,7.1+b,p[2]+6.45+e] for a in (-.12,.12) for b in (-.25,.15) for e in (0,.12)])
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- 64
def d64(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(64);zb=-1.2;L,D=9.28,17.3;ZE,ZK=3.15,7.75;c=L/2;f=lambda x:ZK-(ZK-ZE)*abs(x-c)/c;d.FR=d.PAR='Okno_66';T,J='Tynk_64','Tynk_64j'
    gp=[(0,zb),(L,zb),(L,ZE),(c,ZK-.08),(0,ZE)]
    w((0,0),(1,0),L,0,zb,[(3.25,3.05,1.4,1.6,'otwor'),(2.75,.85,1.45,1.1,'okno')],T,prof=gp)
    for x in np.arange(2.6,3.95,.17): bx('Deski_ciemne',x,x+.15,.05,.09,3.05,4.65)
    bx('Metal_ciemny',3.24,3.26,.04,.1,3.05,4.65)
    # jaśniejsze obramienia muru: lizeny, gzyms i skosy
    for x0,x1,z0,z1 in ((0,.45,zb,ZE),(L-.45,L,zb,ZE),(0,L,ZE-.12,ZE+.2),(2.4,2.55,3.0,4.85),(3.95,4.1,3.0,4.85),(2.4,4.1,4.65,4.85),(1.35,1.6,zb,ZE),(4.2,4.45,zb,ZE)): bx(J,x0,x1,-.05,0,z0,z1)
    for s in (-1,1): hull(J,[[c+s*a,y,z] for y in (-.05,0) for a,z in ((0,ZK-.1),(0,ZK-.75),(c,ZE),(c-.65,ZE))])
    for x,z in ((4.15,2.75),(4.35,2.95),(2.25,2.85),(2.3,3.1)): [bx('Cegla_ruda',x+rng.uniform(-.2,.2),x+rng.uniform(.22,.42),-.06,0,z+i*.09,z+i*.09+.075) for i in range(4)]
    for _ in range(42): x,z=rng.uniform(.5,L-.5),rng.uniform(.2,6.6);r=rng.uniform(.04,.12);z<f(x)-.5 and hull('Tynk_64c',[[x+r*np.cos(t),-e,z+r*np.sin(t)] for e in (.002,.008) for t in np.linspace(0,6.28,7)[:-1]])
    w((L,0),(0,1),D,ZE,zb,[(3.0,-.1,2.6,2.6,'otwor'),(6.6,1.0,1.1,1.2,'okno'),(10.2,.1,1.0,2.1,'drzwi'),(13.8,1.0,1.3,1.2,'okno')],'Tynk_64n');bx('Drewno_rude',L-.08,L+.02,1.7,4.3,-.2,2.5);w((L,D),(-1,0),L,0,zb,[(2.6,1.0,1.3,1.2,'okno'),(6.6,1.0,1.3,1.2,'okno'),(c,4.2,1.3,1.3,'okno')],'Tynk_64n',prof=gp);w((0,D),(0,-1),D,ZE,zb,[(3,1.0,1.1,1.1,'okno'),(8,1.0,1.1,1.1,'okno'),(13,1.0,1.1,1.1,'okno')],'Tynk_64n')
    for x0,x1 in ((-.6,c),(c,L+.6)): gont([(x0,-.65),(x1,-.65),(x1,D+.6),(x0,D+.6)],lambda x,y:f(x)+.05,('Dach_64','Dach_64b'),(1 if x0<0 else -1,0),.4,.02,'Deski_66')
    for y in (-.65,D+.6):
        for x in (-.6,L+.6): deska((x,y,f(x)+.06),(c,y,ZK+.06),'Dach_64b',.22)
    for x in (.35,1.6,3.1,L-3.1,L-1.6,L-.35): hull('Deski_66',[[x+a,y,f(x)+h] for a in (-.06,.06) for y in (-.6,0) for h in (-.2,-.06)])
    for x,s in ((-.6,-1),(L+.6,1)): deska((x,-.65,f(x)+.05),(x,D+.6,f(x)+.05),'Dach_64b',.16);cyl('Metal_brazowy',[x+s*.08,-.65,f(x)],[x+s*.08,D+.6,f(x)],.07,8)
    listwa((c,-.65,ZK+.09),(c,D+.6,ZK+.09),'Dach_64b',.16);cyl('Metal_brazowy',[L+.07,5.0,ZE-.1],[L+.07,5.0,-.2],.05,8)
    for y in (4.4,8.4,12.2):                                             # okna połaciowe od północy
        for m,e,h in (('Metal_ciemny',0,.1),('Szyba_jasna',.06,.125)): hull(m,[[x,yy,f(x)+k] for x in (6.1+e,7.15-e) for yy in (y-.42+e,y+.42-e) for k in (.04,h+.03)])
    bx('Klinkier_ciemny',c+.2,c+.85,11.2,11.9,ZK-.9,ZK+.75);bx('Beton_stary',c+.15,c+.9,11.15,11.95,ZK+.75,ZK+.83)
    # zarośnięty płotek od strony ronda, graty w ogródku
    siatka(G,[(.2,-2.6),(L+4.2,-2.4)]);siatka(G,[(L+4.2,-2.4),(L+5.0,6.0)])
    for _ in range(900):
        x=rng.uniform(.2,L+3.5);h=1.1+1.7*np.exp(-((x-6.2)/1.5)**2)+.5*np.sin(x*2.1);leaf(G((x,-1.9+rng.normal(0,.45)),rng.uniform(.05,max(.4,h))),rng,rng.uniform(.14,.3),['Galezie','Pnacze_144','Trawa_sucha','Liscie_jasne'][int(rng.choice(4,p=[.35,.25,.2,.2]))],5,.05)
    for i in range(46): x=rng.uniform(.6,L+3);a=G((x,-1.9+rng.normal(0,.3)));cyl('Galezie',a,[a[0]+rng.normal(0,.6),a[1]+rng.normal(0,.4),a[2]+rng.uniform(.9,2.4)],.014,4)
    for x,y,m in ((9.9,-1.0,'Niebieska_sk'),(10.9,-1.2,'Worek_zolty'),(11.8,-.8,'Plandeka'),(12.6,-1.3,'Kosz_czerw')): hull(m,np.array(G((x,y),.3))+rng.normal(0,.22,(10,3)))
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- „rondo”
WYSPA_O,WYSPA_U,WYSPA_A=np.array([112.1,-25.1]),np.array([.80,-.60]),(5.2,2.1)
def wyspa(k=1.): n=np.array([.60,.80]);return [tuple(WYSPA_O+WYSPA_U*WYSPA_A[0]*k*np.cos(t)*(1+.06*np.sin(3*t))+n*WYSPA_A[1]*k*np.sin(t)*(1+.08*np.cos(2*t))) for t in np.linspace(0,2*np.pi,41)[:-1]]
RONDO=[(108.6,-14.6),(116.5,-20.6),(128.4,-31.0),(132.5,-36.5),(128.5,-38.5),(121.0,-35.6),(117.2,-32.4),(106.4,-36.9),(109.5,-44.5),(119.8,-68.2),(107.0,-73.6),(98.4,-52.2),(102.8,-38.4),(102.6,-35.5),(101.6,-29.2),(100.4,-22.4),(98.5,-18.0),(105.2,-15.4)]
def rondo(zr):
    d.G={};rng=np.random.default_rng(640);G=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h];n=np.array([.60,.80])
    # wysepka: lekko wypukła darń z mleczami
    R=[1.,.93,.75,.5,.2];H=[.02,.1,.17,.21,.22];K=[[G(p,h) for p in wyspa(r)] for r,h in zip(R,H)];m=len(K[0])
    for A,B in zip(K[:-1],K[1:]):
        for i in range(m): d.quad('Darn_rondo',A[i],A[(i+1)%m],B[(i+1)%m],B[i])
    o=G(WYSPA_O,.225)
    for i in range(m): d.add('Darn_rondo',[K[-1][i],K[-1][(i+1)%m],o])
    for i in range(620):
        a,r=rng.uniform(0,6.28),np.sqrt(rng.random());p=WYSPA_O+WYSPA_U*WYSPA_A[0]*r*1.02*np.cos(a)+n*WYSPA_A[1]*r*1.04*np.sin(a);leaf(G(p,.06+.18*(1-r*r)+rng.uniform(0,.1)),rng,rng.uniform(.1,.24),['Trawa_kepka','Liscie_jasne','Trawa_pobocze'][int(rng.integers(3))],6,.05)
    for i in range(46): a,r=rng.uniform(0,6.28),np.sqrt(rng.random())*.9;p=WYSPA_O+WYSPA_U*WYSPA_A[0]*r*np.cos(a)+n*WYSPA_A[1]*r*np.sin(a);z=.12+.18*(1-r*r);c=G(p,z+.12);hull('Mlecz',[[c[0]+.04*np.cos(t),c[1]+.04*np.sin(t),c[2]+e] for t in np.linspace(0,6.28,7)[:-1] for e in (0,.02)])
    # kałuże i kamyki
    for p,r in (((106.6,-31.2),(.9,.45)),((109.2,-30.4),(.7,.4)),((104.4,-27.2),(.6,.35))): hull('Woda',[[p[0]+r[0]*np.cos(t),p[1]+r[1]*np.sin(t),G(p)[2]+h] for t in np.linspace(0,6.28,13)[:-1] for h in (.062,.07)])
    for i in range(150): a=rng.uniform(0,6.28);k=rng.uniform(1.05,1.6);p=WYSPA_O+WYSPA_U*WYSPA_A[0]*k*np.cos(a)+n*WYSPA_A[1]*(k+.4)*np.sin(a);hull('Kamien_szary',np.array(G(p,.07))+rng.normal(0,.035,(6,3)))
    mo.postaw(zr,'Slup_lampa',125.6,-34.4,(.75,.66),1.,.95)
    return d.G
_r=np.random.default_rng(1770)
def _t(u,g,op): return lambda M_,x,y,h,w,o:(M_,*[float(v) for v in u.W(x,y)],float(h),float(w),o,g,op)
a,b,c,e,f_=_t(U17,'017','Dom 17'),_t(U70,'070','Dom 70'),_t(U67,'067','Dom 67'),_t(U66,'066','Stodoła 66'),_t(U64,'064','Dom 64')
DRZ=[a('Birch',-7.4+_r.normal(0,.4),y,_r.uniform(10,12.5),4.4,'Brzoza brodawkowata') for y in (-1.5,1.5,4.2,7.5)]+[a('Plantation pine',9.6,-8.6,7.6,4.6,'Świerk srebrny'),a('Walnut',12.8,-3.5,6.5,6.2,'Czereśnia'),a('Fruit tree',16.5,1.5,5.5,5,'Drzewo owocowe'),a('Beech',19,-6,10,7.5,'Drzewo liściaste'),a('Hornbeam',4,14,8,6.5,'Drzewo liściaste'),a('Hornbeam',-9.5,-13.6,6.5,5,'Drzewo liściaste')]
DRZ+=[b('Plantation pine',2.3,-2.7,4.6,2.8,'Świerk srebrny')]+[b(['Bush','Hazel','Bush'][i%3],10.9+i*1.55,-18.0+_r.normal(0,.2)+.22*i,_r.uniform(2.1,2.6),2.5,'Żywopłot z tuj') for i in range(10)]+[b('Bush',2.4-i*1.7,-18.6-_r.uniform(0,.5),_r.uniform(1.9,2.4),2.4,'Żywopłot') for i in range(4)]+[b('Walnut',-4.5,-14.5,11,9,'Orzech włoski'),b('Walnut',-8.5,-8,10,8.5,'Drzewo owocowe'),b('Beech',-10,1,12,8.5,'Drzewo liściaste'),b('Birch',-5.5,12,10.5,4.5,'Brzoza brodawkowata'),b('Cypress',15.5,5.5,6.5,2.2,'Żywotnik (tuja)'),b('Cypress',17.2,6.2,6.0,2.1,'Żywotnik (tuja)')]
DRZ+=[c('Walnut',-.9,-14.2,7.2,6.2,'Czereśnia'),c('Walnut',-1.6,-9.0,6.5,5.4,'Czereśnia'),c('Fruit tree',5.2,-14.5,5.6,5.2,'Wiśnia'),c('Fruit tree',5.0,-9.8,5.2,4.8,'Wiśnia'),c('Pine',8.8,-18.6,7.0,4.4,'Sosna zwyczajna'),c('Hornbeam',15.2,-14.0,7.5,6.5,'Drzewo owocowe'),c('Fruit tree',13.6,-5.2,3.6,3.2,'Jabłoń'),c('Fruit tree',17.0,1.2,5.4,4.6,'Jabłoń'),c('Bush',-1.4,-1.8,2.4,2.6,'Krzew liściasty')]+[c('Plantation pine',-3.0-i*1.9,-20.2+_r.normal(0,.5),_r.uniform(4.6,6.8),3.0,'Świerk pospolity') for i in range(3)]
_p=lambda M_,s,k,h,w,o:(M_,*[float(v) for v in P26(s,k)],float(h),float(w),o,'026','Działka po domu 26')
DRZ+=[_p('Walnut',2.4,3.4,9,7.5,'Orzech włoski'),_p('Beech',8.4,-.2,11.5,6.5,'Olsza'),_p('Beech',9.6,.9,12,6.5,'Olsza'),_p('Locust',7.6,1.3,10.5,6,'Olsza'),_p('Walnut',-5,5.5,8.5,7.5,'Czereśnia'),_p('Hornbeam',-7.5,11,8,7,'Drzewo liściaste'),_p('Beech',1.5,23.5,11,8.5,'Drzewo liściaste'),_p('Hornbeam',14,21,9,7.5,'Drzewo liściaste'),_p('Hazel',-3.5,19.5,4,4.4,'Leszczyna'),_p('Hazel',5.5,22,4.2,4.6,'Leszczyna'),_p('Bush',12.5,14.5,3.2,3.6,'Krzew liściasty'),_p('Hazel',15,8.5,4.2,4.4,'Leszczyna'),_p('Bush',12.2,3.2,2.6,3,'Krzew liściasty'),_p('Fruit tree',-1.5,12.5,5.5,5.2,'Jabłoń'),_p('Fruit tree',9,10.5,5.6,5.4,'Jabłoń')]
DRZ+=[e('Walnut',35.0,-5.6,7.5,7.5,'Orzech włoski'),e('Walnut',31.2,-7.8,6.8,6.5,'Orzech włoski'),e('Sapling',24.2,-4.6,5.2,3.4,'Młode drzewo'),e('Sapling',19.0,-5.8,3.6,2.4,'Młode drzewo'),e('Sapling',1.8,-4.2,4.0,3.0,'Młode drzewo'),e('Walnut',13.0,-8.0,8.5,8,'Orzech włoski'),e('Bush',-.9,4.5,1.8,2.2,'Krzew liściasty'),e('Bush',-1.0,7.4,1.6,2.0,'Krzew liściasty'),e('Walnut',-7.5,3.5,7.5,6.5,'Drzewo owocowe')]
DRZ+=[f_('Birch',12.4,-2.0,9.5,4.2,'Brzoza brodawkowata'),f_('Hazel',7.3,-2.0,2.8,2.4,'Krzew liściasty'),f_('Plantation pine',16.5,1.5,10.5,5,'Świerk pospolity'),f_('Bush',14.0,9.5,2.0,2.6,'Krzew liściasty')]
