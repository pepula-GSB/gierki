# Bliźniak 88 (Grawerska 31, biały, z przejazdem na słupach) i 101 (Grawerska 29, różowobeżowy). x wzdłuż Grawerskiej na północ, 0 = granica połówek; y w głąb.
import numpy as np, trimesh, dom62 as d, moduly as mo
from wsp import *
_e=np.array([11.9,-51.0])-np.array([15.3,-59.4]);Bp,ex,ey=rama((15.3,-59.4),_e);toW=lambda x,y:Bp+ex*x+ey*y
X0,X1,X2,D=-9.35,9.1,13.2,9.1
F,E,SP=.95,6.95,3.5
KOSTKA=[(-14.5,-7.4),(17.0,-7.1),(17.0,-5.6),(12.6,-3.0),(12.9,13.5),(9.2,13.5),(9.1,0),(-9.4,0),(-10.6,-1),(-14.5,-1)]
def okno(lista,x,b,ww,h): lista.append((x,b,ww,h,'okno1'))
def build88(zr):
    d.G={};_dom(zr,0);return d.G
def build101(zr):
    d.G={};_dom(zr,1);return d.G
def _dom(zr,ro):
    w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;zb=-1.6;T='Tynk_101' if ro else 'Tynk_88';R='Ramy_braz' if ro else 'PCV_biale';d.FR=R;d.PAR='Ramy_grafit' if not ro else 'Ramy_braz';x0,x1=(X0,0) if ro else (0,X1)
    ok=[(-7.0,1.85,2.65),(-2.3,1.80,2.0)] if ro else [(1.95,1.5,1.5),(6.3,1.85,1.85)];op=[(c-x0,b,ww,h,'okno1') for c,ww,_ in ok for b,h in ((1.95,1.35),(4.8,1.4))]
    w((x0,0),(1,0),x1-x0,E,F,op,T)
    for c,ww,_ in ok:
        for b,h in ((1.95,1.35),(4.8,1.4)): bx(R,c-.04,c+.04,.09,.15,b,b+h);[q('Firanka',[a,.139,b+.07],[a+ww*.16,.139,b+.07],[a+ww*.16,.139,b+h-.07],[a,.139,b+h-.07]) for a in (c-ww/2+.08,c+ww/2-.08-ww*.16)]
    # tył (zgadnięty) z wykuszem wg obrysu
    w((x1,D),(-1,0),x1-x0,E,F,[(k,b,1.3,1.35,'okno1') for k in (1.4,7.9) for b in (1.95,4.8)],T);a,b=(-6.4,-1.55) if ro else (.75,5.65)
    w((b,D),(0,1),3.0,E-.1,zb,[],T);w((b,D+3.0),(-1,0),b-a,E-.1,zb,[((b-a)/2,z,1.8,1.4,'okno') for z in (1.95,4.8)],T);w((a,D+3.0),(0,-1),3.0,E-.1,zb,[],T)
    # cofnięta piwnica
    C='Cokol_roz' if ro else 'Cokol_braz';w((x0+.1*ro,.12),(1,0),x1-x0-.1*ro,F,zb,[(x1-x0-1.7,.25,.9,.5,'okno1')] if ro else [],C);w((x1,D-.1),(-1,0),x1-x0,F,zb,[],C);q(T,[x0,0,F],[x0,.14,F],[x1,.14,F],[x1,0,F])
    if ro:
        w((X0,D),(0,-1),D,E,F,[(3.2,b,1.3,1.4,'okno1') for b in (1.95,4.8)]+[(6.6,b,1.2,1.4,'okno1') for b in (1.95,4.8)],T);w((X0+.1,D),(0,-1),D-.1,F,zb,[(2.4,.15,.8,.5,'okno1'),(6.5,.15,.8,.5,'okno1')],C)
        cyl('Metal_brazowy',[X0+.35,-.08,E-.1],[X0+.35,-.08,-.1],.05,8)
    else:
        w((X1,.0),(0,1),D,SP,zb,[(2.0,1.0,.95,2.1,'drzwi'),(6,1.6,1.2,1.1,'okno1')],'Tynk_88b')
        # skrzydło nad przejazdem
        w((X1,0),(1,0),X2-X1,E+.1,SP,[(2.05,4.75,1.45,1.45,'okno1')],T);w((X2,0),(0,1),D,E+.1,SP,[(3.35,SP+.12,.95,2.35,'drzwi'),(5.75,SP+.12,.95,2.35,'drzwi')],T);w((X2,D),(-1,0),X2-X1,E+.1,SP,[(2,4.8,1.3,1.35,'okno1')],T)
        for y in (3.35,5.75): bx('PCV_biale',X2-.02,X2+.02,y-.48,y+.48,SP+.12,SP+2.47);bx('Szyba',X2+.02,X2+.03,y-.38,y+.38,SP+.3,SP+2.37)
        q('Tynk_88b',[X1,0,SP],[X1,D,SP],[X2,D,SP],[X2,0,SP]);q('Tynk_88b',[X1,0,SP],[X2,0,SP],[X2,D,SP],[X1,D,SP])
        for y in (.3,3.1,5.9,8.75): bx('Tynk_88',X2-.5,X2-.05,y-.23,y+.23,zb,SP);bx('Cokol_braz',X2-.52,X2-.03,y-.25,y+.25,zb,zr(X2,y)+.75)
        # beżowe pasy na narożnikach
        for a in ((X2-1.05,X2+.012,-.012,.0),(X2,X2+.012,-.012,1.0),(X2,X2+.012,D-1.0,D+.012)):
            bx('Pas_bez',*a,SP,E+.1)
            for k in range(1,5): z=SP+k*.7;bx('Pas_fuga',a[0]-.004,a[1]+.004,a[2]-.004,a[3]+.004,z-.012,z+.012)
        bx('Pas_bez',-.0,.62,-.012,0,F,E)
        for k in range(1,9): z=F+k*.67;bx('Pas_fuga',0,.62,-.016,0,z-.012,z+.012)
        # balkon
        bx('Tynk_88',X2,X2+1.2,2.1,7.4,SP-.08,SP+.1)
        for p,s in (((X2+.05,2.15),(X2+1.15,2.15)),((X2+1.15,2.15),(X2+1.15,7.35)),((X2+1.15,7.35),(X2+.05,7.35))):
            p,s=np.array(p),np.array(s)
            for h in (.2,1.1): cyl('Plot_czarny',[*p,SP+.1+h],[*s,SP+.1+h],.02,5)
            k=int(np.hypot(*(s-p))/.13)
            for i in range(k+1): c=p+(s-p)*i/k;cyl('Plot_czarny',[*c,SP+.1],[*c,SP+1.2],.009,4)
        cyl('Metal_brazowy',[X2-.6,-.08,E],[X2-.6,-.08,SP-.1],.05,8);cyl('Metal_brazowy',[X2-.6,-.08,SP-.1],[X2-.3,.1,SP-.4],.05,7)
    # dach: płaski z okapem
    o=.65;B='Ramy_braz';K=[(x0-(o if ro else 0),x1+(0 if not ro else 0),-o,D+o,E+.02)]+([] if ro else [(X1-.3,X2+o,-o,D+o,E+.16)])
    for a,b,c,e,z in K:
        hull('Papa_szara',[[x,y,z+.14+k+(.18 if abs(y-D/2)<1 else 0)] for x in (a,b) for y in (c,D/2,e) for k in (0,.08)]);bx(B,a,b,c,e,z,z+.05)
        for y in (c,e): bx('Dach_ciemny2',a,b,y-.03,y+.03,z-.06,z+.24)
        for x in ((a,) if ro else (b,) if b>X1+1 else ()): bx('Dach_ciemny2',x-.03,x+.03,c,e,z-.06,z+.24)
        cyl('Metal_ciemny',[a,c-.08,z+.1],[b,c-.08,z+.1],.07,8)
    if not ro:
        for y in np.arange(.4,D,.95): bx(B,X2,X2+o-.05,y-.06,y+.06,E+.02,E+.16)
    x=-5 if ro else 4;bx('Klinkier_ciemny',x-.35,x+.35,D/2-.3,D/2+.3,E+.2,E+1.3);bx('Beton_stary',x-.42,x+.42,D/2-.37,D/2+.37,E+1.3,E+1.4)
    rng=np.random.default_rng(88+ro)
    if ro:
        # ogrodzenie z poziomych lameli, betonowy murek, skrzynka
        mo.ciag(zr,'Plot_101',[(-14.3,-5.2),(-9.6,-5.5)]);mo.ciag(zr,'Plot_101',[(-9.6,-7.1),(-5.4,-6.9),(-5.2,-.5)]);mo.ciag(zr,'Plot_101',[(-9.6,-5.5),(-9.6,-7.1)],False)
        for a,b in (((-9.6,-7.1),(-5.4,-6.9)),((-5.4,-6.9),(-5.2,-.4)),((-9.6,-5.3),(-9.6,-7.1))):
            a,b=np.array(a),np.array(b);u=(b-a)/np.hypot(*(b-a));n=np.array([-u[1],u[0]])*.09;hull('Beton_jasny',[[*(p+n*s),zr(*p)+h] for p in (a,b) for s in (-1,1) for h in (-.4,.17)])
        z=zr(-9.6,-7.1);bx('Trafo_szary',-9.2,-8.75,-7.42,-7.14,z+.95,z+1.35)
        for _ in range(70): c=[rng.uniform(-9.3,-5.6),rng.uniform(-6.6,-.6)];leaf([*c,zr(*c)+.12],rng,.2,'Trawa_kepka',6,.08)
    else:
        # ogródek w czarnym płotku, furtka, brama przy przejeździe
        G0=[(3.9,-.4),(3.9,-3.55),(7.3,-3.6),(7.3,-.4)];mo.ciag(zr,'Plot_88',G0)
        for a,b in zip(G0[:-1],G0[1:]): a,b=np.array(a),np.array(b);u=(b-a)/np.hypot(*(b-a));n=np.array([-u[1],u[0]])*.07;hull('Krawez_braz',[[*(p+n*s),zr(*p)+h] for p in (a,b) for s in (-1,1) for h in (-.4,.13)])
        M=[zr(*c) for c in ((4,-.5),(4,-3.4),(7.2,-3.4),(7.2,-.5))];q('Grunt_kopiec',[4,-3.45,M[1]+.1],[7.2,-3.45,M[2]+.1],[7.2,-.2,M[3]+.1],[4,-.2,M[0]+.1])
        for _ in range(120): c=[rng.uniform(4.1,7.1),rng.uniform(-3.3,-2.2)];leaf([*c,zr(*c)+.22],rng,.16,'Liscie_jasne' if rng.random()<.6 else 'Trawa_kepka',6,.08)
        mo.ciag(zr,'Plot_88',[(7.5,-2.6),(8.75,-2.6)],True,1.12);mo.ciag(zr,'Plot_88',[(12.5,-2.9),(12.9,-5.9),(16.9,-6.1)],True,1.08);d.skrzydlo(8.9,-2.6,zr(8.9,-2.6),(.1,2.4),(3.6,-.3),2.4,zamk=False);mo.skrzydlo_z(zr,'Plot_88',(8.9,-2.6),(9.0,-.2),1,1.12);d.stop()
        x,y=12.5,-2.9;cyl('Wiata_zolta',[x,y,zr(x,y)+1.6],[x,y,zr(x,y)+1.75],.06,10)
        for i,m in enumerate(('Kubel_niebieski','Kubel_braz','Kubel_czarny')): mo.postaw(zr,m,13.7+.85*i,-5.1,(1,0))
