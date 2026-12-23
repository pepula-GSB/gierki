# Podwórko Pepuli od tyłu: szopa 144, warsztat Matewa 112, płot; oraz ogródek od strony balkonu.
import numpy as np, trimesh, dom62 as d, dom143 as h143, moduly as mo
from wsp import *
# ---- szopa: x wzdłuż ściany od strony domu (zach.->wsch.), y w głąb (północ)
Sb,sx,sy=rama((4.2,59.2),(3.7,1.5));sW=lambda x,y:Sb+sx*x+sy*y
SL,SD,SH=3.99,3.55,3.72
def szopa(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(144);zb=-.9;T='Tynk_144';d.FR='Deski_siwe2';d.PAR='Beton_stary'
    w((0,0),(1,0),SL,SH,zb,[(2.96,3.2,.3,.28,'otwor')],T);w((SL,0),(0,1),SD,SH,zb,[],T);w((SL,SD),(-1,0),SL,SH,zb,[(1.4,3.2,.3,.28,'otwor')],T)
    w((0,SD),(0,-1),SD,SH,zb,[(.75,3.28,.42,.22,'otwor'),(2.36,.04,.8,1.78,'wneka0')],T)
    q('Czern',[.13,SD-1.96,.0],[.13,SD-2.76,.0],[.13,SD-2.76,1.82],[.13,SD-1.96,1.82])
    # plamy tynku: dół szary i zawilgocony, góra żółtawa
    for (o,u,L,sk) in (((0,0),(1,0),SL,[(2.78,3.15,3.15,3.55)]),((0,SD),(0,-1),SD,[(.5,3.22,1.02,3.55),(1.9,-1,2.82,1.95)]),((SL,0),(0,1),SD,[])):
        S=Polygon([(0,-.6),(L,-.6),(L,SH-.02),(0,SH-.02)])
        for a,b,c,e in sk: S=S.difference(Polygon([(a,b),(c,b),(c,e),(a,e)]))
        from shapely.ops import unary_union
        for m,N,za,zb_,ra,rb,k in (('Tynk_144c',5,(3.0,3.5),0,(.5,1.1),(.18,.4),.01),('Tynk_144b',7,(.9,2.3),0,(.3,.9),(.15,.4),.02),('Tynk_144d',9,(-.15,.3),0,(.35,.8),(.12,.3),.03)):
            U=[]
            for _ in range(N):
                x,z,r1,r2=rng.uniform(.2,L-.2),rng.uniform(*za),rng.uniform(*ra),rng.uniform(*rb);U.append(Polygon([(x+r1*np.cos(t)*rng.uniform(.75,1.08),z+r2*np.sin(t)*rng.uniform(.7,1.08)) for t in np.linspace(0,6.28,15)[:-1]]).buffer(.06))
            P=unary_union(U).intersection(S).simplify(.03)
            if not P.is_empty: dziura(m,o,u,P,k)
    # ościeże, drzwiczki na stryszek (białe płyty), niebieska blacha na narożniku
    for a,b,z0,z1 in ((1.86,1.96,0,1.95),(2.76,2.84,0,1.95),(1.86,2.84,1.82,1.97)): bx('Deski_siwe2',-.05,.03,SD-b,SD-a,z0,z1)
    bx('Siding_bialy',-.06,-.02,SD-3.17,SD-2.12,2.0,2.72);bx('Siding_bialy',-.075,-.03,SD-3.15,SD-2.2,2.70,3.28);bx('Metal_ciemny',-.065,-.015,.36,.40,1.98,3.3);bx('Niebieski_144',-.045,-.005,SD-2.18,SD-1.95,3.0,3.5)
    bx('Niebieski_144',-.03,-.004,-.02,.35,1.95,3.45);bx('Niebieski_144',-.03,.10,-.03,-.004,1.95,3.45);cyl('Metal',[-.09,.5,2.35],[-.09,.22,2.33],.012,5)
    # dach: płaski, z dużym okapem od wschodu, obróbka blaszana biała i zardzewiała
    x0,x1,y0,y1=-.5,SL+1.4,-.38,SD+.35;Z=SH+.06;bx('Deski_siwe2',x0+.04,x1-.04,y0+.05,y1-.05,Z,Z+.05);bx('Papa_stara2',x0,x1,y0,y1,Z+.05,Z+.2)
    for y in np.linspace(y0+.25,y1-.25,5): bx('Deski_siwe2',x0+.08,x1-.15,y-.05,y+.05,Z-.12,Z)
    for x in (-.28,SL+1.15): bx('Deski_siwe2',x-.05,x+.05,y0+.1,y1-.1,Z-.2,Z-.1)
    for a,b,m in ((x0,1.3,'Obrob_144'),(1.28,2.3,'Obrob_144b'),(2.3,3.3,'Rdza_jasna'),(3.3,x1,'Blacha_czerw')): bx(m,a,b,y0-.015,y0+.004,Z+.03,Z+.215);bx(m,a,b,y0-.015,y0+.1,Z+.2,Z+.215)
    for a,b,m in ((y0,1.2,'Obrob_144'),(1.2,1.9,'Obrob_144b'),(1.9,y1,'Obrob_144')): bx(m,x0-.015,x0+.004,a,b,Z+.03,Z+.215);bx(m,x0-.015,x0+.1,a,b,Z+.2,Z+.215)
    bx('Obrob_144b',x1-.004,x1+.012,y0,y1,Z+.03,Z+.215);bx('Obrob_144b',x0,x1,y1-.004,y1+.012,Z+.03,Z+.215)
    for _ in range(22): x=rng.uniform(x0,1.3) if rng.random()<.6 else rng.uniform(1.3,3.2);a=rng.uniform(.04,.2);k=Z+rng.uniform(.09,.2);P=Polygon([(x-a,Z+.212),(x+a,Z+.212),(x+a*.4,k),(x-a*.3,k-.02)]).buffer(0);dziura('Rdza_jasna' if x<1.3 else 'Obrob_144',(0,y0-.0165),(1,0),P,.001)
    # winorośl
    tr=[[[.45,-.12,-.1],[.55,-.2,.25],[1.25,-.22,.55],[1.1,-.12,1.1],[.85,-.08,2.0],[.6,-.08,2.9]],[[.5,-.1,-.1],[1.0,-.2,.35],[1.3,-.1,.9],[1.45,-.08,1.7],[1.1,-.1,2.7]],[[.6,-.1,-.1],[.75,-.14,.9],[.75,-.08,1.9],[.35,-.08,3.1]],[[1.1,-.1,.8],[1.5,-.1,1.5],[2.0,-.08,2.2],[2.6,-.08,2.9]]]
    S=[]
    for t in tr:
        for i,(a,b) in enumerate(zip(t[:-1],t[1:])): cyl('Pnacze_144',a,b,.032-.005*i,7)
        S+=t[-3:]
    for _ in range(95):
        p=np.array(S[int(rng.integers(len(S)))],float)+rng.normal(0,.12,3)*[1,0,1];a=rng.uniform(.1,3.04);v=np.array([np.cos(a),0,np.sin(a)*.8+.1])
        for k in range(4):
            e=p+v*rng.uniform(.18,.4);e[1]=-rng.uniform(.04,.2);e[0]=np.clip(e[0],-.2,3.5);e[2]=np.clip(e[2],.7,3.8);cyl('Pnacze_144',p,e,.0065-.001*k,4);p=e;v=v+rng.normal(0,.35,3)*[1,0,1]-[0,0,.16*k]
            if e[2]>1.5 and rng.random()<.5: leaf(p,rng,.16,'Lisc_pnacze',3,.06)
    # klapa oparta o ścianę, bramka z zieloną siatką, kamienie, listwy
    g=lambda x,y:zr(x,y)
    a=g(1.7,-.5);P=lambda x,y,z:[x,y,a+z]
    for A,B in (((-.10,.62),(-.38,.58)),((-.38,.58),(-.78,.04))): hull('Maska_144',[P(x,A[0],A[1]+o) for x in (1.25,2.13) for o in (0,.03)]+[P(x,B[0],B[1]+o) for x in (1.2,2.18) for o in (0,.03)])
    for x in (2.24,2.90): bx('Deski_ciemne',x-.05,x+.05,-.22,-.12,g(x,-.2)-.2,g(x,-.2)+1.45)
    d.skrzydlo(2.28,-.17,g(2.28,-.2),(1,0),(0,-1),.6)
    for x in np.arange(2.3,2.86,.045): bx('Siatka_ziel',x-.003,x+.003,-.173,-.167,g(2.5,-.2)+.05,g(2.5,-.2)+1.35)
    for z in np.arange(.05,1.36,.045): bx('Siatka_ziel',2.28,2.87,-.173,-.167,g(2.5,-.2)+z-.003,g(2.5,-.2)+z+.003)
    d.stop()
    for _ in range(26):
        x=rng.choice([rng.uniform(0,1.1),rng.uniform(3.3,4.1)]);y=-rng.uniform(.08,.35);s=rng.uniform(.05,.12);hull('Kamien_jasny' if rng.random()<.6 else 'Beton_stary',np.array([x,y,g(x,y)+s*.3])+rng.normal(0,1,(9,3))*[s*.7,s*.6,s*.45])
    for y,t in ((.5,.35),(.62,.5),(.75,.42)): cyl('Deski_siwe2',[-.45-t*.3,y,g(-.5,y)],[-.04,y+.15,1.9+t],.022,5)
    for i in range(6): cyl('Siding_bialy' if i%2 else 'Deski_siwe',[-.6-.06*i,1.7+.1*i,g(-.7,1.9)],[-.05,2.1+.1*i,1.2+.09*i],.03,4)
    cyl('Deski_siwe',[-.35,SD+.1,g(-.4,SD)],[x0+.1,SD-.1,Z-.02],.03,5)
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---- warsztat Matewa: x wzdłuż okapu od strony płotu
Wb,wx,wy=rama((-2.9,63.4),(6.7,2.3));wW=lambda x,y:Wb+wx*x+wy*y
WL,WD=7.08,7.3
def warsztat(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(112);zb=-1.0;m=WD/2;HE,HR=2.92,4.22;T='Deski_112';d.FR=d.PAR='Deski_112b'
    pr=[(0,zb),(WD,zb),(WD,HE),(m,HR-.06),(0,HE)]
    w((0,0),(1,0),WL,HE,zb,[],T);w((WL,0),(0,1),WD,0,zb,[],T,prof=pr);w((WL,WD),(-1,0),WL,HE,zb,[(1.8,1.0,1.1,.9,'okno1'),(5.2,1.0,1.1,.9,'okno1')],T);w((0,WD),(0,-1),WD,0,zb,[(2.6,.02,2.6,2.3,'wneka0')],T,prof=pr)
    # wrota od podwórka Matewa (zgadnięte)
    y0,y1=WD-3.9,WD-1.3;bx('Czern',.1,.13,y0,y1,.0,2.32)
    for k in range(14): y=y0+(k+.5)*(y1-y0)/14;bx('Deski_112b' if k%2 else T,.03,.06,y-.09,y+.09,.03,2.3)
    for z in (.4,1.9): bx('Metal_ciemny',.0,.035,y0+.05,y1-.05,z-.03,z+.03)
    # deski na ścianach
    for z in np.arange(-.2,HE-.15,.19):
        bx('Deski_112b',.0,WL,WD,WD+.012,z,z+.012) if not .9<z<1.95 else None;bx('Deski_112b',WL,WL+.012,0,WD,z,z+.012)
        for a,b in ((0,y0-.05),(y1+.05,WD)): bx('Deski_112b',-.012,0,a,b,z,z+.012)
    # mata na ścianie od płotu
    Z0,Z1=.15,2.44;bx('Mata_112',.2,WL-.05,-.05,-.012,Z0,Z1)
    for _ in range(1500):
        x,z=rng.uniform(.28,WL-.15),rng.uniform(Z0+.04,Z1-.04);a=rng.normal(.3,.7);l=rng.uniform(.05,.15);v=np.array([np.cos(a),np.sin(a)]);n=np.array([-v[1],v[0]])*rng.uniform(.006,.014);k=-.052-rng.uniform(0,.012);F=lambda p:[np.clip(p[0],.2,WL-.05),k,np.clip(p[1],Z0,Z1)];c=np.array([x,z]);q(['Mata2','Mata3','Mata_112'][int(rng.choice(3,p=[.42,.4,.18]))],F(c-v*l-n),F(c+v*l-n),F(c+v*l+n),F(c-v*l+n))
    bx('Deski_skrz',.06,.2,-.06,0,zb,HE-.05);bx('Deski_112b',.0,WL,-.07,0,Z1,Z1+.18)
    C=[[4.1+1.45*t,-.1,2.02+.33*np.sin(np.pi*t)] for t in np.linspace(0,1,11)]
    for a,b in zip(C[:-1],C[1:]): cyl('Waz',a,b,.028,6)
    # dach z blachy trapezowej
    ov=.6;tp=(HR-HE)/m;zE=HE-ov*tp;a0,b0=-.42,WL+.45
    for s,yE in ((-1,-ov),(1,WD+ov)):
        P=lambda x,t,k:[x,yE+(m-yE)*t,zE+(HR-zE)*t+k]
        A=[P(a0,0,.06),P(b0,0,.06),P(b0,1,.06),P(a0,1,.06)];q('Blacha_112',*(A if s<0 else A[::-1]));A=[P(a0,0,0),P(b0,0,0),P(b0,1,0),P(a0,1,0)];q('Deski_112b',*(A[::-1] if s<0 else A))
        for x in np.arange(a0+.06,b0-.05,.19):
            B=[(x,.06),(x+.025,.095),(x+.085,.095),(x+.11,.06)]
            for i,((p,k),(r,l)) in enumerate(zip(B[:-1],B[1:])): A=[P(p,0,k),P(r,0,l),P(r,1,l),P(p,1,k)];q('Blacha_112b' if i==1 else 'Blacha_112',*(A if s<0 else A[::-1]))
        for x in (a0,b0): hull('Blacha_112',[[x+e,y,z+k] for e in (-.025,.06 if x==a0 else .025) for y,z in ((yE,zE),(m,HR)) for k in (-.1,.11)])
        for x in np.arange(.15,WL+.1,.98): hull('Deski_112',[[x+e,y,z+k] for e in (-.05,.05) for y,z in ((yE+(m-yE)*.02,zE+(HR-zE)*.02),(yE+(m-yE)*.2,zE+(HR-zE)*.2)) for k in (-.15,0)])
        cyl('Metal_ciemny',[a0,yE+s*.05,zE-.0],[b0,yE+s*.05,zE-.0],.05,8) if s>0 else None
    hull('Blacha_112',[[x,m+y,HR+z] for x in (a0,b0) for y,z in ((-.16,.06),(.16,.06),(0,.13))])
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---- podwórko: układ świata (x = wschód, y = północ)
Bp,ex,ey=np.zeros(2),np.array([1.,0.]),np.array([0.,1.])
PLOT=[(.62,47.75),(-2.65,57.6),(-4.05,61.35),(2.75,62.95),(6.9,64.45),(9.75,65.43)]
ZIEMIA=[(.8,47.6),(-2.5,57.6),(-3.9,61.2),(2.8,62.8),(6.9,64.3),(9.65,65.2),(15.9,52.8),(9.2,50.4)]
h=lambda x,y:tuple(h143.toW(x,y))
PANEL=[h(.1,-.25),h(1.45,-19.0)]   # granica z Maryśką wg linii użytkownika
WSCHOD=[(9.75,65.43),(11.3,57.2),(15.0,54.5),h(16.3,11.5)]
def podworko(zr):
    d.G={};bx,cyl,q=d.bx,d.cyl,d.quad;rng=np.random.default_rng(905);g=lambda x,y:zr(x,y)
    def ob(m,c,u,l,w,z0,z1,g0=None):
        """klocek obrócony: środek c, kierunek u, długość l, szerokość w"""
        u=np.array(u,float);u/=np.hypot(*u);n=np.array([-u[1],u[0]]);b=g(*c) if g0 is None else g0;hull(m,[[*(np.array(c)+u*a*l/2+n*e*w/2),b+z] for a in (-1,1) for e in (-1,1) for z in (z0,z1)])
    mo.ciag(zr,'Plot_143',PLOT);mo.ciag(zr,'Plot_panel',PANEL)
    for a,b_ in zip(WSCHOD[:-1],WSCHOD[1:]):
      a,b_=np.array(a,float),np.array(b_,float);n=max(1,round(np.hypot(*(b_-a))/2.5))
      for i in range(n): p,s=a+(b_-a)*i/n,a+(b_-a)*(i+1)/n;q('Siatka',[*p,g(*p)],[*s,g(*s)],[*s,g(*s)+1.4],[*p,g(*p)+1.4])
    # grządki, wiadra
    u=np.array([-.36,.93]);u/=np.hypot(*u);v=(u[1],-u[0]);o=np.array([1.15,57.5])
    for k in range(5): mo.postaw(zr,'Skrzynia',*(o+u*1.02*k),v,.9)
    mo.postaw(zr,'Skrzynia',-1.5,59.9,(.97,.2),.9);mo.postaw(zr,'Skrzynia',8.15,57.7,(.97,.25),1.1)
    for n,x,y,a in (('Wiadro',1.85,54.95,0),('Wiadro',2.5,55.45,1),('Wiadro_czarne',2.15,55.35,2),('Wiadro',2.2,55.75,2),('Wiadro_czarne',2.85,55.55,0)): mo.postaw(zr,n,x,y,(np.cos(a),np.sin(a)),1.1)
    # niebieska skrzynka z wodą
    c=(6.78,57.45);b=g(*c);ob('Niebieska_sk',c,(.97,-.25),.62,.42,0,.30,b);ob('Woda_wiadro',c,(.97,-.25),.56,.36,.29,.305,b)
    for a,w in ((-.2,.02),(.2,.02)): ob('Niebieska_sk',np.array(c)+np.array([.25,.97])*a,(.97,-.25),.64,.03,.28,.34,b)
    for a in (-.31,.31): ob('Niebieska_sk',np.array(c)+np.array([.97,-.25])*a,(.25,.97),.42,.03,.28,.34,b)
    # kompost i resztki warzyw
    for c_,n,sx_,sy_,z in (((8.75,58.4),60,.4,.35,.33),((7.6,58.2),55,1.0,.6,.02),((-.95,60.4),30,.35,.28,.3)):
        for _ in range(n): x,y=np.array(c_)+rng.normal(0,.5,2)*[sx_*1.2,sy_*1.2];s=rng.uniform(.02,.055);hull(['Kompost','Kompost2','Kwiat_hort2'][int(rng.integers(3))],np.array([x,y,g(*c_)*(z>.1)+(g(x,y) if z<.1 else 0)+z+rng.uniform(0,.04)])+rng.normal(0,1,(6,3))*[s,s,s*.3])
    # stolik z folią, blat na nogach, deski, krata
    c=np.array([3.95,55.95]);b=g(*c);ob('Siding_bialy',c,(.97,.2),.62,.5,.60,.64,b);ob('Obrob_144',c,(.9,.4),.6,.46,.64,.67,b)
    for a in (-.27,.27):
        for e in (-.2,.2): ob('Metal',c+[a,e],(1,0),.03,.03,0,.6,b)
    c=np.array([3.05,58.05]);b=g(*c);ob('Niebieski_144',c,(.5,-.86),1.25,.62,.5,.53,b)
    for a in (-.5,.5):
        for e in (-.22,.22): p=c+np.array([.5,-.86])*a+np.array([.86,.5])*e;cyl('Metal_ciemny',[*p,b],[*p,b+.5],.015,5)
    for k in range(7): ob('Deski_siwe' if k%2 else 'Deski_siwe2',np.array([3.75,55.15])+[.04*(k%3),.13*(k%3)-.1],(.95,.3),1.7+.1*(k%3),.12,.07*(k//3),.07*(k//3)+.06)
    b=g(-.1,55.1);A,B=np.array([-.65,55.05]),np.array([.36,55.15])
    for t in np.linspace(0,1,13): p=A+(B-A)*t;cyl('Metal_jasny',[*p,b+.02],[*p,b+1.0],.006 if 0<t<1 else .018,5)
    for z in np.linspace(.02,1.0,11): cyl('Metal_jasny',[*A,b+z],[*B,b+z],.006 if .03<z<.99 else .018,5)
    # zielona plandeka
    V=[];n=9;c=np.array([.1,57.1])
    Z=lambda i,j:g(*c)+.04+.36*np.exp(-((i-4)/2.6)**2-((j-4)/2.8)**2)+rng.uniform(0,.06);K=[[[c[0]+(i-4)*.22+rng.uniform(-.03,.03),c[1]+(j-4)*.25+rng.uniform(-.03,.03),Z(i,j)] for j in range(n)] for i in range(n)]
    for i in range(n-1):
        for j in range(n-1): q('Plandeka' if (i*3+j)%4 else 'Plandeka2',K[i][j],K[i+1][j],K[i+1][j+1],K[i][j+1])
    for _ in range(16): x=rng.uniform(.2,1.5);p=np.array([x,55.75+rng.uniform(-.15,.25)]);e=p+rng.normal(0,.13,2);cyl('Galazki',[*p,g(*p)-.1],[*e,g(*p)+rng.uniform(1.0,1.75)],rng.uniform(.01,.02),5)
    # biała szafka z żaluzją przy szopie, pieniek brzozowy
    c=np.array([1.95,60.75]);b=g(*c);ob('Siding_bialy',c,(.93,.36),.75,.5,0,1.15,b);ob('Deski_ciemne',c,(.93,.36),.95,.7,1.15,1.2,b)
    for z in np.arange(.12,1.1,.11): ob('Siding_cien',c-np.array([-.36,.93])*.255,(.93,.36),.68,.012,z,z+.015,b)
    cyl('Kora_brzoza',[8.0,56.2,g(8,56.2)+.11],[8.75,56.05,g(8.7,56)+.11],.11,10)
    for _ in range(40): x,y=rng.uniform(6,10.6),rng.uniform(58.8,62.5);a=rng.uniform(0,3);cyl('Galazki',[x,y,g(x,y)+.02],[x+.4*np.cos(a),y+.4*np.sin(a),g(x,y)+.04],.008,4)
    for k in range(6): ob('Deski_siwe2' if k%2 else 'Deski_ciemne',(10.3,60.0+.16*(k%3)),(.96,-.28),3.0,.14,.08*(k//3),.08*(k//3)+.07)
    # przewód od szopy do domu
    a=np.array([*sW(-.1,-.1),0.]);a[2]=g(4.2,59.2)+3.5;e=np.array([*h(8.6,11.5),0.]);e[2]=g(*h(8.6,11.9))+4.3;P=[a+(e-a)*t-[0,0,.55*4*t*(1-t)] for t in np.linspace(0,1,13)]
    for p,r in zip(P[:-1],P[1:]): cyl('Kabel',p,r,.012,5)
    # ---- przed domem, widok z balkonu
    for x,y,s in ((3.5,-2.6,1.),(4.4,-2.9,1.05),(5.3,-2.6,.95),(2.6,-2.9,.85)): mo.postaw(zr,'Hortensja',*h(x,y),(np.cos(x*9),np.sin(x*9)),s)
    for x,y,r,hh in ((2.45,-4.6,.12,.28),(2.68,-4.5,.09,.24),(2.75,-4.85,.1,.05)): p=h(x,y);b=g(*p);cyl('Deski',[*p,b-.1],[*p,b+hh],r,10);cyl('Siano2',[*p,b+hh],[*p,b+hh+.005],r*.93,10)
    mo.postaw(zr,'Opony',*h(4.6,-12.1))
    for i in range(3):
        for j in range(2):
            p=np.array(h(6.0+.45*i,-16.4+.4*j));b=g(*p)
            for k in range(8 if i else 6): cyl('Eko_kratka',[*p,b+.1*k],[*p,b+.1*k+.085],.2-.02*(k%2),8)
    # juka, kamienie przy słupku, krawężnik pod panelami
    p=np.array([*h(11.6,-5.9),0]);p[2]=g(p[0],p[1])
    for _ in range(34): a,t=rng.uniform(0,6.28),rng.uniform(.25,1.2);e=p+np.array([np.cos(a)*np.cos(t),np.sin(a)*np.cos(t),np.sin(t)])*rng.uniform(.4,.6);n=np.array([-np.sin(a),np.cos(a),0])*.022;T=[p-n,p+n,e];d.add('Lisc_juka',T);d.add('Lisc_juka',T[::-1])
    for _ in range(15): x,y=12.5+rng.uniform(-.7,.8),-10.3+rng.uniform(-.35,.35);x2,y2=h(x,y);s=rng.uniform(.08,.17);hull('Kamien_jasny',np.array([x2,y2,g(x2,y2)+s*.3])+rng.normal(0,1,(9,3))*[s*.7,s*.7,s*.45])
    for a,b in zip(PANEL[:-1],PANEL[1:]):
        a,b=np.array(a),np.array(b);n=int(np.hypot(*(b-a))/.7)
        for i in range(n): p=a+(b-a)*(i+.5)/n;ob('Kamien_jasny' if i%3 else 'Beton_stary',p,(b-a)+rng.normal(0,.4,2),.62,.14,-.1,rng.uniform(.03,.1))
    # karmnik na słupku bramy, latarnia na słupie
    p=h(*h143.L(-2.8));b=g(*p)+1.4;ob('Beton',p,(.878,.479),.26,.26,-.4,0.08,b);ob('Deski_siwe',p,(1,0),.24,.24,.08,.11,b)
    for a in (-.1,.1): ob('Deski_siwe',np.array(p)+[a,0],(1,0),.02,.2,.1,.28,b)
    hull('Deski_siwe2',[[p[0]+x,p[1]+y,b+z] for x,z in ((-.18,.26),(.18,.26),(0,.42)) for y in (-.16,.16)])
    p=np.array(h(*h143.L(-2.5,-.35)));b=g(*p)+7.0;u=np.array(h(*h143.L(-2.5,-1.6)))-p;u/=np.hypot(*u);E=[(0,-.3),(.05,.55),(.3,.95),(.8,1.05)]
    for (a,z),(r,t) in zip(E[:-1],E[1:]): cyl('Metal',[*(p+u*a),b+z],[*(p+u*r),b+t],.035,7)
    ob('Trafo_szary',p+u*1.0,u,.55,.22,1.0,1.12,b);ob('Znak_bialy',p+u*1.02,u,.4,.16,.97,1.0,b)
    return d.G
DRZ=[('Hornbeam',7.73,57.65,5.4,3.4,'Drzewo owocowe'),('Hornbeam',5.97,57.08,2.5,1.5,'Drzewo owocowe, młode'),('Fruit tree',2.75,56.6,3.3,2.2,'Drzewo owocowe'),('Hazel',-.7,61.6,2.7,1.8,'Leszczyna'),('Walnut',8.86,64.0,8.8,6.2,'Duże drzewo za szopą'),
 ('Fruit tree',*h(9.6,-7.3),3.0,2.4,'Drzewko owocowe przed domem'),('Hazel',*h(4.3,-9.7),3.6,2.4,'Leszczyna'),('Hazel',*h(10.6,-8.8),2.2,1.5,'Krzew przy furtce')]

DRZ=[t+('144','Podwórko Pepuli') for t in DRZ]

# ---- przy wejściu (od wschodu): furtka, stół, kosz, ławka, drewno. Układ domu Pepuli.
ZIEMIA2=[h(8.85,3.2),h(13.4,4.6),h(14.2,11.2),h(16.2,11.2),h(15.8,14.5),h(9,14),h(8.85,11.5)]
DRZ+=[('Hornbeam',*h(11.8,18.6),4.6,2.8,'Drzewo owocowe','144','Podwórko Pepuli')]
def wejscie(zr):
    d.G={};bx,cyl,q=d.bx,d.cyl,d.quad;rng=np.random.default_rng(906);g=zr
    Y=11.6
    # furtka w zielonej ramie
    z=g(9.5,Y);a,b=9.0,9.98
    d.skrzydlo(b,Y,z,(-1,0),(0,1),1.)
    for x in (a,b): bx('Zielen_ramka',x-.022,x+.022,Y-.022,Y+.022,z+.05,z+1.27)
    for k in (.07,1.25): bx('Zielen_ramka',a,b,Y-.022,Y+.022,z+k-.022,z+k+.022)
    for x in np.arange(a+.06,b,.055): bx('Siatka_ogr',x-.0025,x+.0025,Y-.0025,Y+.0025,z+.07,z+1.25)
    for k in np.arange(.2,1.2,.2): bx('Siatka_ogr',a,b,Y-.003,Y+.003,z+k-.003,z+k+.003)
    bx('Metal_ciemny',a-.04,a+.04,Y-.04,Y+.03,z+.88,z+1.1);cyl('Metal_ciemny',[a+.01,Y-.06,z+1.0],[a+.14,Y-.06,z+1.0],.01,6);d.stop()
    for x in (10.07,): bx('Antracyt',x-.03,x+.03,Y-.03,Y+.03,z-.4,z+1.3)
    mo.ciag(zr,'Plot_zielony',[(10.15,Y),(16.25,11.5)])
    # stół z metalowymi nogami i to, co na nim
    x0,x1,y0,y1=10.55,12.55,10.25,10.85;z=g(11.5,10.5);bx('Deski_siwe2',x0,x1,y0,y1,z+.72,z+.75);bx('Metal_ciemny',x0,x1,y0,y0+.03,z+.67,z+.72);bx('Metal_ciemny',x0,x1,y1-.03,y1,z+.67,z+.72)
    for x in (x0+.02,x1-.06):
        for y in (y0,y1-.04): bx('Metal_ciemny',x,x+.04,y,y+.04,z-.05,z+.7)
    T=z+.75;c=np.array([10.78,10.55,T]);E=[(0,.0,.11),(.0,.06,.115),(.0,.14,.10),(.0,.19,.07)]
    for (_,k,r),(_,k2,r2) in zip(E[:-1],E[1:]): cyl('Konewka',c+[0,0,k],c+[0,0,k2],(r+r2)/2,14)
    cyl('Konewka',c+[.09,0,.05],c+[.36,0,.22],.016,7);cyl('Konewka',c+[.35,0,.215],c+[.40,0,.235],.03,8);H=[c+[-.08+.17*np.sin(t)-.1,0,.12+.12*(1-np.cos(t))*.9] for t in ()] 
    P=[c+[-.10,0,.05],c+[-.19,0,.12],c+[-.17,0,.22],c+[-.05,0,.27],c+[.06,0,.2]];[cyl('Konewka',p,r,.012,6) for p,r in zip(P[:-1],P[1:])]
    def skrz(m,x,y,w,l,hh,zz,t=.015): bx(m,x,x+w,y,y+l,zz,zz+.015);[bx(m,*e,zz,zz+hh) for e in ((x,x+w,y,y+t),(x,x+w,y+l-t,y+l),(x,x+t,y,y+l),(x+w-t,x+w,y,y+l))]
    skrz('Metal_ciemny',11.1,10.5,.4,.3,.1,T);skrz('Skrz_ziel',11.95,10.4,.5,.2,.17,T);bx('Ziemia_143',11.97,12.43,10.42,10.58,T+.1,T+.15);bx('Niebieska_sk',11.45,11.55,10.35,10.43,T,T+.06)
    for k in (0,.13): hull('Plandeka2',[[11.62+k+i,10.38+j,T+v] for i,j,v in ((0,0,0),(.09,0,0),(0,.26,0),(.09,.26,0),(.01,.14,.07),(.08,.14,.07),(.02,.25,.05),(.07,.25,.05))])
    # czerwony kosz na kółkach, wiadro, worek, skrzynki
    x,y=10.22,10.75;z=g(x,y)
    def rama_(zz,w,l): return [[x-w,y-l,zz],[x+w,y-l,zz],[x+w,y+l,zz],[x-w,y+l,zz]]
    A,B,C=rama_(z+.06,.17,.2),rama_(z+.32,.2,.235),rama_(z+.55,.235,.27);q('Kosz_czerw',*A[::-1]);q('Kosz_czerw',*A)
    for i in range(4):
        j=(i+1)%4
        for P0,P1,f0,f1 in ((B,C,.0,.18),(B,C,.8,1.)):
            m_=[np.array(P0[i])+(np.array(P1[i])-P0[i])*f0,np.array(P0[j])+(np.array(P1[j])-P0[j])*f0,np.array(P0[j])+(np.array(P1[j])-P0[j])*f1,np.array(P0[i])+(np.array(P1[i])-P0[i])*f1];q('Kosz_czerw',*m_);q('Kosz_czerw',*m_[::-1])
        for t in np.linspace(0,1,8): p0=np.array(A[i])+(np.array(A[j])-A[i])*t;p1=np.array(C[i])+(np.array(C[j])-C[i])*t;cyl('Kosz_czerw',p0,p1,.011 if 0<t<1 else .02,5)
        for f in (.25,.5,.75): cyl('Kosz_czerw',np.array(A[i])+(np.array(B[i])-A[i])*f,np.array(A[j])+(np.array(B[j])-A[j])*f,.008,4)
    R=[[x-.13,y+.26,z+.5],[x-.11,y+.3,z+.95],[x+.11,y+.3,z+.95],[x+.13,y+.26,z+.5]];[cyl('Kosz_czerw',p,r,.024,7) for p,r in zip(R[:-1],R[1:])]
    hull('Skrz_ziel',np.array([x+.03,y,z+.5])+rng.normal(0,.06,(12,3)));hull('Worek_zolty',np.array([x-.08,y-.06,z+.48])+rng.normal(0,.05,(12,3)))
    mo.postaw(zr,'Wiadro_czarne',10.5,10.15,(1,0),1.1)
    z=g(11.0,10.6);k=d.ico.vertices*(1+.1*np.sin(d.ico.vertices@rng.normal(0,5,3)))[:,None]*[.22,.36,.14];a=.75;Ry=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);Rz=np.array([[0,-1,0],[1,0,0],[0,0,1]]);d.add('Worek_zolty',(k@Rz.T@Ry.T+[11.05,10.6,z+.29])[d.ico.faces])
    z=g(11.6,10.4);skrz('Skrz_ziel',11.5,10.2,.62,.42,.24,z);hull('Metal_ciemny',[[11.55+i,10.3+j,z+v] for i,j,v in ((0,0,.2),(.5,.05,.2),(.5,.2,.22),(0,.2,.22),(.3,.1,.34))])
    # ławka, mata, kalosze
    z=g(9.2,8.1);x0,x1,y0,y1=8.97,9.39,7.5,8.62
    for i in range(4): bx('Turkus',x0+i*.107,x0+i*.107+.098,y0,y1,z+.43,z+.46)
    for y in (y0+.1,y1-.16):
        bx('Turkus2',x0+.02,x1-.02,y,y+.06,z+.34,z+.43);bx('Turkus2',x0+.02,x1-.02,y,y+.06,z+.08,z+.15)
        for x in (x0+.03,x1-.09): bx('Turkus',x,x+.06,y-.01,y+.07,z-.03,z+.36)
    bx('Turkus',x1-.06,x1-.03,y0+.05,y1-.05,z+.33,z+.42)
    z=max(g(9.4,9),g(9.9,10));x0,x1,y0,y1=9.22,9.82,8.95,9.95
    for x in np.linspace(x0,x1,11): bx('Opona',x-.009,x+.009,y0,y1,z+.0,z+.022)
    for y in np.linspace(y0,y1,18): bx('Opona',x0,x1,y-.009,y+.009,z+.0,z+.022)
    for x,y in ((9.13,9.72),(9.17,9.9)): hull('Kalosz',[[x+i,y+j,z+v] for i,j,v in ((-.05,-.05,0),(.18,-.045,0),(.18,.045,0),(-.05,.05,0),(-.05,-.05,.13),(-.05,.05,.13),(.06,-.05,.13),(.06,.05,.13),(.17,-.03,.07),(.17,.03,.07))]);cyl('Kalosz2',[x,y,z+.13],[x,y,z+.17],.062,10)
    # drewno za furtką
    for i,(x,y,l,a) in enumerate(((9.7,14.3,1.7,.1),(9.75,14.55,1.9,.05),(9.6,14.8,1.8,.12),(9.9,15.05,1.7,0.),(9.6,14.0,1.5,.3))): mo.postaw(zr,'Polano',x,y,(np.cos(a),np.sin(a)),1.25 if l>1.6 else 1.)
    z=g(10.4,14.7)
    def na(n,x,y,a,s,zz): d.G.setdefault('MODUL',[]).append((n,x,y,float(z+zz),float(np.cos(a)),float(np.sin(a)),s,1.))
    for x,y,a,s,k in ((9.8,14.42,.08,1.2,.24),(9.85,14.7,.05,1.25,.25),(9.9,14.95,.1,1.1,.24),(9.95,14.55,.05,1.15,.47),(10.0,14.82,.1,1.1,.47)): na('Polano',x,y,a,s,k)
    for i in range(5): na('Polano_brzoza',10.7+.02*i,15.35+.21*(i%3)+.1*(i//3),-.15,.9,.0+.17*(i//3))
    for x,y,a in ((9.1,13.6,.2),(9.2,13.35,.45)): mo.postaw(zr,'Polano_brzoza',x,y,(np.cos(a),np.sin(a)),.75)
    for i in range(26): r=rng.uniform(0,1)**.6;t=rng.uniform(0,6.28);na('Szczapa',11.75+.6*r*np.cos(t),14.3+.45*r*np.sin(t),rng.uniform(0,6.28),rng.uniform(.8,1.05),.32*(1-r)+g(11.75,14.3)-z)
    return d.G
