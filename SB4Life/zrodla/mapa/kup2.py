# Kupiecka, część 2: domy 16, 7 i 23, garaż 138 oraz łąka z trafostacją (po usuniętych 105, 107 i 110). Ściany niewidoczne na zdjęciach zgadnięte.
import numpy as np, dom62 as d, moduly as mo
from wsp import *
from kup_domy import U,pocz,siatka,skrzydlo,slupek,balk,plaski,w_siatka
U16=U((166.8,-74.4),(172.1,-84.5));U7=U((140.1,-19.5),(148.4,-15.6));U23=U((118.3,16.3),(121.4,8.4));U138=U((136.7,26.2),(131.6,24.3));SW=U((0,0),(1,0))
def w_sztach(F,w,dol,h):
    """sztachety zaokrąglone u góry"""
    n=max(3,round(w/.155))
    for i in range(n):
        a=w*(i+.5)/n;t=h+.1+.05*np.sin(np.pi*(i+.5)/n);hull('Brama_7',[F(a+x,z,k) for k in (-.035,-.015) for x,z in ((-.05,.08),(.05,.08),(-.05,t),(.05,t),(-.028,t+.05),(.028,t+.05))])
def w_loki(F,w,dol,h):
    """pręty ze srebrnymi zawijasami, ząbki na górze i gęste sztachetki na dole"""
    n=max(4,round(w/.15))
    for i in range(1,n):
        a=w*i/n;d.cyl('Brama_23',F(a,dol),F(a,h),.008,4)
        if i%2:
            for z in np.arange(dol+.16,h-.12,.21):
                for s,q in ((1,.05),(-1,-.05)):
                    P=[F(a+s*(.012+.032*(1-np.cos(t))/2),z+q+.035*np.sin(t)) for t in np.linspace(0,5.2,6)]
                    for A,B in zip(P[:-1],P[1:]): d.cyl('Srebro_23',A,B,.006,3)
    for a in np.arange(.08,w-.04,.19): hull('Brama_23',[F(a+x,h+z,k) for x,z in ((-.06,.02),(.06,.02),(0,.11)) for k in (-.008,.008)])
    for a in np.arange(.07,w-.03,.1): hull('Brama_23',[F(a+x,z,k) for x in (-.018,.018) for z in (.08,dol) for k in (-.008,.008)])
def w_deseczki(F,w,dol,h):
    """siatka w ramie i krótkie deseczki na dole"""
    d.siatka_brama(F(.04,dol+.02),F(w-.04,dol+.02),F(w-.04,h-.02),F(.04,h-.02));d.cyl('Brama_16',F(0,dol),F(w,h),.012,5)
    for a in np.arange(.09,w-.03,.16): hull('Deski_16',[F(a+x,z,k) for x in (-.055,.055) for z in (.06,dol-.02) for k in (-.028,-.01)])
def hedge(G,P,rng,h=1.55,s=.42,m=('Zywoplot_16','Liscie_jasne','Trawa_kepka'),gest=55):
    """strzyżony żywopłot wzdłuż łamanej"""
    for a,b in zip(P[:-1],P[1:]):
        a,b=np.array(a,float),np.array(b,float);l=np.hypot(*(b-a));v=(b-a)/l;n=np.array([v[1],-v[0]]);k=max(1,round(l/1.1));R=[a+v*l*i/k for i in range(k+1)]
        for p,q in zip(R[:-1],R[1:]): hull(m[0],[G(r+n*e*(s-.06 if z>.5 else s-.02),z) for r in (p,q) for e in (-1,1) for z in (.02,h-.06)])
        for _ in range(int(l*gest)):
            t,u=rng.uniform(0,l),rng.uniform(0,1)
            p,z=(a+v*t+n*rng.choice([-1,1])*s*rng.uniform(.9,1.04),rng.uniform(.05,h)) if u<.68 else (a+v*t+n*rng.uniform(-s,s),h+rng.normal(0,.03))
            leaf(G(p,z),rng,rng.uniform(.13,.24),m[int(rng.choice(3,p=[.62,.2,.18]))],6,.05)
