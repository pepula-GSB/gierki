# Podwórko za remizą: hala 98 przy Kupieckiej, warsztat 96, ściany 97 i 121 od podwórka, garażyk, brama i płoty. Według pięciu zdjęć.
import numpy as np, dom62 as d, moduly as mo
from wsp import *
from shapely.geometry import box as sb, Polygon as Po
from dom18 import ribbon,arc
# --- 98: x wzdłuż ściany od Kupieckiej z południa na północ, y w głąb (zachód)
B98,x98,y98=rama((194.6,-198.8),(183.1-194.6,-177.3+198.8));W98=lambda x,y:B98+x98*x+y98*y;L98,D98=24.38,12.3
def hala98(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(98);zb=-1.6;T='Tynk_98';L,D=L98,D98;HE,HR=3.5,4.45;f=lambda y:HE+(HR-HE)*(1-abs(y-D/2)/(D/2));d.FR=d.PAR='Metal_brazowy'
    OK=[(5.0,2.0),(10.9,2.0),(15.7,2.0),(21.0,2.1)]
    w((0,0),(1,0),L,HE,zb,[(c,2.35,s,.95,'otwor') for c,s in OK],T)
    for n_,(c,s) in enumerate(OK):                           # okna fabryczne: małe szyby, część zabita albo zamalowana
        for i in range(6):
            for j in range(2): m=['Szyba_jasna','Szyba','Firanka','Szyba_jasna','Papa_szara','Tynk_krem'][int(rng.choice(6,p=[.3,.25,.15,.12,.1,.08]))];x=c-s/2+s*i/6;bx(m,x+.02,x+s/6-.02,.07,.09,2.37+.46*j,2.81+.46*j)
        for i in range(7): x=c-s/2+s*i/6;bx('Metal_brazowy',x-.015,x+.015,.04,.08,2.35,3.3)
        for z in (2.35,2.82,3.28): bx('Metal_brazowy',c-s/2,c+s/2,.04,.08,z-.015,z+.015)
        bx('Beton_stary',c-s/2-.12,c+s/2+.12,-.09,.05,2.27,2.35)
    c,s=OK[1]                                                 # krata w romby
    for g in (1,-1):
        for a in np.arange(c-s/2-.9,c+s/2+.9,.2):
            P=[(a+g*(z-2.35),z) for z in np.linspace(2.35,3.3,14)];P=[p for p in P if c-s/2<=p[0]<=c+s/2]
            if len(P)>1: cyl('Rdza',[P[0][0],-.04,P[0][1]],[P[-1][0],-.04,P[-1][1]],.008,4)
    bx('Metal_ciemny',15.0,15.3,-.1,.08,2.4,2.68);cyl('Metal_ciemny',[14.2,-.02,3.05],[14.2,.02,3.05],.07,10)
    # szczyty: od południa z pilastrami, od północy gładki
    for (o,v) in (((L,0),(0,1)),((0,D),(0,-1))): w(o,v,D,0,zb,[],'Tynk_98b' if v[1]>0 else 'Tynk_98c',prof=[(0,zb),(D,zb),(D,HE-.02),(D/2,HR-.06),(0,HE-.02)])
    for y in (.2,4.1,8.2,12.1): hull('Tynk_98',[[-.06+e,y+a,z] for e in (0,.06) for a in (-.16,.16) for z in (zb,f(y)-.1)])
    cyl('Metal_ciemny',[L+.07,D/2,-.2],[L+.07,D/2,HR-.1],.05,8)
    for _ in range(40): y=rng.uniform(.5,D-.5);z=rng.uniform(.2,2.9);a,b=rng.uniform(.2,.9),rng.uniform(.3,1.0);hull('Beton_plama2',[[L+e,y+a*np.cos(t),z+b*np.sin(t)] for e in (.003,.006) for t in np.linspace(0,6.28,8)[:-1]]) if z+b<3.2 else None
    # od podwórka: pięć boksów
    bo=[2.6,7.2,11.8,16.5,21.4];w((L,D),(-1,0),L,HE,zb,[(c,-.2,3.2,2.75,'otwor') for c in bo],'Tynk_98d')
    K=lambda s,k,z:[L-s,D+k,z]
    def skrz(s0,kat,sz,m,z0=-.15,z1=2.5,zn=1):
        """skrzydło wrót: zawias s0, odchylone o kat stopni"""
        a=np.radians(kat);v=np.array([np.cos(a)*zn,np.sin(a)]);n=np.array([-v[1],v[0]]);F=lambda t,e,z:K(s0+v[0]*t+n[0]*e,.03+v[1]*t+n[1]*e,z)
        hull(m,[F(t,e,z) for t in (0,sz) for e in (-.02,.02) for z in (z0,z1)])
        for z in (z0+.1,(z0+z1)/2,z1-.1): hull('Metal_ciemny',[F(t,e,z+h) for t in (0,sz) for e in (-.035,.035) for h in (-.03,.03)])
        for t in (.02,sz-.02): hull('Metal_ciemny',[F(t+h,e,z) for h in (-.025,.025) for e in (-.035,.035) for z in (z0,z1)])
    for i,c in enumerate(bo):
        m=['Blacha_szara','Wrota_98','Wrota_98b','Deski_siwe','Wrota_98b'][i];k1,k2=[(105,118),(0,100),(0,0),(0,0),(0,0)][i];skrz(c-1.6,k1,1.58,m);skrz(c+1.6,k2,1.58,['Blacha_szara','Wrota_98','Wrota_98','Deski_siwe2','Wrota_98b'][i],zn=-1)
        if i in (2,3): hull('Blacha_zolta98' if i==2 else 'Deski_szare',[K(c+a,k,z) for a in (-2.1,2.1) for k in (0,.05) for z in (2.62,3.2)])
        for a in (-1.75,1.75): hull('Beton_stary',[K(c+a+b,k,z) for b in (-.14,.14) for k in (0,.07) for z in (zb,HE-.1)])
    # dach
    for s in (0,1):
        P=[(-.35,-.4),(L+.35,-.4),(L+.35,D/2),(-.35,D/2)] if s==0 else [(-.35,D/2),(L+.35,D/2),(L+.35,D+.4),(-.35,D+.4)];gont(P,(lambda x,y:f(y)+.02),('Papa_szara','Dach_98'),(0,1-2*s),1.0,.012,'Beton_stary',.16)
    for y,m in ((-.4,'Okap_98'),(D+.4,'Blacha_szara')): deska((-.35,y,f(y)),(L+.35,y,f(y)),m,.26)
    cyl('Blacha_szara',[-.35,-.5,HE-.06],[L+.35,-.5,HE-.06],.07,8);cyl('Blacha_szara',[L-.1,-.48,HE-.1],[L-.1,-.06,HE-.5],.05,8);cyl('Blacha_szara',[L-.1,-.06,HE-.5],[L-.1,-.06,-.4],.05,8)
    for y in (-.4,): bx('Okap_98',-.02,L+.02,-.06,0,HE-.32,HE-.06)
    for x in (-.35,L+.35): deska((x,-.4,f(-.4)),(x,D/2,HR),'Okap_98',.2);deska((x,D/2,HR),(x,D+.4,f(D+.4)),'Okap_98',.2)
    bx('Klinkier',8.0,8.5,7.6,8.1,3.9,5.5)
    # ściana od Kupieckiej: napisy i bazgroły (własne), tablica
    E=((0,0),(1,0),(0,-1));napis('Farba_czarna','STARE BIELSKO',.3,(15.2,0,1.75),(1,0),(0,-1),.006);napis('Farba_czarna','ELITA',.2,(14.7,0,1.32),(1,0),(0,-1),.006)
    g=lambda x:zr(x,-.4);F=lambda x,z:(x,z+g(x))
    def buba(x,m,m2,s,z):
        for k in range(3): o=(k-1)*s*1.15;P=[(x+o+np.cos(t)*s*.55*(1+.2*np.sin(3*t+k)),z+np.sin(t)*s*(.8+.2*np.cos(2*t+k))) for t in np.linspace(0,6.28,17)];ribbon(m2,[p for p in P],.2*s,*E,.006);ribbon(m,P,.09,*E,.012)
    napis('Farba_niebieska','SB',1.25,(21.4,0,.75),(1,0),(0,-1),.006);ribbon('Farba_czarna',arc(21.4,.72,1.35,.8,0,360,24),.07,*E,.01)
    buba(18.4,'Farba_fiolet','Farba_biala',.6,.95);buba(15.0,'Znak_czerwony','Farba_turkus',.5,.75);ribbon('Farba_fiolet',arc(19.1,1.95,.36,.34,0,360,16),.08,*E,.008);ribbon('Farba_fiolet',arc(19.75,1.85,.3,.42,30,330,14),.08,*E,.008);ribbon('Farba_turkus',[(8.2,.6),(8.4,1.1),(8.6,.6),(8.8,1.1),(9.0,.6)],.07,*E,.008)
    # bluszcz od południowego narożnika
    def bl(p,n): leaf(p,rng,rng.uniform(.15,.3),['Liscie_dom','Zywoplot','Liscie_jasne'][int(rng.choice(3,p=[.5,.3,.2]))],5,.08)
    for _ in range(1500):
        x=abs(rng.normal(0,3.2))
        if x<7.6: bl([x-.1,-.08-abs(rng.normal(0,.1)),rng.uniform(g(min(x,20)),3.75 if x<5.5 else 2.2)],0)
    for _ in range(420): y=abs(rng.normal(0,.9));bl([-.1-abs(rng.normal(0,.1)),y,rng.uniform(-.5,3.75)],0)
    for x in (9.0,14.0,17.6):
        for _ in range(60): z=abs(rng.normal(0,.9));bl([x+rng.normal(0,.16+.15*(z<.7)),-.06,g(x)+min(z,2.3)],0)
    d.FR=d.PAR='Drewno_ciemne';return d.G
# --- 96: x od wschodu na zachód wzdłuż ściany od podwórka, y w głąb (południe)
B96,x96,y96=rama((189.9,-210.6),(169.5-189.9,-215.9+210.6));W96=lambda x,y:B96+x96*x+y96*y;L96,D96=21.08,8.45
def warsztat96(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(96);zb=-1.6;T='Tynk_96';L,D=L96,D96;HE,HR=3.0,4.75;f=lambda y:HE+(HR-HE)*(1-abs(y-D/2)/(D/2));d.FR=d.PAR='Metal_brazowy'
    O=[(2.7,1.45,1.5,.85,'okno1'),(4.5,1.45,1.5,.85,'okno1'),(10.4,1.45,1.5,.85,'okno1'),(12.2,1.45,1.5,.85,'okno1'),(18.1,0,1.0,2.1,'drzwi'),(19.9,.95,1.4,.8,'okno1')]
    w((0,0),(1,0),L,HE,zb,O,T)
    for c,b,s,h,k in O:
        if k!='drzwi': [bx('Beton_jasny',c-s/2+s*i/4-.02,c-s/2+s*i/4+.02,.08,.12,b,b+h) for i in (1,2,3)];bx('Beton_jasny',c-s/2,c+s/2,.08,.12,b+h/2-.02,b+h/2+.02)
    for c,s,h,m in ((.95,1.5,2.35,'Drzwi_rdzawe'),(7.5,3.5,2.6,'Wrota_96'),(15.2,2.9,2.4,'Wrota_96n')):          # wrota
        bx(m,c-s/2,c+s/2,-.05,0,-.1,h);bx('Metal_ciemny',c-.012,c+.012,-.056,0,-.1,h)
        for t in np.linspace(-s/2,s/2,int(s/.22)+1): bx('Metal_brazowy',c+t-.006,c+t+.006,-.056,0,-.1,h)
        bx('Beton_stary',c-s/2-.12,c+s/2+.12,-.07,0,h,h+.16)
    for x in (.0,1.9,5.6,9.4,13.4,17.2,L): bx('Beton_slup',max(0,x-.13),min(L,x+.13),-.05,0,zb,HE-.05)
    bx('Beton_stary',0,L,-.03,0,zb,.35)
    for (o,v,k) in (((L,0),(0,1),1),((0,D),(0,-1),-1)):
        w(o,v,D,0,zb,[(2.9,.9,1.6,1.1,'okno1')] if k>0 else [],'Tynk_96b',prof=[(0,zb),(D,zb),(D,HE-.02),(D/2,HR-.06),(0,HE-.02)]);x=L if k>0 else 0
        for y in np.linspace(.12,D-.12,6): hull('Beton_slup',[[x+k*e,y+a,z] for e in (0,.05) for a in (-.11,.11) for z in (zb,f(y)-.12)])
        for z in (1.2,2.4): hull('Beton_slup',[[x+k*e,y,z+h] for e in (0,.04) for y in (0,D) for h in (-.07,.07)])
    w((L,D),(-1,0),L,HE,zb,[(c,1.45,1.5,.85,'okno1') for c in (3,7,11,15,19)],T)
    for s in (0,1):
        P=[(-.4,-.45),(L+.4,-.45),(L+.4,D/2),(-.4,D/2)] if s==0 else [(-.4,D/2),(L+.4,D/2),(L+.4,D+.45),(-.4,D+.45)];gont(P,lambda x,y:f(y)+.02,('Dach_96','Dach_96b'),(0,1-2*s),.9,.012,'Podbitka_ciemna',.12)
    for i in range(41): x=-.4+(L+.8)*i/40;[hull('Dach_96b',[[x+e,y,f(y)+.02+h] for e in (-.015,.015) for y in (a,D/2) for h in (0,.035)]) for a in (-.45,D+.45)]
    for y in (-.45,D+.45): deska((-.4,y,f(y)),(L+.4,y,f(y)),'Dach_96b',.16)
    for x in (-.4,L+.4): deska((x,-.45,f(-.45)),(x,D/2,HR),'Dach_96b',.2);deska((x,D/2,HR),(x,D+.45,f(D+.45)),'Dach_96b',.2)
    listwa((-.4,D/2,HR+.03),(L+.4,D/2,HR+.03),'Dach_96b',.16)
    for _ in range(260): y=1.7+rng.normal(0,.35);leaf([-.1-abs(rng.normal(0,.07)),y,rng.uniform(1.5,f(y)+.15)],rng,rng.uniform(.14,.26),['Liscie_dom','Zywoplot'][int(rng.random()<.4)],5,.07)
    d.FR=d.PAR='Drewno_ciemne';return d.G
# --- reszta w układzie świata (x wschód, y północ)
PLAC=[[(151.4,-187.4),(157.6,-184.2),(161.2,-189.6),(172.0,-185.0),(183.4,-205.4),(189.2,-210.3),(170.0,-215.4),(171.2,-221.5),(165.0,-227.0),(162.4,-227.2),(154.2,-201.8),(155.9,-201.2),(154.6,-196.3),(154.6,-192.6)]]
def podworko(zr,ta):
    """ta – wysokość dachu budynku 97 w tym układzie"""
    d.G={};bx,q,cyl=d.bx,d.quad,d.cyl;rng=np.random.default_rng(121);G=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h];top=ta-.05
    N1,N2,E1,S1,S2=[np.array(p) for p in ((147.5,-196.66),(154.08,-194.94),(155.79,-201.11),(154.07,-201.64),(162.27,-227.2))]
    class S:            # ściana: s wzdłuż, patrząc z zewnątrz w prawo; k wysunięcie
        def __init__(s,a,b): s.a=np.array(a,float);s.l=np.hypot(*(np.array(b)-a));s.v=(np.array(b)-a)/s.l;s.n=np.array([s.v[1],-s.v[0]])
        def P(s,t,k,z): return [*(s.a+s.v*t+s.n*k),z]
        def g(s,t): p=s.a+s.v*t+s.n*.4;return zr(*map(float,p))
        def pl(s,m,t0,t1,z0,z1,k0=0.,k1=.04): hull(m,[s.P(t,k,z) for t in (t0,t1) for k in (k0,k1) for z in (z0,z1)])
        def okno(s,c,b,sz,h):
            s.pl('Czern',c-sz/2,c+sz/2,b,b+h,0,.012);s.pl('Szyba',c-sz/2,c+sz/2,b,b+h,.012,.02)
            for t in (c-sz/2,c,c+sz/2): s.pl('PCV_biale',t-.04,t+.04,b,b+h,.0,.05)
            for z in (b,b+h): s.pl('PCV_biale',c-sz/2-.04,c+sz/2+.04,z-.04,z+.04,0,.05)
            s.pl('Beton_stary',c-sz/2-.1,c+sz/2+.1,b-.12,b-.04,0,.12)
        def drzwi(s,c,sz,h,m,k=.03):
            b=s.g(c);s.pl(m,c-sz/2,c+sz/2,b-.1,b+h,0,k)
            for t in np.linspace(c-sz/2,c+sz/2,max(2,int(sz/.25))+1): s.pl('Metal_brazowy',t-.008,t+.008,b-.1,b+h,k,k+.006)
            s.pl('Metal_ciemny',c-.012,c+.012,b-.1,b+h,k,k+.01)
    PN=S(N2,N1);PE=S(E1,N2);W7=S(S2,S1)
    # 121: tynk, okno od ulicy z zasłonami, lampa, skrzynka, wejście od podwórka pod daszkiem
    for s in (PN,PE): s.pl('Tynk_121',0,s.l,-5,top,0,.02);s.pl('Beton_stary',0,s.l,-5,max(s.g(0),s.g(s.l))+.35,.02,.05)
    PN.okno(4.2,PN.g(4.2)+1.25,1.6,1.25);hull('Firanka',[PN.P(t,.022,z) for t in (3.55,3.95) for z in (PN.g(4.2)+1.3,PN.g(4.2)+2.4)]+[PN.P(3.6,.026,PN.g(4.2)+1.3)])
    for _ in range(26):
        s=[PN,PE][int(rng.random()<.5)];t=rng.uniform(.4,s.l-.4);z=s.g(t)+rng.uniform(.1,2.2);a,b=rng.uniform(.15,.5),rng.uniform(.1,.35);hull(['Beton_plama','Beton_plama2'][int(rng.random()<.6)],[s.P(t+a*np.cos(u),k,z+b*np.sin(u)) for k in (.02,.024) for u in np.linspace(0,6.28,9)[:-1]])
    z=PE.g(5)+1.9;PE.pl('Metal_ciemny',5.85,5.97,z,z+.2,.02,.14);PE.pl('Skrzynka_szara',5.5,5.8,z-.75,z-.3,.02,.08)
    PE.okno(4.2,PE.g(4.2)+1.1,1.3,1.2);PE.drzwi(1.7,1.0,2.1,'Drzwi_rdzawe',.06);b=PE.g(1.7);hull('Blacha_jasna',[PE.P(t,k,z) for t in (.1,3.2) for k,z in ((0,b+2.55),(0,b+2.62),(1.5,b+2.3),(1.5,b+2.36))])
    for t in (.3,3.0): cyl('Metal_ciemny',PE.P(t,0,b+1.9),PE.P(t,1.4,b+2.3),.02,5)
    PE.pl('Plyta2',1.0,2.4,b-.5,b+.1,0,.8);cyl('Metal',[151.6,-198.4,ta],[151.6,-198.4,ta+2.6],.03,6);cyl('Metal',[151.1,-198.4,ta+2.2],[152.1,-198.4,ta+2.2],.015,5)
    # 97 od podwórka (s rośnie na północ): okna, wrota, plakaty, daszek, drewniana wiata na końcu
    s=W7;s.pl('Tynk_97',0,s.l,-5,top,0,.02);s.pl('Beton_mur',0,s.l,-5,max(s.g(0),s.g(s.l))+.1,.02,.04)
    for c in (4.6,7.2): s.okno(c,s.g(c)+1.0,1.2,1.25)
    s.drzwi(11.2,3.4,2.45,'Wrota_97');s.drzwi(14.6,1.1,2.15,'Wrota_97');b=s.g(14.6);hull('Blacha_jasna',[s.P(t,k,z) for t in (13.6,15.6) for k,z in ((0,b+2.5),(0,b+2.55),(1.1,b+2.2),(1.1,b+2.25))])
    s.pl('Tynk_krem',16.3,20.0,s.g(18)+.5,s.g(18)+2.3,.02,.03)
    for t,h,c in ((16.9,1.3,'Znak_bialy'),(17.7,1.0,'Szyld'),(18.5,1.35,'Znak_bialy'),(19.3,1.0,'Baner_bialy')): s.pl(c,t-.25,t+.25,s.g(t)+h,s.g(t)+h+.65,.03,.036)
    b=s.g(22.6);s.pl('Czern',21.2,24.0,b-.1,b+2.5,.02,.03)                  # otwarty warsztat, skrzydła odchylone
    for t,v in ((21.2,-1),(24.0,1)): hull('Wrota_97',[s.P(t+v*a*.35,.03+a*1.3+e*.0,z) for a in (0,1) for e in (0,1) for z in (b-.1,b+2.45)]+[s.P(t+v*(a*.35+.04),.03+a*1.3,z) for a in (0,1) for z in (b-.1,b+2.45)])
    s.pl('Blacha_jasna',0,s.l,top+.0,top+.12,.0,.3)
    c=s.P(1.0,-1.6,0);bx('Cegla_ciemna',c[0]-.3,c[0]+.3,c[1]-.3,c[1]+.3,ta-.1,ta+1.9);bx('Beton_stary',c[0]-.36,c[0]+.36,c[1]-.36,c[1]+.36,ta+1.9,ta+2.0)
    o=np.array([163.0,-227.4]);u=s.v;n=s.n;A=lambda a,b_,h:[*(o+n*a-u*b_),h];gz=zr(165,-229.5)                     # wiata z ciemnych desek
    for a,b_ in ((0.1,0),(4.4,0),(0.1,4.6),(4.4,4.6),(2.2,0)): hull('Deski_ciemne',[A(a+i*.07,b_+j*.07,h) for i in (-1,1) for j in (-1,1) for h in (gz-.8,gz+2.5)])
    hull('Papa',[A(a,b_,h) for a in (-.1,4.9) for b_ in (-.6,5.0) for h in (gz+2.5+.06*a,gz+2.62+.06*a)]);hull('Deski_ciemne',[A(a,b_,h) for a in (.1,4.4) for b_ in (4.58,4.64) for h in (gz-.6,gz+2.5)]);hull('Deski_ciemne',[A(a,b_,h) for a in (4.38,4.44) for b_ in (0,4.6) for h in (gz-.6,gz+1.2)])
    # (garażyk pośrodku podwórka usunięty na życzenie)
    # brama: filary z betonowych cegieł, skrzydło z siatki z pełnym dołem, tablica
    F1,F2=np.array([155.0,-192.6]),np.array([160.4,-188.9]);u=(F2-F1)/np.hypot(*(F2-F1));v=np.array([-u[1],u[0]])
    for p in (F1,F2):
        z=zr(*map(float,p))
        for i in range(9): hull('Beton_stary' if i%2 else 'Beton_mur',[[*(p+u*a*(.24+.012*(i%2))+v*b_*(.24+.012*(i%3)))]+[z-.3+i*.23+h] for a in (-1,1) for b_ in (-1,1) for h in (0,.222)])
        hull('Papa_szara',[[*(p+u*a*.3+v*b_*.3),z+1.77+h] for a in (-1,1) for b_ in (-1,1) for h in (0,.08)])
    z=G(F1)[2];p=F1+v*.27;hull('Znak_czerwony',[[*(p+u*a+v*k),z+h] for a in (-.18,.18) for k in (0,.02) for h in (1.25,1.5)])
    for p,t,c in ((F2-u*.3,np.array([157.1,-185.7])-F2,1),(F1+u*.3,np.array([154.2,-190.9])-F1,-1)):
        sz=4.2 if c>0 else 1.9;t=t/np.hypot(*t);zz=G(p)[2];d.skrzydlo(*p,zz,t,-u*c,sz,zamk=False);q_=lambda a,h:[*(p+t*a),zz+h]
        for h in (.12,.48,1.5): cyl('Metal',q_(0,h),q_(sz,h),.025,6)
        for a in np.linspace(0,sz,4 if c>0 else 2): cyl('Metal',q_(a,.1),q_(a,1.5),.025,6)
        N=np.array([-t[1],t[0]]);hull('Blacha_szara',[[*(p+t*a+N*k),zz+h] for a in (0,sz) for k in (-.008,.008) for h in (.14,.46)]);d.siatka_brama(q_(.02,.5),q_(sz-.02,.5),q_(sz-.02,1.48),q_(.02,1.48));d.stop()
    a,b=np.array([158.15,-184.95]),np.array([159.35,-185.95]);c=(a+b)/2;t=(b-a)/np.hypot(*(b-a));t,nn=-t,np.array([-t[1],t[0]]);nn=nn if nn@(np.array([149.8,-186.9])-c)>0 else -nn;z=G(c)[2]+.85
    t=np.array([-nn[1],nn[0]])
    for k in (-.7,.7): cyl('Metal_brazowy',G(c+t*k,-.3),[*(c+t*k),z+1.3],.035,6)
    hull('Znak_bialy',[[*(c+t*k+nn*e),z+h] for k in (-.78,.78) for e in (.03,.05) for h in (.42,1.32)]);hull('Baner',[[*(c+t*k+nn*e),z+h] for k in (-.78,.78) for e in (.03,.05) for h in (-.05,.4)])
    T=lambda m,tx,h,zz_,s_=0.:napis(m,tx,h,(*(c+t*s_),z+zz_),t,nn,.055)
    T('Znak_czerwony','GAŚNICE',.2,1.14);T('Farba_czarna','REMONT',.1,.9);T('Farba_czarna','SPRZEDAŻ',.1,.72);T('Farba_czarna','LEGALIZACJA',.1,.54);T('Farba_czarna','NAPEŁNIANIE',.1,.25);T('Farba_czarna','BUTLI CO2',.1,.07,-.18)
    hull('Znak_czerwony',[[*(c+t*k+nn*e),z+h] for e in (.052,.06) for k,h in ((.3,.04),(.3,.1),(.5,.04),(.5,.1))]);hull('Znak_czerwony',[[*(c+t*k+nn*e),z+h] for e in (.052,.06) for k,h in ((.5,0.),(.5,.14),(.64,.07))])
    # płoty z siatki na betonowych słupkach
    for P in ([(154.6,-192.2),(153.0,-190.9),(149.6,-192.6),(146.6,-194.4),(147.3,-196.5)],[(160.8,-188.7),(166.2,-186.2),(171.9,-182.6)],[(194.9,-199.5),(198.6,-205.4),(202.0,-212.0),(192.2,-213.2)]):
        for a,b in zip(P[:-1],P[1:]):
            a,b=np.array(a),np.array(b);n_=max(1,round(np.hypot(*(b-a))/2.6))
            for i in range(n_):
                p,r=a+(b-a)*i/n_,a+(b-a)*(i+1)/n_;q('Siatka',G(p,.06),G(r,.06),G(r,1.3),G(p,1.3));z=G(p)[2];hull('Beton_slup2',[[p[0]+i_*.07,p[1]+j*.07,z+h] for i_ in (-1,1) for j in (-1,1) for h in (-.4,1.45)]+[[*p,z+1.55]])
    c=np.array([151.9,-193.4]);z=G(c)[2];R_=lambda r,h:[[c[0]+r*np.cos(t),c[1]+r*np.sin(t),z+h] for t in np.linspace(0,6.28,15)[:-1]]
    hull('Beton_jasny',R_(.22,-.1)+R_(.3,.08));hull('Beton_jasny',R_(.34,.08)+R_(.62,.42));hull('Ziemia_143',R_(.56,.4)+R_(.5,.46))
    for _ in range(130): a=rng.uniform(0,6.28);r=.5*np.sqrt(rng.random());leaf([c[0]+r*np.cos(a),c[1]+r*np.sin(a),z+rng.uniform(.46,.75)],rng,rng.uniform(.08,.15),['Liscie_jasne','Znak_czerwony','Kwiat_lilia','Kwiaty_biale','Liscie_dom'][int(rng.choice(5,p=[.35,.2,.15,.1,.2]))],5,.05)
    mo.postaw(zr,'Slup_beton',197.6,-200.6,(.5,-.86))
    d.FR=d.PAR='Drewno_ciemne';return d.G
_r=np.random.default_rng(970);_t=lambda M_,x,y,h,w,o,g='098':(M_,float(x),float(y),h,w,o,g,{'098':'Hala 98','097':'Podwórko za remizą'}[g])
DRZ=[]
for i in range(9): p=W98(1.5+i*2.75,-2.2+_r.normal(0,.35));DRZ.append(_t(['Scrub','Thicket','Bush','Scrub'][i%4],*p,float(_r.uniform(1.3,2.0)),float(_r.uniform(2.2,3.0)),'Zarośla'))
DRZ+=[_t('Hazel',*W98(26.4,-.4),4.6,4.4,'Krzew liściasty'),_t('Hazel',*W98(27.0,3.2),4.8,4.6,'Krzew liściasty'),_t('Bush',*W98(26.4,6.6),4.0,4.2,'Krzew liściasty'),_t('Bush',*W98(26.2,9.8),3.2,3.6,'Krzew liściasty'),_t('Beech',*W98(5.6,-3.0),12.5,9,'Jesion'),_t('Walnut',*W98(-1.4,-2.6),12,8,'Jesion')]
DRZ+=[_t('Bush',*(np.array([195.8,-200.9])+(np.array([201.2,-211.6])-[195.8,-200.9])*k/5),float(_r.uniform(2.0,2.6)),2.6,'Krzew liściasty (żywopłot)','097') for k in range(6)]
DRZ+=[_t('Hornbeam',148.9,-194.0,5.4,4.4,'Drzewo liściaste','097'),_t('Bush',163.4,-186.2,1.8,2.2,'Krzew liściasty','097'),_t('Beech',186.5,-222.5,12,9,'Drzewo liściaste','097'),_t('Walnut',177.0,-227.5,11.5,9,'Drzewo liściaste','097'),_t('Oak',167.5,-238.5,12,9,'Drzewo liściaste','097')]
