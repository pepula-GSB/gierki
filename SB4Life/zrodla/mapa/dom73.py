# Sklep spożywczy (nr 73): szczyt do Sobieskiego, zielona drewniana wieża jak na dawnej remizie. x wzdłuż szczytu, y w głąb.
import numpy as np, trimesh, dom62 as d
from wsp import *
Bp,ex,ey=rama((133.2,-181.8),(6.8,3.0));toW=lambda x,y:Bp+ex*x+ey*y
B,D,HE,HR=7.43,12.6,2.5,5.8
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(73);g=zr(3.7,-.3)+.03;zb=g-1.2;d.FR=d.PAR='Metal_ciemny';c=B/2
    f=lambda x:HE+(HR-HE)*(1-abs(x-c)/c);T='Tynk_sklep';K='Cegla_sklep'
    pr=[(0,zb),(B,zb),(B,g+HE),(c,g+HR),(0,g+HE)]
    w((0,0),(1,0),B,0,zb,[(4.78,g+.02,1.0,2.08,'wneka0')],T,prof=pr);w((B,D),(-1,0),B,0,zb,[],T,prof=pr)
    # niska niebiesko-biała szopa za sklepem, wg zdjęcia od tyłu
    sx0,sx1,sy=-.4,6.2,D+4.6;zs=min(zr(sx0,sy),zr(sx1,sy))-.4
    w((sx0,sy),(0,-1),sy-D,g+2.0,zs,[(3.0,g-.2,.9,1.85,'drzwi')],'Szopa');w((sx1,sy),(-1,0),sx1-sx0,g+2.0,zs,[],'Szopa');w((sx1,D),(0,1),sy-D,g+2.0,zs,[],'Szopa');hull('Papa',[[x,y,g+z+k] for x in (sx0-.2,sx1+.2) for y,z in ((D,2.3),(sy+.25,1.98)) for k in (0,.1)])
    w((B,0),(0,1),D,g+HE,zb,[(4,g+.9,.9,1.0,'okno1'),(8.5,g+.9,.9,1.0,'okno1')],T);w((0,D),(0,-1),D,g+HE,zb,[(4,g+.9,.9,1.0,'okno1'),(8.5,g+.9,.9,1.0,'okno1')],T)
    # ceglane narożniki i schodkowy gzyms
    for a,b in ((0,.46),(B-.46,B)): bx(K,a,b,-.08,0,zb,g+HE)
    for a,b in ((-.06,.6),(B-.6,B+.06)): bx(K,a,b,-.14,0,zb,g+.22)
    n=44
    for i in range(n):
        a,b=B*i/n,B*(i+1)/n;zt_=min(f(a),f(b))+.02;zd=np.floor((f((a+b)/2)-.62)/.2)*.2
        if i in (0,n-1): zd=HE-.2
        hull('Cegla_jasna' if abs((a+b)/2-c)<.75 and zt_>HR-.75 and False else K,[[x,y,g+z] for x in (a,b) for y in (-.08,0) for z in (zd,)]+[[x,y,g+f(x)+.02] for x in (a,b) for y in (-.08,0)])
    hull('Cegla_jasna',[[x,y,g+z] for x,z in ((c-.62,HR-.55),(c+.62,HR-.55),(c,HR-.02)) for y in (-.11,-.05)])
    for r in (.3,.24): cyl(T,[c-.15,-.0,g+3.95],[c-.15,-.06 if r>.25 else -.09,g+3.95],r,14)
    # okno zasłonięte banerem, łuk z cegły
    for a,b in ((.5,.7),(2.95,3.15)): bx(K,a,b,-.1,0,g+.1,g+2.0)
    for i in range(13):
        t=(i+.5)/13;x=.5+2.65*t;z=2.0+.22*(1-(2*t-1)**2);hull(K if i!=6 else T,[[x+a,y,g+z+b] for a in (-.1,.1) for y in (-.12,0) for b in ((-.02,.24) if i!=6 else (-.04,.34))])
    bx('Baner',.72,2.93,-.09,-.03,g+.42,g+2.0);bx(T,.6,3.05,-.12,0,g+.3,g+.4)
    napis('Deski_ciemne','SKLEP',.22,(1.82,-.11,g+1.78),(1,0),(0,-1),.0);napis('Deski_ciemne','SPOŻYWCZY',.2,(1.82,-.11,g+1.5),(1,0),(0,-1),.0)
    for i in range(22):
        x,z=rng.uniform(.95,2.7),rng.uniform(.58,1.2);m=['Znak_czerwony','Kwiaty_zolte','Liscie_jasne','Wiata_zolta'][i%4];r=rng.uniform(.08,.15);cyl(m,[x,-.09,g+z],[x,-.105-.001*i,g+z],r,12)
    # szyld
    bx('Szyld',2.75,4.5,-.07,-.02,g+2.62,g+3.42);napis('Znak_niebieski','Sklep',.23,(3.62,-.1,g+3.2),(1,0),(0,-1),0);napis('Znak_niebieski','spożywczy',.24,(3.62,-.1,g+2.86),(1,0),(0,-1),0)
    # drzwi i otwarta krata
    bx('Szyba',4.35,5.21,-.02+.1,.14,g+.05,g+2.05)
    for a in ((4.3,4.39,0,2.08),(5.19,5.28,0,2.08),(4.3,5.28,1.98,2.08),(4.3,5.28,0,.14),(4.3,5.28,.92,1.04)): bx('Metal_ciemny',a[0],a[1],.02,.1,g+a[2],g+a[3])
    bx('Metal',5.08,5.14,-.06,.02,g+.85,g+1.25);bx('PCV_biale',4.62,4.9,.06,.085,g+1.45,g+1.75)
    for x in np.linspace(3.28,4.2,8): cyl('Metal_ciemny',[x,-.13,g+.08],[x,-.13,g+2.02],.012,5)
    for z in (.1,1.05,2.0): cyl('Metal_ciemny',[3.28,-.13,g+z],[4.2,-.13,g+z],.015,5)
    bx('PCV_biale',4.7,5.35,-.16,0,g+2.32,g+2.4);cyl('PCV_biale',[5.1,-.04,g+2.4],[5.15,-.04,g+3.6],.02,6);bx('PCV_biale',5.03,5.27,-.14,0,g+3.6,g+3.85);bx('Znak_czerwony',5.03,5.27,-.145,-.0,g+3.56,g+3.63)
    # dach
    OV=.3;sl=(HR-HE)/c
    for s in (-1,1):
        n=26
        for i in range(n):
            t0,t1=i/n,(i+1)/n;P=lambda t,y,k:[c+s*(c+OV)*(1-t),y,g+HE-sl*OV+(HR-HE+sl*OV)*t+k];hull('Dach_sklep',[P(t0,y,k) for y in (-.35,D+.35) for k in (.05,.16)]+[P(t1,y,k) for y in (-.35,D+.35) for k in (.05,.11)])
        for y in (-.37,D+.37): hull('Dach_sklep',[P(t,y+a,k) for t in (0,1) for a in (-.02,.02) for k in (-.08,.17)])
    bx('Dach_sklep',c-.14,c+.14,-.36,D+.36,g+HR+.06,g+HR+.2)
    wieza(c,1.35,g+HR)
    d.FR=d.PAR='Drewno_ciemne';return d.G