# ---------------------------------------------------------------- 16
DR16=[('Podjazd_16','Asfalt_stary',[(-5.4,-11.2),(-1.2,-11.2),(-1.3,-7.5),(-.9,-2),(-.9,11.5),(-4.6,11.5),(-4.6,-2),(-5.2,-7.5)]),('Chodnik_16','Plac',[(3.8,-8.1),(5.0,-8.1),(5.8,-2.2),(4.4,-2.2)])]
def d16(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(16);T='Tynk_16';zb=-1.3;L,D=11.43,11.2;ZE,ZK=6.95,8.35;c=5.6;k=(ZK-ZE)/c;f=lambda y:ZK-k*abs(y-c);d.FR=d.PAR='PCV_biale';zs=f(-2.0)
    w((0,0),(1,0),4.17,ZE,zb,[(1.15,.75,.9,2.15,'balkon'),(2.75,1.5,1.5,1.4,'okno'),(1.15,3.55,.9,2.2,'balkon'),(2.75,4.35,1.5,1.45,'okno')],T)
    w((4.17,0),(0,-1),2.0,zs,zb,[],T);w((4.17,-2.0),(1,0),3.0,zs,zb,[(.8,.15,.95,2.1,'drzwi'),(.8,3.1,.75,2.95,'okno1')],T);w((7.17,-2.0),(0,1),2.0,zs,zb,[],T)
    bx('Drewno_rude',4.5,5.43,-2.02,-1.95,.15,2.23)
    for i in range(5): bx('Szyba_jasna',4.62+i*.14,4.7+i*.14,-2.035,-2.0,.75,2.05)
    hull('Dach_16b',[[x,y,z] for x in (4.2,6.15) for y,z in ((-2.0,2.75),(-2.0,2.5),(-2.95,2.45),(-2.95,2.33))]);bx('Plyta',4.2,6.2,-3.2,-2.0,zb,.12)
    w((7.17,0),(1,0),L-7.17,ZE,zb,[(2.1,1.5,1.5,1.4,'okno'),(2.1,4.35,1.5,1.45,'okno')],T)
    gp=[(0,zb),(D,zb),(D,f(D)),(D-c if False else c,ZK-.04),(0,f(0))]
    w((L,0),(0,1),D,0,zb,[(3.2,1.5,1.4,1.4,'okno'),(8.0,1.5,1.4,1.4,'okno'),(3.2,4.35,1.4,1.45,'okno'),(8.0,4.35,1.4,1.45,'okno')],T,prof=gp);w((L,D),(-1,0),L,f(D),zb,[(2.5,1.5,1.5,1.4,'okno'),(8.5,1.5,1.5,1.4,'okno'),(2.5,4.35,1.5,1.45,'okno'),(8.5,4.35,1.5,1.45,'okno')],T)
    w((0,D),(0,-1),D,0,zb,[],T,prof=[(0,zb),(D,zb),(D,f(0)),(D-c,ZK-.04),(0,f(D))])
    for a in ((-.02,4.17,-.02,0),(7.17,L+.02,-.02,0),(4.15,7.19,-2.02,-2.0),(-.02,0,0,D),(L,L+.02,0,D),(0,L,D,D+.02)): bx('Cokol_16',*a,zb,.6)
    for x in np.arange(.15,4.1,.32): bx('Cegla_ruda',x,x+.27,-.035,0,.18+.2*(int(x/.32)%2),.36+.2*(int(x/.32)%2))
    for z in (.72,3.5): balk(.08,4.12,-1.25,z,'Srebro_23',None,.95,(1,0))
    bx('Dach_16b',.02,4.15,-1.3,-1.22,3.3,3.36)
    M_=('Dach_16','Dach_16b')
    gont([(-.75,-.75),(4.0,-.75),(4.0,c),(-.75,c)],lambda x,y:f(y)+.07,M_,(0,1),.36,.03);gont([(4.0,-2.7),(7.4,-2.7),(7.4,c),(4.0,c)],lambda x,y:f(y)+.07,M_,(0,1),.36,.03);gont([(7.4,-.75),(L+.75,-.75),(L+.75,c),(7.4,c)],lambda x,y:f(y)+.07,M_,(0,1),.36,.03);gont([(-.75,c),(L+.75,c),(L+.75,D+.75),(-.75,D+.75)],lambda x,y:f(y)+.07,M_,(0,-1),.36,.03)
    for x0,x1,y in ((-.75,4.,-.75),(4.,7.4,-2.7),(7.4,L+.75,-.75),(-.75,L+.75,D+.75)):      # krawędź z falistej dachówki
        deska((x0,y,f(y)+.05),(x1,y,f(y)+.05),'Dach_16b',.16)
        for x in np.arange(x0+.1,x1,.2): cyl('Dach_16',[x,y-.03,f(y)+.1],[x,y+.25,f(y+.25)+.1],.05,6)
    for x in (-.75,L+.75):
        for y in (-.75,D+.75): deska((x,y,f(y)+.08),(x,c,ZK+.08),'Grafit',.22)
    for x in (4.0,7.4): deska((x,-2.7,f(-2.7)+.07),(x,-.75,f(-.75)+.07),'Dach_16b',.16)
    listwa((-.75,c,ZK+.11),(L+.75,c,ZK+.11),'Dach_16');cyl('Obw_16',[7.3,-.12,ZE-.2],[7.3,-.12,-.1],.06,8);cyl('Obw_16',[7.3,-.7,ZE-.05],[7.3,-.12,ZE-.3],.06,8)
    bx('Klinkier',6.2,6.9,6.2,6.8,ZK-.7,ZK+.95);bx('Beton_stary',6.15,6.95,6.15,6.85,ZK+.95,ZK+1.03)
    for a,b in (((7.9,-3.4),(11.6,-3.4)),((11.6,-3.4),(11.6,-1.2))): a,b=np.array(a),np.array(b);hull('Cegla_ruda',[G(p+o,z) for p in (a,b) for o in (np.array([0,0]),np.array([.22,.22])) for z in (-.3,.75)])
    # altanka: gont czerwony, słupy i kratka
    X,Y,W_=17.3,-1.6,3.6;g=max(zr(X+i*W_,Y+j*W_) for i in (0,1) for j in (0,1))+.06;bx('Plyta',X-.1,X+W_+.1,Y-.1,Y+W_+.1,g-.5,g)
    for i in (0,.5,1):
        for j in (0,1): bx('Deski_16',X+i*W_-.06,X+i*W_+.06,Y+j*W_-.06,Y+j*W_+.06,g,g+2.15)
    fa=lambda x,y:g+3.05-.95*abs(y-Y-W_/2)/(W_/2+.5)
    for s in (0,1): y0=Y-.5 if s==0 else Y+W_+.5;gont([(X-.5,y0),(X+W_+.5,y0),(X+W_+.5,Y+W_/2),(X-.5,Y+W_/2)],fa,('Gont_16','Gont_16b'),(0,1-2*s),.18,.015,'Deski_16',.05);[deska((x,y0,fa(x,y0)+.04),(x,Y+W_/2,g+3.09),'Deski_16',.16) for x in (X-.5,X+W_+.5)]
    listwa((X-.5,Y+W_/2,g+3.08),(X+W_+.5,Y+W_/2,g+3.08),'Gont_16b',.12)
    for (ax,ay),(bx_,by) in (((X,Y),(X+W_,Y)),((X,Y+W_),(X+W_,Y+W_)),((X+W_,Y),(X+W_,Y+W_))):
        a,b=np.array([ax,ay]),np.array([bx_,by]);v=(b-a)/W_;P=lambda s,z:[*(a+v*s),g+z]
        for z in (.12,.95,2.05): hull('Deski_16',[[*(a+v*s+o),g+z+e] for s in (0,W_) for o in (np.array([.03,.03]),np.array([-.03,-.03])) for e in (0,.07)])
        for s in np.arange(-.8,W_,.2):
            for s0,s1 in ((s,s+.8),(s+.8,s)):
                u,t=np.clip([s0,s1],0,W_);z0,z1=[.14+.8*abs(r-s0)/.8 for r in (u,t)];abs(u-t)>.05 and cyl('Deski_16',P(u,z0),P(t,z1),.013,4)
    for s in (0,1): bx('Deski_16',X+W_*.5-.9,X+W_*.5+.9,Y+.5+s*1.9,Y+.85+s*1.9,g+.4,g+.46)
    bx('Deski_16',X+W_*.5-.8,X+W_*.5+.8,Y+1.35,Y+2.2,g+.72,g+.78);cyl('Deski_16',[X+W_/2,Y+1.78,g],[X+W_/2,Y+1.78,g+.72],.09,8)
    # ogrodzenie od ulicy
    Yb=-8.1
    for x in (-5.45,-1.15): slupek(G,(x,Yb),'Brama_16',1.35,.06)
    skrzydlo(G,(-5.38,Yb),(-.35,2.1),(1,0),2.1,w_deseczki,'Brama_16',1.25,.36);skrzydlo(G,(-1.22,Yb),(.35,2.1),(-1,0),2.1,w_deseczki,'Brama_16',1.25,.36)
    siatka(G,[(-1.05,Yb),(3.65,Yb)],h=1.15)
    for x in (3.75,5.0): slupek(G,(x,Yb),'Metal_ciemny',1.5,.045)
    skrzydlo(G,(4.94,Yb),(-1,0),(0,1.12),1.12,w_siatka,'Metal_ciemny',1.3,.1);p=G((4.35,Yb));cyl('Metal_ciemny',G((3.8,Yb),1.42),G((4.94,Yb),1.42),.012,5);hull('Skrzynka_cz',[[4.35+a,Yb-.1+b,p[2]+z] for a,b,z in [(i,j,k_) for i in (-.14,.14) for j in (-.08,.08) for k_ in (.75,1.1)]+[(0,j,1.22) for j in (-.1,.1)]])
    hedge(G,[(5.45,Yb-.1),(13,Yb-.1),(21.5,Yb-.2)],rng);hedge(G,[(-5.95,Yb),(-9.5,Yb+.2)],rng,1.45);hedge(G,[(-5.9,-7.4),(-5.9,-2.4)],rng,1.4)
    for _ in range(140): x,y=rng.uniform(-.6,3.6),rng.uniform(-7.6,-2.6);leaf(G((x,y),rng.uniform(.04,.28)),rng,rng.uniform(.12,.28),['Liscie_jasne','Trawa_kepka','Liscie_dom','Kwiat_petunia'][int(rng.choice(4,p=[.38,.3,.24,.08]))],6,.05)
    for x,y in ((1.4,-5.8),(2.6,-4.6),(.4,-4.2)): [leaf(G((x+rng.normal(0,.22),y+rng.normal(0,.22)),rng.uniform(.1,.7)),rng,rng.uniform(.12,.24),'Liscie_jasne',6,.05) for _ in range(28)]
    bx('Kubel_nieb',-6.9,-6.35,-9.35,-8.8,zr(-6.6,-9)-.05,zr(-6.6,-9)+1.0)
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- 7
_p7=[U7.l(*p) for p in ((123.9,-20.9),(126.9,-23.5),(127.85,-24.35))]
DR7=[('Podjazd_7','Plac',[tuple(U7.l(*p)) for p in ((121.9,-22.9),(125.3,-25.8),(127.2,-22.6),(131.6,-17.6),(134.4,-15.6),(133.2,-11.2),(134.6,-9.9),(132.6,-5.6),(130.8,-7.0),(133.2,-11.9),(129.3,-14.0),(127.2,-14.2),(126.0,-16.4))]),('Chodnik_7','Plac',[(-2.0,-.2),(-.9,-.2),(-.4,2.6),(-2.6,2.6),(-4.6,.8),(-4.2,-.2)])]
def d7(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(7);T='Tynk_7';zb=-1.1;L,D=9.17,10.6;c=L/2;ZE,ZK=3.75,8.5;k=(ZK-ZE)/c;s_=lambda x:ZK-k*abs(x-c);ZH=6.95;w1=c*(ZK-ZH)/(ZK-ZE);yr=2.0;y0=-.6;hp=(ZK-ZH)/(yr-y0);d.FR=d.PAR='PCV_biale'
    zt_=ZH+hp*.6;w2=(ZK-zt_)/k;gp=[(0,zb),(L,zb),(L,ZE),(c+w2,zt_-.04),(c-w2,zt_-.04),(0,ZE)]
    w((0,0),(1,0),L,0,zb,[(2.75,1.5,1.45,1.4,'okno'),(6.6,1.5,1.45,1.4,'okno'),(c,4.75,1.35,1.4,'okno'),(c-2.35,4.85,.5,.75,'okno1'),(c+2.35,4.85,.5,.75,'okno1')],T,prof=gp)
    w((L,0),(0,1),D,ZE,zb,[(2.5,1.5,1.4,1.4,'okno'),(6.5,1.5,1.4,1.4,'okno')],T);w((L,D),(-1,0),L,0,zb,[(c,4.75,1.35,1.4,'okno')],T,prof=gp);w((0,D),(0,-1),D,ZE,zb,[(8.6,1.5,1.2,1.4,'okno')],T)
    for x in (-.0,L): bx('Tynk_7b',x-.02,x+.02,-.02,0,zb,ZE)
    for _ in range(16): x,z=rng.uniform(.4,8.8),rng.uniform(-.2,1.1);a,b=rng.uniform(.2,.6),rng.uniform(.08,.22);hull('Tynk_7b',[[x+a*np.cos(t)*rng.uniform(.8,1.1),-e,z+b*np.sin(t)*rng.uniform(.8,1.1)] for t in np.linspace(0,6.28,15)[:-1] for e in (.002,.005)])
    M_=('Dach_7','Dach_7b');X0,X1,Y1=-.65,L+.65,D+.6
    for s in (0,1):
        a,b=(X0,c-w1) if s==0 else (X1,c+w1);gont([(a,y0),(b,y0),(c,yr),(c,D-yr),(b,Y1),(a,Y1)],lambda x,y:s_(x)+.06,M_,(1-2*s,0),.33,.028);deska((a,y0,s_(a)+.06),(a,Y1,s_(a)+.06),'Obw_7',.2);cyl('Obw_7',[a-.08*(1-2*s),y0,s_(a)+.02],[a-.08*(1-2*s),Y1,s_(a)+.02],.065,8)
        for y in (y0,Y1): deska((a,y,s_(a)+.06),(b,y,ZH+.06),'Obw_7',.2)
    gont([(c-w1,y0),(c+w1,y0),(c,yr)],lambda x,y:ZH+hp*(y-y0)+.06,M_,(0,1),.33,.028);gont([(c-w1,Y1),(c+w1,Y1),(c,D-yr)],lambda x,y:ZH+hp*(Y1-y)+.06,M_,(0,-1),.33,.028)
    for y,y2 in ((y0,yr),(Y1,D-yr)): deska((c-w1,y,ZH+.06),(c+w1,y,ZH+.06),'Obw_7',.18);[listwa((c+e*w1,y,ZH+.09),(c,y2,ZK+.09),'Dach_7',.1) for e in (-1,1)]
    listwa((c,yr,ZK+.09),(c,D-yr,ZK+.09),'Dach_7')
    # daszek między piętrami na szczycie
    gont([(X0+.05,-.75),(X1-.05,-.75),(X1-.05,0),(X0+.05,0)],lambda x,y:4.15+.62*y,M_,(0,1),.3,.02);deska((X0+.05,-.75,3.69),(X1-.05,-.75,3.69),'Obw_7',.16)
    # przybudówka z podcieniem: kolumna i wejście od południa
    A=-2.9;zp=lambda x:2.78+(s_(.75)-2.78-.05)*(x+3.45)/4.2
    w((A,9.35),(0,-1),5.05,2.75,zb,[],'Tynk_7r');w((A,4.3),(1,0),2.9,3.3,zb,[(1.75,.12,1.0,2.1,'drzwi')],'Tynk_7r');w((0,9.35),(-1,0),2.9,3.3,zb,[],'Tynk_7r');bx('Drewno_rude',A+1.28,A+2.22,4.27,4.34,.12,2.2)
    for y in (2.75,4.2): bx('Tynk_7r',A-.02,A+.22,y,y+.24,zb,2.8)
    bx('Plyta',A-.3,0,2.5,4.3,zb,.1);gont([(-3.45,2.3),(.75,2.3),(.75,9.85),(-3.45,9.85)],lambda x,y:zp(x),M_,(1,0),.33,.028);deska((-3.45,2.3,2.78),(-3.45,9.85,2.78),'Obw_7',.16);[deska((-3.45,y,2.8),(.0,y,zp(0)+.02),'Obw_7',.16) for y in (2.3,9.85)];cyl('Obw_7',[-3.53,2.3,2.74],[-3.53,9.85,2.74],.06,8)
    # garaż z czerwoną bramą i niski budynek z tyłu
    ya,yb=10.6,15.2;gd=zr(-1.2,12.9)
    w((-.12,yb),(0,-1),yb-ya,2.55+gd,zb,[(2.3,gd+.02,2.5,2.05,'otwor')],'Tynk_7r');w((3.42,ya),(0,1),yb-ya,2.55+gd,zb,[],'Tynk_7r');w((3.42,yb),(-1,0),3.54,2.55+gd,zb,[],'Tynk_7r');bx('Brama_7r',-.1,-.04,yb-3.55,yb-1.05,gd+.02,gd+2.07);bx('Czern',-.11,-.06,yb-2.31,yb-2.29,gd+.02,gd+2.07)
    plaski((-.6,3.7,ya+.6,yb+.3),lambda x,y:2.55+gd,'Papa',.14,'Obw_7')
    w((5.85,17.7),(0,-1),7.1,2.8+gd,zb,[(2.5,1.1+gd,1.1,.9,'okno1')],'Tynk_7r');w((5.85,17.7),(1,0),0.01,.1,0,[],'Tynk_7r');w((14.1,17.75),(-1,0),8.25,2.8+gd,zb,[(4,1.1+gd,1.1,.9,'okno1')],'Tynk_7r');w((14.1,12.2),(0,1),5.55,2.8+gd,zb,[],'Tynk_7r');w((9.05,12.2),(1,0),5.05,2.8+gd,zb,[(1.6,.05+gd,1.0,2.1,'drzwi')],'Tynk_7r');w((9.05,10.6),(0,1),1.6,2.8+gd,zb,[],'Tynk_7r')
    plaski((5.6,14.4,11.2,18.0),lambda x,y:2.8+gd,'Papa',.14,'Obw_7')
    for i in range(26): z=gd+.08+.13*(i//5);x,y=-1.0+rng.normal(0,.04),yb-.1+.3*(i%5)-.2;hull('Worek_bialy',np.array([x,y,z])+np.array([[a,b,e] for a in (-.28,.28) for b in (-.14,.14) for e in (-.05,.06)])*rng.uniform(.85,1.1,(8,3)))
    bx('Klinkier',c-.95,c-.3,7.0,7.6,7.2,9.55);bx('Beton_stary',c-1.0,c-.25,6.95,7.65,9.55,9.63)
    # ogrodzenie: różowe filary z ceglanym daszkiem, brama i furtka ze sztachet, tabliczka
    P0,P1,P2=_p7;v=(P1-P0)/np.hypot(*(P1-P0));n=np.array([-v[1],v[0]]);n=n if n@(np.array([c,0])-P0)>0 else -n
    for p in (P0,P1,P2):
        g=G(p)[2];C=lambda r,z:[[*(p+v*a*r+n*b*r),z] for a in (-1,1) for b in (-1,1)];hull('Tynk_7f',C(.14,g-.5)+C(.14,g+1.5));hull('Cegla_ruda2',C(.19,g+1.5)+C(.19,g+1.58)+[[*(p+v*a*.19),g+1.75] for a in (-1,1)])
    l=np.hypot(*(P1-P0))/2-.17;skrzydlo(G,P0+v*.16,n-.12*v,v,l,w_sztach,'Brama_7',1.0,.1);skrzydlo(G,P1-v*.16,n+.12*v,-v,l,w_sztach,'Brama_7',1.0,.1);l=np.hypot(*(P2-P1))-.33;skrzydlo(G,P2-v*.16,-v,n,l,w_sztach,'Brama_7',1.0,.1)
    t=(P1+P2)/2;g=G(t)[2];hull('Zielona_tab',[[*(t+v*a-n*b),g+z] for a in (-.15,.15) for b in (.05,.065) for z in (.92,1.18)]);napis('PCV_biale','11',.13,(*(t-n*.066),g+1.08),tuple(v),tuple(-n),.004)
    R=lambda *X:[U7.l(*p) for p in X];siatka(G,R((128.1,-24.6),(133.6,-29.6),(138.5,-35.6)));siatka(G,R((142.4,-41.6),(147.0,-49.6),(151.0,-57.5)));siatka(G,R((123.6,-20.6),(118.6,-15.9),(114.6,-9.6)))
    # stara furtka w siatce, otwarta
    a,b=R((138.6,-35.8),(142.3,-41.4));v2=(b-a)/np.hypot(*(b-a));n2=np.array([-v2[1],v2[0]]);n2=n2 if n2@n>0 else -n2
    for p in (a,b): slupek(G,p,'Metal_brazowy',1.5,.05)
    skrzydlo(G,a+v2*.07,v2*.96+n2*.28,v2,3.1,w_siatka,'Metal_brazowy',1.35,.08);skrzydlo(G,b-v2*.07,n2,-v2,np.hypot(*(b-a))-3.3,w_siatka,'Metal_brazowy',1.35,.08)
    # słup, biały krzak przy nim, strzyżony bukszpan
    sl=U7.l(129.4,-27.4);mo.postaw(zr,'Slup_drewniany',float(sl[0]),float(sl[1]),(1,0))
    for p,m,nn in ((U7.l(128.9,-27.0),'Krzak_srebrny',150),(U7.l(123.0,-19.6),'Kwiat_fiolet',60),(U7.l(123.0,-19.6),'Liscie_dom',120)):
        for _ in range(nn): leaf(G(p+rng.normal(0,.3,2),abs(rng.normal(.45,.32))),rng,rng.uniform(.12,.26),m,6,.06)
    for p in R((129.4,-19.8),(130.6,-21.0)): g=G(p)[2];hull('Beton_jasny',[[p[0]+a,p[1]+b,g+z] for a in (-.45,.45) for b in (-.25,.25) for z in (-.1,.32)]);[leaf([p[0]+rng.uniform(-.4,.4),p[1]+rng.uniform(-.2,.2),g+.4],rng,.16,['Liscie_dom','Kwiat_petunia'][i%2],5,.05) for i in range(16)]
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- 23
_g23=[U23.l(*p) for p in ((110.0,-1.4),(112.0,-5.6))]
DR23=[('Podjazd_23a','Plac',[tuple(U23.l(*p)) for p in ((107.9,-2.3),(110.4,-3.1),(118.9,2.7),(126.1,6.0),(132.6,9.3),(132.2,10.2),(125.7,6.9),(118.4,3.6),(110.2,-2.0),(107.4,-1.2))]),('Podjazd_23b','Plac',[tuple(U23.l(*p)) for p in ((109.0,-5.2),(111.6,-5.0),(120.1,.9),(127.2,4.2),(133.6,7.4),(133.2,8.3),(126.8,5.1),(119.6,1.8),(111.2,-4.0),(108.6,-4.0))])]
def d23(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(23);T='Tynk_23';B='Beton_23';zb=-1.2;L,D=8.49,8.9;H=7.0;d.FR=d.PAR='PCV_biale'
    w((0,0),(1,0),L,H,zb,[(2.3,1.95,1.25,1.4,'okno'),(5.95,1.95,1.25,1.4,'okno'),(2.3,4.75,1.25,1.4,'okno'),(5.95,4.75,1.25,1.4,'okno')],T)
    for x in (2.3,5.95):
        for a in np.linspace(-.55,.55,8): cyl('Metal_brazowy',[x+a,-.05,1.95],[x+a,-.05,3.35],.01,4)
        for z in (2.3,3.0): cyl('Metal_brazowy',[x-.62,-.05,z],[x+.62,-.05,z],.01,4)
    w((L,0),(0,1),D,H,zb,[(1.35,1.05,.85,2.2,'balkon'),(2.75,1.85,1.6,1.4,'okno'),(6.5,1.85,1.5,1.4,'okno'),(1.35,3.85,.85,2.25,'balkon'),(2.75,4.7,1.6,1.4,'okno'),(6.5,4.7,1.5,1.4,'okno')],T)
    w((L,D),(-1,0),L+2.67,H,zb,[(2.2,1.95,1.3,1.4,'okno'),(5.8,1.95,1.3,1.4,'okno'),(2.2,4.75,1.3,1.4,'okno'),(5.8,4.75,1.3,1.4,'okno')],T)
    w((-2.67,D),(0,-1),5.7,6.75,zb,[(3.5,4.35,.85,1.5,'okno1')],T);w((-2.67,3.2),(1,0),2.67,6.75,zb,[(.7,4.6,.6,1.2,'okno1'),(1.9,3.75,.85,2.15,'balkon')],T);w((0,3.2),(0,-1),3.2,H,zb,[],T);bx(T,-2.6,.05,3.3,D-.1,6.5,6.8)
    bx('Tynk_23b',-.02,L+.02,-.02,0,zb,.55);bx('Tynk_23b',L,L+.02,0,D,zb,.55)
    plaski((-.15,L+.5,-.5,D+.5),lambda x,y:H+.10-.012*x,'Papa',.17,'Obrobka_23');plaski((-3.0,-.15,2.9,D+.5),lambda x,y:6.78,'Papa',.16,'Obrobka_23')
    for x,y in ((.12,-.1),(L-.1,-.1)): cyl('Obw_16',[x,y,H],[x,y,.1],.05,8)
    # balkon od południa, na piętrze; na dole taras
    y0,y1=.35,5.0;bx('Beton_stary',L,L+1.25,y0,y1,3.62,3.8);bx('Brama_23',L+1.22,L+1.27,y0,y1,3.6,3.84);bx('Beton_stary',L,L+1.25,y0,y1,zb,.98)
    for z in (3.8,.98):
        for a,b in (((L,y0),(L+1.22,y0)),((L+1.22,y0),(L+1.22,y1)),((L+1.22,y1),(L,y1))):
            a,b=np.array(a),np.array(b);n=max(2,round(np.hypot(*(b-a))/.12))
            for e in (.08,.95): cyl('Roz_23',[*a,z+e],[*b,z+e],.018,5)
            for i in range(n+1): p=a+(b-a)*i/n;cyl('Roz_23',[*p,z+.08],[*p,z+.95],.009,4)
    # parterowa przybudówka z podcieniem
    za=lambda x:2.95+(x+8.6)*.075
    w((-8.2,9.04),(0,-1),9.04,2.95,zb,[(2.25,.85,1.5,1.45,'okno'),(6.5,1.9,.95,.5,'okno1')],B);w((-8.2,0),(1,0),3.5,3.1,zb,[(1.7,1.55,.85,.6,'okno1')],B);w((-4.7,0),(0,-1),2.76,3.2,zb,[(1.35,.05,.95,2.1,'drzwi')],B);bx('PCV_biale',-4.73,-4.67,-1.82,-.88,.05,2.15);bx('Szyba',-4.74,-4.7,-1.55,-1.15,1.2,1.9)
    w((-4.7,-2.76),(1,0),2.03,3.25,zb,[(1.0,1.2,.95,.85,'okno1')],B);w((-2.67,-2.76),(0,1),6.0,3.3,zb,[],B);w((-2.67,D+.14),(-1,0),5.53,3.3,zb,[(2.5,1.0,1.2,1.2,'okno')],B);bx('Cegla_23',-4.6,-2.75,-2.79,-2.74,2.5,3.2);bx('Cegla_23',-8.1,-4.75,-.03,.02,2.35,3.0)
    bx('Deski_siwe',-8.15,-7.97,-2.85,-2.67,-.8,3.0);bx('Beton_stary',-8.3,-4.7,-2.95,0,zb,.04)
    for P in ((-8.6,0.,-.1,D+.5),(-8.6,-2.35,-3.1,-.1)):
        x0,x1,a,b=P;hull('Papa_czerw',[[x,y,za(x)+h] for x in (x0,x1) for y in (a,b) for h in (.05,.13)]);deska((x0,a,za(x0)+.1),(x0,b,za(x0)+.1),'Obrobka_23',.18)
    for a,b in (((-8.6,-3.1),(-2.35,-3.1)),((-8.6,D+.5),(0,D+.5)),((-2.35,-3.1),(-2.35,-.1))): deska((*a,za(a[0])+.1),(*b,za(b[0])+.1),'Obrobka_23',.18)
    for a,b in (((-2.3,-.05),(-.05,-.05)),((-2.3,-.05),(-2.3,3.1))):
        a,b=np.array(a),np.array(b);n=round(np.hypot(*(b-a))/.12);z=za(-2)+.12
        for e in (.05,.95): cyl('Metal_brazowy',[*a,z+e],[*b,z+e],.018,5)
        for i in range(n+1): p=a+(b-a)*i/n;cyl('Metal_brazowy',[*p,z],[*p,z+.95],.009,4)
    for x,y in ((1.2,5.6),(3.4,6.3)): bx('Beton_mur',x,x+.8,y,y+.6,H,H+.95);bx('Beton_stary',x-.06,x+.86,y-.06,y+.66,H+.95,H+1.03)
    bx('Klinkier',-2.0,-1.5,7.2,7.7,6.8,7.6);bx('Beton_mur',-6.0,-5.6,4.2,4.6,3.1,4.0)
    for x,y,h in ((2.2,5.2,2.6),(-1.7,7.4,1.6)): cyl('Metal',[x,y,H],[x,y,H+h],.02,5);[cyl('Metal',[x-.3,y,H+h-.5+i*.12],[x+.3,y,H+h-.5+i*.12],.007,4) for i in range(4)]
    # graty przed wejściem
    for i in range(12): a=np.array([-6.9+rng.normal(0,.5),-2.2+rng.normal(0,.3),.1+i*.045]);hull('Deski_siwe' if i%3 else 'Drewno_ciete2',[a+np.array([e*.9,e*.2*(i%4-1.5)+f_,h]) for e in (-1,1) for f_ in (-.07,.07) for h in (0,.04)])
    for x,y,m in ((-7.6,-.5,'Kubel_nieb'),(-7.0,-.45,'Kubel_nieb'),(-5.6,-.4,'Grafit')): cyl(m,[x,y,.04],[x,y,.5],.22,10)
    # brama przy Kupieckiej
    P0,P1=_g23;v=(P1-P0)/np.hypot(*(P1-P0));n=np.array([-v[1],v[0]]);n=n if n@(-P0)>0 else -n
    for p in (P0,P1): slupek(G,p,'Brama_23',1.6,.06)
    l=np.hypot(*(P1-P0))/2-.07;skrzydlo(G,P0+v*.07,v,n,l,w_loki,'Brama_23',1.3,.34);skrzydlo(G,P1-v*.07,-v,n,l,w_loki,'Brama_23',1.3,.34)
    g=G(P0+v*.3)[2];c_=P0+v*.32-n*.07;hull('Skrzynka_br',[[*(c_+v*a-n*b),g+z] for a in (-.14,.14) for b in (0,.1) for z in (.98,1.42)])
    R=lambda *X:[U23.l(*p) for p in X];siatka(G,R((109.9,-1.1),(106.6,7.4),(103.8,14.5)));siatka(G,R((112.2,-5.9),(119.0,-1.6),(128.0,2.6)))
    for p in R((117.5,5.2),(119.0,6.1),(116.0,7.6)): [leaf(G(p+rng.normal(0,.3,2),abs(rng.normal(.4,.3))),rng,rng.uniform(.14,.3),['Trawa_kepka','Liscie_dom'][i%2],7,.06) for i in range(50)]
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- garaż 138 z malunkiem (wzór własny, abstrakcyjny)
def d138(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(138);L,D=5.44,4.9;T='Tynk_138';zb=-.9
    w((0,0),(1,0),L,3.15,zb,[],T);w((L,0),(0,1),D,3.05,zb,[(3.2,2.0,.75,.6,'okno1'),(1.1,.02,1.0,2.0,'drzwi')],T);bx('Pom_138',L-.03,L+.03,.62,1.58,.02,2.0);w((L,D),(-1,0),L,2.95,zb,[(2.7,.02,2.6,2.2,'otwor')],T);bx('Drzwi_rdzawe',1.45,4.05,D-.05,D+.03,.02,2.22);w((0,D),(0,-1),D,3.05,zb,[],T)
    plaski((-.3,L+.3,-.3,D+.3),lambda x,y:3.14-.03*y,'Papa',.13,'Blacha_szara')
    def bl(m,cx,cz,r,s,k,nn=26):
        hull(m,[[cx+r*(1+.16*np.sin(3*t+s))*np.cos(t),-k-e,cz+r*s*(1+.12*np.cos(5*t))*np.sin(t)] for t in np.linspace(0,6.28,nn)[:-1] for e in (0,.002)])
    for i in range(9): bl('Graf_nieb',.9+i*.36,2.1+.28*np.sin(i*1.7),.3,.9,.004+i*.0004);bl('Graf_biel',.95+i*.36,2.14+.28*np.sin(i*1.7),.15,.9,.010+i*.0004)
    for i,m in enumerate(('Graf_czerw','Pom_138','Graf_ziel','Graf_zolty','Graf_nieb','Graf_czerw','Pom_138')): bx('Grafit',.18+i*.72,.86+i*.72,-.004,0,.12,1.32);bl(m,.52+i*.72,.72,.3,1.6,.006);bl('Graf_biel',.46+i*.72,.8+.1*(i%2),.1,1.8,.01);bl('Grafit',.6+i*.72,.6-.1*(i%2),.08,1.5,.012)
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- łąka z trafostacją przy skrzyżowaniu z Zapłociem
DRL=[('Wjazd_laka','Pobocze',[(73.8,80.2),(75.6,77.6),(78.2,78.4),(83,79.6),(88,79.4),(88,81.0),(82.5,81.6),(77.4,81.4)])]
TRAFO=np.array([83.4,85.6])
def laka(zr):
    d.G={};bx,q,cyl=d.bx,d.quad,d.cyl;rng=np.random.default_rng(105);G=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h]
    g=G(TRAFO)[2];X,Y=TRAFO;P=lambda x,y,z:[X+x,Y+y,g+z]
    for y in (0,-.62): cyl('Beton_slup',P(0,y,-.6),P(.0,y*.55-.02,10.2),.15,10);cyl('Czern',P(.17,y,1.5),P(.1,y*.55,9.6),.04,6)
    for z in np.arange(1.2,9.6,1.4): bx('Beton_slup',X-.07,X+.07,Y-.6,Y,g+z,g+z+.12)
    # poprzeczniki, izolatory, odłączniki
    izo=lambda p,h=.28:[cyl('Izolator',[p[0],p[1],p[2]+i*h/4],[p[0],p[1],p[2]+i*h/4+.04],.07-.006*i,8) for i in range(4)]+[cyl('Metal_ciemny',p,[p[0],p[1],p[2]+h],.018,5)]
    for z,r in ((9.7,1.15),(8.9,.95),(6.6,.8)):
        bx('Metal_ciemny',X-.06,X+.06,Y-r-.25,Y+r,g+z,g+z+.09);[izo(P(0,y,z+.09)) for y in np.linspace(-r-.15,r-.1,3)]
    for y in (-.9,-.2,.6):
        K=[P(0,y,9.75),P(-.45,y+.25,9.2),P(-.35,y+.3,8.1),P(.15,y*.6+.4,6.9),P(0,y*.4+.9,4.4)]
        for a,b in zip(K[:-1],K[1:]): cyl('Czern',a,b,.012,4)
    # podest z transformatorem i barierką po stronie północnej
    bx('Metal',X-.75,X+.75,Y+.1,Y+2.6,g+2.95,g+3.05)
    for x in (-.7,.7): cyl('Metal',P(x,2.0,2.98),P(x*.2,.1,1.7),.04,6)
    bx('Trafo_szary',X-.42,X+.42,Y+.35,Y+1.45,g+3.1,g+4.15);[bx('Trafo_szary',X-.56,X+.56,Y+.42+i*.12,Y+.45+i*.12,g+3.2,g+4.02) for i in range(9)];[izo(P(x,.9,4.15),.3) for x in (-.25,0,.25)];cyl('Trafo_szary',P(-.3,1.35,4.35),P(.3,1.35,4.35),.12,10)
    R=[(-.7,1.55),(-.7,2.55),(.7,2.55),(.7,1.55)]
    for a,b in zip(R[:-1],R[1:]):
        for z in (3.55,4.15): cyl('Metal_jasny',P(*a,z),P(*b,z),.022,6)
    for a in R: cyl('Metal_jasny',P(*a,3.0),P(*a,4.15 if a[1]>2 else 4.5),.022,6)
    # szafka na słupku
    bx('Trafo_jasny',X-.35,X+.3,Y-1.35,Y-.8,g+.25,g+1.55);hull('Trafo_jasny',[P(a,b,z) for a in (-.42,.37) for b in (-1.42,-.73) for z in (1.55,1.62)]+[P(0,b,1.72) for b in (-1.42,-.73)]);bx('Beton_stary',X-.3,X+.25,Y-1.3,Y-.85,g-.4,g+.25);bx('Metal_ciemny',X-.36,X-.35,Y-1.08,Y-1.07,g+.35,g+1.5)
    mo.postaw(zr,'Slup_drewniany',77.4,87.9,(.6,.8));a=G((77.7,87.6));bx('Beton_jasny',a[0]-.12,a[0]+.12,a[1]-.12,a[1]+.12,a[2]-.3,a[2]+1.0)
    mo.postaw(zr,'Slup_drewniany',104.5,108.5,(.6,.8))
    siatka(G,[(77.2,82.0),(77.6,86.4),(80.6,90.6),(91.8,101.8),(107.4,113.4),(120.8,123.4)]);siatka(G,[(77.2,78.0),(79.2,74.2),(82.4,67.4),(88.2,53.2),(95.2,36.6),(100.3,22.6),(103.7,14.8)])
    # zarośla i baldachy przy płotach
    for p,nn,s in ((( 78.6,85.6),150,(1.0,1.6)),((81.2,87.6),200,(1.5,1.0)),((79.4,81.2),90,(.7,.7)),((79.0,76.0),170,(.7,1.4)),((81.4,71.0),150,(.7,1.8)),((84.8,62.5),110,(.7,2.0)),((90.2,50),110,(.7,2.4)),((96.0,36),90,(.7,2.0))):
        for _ in range(nn): z=abs(rng.normal(.45,.35));leaf(G((p[0]+rng.normal(0,s[0]*.6),p[1]+rng.normal(0,s[1]*.6)),z),rng,rng.uniform(.14,.36),['Trawa_kepka','Liscie_jasne','Liscie_dom','Trawa_sucha'][int(rng.choice(4,p=[.35,.3,.2,.15]))],7,.07)
    for _ in range(120):
        p=np.array([80.8,87.2])+rng.normal(0,1,2)*[1.6,1.1];c=G(p,rng.uniform(.6,1.15));cyl('Liscie_jasne',G(p),c,.008,3);hull('Kwiat_bialy',[[c[0]+.07*np.cos(t),c[1]+.07*np.sin(t),c[2]+e] for t in np.linspace(0,6.28,7)[:-1] for e in (0,.02)])
    return d.G
_r=np.random.default_rng(1607)
def _t(u,g,op): return lambda M_,x,y,h,w,o:(M_,*[float(v) for v in u.W(x,y)],float(h),float(w),o,g,op)
a,b,c=_t(U16,'016','Dom 16'),_t(U7,'007','Dom 7'),_t(U23,'023','Dom 23');e,s7,l_=_t(SW,'105','Łąka przy Zapłociu'),_t(SW,'007','Dom 7'),_t(SW,'023','Dom 23')
DRZ=[a('Cypress',-1.0,-3.3,7.6,1.9,'Żywotnik kolumnowy'),a('Cypress',2.5,-3.6,8.4,3.4,'Żywotnik (tuja)'),a('Cypress',8.9,-5.4,8.8,4.2,'Żywotnik (tuja)'),a('Cypress',10.9,-5.8,8.2,3.8,'Żywotnik (tuja)'),a('Cypress',14.2,-5.6,8.2,3.0,'Żywotnik (tuja)'),a('Plantation pine',13.6,-3.6,11.5,6.8,'Świerk pospolity'),a('Fruit tree',-13.5,8,5.2,5.4,'Czereśnia'),a('Fruit tree',-10,12.5,4.4,4.2,'Jabłoń'),a('Birch',-6.5,16,9.5,4.4,'Brzoza brodawkowata'),a('Beech',21.8,-4.2,6.6,5.2,'Ostrokrzew'),a('Walnut',19.5,9,7,6.5,'Drzewo owocowe')]
DRZ+=[s7('Plantation pine',121.4,-14.6,8.2,4.2,'Świerk pospolity'),s7('Hazel',119.0,-12.2,4.2,4.2,'Bez lilak'),s7('Hazel',122.8,-10.9,4.6,4.4,'Bez lilak'),s7('Pine',130.6,-25.0,9.0,6.6,'Sosna zwyczajna'),s7('Pine',145.6,-43.4,10.5,8.6,'Sosna czarna'),s7('Fruit tree',152.5,-38.0,5.2,5.0,'Czereśnia'),s7('Fruit tree',157,-31,4.8,4.8,'Wiśnia'),s7('Birch',156.5,-46,10,4.2,'Brzoza brodawkowata'),s7('Cypress',136.6,-23.2,6.4,1.9,'Jałowiec'),s7('Cypress',137.9,-24.0,6.0,1.8,'Jałowiec'),s7('Bush',141.5,-27.5,1.5,2.4,'Bukszpan'),s7('Bush',143.6,-26.4,1.4,2.2,'Bukszpan')]
DRZ+=[s7('Cypress',129.6+i*1.18,-24.2-i*1.28,float(_r.uniform(5.4,6.8)),2.6,'Żywotnik (tuja)') for i in range(8)]+[s7('Cypress',115.4+i*1.25,-9.6-i*1.35,float(_r.uniform(1.3,1.9)),.9,'Młoda tuja') for i in range(5)]
DRZ+=[l_('Plantation pine',x,y,h,h*.48,'Świerk srebrny' if i%3==0 else 'Świerk pospolity') for i,(x,y,h) in enumerate(((106.9,8.2,6.6),(108.2,4.4,8.0),(110.2,7.4,7.2),(109.6,11.6,6.2),(112.6,4.2,5.4),(113.4,9.4,7.4),(111.2,.8,4.6),(106.0,12.2,5.0)))]+[l_('Hazel',104.4,16.4,3.0,3.6,'Bez lilak'),l_('Bush',115.6,13.4,1.7,1.7,'Krzew liściasty'),l_('Bush',116.8,10.6,1.6,1.6,'Krzew liściasty'),l_('Cypress',118.3,4.6,1.5,.8,'Młoda tuja'),l_('Cypress',120.3,5.4,1.3,.8,'Młoda tuja'),l_('Cypress',122.2,.8,3.2,1.0,'Jałowiec'),l_('Cypress',124.6,1.9,2.8,1.0,'Jałowiec'),l_('Walnut',134.6,15.2,7.2,6.5,'Orzech włoski'),l_('Walnut',141,22.5,6.5,6,'Drzewo owocowe')]
DRZ+=[e(['Walnut','Hornbeam','Beech','Hazel'][i%4],141.5+float(_r.normal(0,1.6))+(92-y)*.16,y,float(_r.uniform(5.2,9.5)),float(_r.uniform(5,7.5)),['Orzech włoski','Drzewo liściaste','Drzewo liściaste','Leszczyna'][i%4]) for i,y in enumerate(np.arange(104,36,-6.2))]+[e('Beech',146,30.5,10.5,8,'Drzewo liściaste'),e('Hazel',79.4,88.4,2.6,2.4,'Zarośla'),e('Bush',82.6,66.5,1.8,2.0,'Zarośla'),e('Bush',94.2,40.4,1.6,1.9,'Zarośla')]
