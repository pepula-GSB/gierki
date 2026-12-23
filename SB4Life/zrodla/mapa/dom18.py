# Budynek 18: hala po pożarze, dobudówka z graffiti, rampa „SB”, trafo, zjazd ze Szklanej.
# Układ: x wzdłuż budynku na wschód (ku Szklanej), y na północ; (0,0) = płd.-zach. narożnik dobudówki.
import numpy as np, trimesh, dom62 as d, dom143 as p, las
from dom85 import leaf
Bp=np.array([184.8,170.1]);ex=np.array([26.7,10.]);ex/=np.hypot(*ex);ey=np.array([-ex[1],ex[0]]);toW=lambda x,y:Bp+ex*x+ey*y
RX0,RX1,RY=26.4,33.5,-5.8           # rampa (wyliczona z trzech zdjęć)
SPALONA=False                       # True = stan po pożarze z 2017, False = nowe zdjęcia (zielony dach)
ZJAZD=[(49.5,-7.3),(50.2,-5.4),(48.6,-2.6),(45.2,.4),(42,2.6),(38.5,3.6),(33.3,3.4),(33.3,13.6),(41,13),(46.5,8.6),(50.2,3.4),(53.2,-.8),(56.5,-4.2),(60.5,-5.6),(61,-7.3)]
def ribbon(m,P,w,org,u,n,k):
    """płaska kreska na ścianie: P=[(s,z)], org – początek, u – kierunek ściany, n – normalna, k – odsunięcie"""
    P=np.array(P,float);F=lambda s,z:np.array([*(np.array(org)+np.array(u)*s+np.array(n)*k),z])
    for a,b in zip(P[:-1],P[1:]):
        v=b-a;l=np.hypot(*v)
        if l<1e-6: continue
        t=np.array([-v[1],v[0]])/l*w/2;Q=[F(*(a+t)),F(*(a-t)),F(*(b-t)),F(*(b+t))];d.quad(m,*Q);d.quad(m,*Q[::-1])
    for c in P:
        R=[F(*(c+w/2*np.array([np.cos(t),np.sin(t)]))) for t in np.linspace(0,2*np.pi,9)[:-1]]
        for i in range(1,7): d.add(m,[R[0],R[i],R[i+1]]);d.add(m,[R[0],R[i+1],R[i]])
