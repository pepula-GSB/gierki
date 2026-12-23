# Dom 77 (Grawerska 35): kremowy, dach z grafitowej dachówki, ganek na słupach, garaż. x wzdłuż Grawerskiej na północ, y w głąb (zachód).
import numpy as np, trimesh, dom62 as d
from wsp import *
import moduly as mo
Bp,ex,ey=rama((2.2,-30.0),(-4.3,10.8));toW=lambda x,y:Bp+ex*x+ey*y
loc=lambda X,Y:((np.array([X,Y],float)-Bp)@ex,(np.array([X,Y],float)-Bp)@ey)
L,D,HE,HR=11.62,8.84,3.35,7.4
_u=np.array([-.797,-.604]);_n=np.array([.604,-.797]);_q=lambda t,o:np.array([-5.3,-7.8])+_u*t+_n*o        # wzdłuż Zapłocia na południowy zachód, o metrów od osi drogi
PODJAZD=[(7.9,-5.5),(14.0,-5.5),(13.9,-9.4),(8.6,-9.6)];KOSTKA=[(3.6,-5.5),(14.1,-5.5),(13.2,-.0),(3.6,0)]
SOSNY=[(*_q(3.6,3.9),11.5),(*_q(6.9,3.8),10.8),(*_q(10.6,3.9),11.8),(*_q(12.9,3.7),10.2)]
import dom88;POLN=dom88.toW(17.3,-5.9)      # koniec żywopłotu przy bramie domu 88
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(77);g=0.;zb=-1.4;m=D/2;T='Tynk_77';B='Ramy_braz';d.FR='PCV_biale';d.PAR=T;tp=(HR-HE)/m
    pr=[(0,zb),(D,zb),(D,HE),(m,HR),(0,HE)]
    w((0,0),(1,0),L,HE,zb,[(2.35,1.15,1.1,1.25,'okno1'),(6.1,.05,.95,2.05,'wneka0'),(9.67,-.05,2.0,2.15,'wneka0')],T)
    d.FR='Ramy_grafit';w((L,0),(0,1),D,0,zb,[(4.12,2.9,1.65,1.85,'okno'),(4.12,1.45,1.35,.62,'okno1')],T,prof=pr)
    d.FR='PCV_biale';w((L,D),(-1,0),L,HE,zb,[(2.5,.9,1.2,1.3,'okno1'),(5.9,.05,1.7,2.15,'okno'),(9.3,.9,1.2,1.3,'okno1')],T);w((0,D),(0,-1),D,0,zb,[(4.4,4.2,1.3,1.3,'okno')],T,prof=pr)
    bx('Drzwi_ganek',5.62,6.58,.08,.13,.05,2.1)
    for a,b,e,f_ in ((5.74,6.46,.2,.75),(5.74,6.04,.9,1.45),(6.16,6.46,.9,1.45),(5.74,6.46,1.6,1.95)): bx('Drzwi_ganek2',a,b,.065,.08,e,f_)
    bx('Szyba',6.02,6.18,.06,.075,1.62,1.93);bx('Metal_jasny',5.68,5.72,.03,.08,1.0,1.15)
    # wykusz od południa (obrys z mapy, wygląd zgadnięty)
    P=[(-.45,1.35),(-2.82,1.35),(-3.75,2.6),(-3.65,4.2),(-2.6,5.1)];P=[(0.,1.35)]+[(x,y+.55) if x<-1 else (x,y) for x,y in [(-2.2,1.35),(-3.1,2.3),(-3.1,4.1),(-2.2,5.3)]]+[(0.,6.3)]
    for a,b in zip(P[:-1],P[1:]):
        a,b=np.array(a),np.array(b);l=np.hypot(*(b-a));u=(a-b)/l;w(tuple(b),tuple(u),l,2.75,zb,[(l/2,.8,min(1.3,l-.5),1.4,'okno1')] if l>1.3 else [],T)
    top=np.array([0,3.8,3.35])
    for a,b in zip(P[:-1],P[1:]):
        o=lambda p:[p[0]*1.16 if p[0]<-.1 else 0,3.8+(p[1]-3.8)*1.16,2.72];A,E=np.array(o(a)),np.array(o(b));Q=np.array([A,E,top]);c=np.cross(Q[1]-Q[0],Q[2]-Q[0])[2];d.add('Dachowka_grafit2',Q if c>0 else Q[::-1]);d.add(B,(Q[::-1] if c>0 else Q)-[0,0,.08])
    # drzwi garażowe, numeru domu nie ma
    bx('Brama_drewno',8.67,10.67,.08,.12,-.05,2.1)
    for k in range(1,9): bx('Ramy_braz',8.67,10.67,.072,.08,-.05+k*.239-.008,-.05+k*.239+.008)
    for x0,x1,z0,z1 in ((8.6,8.67,-.05,2.17),(10.67,10.74,-.05,2.17),(8.6,10.74,2.1,2.17)): bx(B,x0,x1,-.02,.1,z0,z1)
    for x in (7.0,9.7): cyl('Szklo_kosz',[x,-.12,2.62],[x,-.12,2.82],.09,10);cyl('Metal_ciemny',[x,0,2.75],[x,-.12,2.75],.03,6)
    # dach
    OV=.75;a,b=-.75,L+.75;mt=['Dachowka_grafit2','Dachowka_grafit3','Dachowka_grafit4'];zE=HE-OV*tp*.72
    polac(a,b,-OV,zE,m,HR,rng,mt,22,.33);polac(a,b,D+OV,zE,m,HR,rng,mt,22,.33)
    for x in np.arange(a,b,.4): cyl('Dachowka_grafit3',[x,m,HR+.07],[min(b,x+.38),m,HR+.07],.12,7)
    for yE in (-OV,D+OV):
        for x in (a,b): hull(B,[[x+s,y,z+k] for s in (-.035,.035) for y,z in ((yE,zE),(m,HR)) for k in (-.2,.09)])
        bx(B,a,b,yE-.02,yE+.03,zE-.14,zE+.03);s=np.sign(yE);cyl('Metal_ciemny',[a,yE+s*.07,zE],[b,yE+s*.07,zE],.07,8)
    for y,z in ((.35,HE+.35*tp-.25),(D-.35,HE+.35*tp-.25),(m,HR-.3)): bx(B,L,b,y-.07,y+.07,z-.09,z+.09);bx(B,a,0,y-.07,y+.07,z-.09,z+.09)
    for x in (.25,L-.25): cyl('Metal_ciemny',[x,-OV-.06,zE-.08],[x,-.1,zE-.5],.045,7);cyl('Metal_ciemny',[x,-.1,zE-.5],[x,-.1,-.1],.045,7)
    zd=lambda y:HE+tp*y+.07
    for xc,y0,y1,ww in ((1.75,1.55,2.65,.85),(4.35,1.55,2.65,.8),(7.35,1.45,2.45,.8),(9.6,1.2,2.2,.8)):
        N=np.array([0,-tp,1]);N/=np.linalg.norm(N);F=lambda x,y,k:np.array([x,y,zd(y)])+N*k;hull('Metal_ciemny',[F(x,y,k) for x in (xc-ww/2,xc+ww/2) for y in (y0,y1) for k in (0,.15)]);hull('Szyba_jasna',[F(x,y,k) for x in (xc-ww/2+.08,xc+ww/2-.08) for y in (y0+.08,y1-.08) for k in (.13,.165)])
    for x,y,h in ((3.75,2.55,7.75),(4.75,m+.5,8.2)):
        bx('Klinkier_ciemny',x-.33,x+.33,y-.3,y+.3,zd(y)-.6,h);bx('Cegla_ciemna',x-.4,x+.4,y-.37,y+.37,h,h+.12);cyl('Metal_ciemny',[x,y,h+.1],[x,y,h+.32],.1,8)
    # ganek na dwóch słupach
    cx=6.35;yf=-2.35;ha=2.45;zo=2.75;za=4.95;hull(T,[[x,y,z] for y in (-.82,-.02) for x,z in ((cx-2.05,3.0),(cx+2.05,3.0),(cx-1.9,3.2),(cx+1.9,3.2),(cx,4.78))]);yb=lambda z:max(-.6,(z-HE)/tp)
    for s in (-1,1):
        x=cx+s*1.72;bx('Slup_ganek',x-.15,x+.15,yf+.1,yf+.4,zb,2.75);bx('Ganek_jasny' if 0 else 'Slup_ganek',x-.19,x+.19,yf+.06,yf+.44,-.1,.12)
        bx(B,x-.09,x+.09,yf-.15,0,2.75,2.95);e=cx+s*ha;A=[[e,yf-.45,zo],[cx,yf-.45,za],[cx,yb(za)+.15,za],[e,yb(zo),zo]]
        n=10
        for i in range(n):
            for j in range(8):
                l=lambda p,r,t:np.array(p)+(np.array(r)-np.array(p))*t;f0,f1=l(A[0],A[1],i/n),l(A[0],A[1],(i+1)/n);b0,b1=l(A[3],A[2],i/n),l(A[3],A[2],(i+1)/n);Q=[l(f0,b0,j/8),l(f0,b0,(j+1)/8),l(f1,b1,(j+1)/8),l(f1,b1,j/8)];k=(.13,.13,.08,.08);Q=[p+[0,0,h] for p,h in zip(Q,k)];c=np.cross(Q[1]-Q[0],Q[3]-Q[0])[2];d.quad(mt[int(rng.integers(3))],*(Q if c>0 else Q[::-1]))
        Q=[np.array(p) for p in A];c=np.cross(Q[1]-Q[0],Q[3]-Q[0])[2];d.quad(B,*(Q[::-1] if c>0 else Q))
        Q=[np.array(p)+[0,0,.075] for p in A];d.quad(mt[1],*(Q if c>0 else Q[::-1]));hull(B,[[p[0],p[1]+o,p[2]+k] for p in A[:2] for o in (-.04,.04) for k in (-.24,.12)]);cyl('Metal_ciemny',[e+s*.05,yf-.45,zo+.02],[e+s*.05,yb(zo),zo+.02],.06,7)
        hull(B,[[x+k*s*-.0,yf+.25+o,z] for k in (0,) for o in (-.05,.05) for z in (2.5,)]+[[x-s*.75,yf+.25+o,2.98] for o in (-.05,.05)]+[[x-s*.6,yf+.25+o,2.98] for o in (-.05,.05)]+[[x,yf+.25+o,2.36] for o in (-.05,.05)])
    bx(B,cx-2.3,cx+2.3,yf+.12,yf+.34,2.92,3.12);cyl(B,[cx,yf-.4,za-.08],[cx,yb(za),za-.08],.09,6)
    bx('Plac_ganek',cx-2.1,cx+2.1,yf-.1,0,zb,.0)
    # balkonik od Zapłocia
    bx(T,L,L+.55,3.15,5.1,2.62,2.8)
    for k in range(5): bx(B,L+.5,L+.55,3.12,5.13,2.92+k*.2,3.05+k*.2);bx(B,L,L+.55,3.12,3.16,2.92+k*.2,3.05+k*.2);bx(B,L,L+.55,5.09,5.13,2.92+k*.2,3.05+k*.2)
    for y in (3.14,4.12,5.11): bx(B,L+.44,L+.5,y-.04,y+.04,2.8,3.9)
    bx('Ramy_grafit',L,L+.1,3.2,5.05,4.72,4.95)
    # --- płot z zaokrąglonych desek, furtka i brama przesuwna
    Z=lambda x,y,h=0:[float(x),float(y),zr(float(x),float(y))+h]
    F=-5.55;xs=[5.3,7.1,8.35,10.1,13.95]
    mo.ciag(zr,'Plot_77',[(x,F+.1) for x in xs[:2]]);mo.ciag(zr,'Plot_77',[(x,F+.1) for x in xs[2:4]]);mo.postaw(zr,'Plot_77_slupek',xs[4],F+.1)
    d.skrzydlo(xs[1],F+.1,zr(xs[1],F+.1),(1,0),(.05,1),1.25);mo.skrzydlo_z(zr,'Plot_77',(xs[1]+.06,F+.1),(xs[2]-.06,F+.1),1,bez=('Slupek_77',));d.stop()
    d.skrzydlo(xs[3],F+.1,zr(xs[3],F+.1),(1,0),(-3.75,.16),3.85,'suw');mo.skrzydlo_z(zr,'Plot_77',(xs[3]+.06,F+.1),(xs[4]-.06,F+.1),2,bez=('Slupek_77',));d.stop()
    mo.ciag(zr,'Plot_77',[(14.05,F),(15.2,F-.9),(16.3,F-1.5)])
    x,y=10.1,F+.1;cyl('Wiata_zolta',Z(x,y,1.58),Z(x,y,1.72),.07,10);cyl('Wiata_zolta',Z(x,y,1.72),Z(x,y,1.76),.045,10);bx('Metal_ciemny',6.55,6.95,F-.16,F-.03,zr(6.7,F)+1.0,zr(6.7,F)+1.3)
    # --- żywopłot
    na,nb,nc=loc(*_q(1.6,5.3)),loc(*_q(13.9,5.3)),loc(-7.9,-32.0)
    mo.ciag(zr,'Zywoplot',[(14.2,-4.7),(16.2,-4.9),na,nb],t=1.05);mo.ciag(zr,'Zywoplot',[nb,nc],t=.92);mo.ciag(zr,'Zywoplot',[(5.1,F+.6),(-4.2,F+.5),tuple(loc(*POLN))],t=.95)
    _a,_b=np.array((-4.4,F-.15)),np.array(loc(*POLN))+[0,-.75];k=max(1,round(np.hypot(*(_b-_a))/3))
    for i in range(k): a,b=_a+(_b-_a)*i/k,_a+(_b-_a)*(i+1)/k;q('Siatka',Z(*a),Z(*b),Z(*b,1.5),Z(*a,1.5))
    # siatka przed żywopłotem i furtka z siatki
    A,E=np.array(loc(*_q(2.0,4.65))),np.array(loc(*_q(13.9,4.65)));k=4
    for i in range(k): a,b=A+(E-A)*i/k,A+(E-A)*(i+1)/k;q('Siatka',Z(*a),Z(*b),Z(*b,1.45),Z(*a,1.45))
    # drewniany słup na betonowych szczudłach, skrzynki
    mo.postaw(zr,'Slup_drewniany',*loc(*_q(.9,4.2)));mo.postaw(zr,'Slup_lampa',*(np.array(loc(*POLN))+[.6,-1.75]),(0,-1))
    for p in ((15.1,-7.0),(15.85,-7.35)): mo.postaw(zr,'Kubel_niebieski',*p)
    d.FR=d.PAR='Drewno_ciemne';return d.G