def wieza(x,y,z0,h=2.35,a=.98):
    """drewniana wieżyczka: żaluzje, wygięty hełm, grzybek i szpic"""
    bx,cyl,q=d.bx,d.cyl,d.quad;G1,G2,G3='Wieza_zielona','Wieza_jasna','Wieza_dach';b=z0-1.15;t=z0+h
    bx(G1,x-a,x+a,y-a,y+a,b,t);R=np.array([[0,-1],[1,0]])
    for k in range(4):
        M=np.linalg.matrix_power(R,k);P=lambda u,o,z:[*(np.array([x,y])+M@np.array([u,-a-o])),z]
        H=lambda m,u0,u1,o0,o1,z_0,z_1:hull(m,[P(u,o,z) for u in (u0,u1) for o in (o0,o1) for z in (z_0,z_1)])
        for u in (-a,a-.14): H(G2,u-.02,u+.16,-.02,.06,b,t)
        for zz in (z0+.1,z0+.72,t-.2): H(G2,-a,a,0,.07,zz,zz+.12)
        for u in np.linspace(-a+.16,a-.28,10): H(G1,u,u+.12,0,.03,b,z0+.72)
        H(G2,-.07,.07,0,.06,z0+.84,t-.2)
        for s in (-1,1):
            u0,u1=sorted((s*.09,s*(a-.16)))
            if k==3 and s==1: H('Czern',u0,u1,0,.012,z0+.84,t-.2);H('Deski_szare',u0+.12,u0+.3,.0,.04,z0+.84,t-.4);continue
            for i in range(11): zz=z0+.86+i*.118;hull(G1,[P(u,o,zz+e) for u in (u0,u1) for o,e in ((.0,.1),(.05,0),(.0,.12),(.055,.025))])
    C=[(a+.48,0),(a+.2,.22),(a-.08,.6),(a-.36,1.25),(a-.62,2.05),(.1,3.0)]
    ring=lambda r,z:[[x-r,y-r,z],[x+r,y-r,z],[x+r,y+r,z],[x-r,y+r,z]]
    bx(G2,x-a-.5,x+a+.5,y-a-.5,y+a+.5,t-.02,t+.08)
    for (r0,h0),(r1,h1) in zip(C[:-1],C[1:]):
        A,B_=ring(r0,t+.08+h0),ring(r1,t+.08+h1)
        for i in range(4): q(G3,A[i],A[(i+1)%4],B_[(i+1)%4],B_[i])
    z=t+3.05;cyl(G2,[x,y,z-.05],[x,y,z+.12],.15,12);cyl(G2,[x,y,z+.12],[x,y,z+.24],.36,16);cyl(G2,[x,y,z+.24],[x,y,z+.36],.2,14);cyl('Metal_ciemny',[x,y,z+.3],[x,y,z+1.7],.02,6)