def arc(cx,cy,rx,ry,a,b,n=12): return [(cx+rx*np.cos(t),cy+ry*np.sin(t)) for t in np.radians(np.linspace(a,b,n))]
S_=arc(.5,1.42,.36,.36,20,270)+arc(.5,.62,.36,.44,90,-160)
B_=[(1.25,.2),(1.25,1.78)]+arc(1.32,1.42,.38,.36,90,-90)+arc(1.32,.63,.46,.43,90,-90)+[(1.25,.2)]
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(18);T='Tynk_hala_bialy';d.FR=d.PAR='Drewno_ciemne'
    R=zr(30,-9)+.07;ZS=R+1.09;ZA=R+3.62;ZE=R+4.35;ZR=R+6.35;zb=R-1.5
    hull=lambda m,P:d.add(m,trimesh.convex.convex_hull(np.array(P,float)).triangles)
    # --- dobudówka: część wschodnia wysunięta, zachodnia cofnięta
    XS=23.2
    for a,b,y,top in ((0,XS,.22,ZA-.12),(XS,28.5,0,ZA)):
        bx(T,a,b,y,5.9,zb,top);bx('Beton_stary',a-.02,b+.02,y-.05,y+.1,zb,ZS+.2)
        hull('Blacha_jasna',[[x,yy,z] for x in (a-.12,b+.3) for yy,z in ((y-.35,top-.02),(y-.35,top+.26),(5.95,top+.5),(5.95,top+.2))])
    cyl('Rdza',[XS,-.07,ZS],[XS,-.07,ZA],.055,8)
    # drzwi przesuwne i ościeżnica od wschodu
    X=28.5;BR='Metal_jasny' if SPALONA else 'Blacha_brazowa';bx(BR,X-.02,X+.07,2.35,4.55,ZS+.04,ZS+2.3);bx('Metal_ciemny',X,X+.12,2.2,4.75,ZS+2.3,ZS+2.4)
    for i in range(15): y=2.37+i*.145; bx(BR,X+.07,X+.092,y,y+.085,ZS+.04,ZS+2.28)
    bx('Czern',X-.01,X+.04,.75,.95,ZS+.35,ZS+.7);cyl('Metal_ciemny',[X+.1,5.75,ZS],[X+.1,5.75,ZA],.05,8)
    # --- hala
    H0,H1,Y0,Y1=-1.83,28.5,5.9,12.28;ym=(Y0+Y1)/2
    bx('Tynk_hala_brud',H0,H1-.3,Y0,Y0+.3,zb,ZE);bx('Tynk_hala_brud',H0,H1-.3,Y1-.3,Y1,zb,ZE);bx('Tynk_hala_brud',H0,H0+.3,Y0,Y1,zb,ZE);bx(T,H1-.3,H1,Y0,Y1,zb,ZE);bx('Beton_stary',H0,H1,Y0,Y1,zb,ZS+.05)
    for x in np.arange(1,27,4.2): bx('Czern',x,x+1.5,Y1-.02,Y1+.03,ZS+1.1,ZS+2.2);bx('Drewno_szare',x-.08,x+1.58,Y1+.0,Y1+.05,ZS+1.0,ZS+1.1)
    bx('Metal_jasny',H1-.01,H1+.05,8.9,9.95,ZS+.05,ZS+2.15);bx('Drewno_szare',H1-.01,H1+.04,8.78,10.07,ZS+2.15,ZS+2.28);bx('Czern',H1-.01,H1+.04,6.9,7.5,ZS+1.2,ZS+1.9)
    if SPALONA:
        # szczyt wschodni z desek
        for i in range(30):
            a=Y0+(Y1-Y0)*i/30;b=a+(Y1-Y0)/30-.015;f=lambda y:ZE+(ZR-ZE)*(1-abs(y-ym)/(ym-Y0))
            hull('Deski_ciemne' if rng.random()<.6 else 'Deski_szare',[[x,y,z] for x in (H1-.1,H1-.05+rng.uniform(0,.02)) for y in (a,b) for z in (ZE-.02,f(y)-.02)])
        q('Czern',[H1-.14,Y0,ZE],[H1-.14,Y1,ZE],[H1-.14,ym,ZR],[H1-.14,ym,ZR])
        # więźba; zachodnia część spalona
        XB=11.2;OV=.4;sl=(ZR-ZE)/(ym-Y0);xs=np.arange(H0+.2,H1-.2,1.25)
        for i,x in enumerate(xs):
            m='Zweglone' if 2.6<x<XB else 'Drewno_szare'
            for s in (-1,1):
                if 3<x<XB and rng.random()<.14: continue
                a=np.array([x,ym+s*(ym-Y0+OV),ZE-sl*OV]);b=np.array([x+(rng.uniform(-.12,.12) if x<XB else 0),ym,ZR-.06])
                o=np.array([0,0,.09]);hull(m,[v+[k,0,0]+z*o for v in (a,b) for k in (-.045,.045) for z in (-1,1)])
            bx(m,x-.04,x+.04,Y0,Y1,ZE-.02,ZE+.1)
        # łaty i kalenica nad spaloną częścią, strzępy płyt
        for s in (-1,1):
            for t in (.08,.32,.56,.8,.97):
                x1=XB+.5 if t<.2 else rng.uniform(3.4,6.5);y=ym+s*(ym-Y0+OV)*(1-t);z=ZE-sl*OV+(ZR-ZE+sl*OV)*t+.1
                hull('Drewno_szare' if t<.6 else 'Zweglone',[[x,y+k,z+h] for x in (H0-.3,x1) for k in (-.04,.04) for h in (-.03,.03)])
        def sheet(x0,x1,t0,t1,s,dz=.15,m='Eternit_falisty'):
            n=max(2,int((x1-x0)/.09));X_=np.linspace(x0,x1,n+1);P=lambda x,t,i:[x,ym+s*(ym-Y0+OV)*(1-t),ZE-sl*OV+(ZR-ZE+sl*OV)*t+dz+(.045 if i%2 else 0)]
            for i in range(n):
                Q=[P(X_[i],t0,i),P(X_[i+1],t0,i+1),P(X_[i+1],t1,i+1),P(X_[i],t1,i)];d.quad(m,*Q);d.quad(m,*Q[::-1])
        for s in (-1,1):
            sheet(XB+.6,H1+.35,0,.5,s,.17);sheet(XB+.3,H1+.35,.48,1,s,.2)
            x=H0-.3
            while x<XB+.4:
                l=rng.uniform(.5,1.0)
                if x<3.2 or x>9.4 or rng.random()<.12: sheet(x,min(x+l,XB+.6),rng.uniform(.62,.82) if x<3.2 else rng.uniform(.1,.6),1 if x<3.2 else rng.uniform(.7,1),s,.18)
                x+=l
        cyl('Eternit_falisty',[XB+.3,ym,ZR+.2],[H1+.35,ym,ZR+.2],.13,8)
        for _ in range(26):
            x=rng.uniform(2.5,11);y=rng.uniform(.6,5);z=ZA+.15+.05*y+rng.uniform(0,.12);a=rng.uniform(0,3.14);l=rng.uniform(.4,1.2);v=np.array([np.cos(a),np.sin(a),0])*l/2;n=np.array([-np.sin(a),np.cos(a),0])*rng.uniform(.04,.22);c=np.array([x,y,z])
            hull('Zweglone' if rng.random()<.4 else 'Eternit_falisty',[c+i*v+j*n+[0,0,k+i*.05] for i in (-1,1) for j in (-1,1) for k in (0,.03)])
        cx=15.1;bx('Cegla_ciemna',cx-.32,cx+.32,ym-.95,ym-.4,ZR-1.2,ZR+.75);hull('Metal_ciemny',[[cx+a*.42,ym-.67+b*.38,ZR+.95] for a in (-1,1) for b in (-1,1)]+[[cx,ym-.67,ZR+1.25]]);bx('Czern',cx-.25,cx+.25,ym-.88,ym-.47,ZR+.75,ZR+.95)
    else:
        # nowa blacha trapezowa: dach i oba szczyty
        sl=(ZR-ZE)/(ym-Y0);OV=.4;f=lambda y:ZE+(ZR-ZE)*(1-abs(y-ym)/(ym-Y0));n=int((H1-H0+.7)/.22)
        for s_ in (-1,1):
            y0=ym+s_*(ym-Y0+OV);z0=ZE-sl*OV+.12;z1=ZR+.12;A,B=[H0-.35,y0,z0],[H1+.35,y0,z0];C_,D_=[H1+.35,ym,z1],[H0-.35,ym,z1]
            q('Blacha_zielona',A,B,C_,D_);q('Blacha_zielona',D_,C_,B,A)
            for k in range(n+1):
                x=H0-.33+k*(H1-H0+.66)/n;hull('Blacha_zielona',[[x+a,y,z+h] for a,h in ((-.05,0),(.05,0),(-.025,.04),(.025,.04)) for y,z in ((y0,z0),(ym,z1))])
            for x in (H0-.36,H1+.36): hull('Metal_ciemny',[[x+a,y,z+h] for a in (-.02,.02) for y,z in ((y0,z0),(ym,z1)) for h in (-.16,.05)])
            hull('Blacha_jasna',[[x,y0+b,z0+h] for x in (H0-.3,H1+.3) for b in (-.1,.02) for h in (-.14,-.02)])
        hull('Blacha_zielona',[[x,ym+a,ZR+h] for x in (H0-.36,H1+.36) for a,h in ((-.2,.06),(.2,.06),(0,.2))])
        for X_,o in ((H1,1),(H0,-1)):
            m=int((Y1-Y0)/.17)
            for k in range(m):
                a=Y0+(Y1-Y0)*k/m;b=a+(Y1-Y0)/m
                for u,v,t in ((a,b,.035),(a+.03,a+.105,.065)): hull('Blacha_zielona2',[[X_+o*c,y,z] for c in (0,t) for y in (u,v) for z in (ZS-.02,f(y)+.02)])
        # wschód: drzwi, okno, szafka, rury, lampa
        bx('Blacha_szara',H1+.06,H1+.10,8.35,9.05,ZS+.03,ZS+2.2);bx('PCV_biale',H1+.06,H1+.11,9.05,9.8,ZS+.03,ZS+2.2);bx('Metal_ciemny',H1+.11,H1+.14,9.14,9.18,ZS+1.0,ZS+1.15)
        bx('PCV_biale',H1+.05,H1+.10,8.65,9.65,ZE+.25,ZE+1.15);bx('Szyba',H1+.09,H1+.115,8.73,9.57,ZE+.33,ZE+1.07)
        bx('Blacha_jasna',H1+.0,H1+.34,6.95,7.6,ZS+1.45,ZS+2.2);cyl('Metal_jasny',[H1+.12,8.28,ZS],[H1+.12,8.28,ZR+.55],.03,6);cyl('Metal_jasny',[H1+.12,7.6,ZE+.1],[H1+.12,Y1,ZE-.25],.03,6)
        for k in (-.3,.3): cyl('Izolator',[H1+.12,8.28+k,ZR+.35],[H1+.12,8.28+k,ZR+.5],.04,6)
        cyl('Metal_ciemny',[H1+.12,7.95,ZR+.35],[H1+.12,8.6,ZR+.35],.02,5);bx('Metal_ciemny',H1+.05,H1+.3,9.75,9.95,ZE+.2,ZE+.32)
        # zachód: brązowe wrota i okienko na poddaszu
        g0=max(ZS,zr(H0-.5,9));bx('Blacha_brazowa',H0-.12,H0-.06,8.1,10.1,g0+.02,g0+2.15);bx('Metal_ciemny',H0-.14,H0-.11,9.08,9.12,g0+.02,g0+2.15);bx('Drewno_szare',H0-.12,H0-.06,8.75,9.45,ZE+.35,ZE+1.1);bx('Szyba',H0-.135,H0-.11,8.83,9.37,ZE+.43,ZE+1.02)
    # --- rampa: najważniejsze miejsce; płyta, odłupany narożnik, spękania, zacieki
    SL=[(RX0,RY+.04),(RX1-.62,RY+.04),(RX1-.6,RY+.25),(RX1-.5,RY+.02),(RX1-.04,RY+.0),(RX1,RY+.05),(RX1,12.3),(28.5,12.3),(28.5,0),(23.6,0),(25.2,-3)]
    from shapely.geometry import Polygon
    Pm=trimesh.creation.extrude_polygon(Polygon(SL),1.0,engine='earcut');V=Pm.triangles.copy();V[:,:,2]=np.where(V[:,:,2]>.5,ZS,zb);d.add('Beton_rampa',V)
    # ściana od drogi z nierówną górną krawędzią
    N=34;xs_=np.linspace(RX0,RX1-.6,N+1);h_=ZS-np.abs(rng.normal(0,.022,N+1))-.005
    for a,b,u,v in zip(xs_[:-1],xs_[1:],h_[:-1],h_[1:]): hull('Beton_rampa',[[x,y,z] for x,z1 in ((a,u),(b,v)) for y in (RY-.02+rng.uniform(-.006,.006),RY+.1) for z in (zb,z1)])
    # słupek narożny oderwany pionową szczeliną
    hull('Beton_rampa2',[[x,y,z] for x,y in ((RX1-.5,RY-.03),(RX1+.02,RY-.05),(RX1+.03,RY+.3),(RX1-.48,RY+.3)) for z in (zb,ZS-.09)]);hull('Beton_rampa2',[[RX1-.46,RY,ZS-.1],[RX1-.02,RY,ZS-.1],[RX1-.02,RY+.3,ZS-.1],[RX1-.46,RY+.3,ZS-.1],[RX1-.3,RY+.12,ZS-.02],[RX1-.06,RY+.14,ZS-.01],[RX1-.06,RY+.3,ZS],[RX1-.4,RY+.3,ZS]])
    bx('Czern',RX1-.62,RX1-.49,RY+.04,RY+.1,zb,ZS-.03)
    hull('Beton_rampa',[[RX1+k,y,z] for k in (-.1,.02) for y in (RY+.3,1.0) for z in (zb,ZS-.004)])
    S=((0,RY-.025),(1,0),(0,-1));S2=((RX1+.02,0),(0,1),(1,0));gz=lambda x,y:zr(x,y)
    for _ in range(26):   # zacieki i łaty na ścianie od drogi
        x=rng.uniform(RX0+.2,RX1-.75);l=rng.uniform(.2,.85);ribbon('Beton_zaciek' if rng.random()<.62 else 'Beton_rdzawy',[(x,ZS-.05),(x+rng.uniform(-.03,.03),ZS-.05-l)],rng.uniform(.04,.17),*S,.012)
    for _ in range(9):
        x=rng.uniform(RX0+.3,RX1-1);z=ZS-rng.uniform(.25,.7);ribbon('Beton_lata',[(x,z),(x+rng.uniform(.05,.2),z-rng.uniform(.05,.2))],rng.uniform(.12,.3),*S,.02)
    for x in (RX0+2.3,RX0+4.6): ribbon('Czern',[(x+rng.uniform(-.02,.02),z) for z in np.linspace(ZS-.02,ZS-1.1,9)],.018,*S,.028)
    ribbon('Czern',[(RX1-1.5+a,ZS-b) for a,b in ((0,.03),(-.06,.2),(.03,.36),(-.02,.55))],.02,*S,.028)
    for _ in range(9):
        y=rng.uniform(RY+.4,-1.6);ribbon('Beton_zaciek',[(y,ZS-.05),(y+.02,ZS-.05-rng.uniform(.2,.7))],rng.uniform(.05,.16),*S2,.012)
    # spękania płyty i trawa w szczelinach
    CR=[((25.2,-2.9),(RX1,-2.5)),((28.4,0),(29.3,RY+.1)),((31.2,-2.6),(30.8,6.2)),((28.6,2.3),(RX1,2.6)),((28.6,6.6),(RX1,6.3)),((31.3,-2.6),(32.4,RY+.1)),((24.6,-1.2),(28.5,-1.0)),((26.6,-2.8),(27.0,RY+.1))]
    for a,b in CR:
        a,b=np.array(a,float),np.array(b,float);N=max(3,int(np.hypot(*(b-a))/.35));P=[a+(b-a)*i/N+rng.uniform(-.09,.09,2)*(0<i<N) for i in range(N+1)]
        for u,v in zip(P[:-1],P[1:]):
            n=np.array([-(v-u)[1],(v-u)[0]]);n/=np.hypot(*n);k=rng.uniform(.012,.03);d.quad('Czern',[*(u-n*k),ZS+.022],[*(v-n*k),ZS+.022],[*(v+n*k),ZS+.022],[*(u+n*k),ZS+.022])
            if rng.random()<.6:
                for _ in range(9): leaf([*((u+v)/2+rng.normal(0,.14,2)),ZS+.07],rng,.10,'Trawa_kepka',5,.05)
    for _ in range(12):
        c=np.array([rng.uniform(26.8,33),rng.uniform(-5.2,6)]);c[0]=max(c[0],28.9) if c[1]>-.4 else c[0];a=rng.uniform(0,3.1);k1,k2=rng.uniform(.35,.9),rng.uniform(.25,.5);w_=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);R_=[[*(c+w_@[np.cos(t)*k1*rng.uniform(.88,1.1),np.sin(t)*k2*rng.uniform(.88,1.1)]),ZS+.02] for t in np.linspace(0,6.283,13)[:-1]];m='Beton_plama' if rng.random()<.5 else 'Beton_plama2'
        for i in range(1,11): d.add(m,[R_[0],R_[i],R_[i+1]])
    # gałęzie i liście pod ścianą, łopiany i mlecze przy podstawie
    for _ in range(14): a=rng.uniform(0,3.1);l=rng.uniform(.2,.5);x,y=27+rng.normal(0,.3),-1.1+rng.normal(0,.2);cyl('Deski_ciemne',[x-np.cos(a)*l,y-np.sin(a)*l,ZS+.04],[x+np.cos(a)*l,y+np.sin(a)*l,ZS+.1],.014,4)
    for i in range(46):
        x=rng.uniform(RX0-.5,RX1+.6);y=RY-rng.uniform(.12,.5);z=zr(x,y);m='Trawa_kepka' if i%3 else 'Liscie_jasne'
        for _ in range(3): leaf([x+rng.normal(0,.1),y+rng.normal(0,.08),z+.14],rng,.16,m,6,.07)
        if rng.random()<.6: leaf([x,y-.1,z+.26],rng,.12,'Kwiaty_zolte',3,.035)
    for x,y in ((31.6,RY-.35),(32.8,RY-.4),(29.2,RY-.35)):
        z=zr(x,y)
        for _ in range(9):
            a=rng.uniform(3.3,6.1);l=rng.uniform(.25,.45);v=np.array([np.cos(a),np.sin(a),0]);n=np.array([-v[1],v[0],0])*.14;b=np.array([x,y,z]);m=b+v*l*.6+[0,0,.32]
            for T_ in ([b,m-n,m+n],[m-n,b+v*l*1.3+[0,0,.28],m+n]): d.add('Liscie_jasne',T_);d.add('Liscie_jasne',T_[::-1])
    # nasyp przy prawym boku
    xo=RX1+2.6;hull('Trawa_pobocze',[[RX1+.02,-2.6,ZS-.5],[RX1+.02,-1.2,ZS-.06],[RX1+.02,12.3,ZS-.04],[RX1+.6,12.0,ZS-.06],[RX1+.5,0,ZS-.1],[xo,-1.5,zr(xo,-1.5)-.05],[xo,12.3,zr(xo,12.3)-.05],[RX1,-3,zb],[RX1,12.3,zb]])
    if SPALONA:
        # daszek z blachy na rurkach przy rampie
        hull('Rdza',[[x,y,z] for x,y,z in ((RX1-.1,-4.3,ZS+.1),(RX1-.1,-2.7,ZS+.1),(RX1+2.5,-4.4,ZS+.02),(RX1+2.5,-2.8,ZS+.02))]+[[x,y,z] for x,y,z in ((RX1-.1,-4.3,ZS+.13),(RX1-.1,-2.7,ZS+.13),(RX1+2.5,-4.4,ZS+.05),(RX1+2.5,-2.8,ZS+.05))])
        for x,y in ((RX1+.7,-4.2),(RX1+.7,-2.95),(RX1+2.2,-4.2),(RX1+2.2,-2.95)): cyl('Rdza',[x,y,zr(x,y)-.3],[x,y,ZS+.05],.03,6)
    # --- napisy (własne litery, nie kopie prawdziwych graffiti)
    E=((28.5,2.5),(0,1),(1,0))
    for pl in (S_,B_):
        pl=[(s,ZS+.12+z) for s,z in pl];ribbon('Farba_czarna',pl,.30,*E,.115);ribbon('Farba_biala',pl,.19,*E,.14)
    F=((24.2,0),(1,0),(0,-1));k=1.25
    sm=lambda c,z,r_:[arc(c,z,r_,r_*1.15,0,360,18),arc(c,z-.05*r_,r_*.55,r_*.5,200,340,8),[(c-.35*r_,z+.35*r_),(c-.33*r_,z+.36*r_)],[(c+.35*r_,z+.35*r_),(c+.37*r_,z+.36*r_)]]
    for pl in sm(1.3,ZS+1.35,.42)+sm(3.0,ZS+1.0,.3)+[[(1.9+t*.12,ZS+1.75+.12*np.sin(t*2.2)) for t in range(15)]]: ribbon('Farba_fiolet' if pl[0][1]>ZS+1.7 else 'Farba_czarna',pl,.045,*F,.03)
    Fw=((0,5.4),(0,-1),(-1,0));zw=zr(0,3)+.15
    for pl in sm(1.0,zw+1.0,.5)+sm(2.5,zw+.8,.36)+sm(4.2,zw+1.15,.45): ribbon('Farba_czarna',pl,.05,*Fw,.03)
    ribbon('Farba_turkus',[(3.2+t*.1,zw+1.75-.02*t+.12*(t%2)) for t in range(16)],.09,*Fw,.03)
    Wz=ZS
    G_=((1.2,.22),(1,0),(0,-1));g0=max(zr(2,-.2),ZS-1)+.35
    for c,r in ((1.6,.78),(3.9,.72),(6.1,.62)): ribbon('Farba_czarna',[(s,g0+z) for s,z in arc(c,.85,r*1.25,r,0,360,20)],.07,*G_,.03)
    for pl in ([(.6,.5),(1.3,1.3),(1.8,.4),(2.6,1.2),(3.1,.5),(4,1.1),(4.6,.5),(5.6,1.2)],[(6.9,.9),(7.1,1.5),(7.9,1.55)],[(7.3,1.0),(7.4,1.35),(7.6,1.1),(7.8,1.4),(8,1.1),(8.2,1.35),(8.2,1.0),(7.3,1.0)]): ribbon('Farba_turkus',[(s,g0+z) for s,z in pl],.06,*G_,.05)
    if SPALONA:
        # --- świerki i brzozy wzdłuż Zapłocia
        for x,y,h,r in ((5.6,-2.1,6.4,1.7),(7.4,-1.7,7.0,1.6),(9.7,-2.3,7.8,1.9),(11.9,-1.9,7.4,1.7),(14.0,-2.4,8.0,1.8)): p.spruce(zr,x,y,h,r,rng,'Swierk_jasny',.04)
        def bush(x,y,H,R_,m,st,sc,n):
            z=zr(x,y);cyl(st,[x,y,z-.3],[x+.1,y,z+H*.9],.012*H,7)
            for _ in range(n):
                t=rng.uniform(.14,1);a=rng.uniform(0,6.28);r=R_*np.sqrt(rng.uniform(0,1))*np.sin(np.pi*min(1,.18+.86*(1-t)**.8))*1.05;leaf([x+np.cos(a)*r,y+np.sin(a)*r,z+t*H],rng,.55,m,11,.15)
            for j in range(8): a=rng.uniform(0,6.28);t=rng.uniform(.3,.8);cyl(st,[x,y,z+H*t],[x+np.cos(a)*R_*.6,y+np.sin(a)*R_*.6,z+H*min(1,t+.14)],.02,4)
        for x,y,H,R_,m,st in ((17.0,-2.0,8.6,1.9,'Liscie_wiosna','Brzoza'),(19.6,-1.9,9.4,2.1,'Liscie_dom','Brzoza'),(21.2,-2.7,3.0,1.2,'Liscie_wiosna','Deski'),(39.6,-.6,11,2.6,'Liscie_dom','Brzoza'),(41.4,.6,7.2,1.8,'Liscie_wiosna','Brzoza')): bush(x,y,H,R_,m,st,.1,int(60*R_))
        for x,y,h,r in ((37.6,-1.2,7.6,1.6),(38.6,1.0,6.4,1.4),(41.6,-1.8,5.2,1.3)): p.spruce(zr,x,y,h,r,rng,'Swierk_jasny',.04)
    else:
        # żywotniki przy sąsiedniej hali, drewniany słup z przewodami, kupa ziemi
        for i in range(8): x=35+i*1.75;p.spruce(zr,x,17.6+rng.uniform(-.2,.2),3.2+rng.uniform(-.4,.5),.75,rng,'Swierk',.02)
        x,y=42.4,-.5;z=zr(x,y);cyl('Drewno_szare',[x,y,z-.5],[x,y,z+8.4],.12,9);cyl('Metal_ciemny',[x,y-.7,z+8.1],[x,y+.7,z+8.1],.035,6)
        for k in (-.6,-.2,.2,.6): cyl('Izolator',[x,y+k,z+8.12],[x,y+k,z+8.3],.04,6)
        p.blobm('Grunt_kopiec',46.2,10.6,zr(46.2,10.6)+.1,1.5,.42,rng);p.blobm('Grunt_kopiec',48,11,zr(48,11)+.05,1.2,.36,rng)
    # --- stacja transformatorowa na dwóch słupach A
    TX,TY,HT=(52.1,54.9),7.8,11.8;g=min(zr(x,y) for x in TX for y in (6.4,9.2));L=lambda s,h:TY+s*1.38*(1-h/HT)+s*.1
    for x in TX:
        for s in (-1,1):
            hull('Beton_slup',[[x+a*(.13 if h<0 else .09),L(s,max(h,0))+b*(.11 if h<0 else .08),g+h] for h in (-.8,HT) for a in (-1,1) for b in (-1,1)])
            for h in np.arange(.6,HT-1,.55): y=L(s,h);bx('Beton_stary',x-.05,x+.05,y-.135,y+.135,g+h,g+h+.28)
        for h in (3.0,4.6,7.1,8.7): cyl('Metal_ciemny',[x,L(-1,h)-.15,g+h],[x,L(1,h)+.15,g+h],.045,6)
    for h in (.75,1.4):
        for s in (-1,1): cyl('Trafo_niebieski',[TX[0]-.2,L(s,h)+s*.12,g+h],[TX[1]+.2,L(s,h)+s*.12,g+h],.035,6)
        for x in TX: cyl('Trafo_niebieski',[x+.14,L(-1,h)-.2,g+h],[x+.14,L(1,h)+.2,g+h],.035,6)
    for h in (3.0,7.1,8.7):
        for s in (-1,1): cyl('Metal_ciemny',[TX[0]-.15,L(s,h),g+h],[TX[1]+.15,L(s,h),g+h],.05,6)
    cyl('Metal_ciemny',[TX[0]-.9,TY,g+HT+.12],[TX[1]+.9,TY,g+HT+.12],.10,8)
    bx('Metal_ciemny',TX[0],TX[1],TY-.55,TY+.75,g+3.0,g+3.08)
    xm=sum(TX)/2-.25;bx('Trafo_szary',xm-.62,xm+.62,TY-.42,TY+.42,g+3.12,g+4.4)
    for i in range(7):
        x=xm-.54+i*.18
        for s in (-1,1): bx('Trafo_szary',x-.02,x+.02,TY+s*.5-.12,TY+s*.5+.12,g+3.25,g+4.28)
    def izo(x,y,z,v,n=5):
        v=np.array(v,float)
        for i in range(n): a=np.array([x,y,z])+v*i/n;cyl('Izolator',a,a+v*.5/n,.085,8)
        cyl('Izolator',[x,y,z],np.array([x,y,z])+v,.035,6)
    for k in (-.38,0,.38): izo(xm+k,TY,g+4.4,(0,0,.42));cyl('Metal_ciemny',[xm+k,TY,g+4.8],[xm+k*1.6,TY-.3,g+7.05],.014,4);izo(xm+k*1.6,TY-.35,g+6.5,(0,0,.5));cyl('Metal_ciemny',[xm+k*1.6,TY-.3,g+7.05],[xm+k*3.6,TY,g+HT],.012,4)
    for x in (TX[0]-.75,xm+.25,TX[1]+.75): izo(x,TY+.1,g+HT+.1,(.0,-.25,-.75),6);izo(x,TY,g+HT+.2,(0,0,.3),3)
    for s in (0,.9): cyl('Metal_ciemny',[TX[1]+.35,TY+.1+s,g+3.05],[TX[1]+.35,TY+.1+s,g+4.15],.02,5)
    for h in (3.6,4.15): cyl('Metal_ciemny',[TX[0]+.3,TY+1.0,g+h],[TX[1]+.35,TY+1.0,g+h],.02,5);cyl('Metal_ciemny',[TX[1]+.35,TY+.1,g+h],[TX[1]+.35,TY+1.0,g+h],.02,5)
    bx('PCV_biale',TX[1]+.1,TX[1]+.62,TY-.5,TY+.42,g+.75,g+2.0);bx('PCV_biale',TX[1]+.2,TX[1]+.5,TY-.3,TY+.2,g-.2,g+.75);bx('Tabliczka',TX[1]+.62,TX[1]+.64,TY-.15,TY+.05,g+1.6,g+1.8)
    bx('PCV_biale',TX[0]-.5,TX[0]-.1,TY-1.15,TY-.4,g+.85,g+2.1);bx('PCV_biale',TX[0]-.4,TX[0]-.2,TY-.95,TY-.6,g-.2,g+.85)
    for y in (TY-.2,TY,TY+.15): cyl('Rdza',[TX[1]+.3,y,g+2.0],[TX[1]+.1,y,g+3.0],.03,6)
    bx('Tabliczka',TX[1]+.1,TX[1]+.14,L(1,2.3)-.1,L(1,2.3)+.1,g+2.15,g+2.45)
    # gruz, worki, kwiaty
    for x,y,r in ((58.5,-2.4,.28),(59.4,-1.8,.35),(57.6,-2.9,.2),(60.2,-2.5,.24)): p.blobm('Kamien_jasny',x,y,zr(x,y)+.05,r,.5,rng)
    for x,y in ((34.6,10.8),(35.5,11.1),(36.2,10.6)): p.blobm('PCV_biale',x,y,zr(x,y)+.3,.45,.75,rng)
    for _ in range(150):
        x,y=rng.uniform(-3,25),rng.uniform(-5.9,-.6);z=zr(x,y)
        for _ in range(3): leaf([x+rng.uniform(-.3,.3),y+rng.uniform(-.3,.3),z+.16],rng,.14,'Trawa_kepka' if rng.random()<.75 else 'Kwiaty_zolte',5,.06)
    d.FR=d.PAR='Drewno_ciemne'
    return d.G

def wyrownaj(Z,S,zt):
    """obniża teren pod płytą rampy, żeby trawa nie przebijała betonu"""
    top=float(zt(*toW(30,-9)))+.07+1.09-.15
    for j in range(Z.shape[0]):
        for i in range(Z.shape[1]):
            q=np.array([i-S,j-S])-Bp
            if abs(q[0])>50 or abs(q[1])>40: continue
            x,y=q@ex,q@ey
            if 27.3<x<33.6 and -5<y<12.6 or 24<x<34 and -5<y<.8: Z[j,i]=min(Z[j,i],top)
