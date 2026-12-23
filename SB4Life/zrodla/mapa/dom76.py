# Dom 76 (Grawerska 32), stan sprzed remontu: szarobeżowy tynk, brązowe okna, garaż w piwnicy, ceglane mury przy wjeździe.
# x wzdłuż ściany od Grawerskiej z północy na południe, y w głąb (wschód).
import numpy as np, trimesh, dom62 as d, moduly as mo
from wsp import *
Bp,ex,ey=rama((32.6,-44.0),(3.3,-9.1));toW=lambda x,y:Bp+ex*x+ey*y
loc=lambda X,Y:((np.array([X,Y],float)-Bp)@ex,(np.array([X,Y],float)-Bp)@ey)
L,D,D1,XE=9.68,15.45,10.6,3.5;AX0,AY0,AY1=-2.68,3.75,10.6;F,E=2.0,8.55
def luk(s,R=4.1,x0=None,k=12,do=1.32):
    """łuk muru przy wjeździe: s=-1 na północ, 1 na południe"""
    x0=(4.75 if s<0 else 8.45);return [(x0+s*(R-R*np.cos(t)),-5.2-R*np.sin(t)) for t in np.linspace(0,do,k)]
WJAZD=[(4.9,0),(4.9,-5.2)]+luk(-1)[1:]+[(-.3,-10.9),(13.6,-9.6)]+luk(1)[1:][::-1]+[(8.3,-5.2),(8.3,0)]
PODJ=[loc(*p) for p in ((17.4,-33.6),(19.4,-38.6),(27.5,-41.0),(33.2,-43.2),(35.6,-42.4),(34.6,-39.2),(27.2,-37.6),(22,-35.6))]
def mur(zr,P,h,rng,gr=.14):
    """ceglany mur wzdłuż łamanej: cegły rysowane pojedynczo, skośny daszek"""
    P=[np.array(p,float) for p in P];s=0.
    for a,b in zip(P[:-1],P[1:]):
        l=np.hypot(*(b-a));u=(b-a)/l;n=np.array([-u[1],u[0]]);za,zb=zr(*a),zr(*b);T=lambda t,o,z:[*(a+u*t+n*o),za+(zb-za)*t/l+z]
        hull('Fuga_muru',[T(t,o,z) for t in (-.01,l+.01) for o in (-gr,gr) for z in (-.7,h)])
        for sg in (-1,1):
            r=0;z=-.12
            while z+.07<h:
                t=-((s+(r%2)*.13)%.26)
                while t<l:
                    t0,t1=max(0,t),min(l,t+.245)
                    if t1-t0>.02: o=sg*(gr+.006);Q=[T(t0,o,z),T(t1,o,z),T(t1,o,z+.066),T(t0,o,z+.066)];d.quad('Cegla_muru' if rng.random()<.6 else 'Cegla_muru%d'%rng.integers(2,4),*(Q if sg<0 else Q[::-1]))
                    t+=.26
                z+=.078;r+=1
        N=max(1,round(l/.27))
        for i in range(N): t0,t1=l*i/N,l*(i+1)/N-.012;hull('Daszek_muru' if rng.random()<.7 else 'Daszek_muru2',[T(t,o,z) for t in (t0,t1) for o,z in ((-gr-.08,h),(gr+.08,h),(-gr-.08,h+.05),(gr+.08,h+.05),(0,h+.13))])
        s+=l
def filar(zr,x,y,h,rng,r=.2):
    z=zr(x,y);d.bx('Cegla_muru',x-r,x+r,y-r,y+r,z-.6,z+h);hull('Daszek_muru',[[x+a*(r+.07),y+b*(r+.07),z+h+k] for a in (-1,1) for b in (-1,1) for k in (0,.05)]+[[x,y,z+h+.17]])
    for k in range(int(h/.078)): d.bx('Fuga_muru',x-r-.004,x+r+.004,y-r-.004,y+r+.004,z+k*.078,z+k*.078+.01)
def dach(R0,R1,k,m,zE,tp,y_x):
    """dach kopertowy na prostokącie (x0,y0)-(x1,y1), kalenica wzdłuż y"""
    (x0,y0),(x1,y1)=R0,R1;h=(x1-x0)/2;c=(x0+x1)/2;z=zE+h*tp;a,b=min(y0+h,(y0+y1)/2),max(y1-h,(y0+y1)/2)
    A=[[x0,y0,zE],[x1,y0,zE],[x1,y1,zE],[x0,y1,zE]];r0,r1=[c,a,z],[c,b,z];K=lambda p:[p[0],p[1],p[2]+k]
    for f in ([A[0],A[1],r0],[A[1],A[2],r1,r0],[A[2],A[3],r1],[A[3],A[0],r0,r1]):
        f=[K(p) for p in f];d.add(m,f[:3]);len(f)==4 and d.add(m,[f[0],f[2],f[3]])
    return c,a,b,z
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(76);zb=-1.9;T='Tynk_76';C='Cokol_76';d.FR='Ramy_76';d.PAR='Ramy_76'
    G0,G1=5.4,7.85;o2=lambda *a:[(*p,'okno1') for p in a]
    # zachód (Grawerska)
    w((0,0),(1,0),L,E,F,o2((1.95,2.95,1.25,1.5),(6.45,2.95,2.0,1.5),(1.95,5.95,1.25,1.5),(6.45,5.95,2.0,1.5)),T)
    w((0,.06),(1,0),L,F,zb,[(1.95,.95,.85,.5,'okno1'),((G0+G1)/2,-.1,G1-G0,2.02,'wneka0')],C);q(T,[0,0,F],[0,.07,F],[L,.07,F],[L,0,F])
    for x in (1.95,6.45):
        for b in (2.95,5.95): bx('Ramy_76',x-.045,x+.045,.08,.15,b,b+1.5)
    bx('Brama_76',G0,G1,.16,.2,-.2,1.95)
    for x in np.arange(G0+.06,G1,.11): bx('Metal_ciemny',x-.006,x+.006,.15,.162,-.2,1.95)
    bx('Metal_jasny',6.55,6.7,.1,.16,.85,.9)
    # południe (układ okien z nowszego zdjęcia)
    w((L,0),(0,1),D,E,F,o2((2.5,2.95,1.75,1.5),(7.0,3.55,1.5,.85),(2.5,5.95,1.75,1.5),(7.0,5.95,1.5,1.45))+[(11.9,5.1,1.5,2.35,'drzwi'),(9.1,F+.1,.9,2.1,'drzwi'),(11.9,F+.1,1.7,2.35,'drzwi')],T)
    for y,b,ww,h in ((11.9,5.1,1.5,2.35),(11.9,F+.1,1.7,2.35)):
        bx('Ramy_76',L-.02,L+.02,y-ww/2,y+ww/2,b,b+h)
        for s in (-1,1): bx('Szyba',L+.015,L+.026,y+s*ww/4-ww/4+.1,y+s*ww/4+ww/4-.1,b+.15,b+h-.12)
    w((L-.06,0),(0,1),D,F,zb,o2((2.5,.9,1.0,.55),(7.0,.9,1.0,.55)),C);q(T,[L,0,F],[L-.07,0,F],[L-.07,D,F],[L,D,F])
    w((L,D),(-1,0),L-XE,E,F,o2((1.6,2.95,1.4,1.5),(4.5,2.95,1.4,1.5),(1.6,5.95,1.4,1.5),(4.5,5.95,1.4,1.5)),T);w((L,D-.06),(-1,0),L-XE,F,zb,[],C)
    w((XE,D),(0,-1),D-D1,E,zb,o2((2.4,2.95,1.3,1.5),(2.4,5.95,1.3,1.5)),T);w((XE,D1),(-1,0),XE,E,zb,o2((1.7,2.95,1.2,1.5),(1.7,5.95,1.2,1.5)),T)
    w((0,AY0),(0,-1),AY0,E,F,[],T);w((.06,AY0),(0,-1),AY0,F,zb,[],C);w((0,D1),(0,-1),D1-AY0,E,6.9,[],T)
    for y0,y1,x in ((0,AY0,0),): q(T,[x,y1,F],[x+.07,y1,F],[x+.07,y0,F],[x,y0,F])
    # przybudówka z wejściem i balkonem
    H=7.45;w((AX0,AY0),(1,0),-AX0,H,zb,[(1.65,1.02,1.0,2.1,'drzwi'),(1.75,4.1,.95,2.1,'drzwi')],T);w((AX0,AY1),(0,-1),AY1-AY0,H,zb,o2((1.6,2.2,1.0,1.3),(5.0,2.2,1.0,1.3),(1.6,5.2,1.0,1.3),(5.0,5.2,1.0,1.3)),T);w((0,AY1),(-1,0),-AX0,H,zb,o2((1.3,3.4,.9,1.2)),T)
    bx('Papa_szara',AX0-.35,.0,AY0-.35,AY1+.3,H,H+.1);bx('Ramy_braz',AX0-.4,0,AY0-.4,AY1+.35,H-.14,H+.02)
    b0=2.35;bx('Beton_stary',AX0+.15,-.0,b0,AY0,3.92,4.08)
    R=[(AX0+.2,AY0-.05),(AX0+.2,b0+.06),(-.05,b0+.06)]
    def porecz(A,z,h=1.0,s=.13,sk=True):
        for a,b in zip(A[:-1],A[1:]):
            a,b=np.array(a),np.array(b);n=max(1,round(np.hypot(*(b-a))/s))
            for k in (.08,h): cyl('Plot_czarny',[*a,z+k],[*b,z+k],.018,5)
            for i in range(n+1): c=a+(b-a)*i/n;cyl('Plot_czarny',[*c,z],[*c,z+h],.009 if 0<i<n else .02,4)
            if sk:
                for i in range(0,n-2,3): c,e=a+(b-a)*i/n,a+(b-a)*(i+3)/n;cyl('Plot_czarny',[*c,z+.5],[*((c+e)/2),z+.85],.008,4);cyl('Plot_czarny',[*((c+e)/2),z+.85],[*e,z+.5],.008,4)
    porecz(R,4.08)
    bx('Beton_stary',AX0+.1,0,AY0-1.35,AY0,-1.2,1.0)
    for k in range(6): bx('Beton_plama',AX0+.55,-.25,AY0-1.35-.3*(k+1),AY0-1.35-.3*k,-1.2,1.0-.165*(k+1))
    porecz([(AX0+.15,AY0-.1),(AX0+.15,AY0-1.3)],1.0)
    # niewielki taras betonowy od południa (zgadnięty)
    bx('Beton_stary',L,L+2.1,8.3,13.3,zb,F);bx('Beton_plama',L,L+2.15,8.25,13.35,F,F+.08);porecz([(L+2.05,8.3),(L+2.05,13.25),(L+.05,13.25)],F+.08,sk=False);porecz([(L+.05,11.2),(L+.22,11.2),(L+.22,12.6),(L+.05,12.6)],5.05,sk=False)
    for k in range(10): bx('Beton_plama',L,L+1.1,8.3-.28*(k+1),8.3-.28*k,zb,F-.2*(k+1)+.08)
    # dach
    o=.6;tp=.30;m='Dach_76';zE=E+.02;bx('Ramy_braz',-o,L+o,-o,D1+o,zE-.04,zE+.1);bx('Ramy_braz',XE-o,L+o,D1,D+o,zE-.04,zE+.1)
    c,a,b,zr_=dach((-o,-o),(L+o,D1+o),.1,m,zE,tp,0);c2,a2,b2,z2=dach((XE-o,3.0),(L+o,D+o),.095,m,zE,tp,0)
    for p,s in (((c,a,zr_),(c,b,zr_)),((c2,b+1,z2),(c2,b2,z2)),((c,a,zr_),(-o,-o,zE)),((c,a,zr_),(L+o,-o,zE)),((c2,b2,z2),(L+o,D+o,zE)),((c2,b2,z2),(XE-o,D+o,zE)),((c,b,zr_),(-o,D1+o,zE))): cyl('Dach_76b',[p[0],p[1],p[2]+.11],[s[0],s[1],s[2]+.11],.07,6)
    for P in ([(-o,-o),(L+o,-o)],[(L+o,-o),(L+o,D+o)],[(-o,-o),(-o,D1+o)]): cyl('Metal_brazowy',[*P[0],zE+.03],[*P[1],zE+.03],.07,8)
    cyl('Blacha_jasna',[L-.1,-.09,E],[L-.1,-.09,-.1],.05,8)
    for x0,x1,y0,y1,h in ((1.9,2.5,2.6,4.4,1.15),(4.4,5.0,9.3,10.1,1.2)): bx('Tynk_komin76',x0,x1,y0,y1,E+.3,zr_+h-.5);bx('Beton_stary',x0-.07,x1+.07,y0-.07,y1+.07,zr_+h-.5,zr_+h-.4)
    # mury wjazdu: przy garażu filarki z deskami, dalej łuki
    for s,x in ((-1,4.75),(1,8.45)):
        Y=[-.3,-1.95,-3.6,-5.2]
        for a_,b_ in zip(Y[:-1],Y[1:]):
            z=min(zr(x,a_),zr(x,b_));mur(zr,[(x,a_),(x,b_)],.5,rng)
            for i in range(11): y=a_-.25-(a_-b_-.5)*i/10;bx('Deski_77',x-.015,x+.015,y-.05,y+.05,z+.62,z+1.12)
            for h in (.72,1.02): bx('Deski_77',x-.03,x-.015,b_+.2,a_-.2,z+h-.03,z+h+.03)
        for y in Y: filar(zr,x,y,1.22,rng)
        mur(zr,luk(s),1.2,rng);P=luk(s)[-1];filar(zr,*P,1.28,rng,.21)
    # tabliczka z nazwą ulicy
    x,y=-.4,-9.6;z=zr(x,y);cyl('Metal',[x,y,z-.3],[x,y,z+1.95],.03,6);bx('Zielony',x-.5,x+.5,y-.05,y-.03,z+1.6,z+1.9);napis('Farba_biala','ul. Grawerska',.14,(x,y-.052,z+1.75),(1,0),(0,-1),.004)
    # brama od północy: dwa otwarte skrzydła
    A,B=[np.array(loc(*p)) for p in ((17.75,-33.9),(19.75,-38.2))]
    for p,v,o in ((A,np.array(loc(19.9,-33.3))-A,B-A),(B,np.array(loc(22.2,-39.0))-B,A-B)): d.brama_modul('Brama_kuta',*p,zr(*p),v,o,2.2,zamk=False)
    for _ in range(260):
        c=np.array([rng.uniform(-1.5,4.2),rng.uniform(-7.5,-.5)]);leaf([*c,zr(*c)+.14],rng,rng.uniform(.14,.28),'Trawa_kepka' if rng.random()<.7 else 'Liscie_jasne',6,.07)
    for _ in range(60): c=np.array([rng.uniform(2.6,4.3),rng.uniform(-4.6,-1.5)]);leaf([*c,zr(*c)+.5],rng,.13,'Kwiat_lilia',5,.07)
    d.FR=d.PAR='Drewno_ciemne';return d.G
_t=lambda M_,x,y,h,w,o:(M_,*toW(x,y),h,w,o,'076','Dom 76')
DRZ=[_t('Plantation pine',1.6,-6.6,13.5,7.0,'Świerk srebrny'),_t('Plantation pine',13.6,-7.6,12.0,6.0,'Świerk srebrny'),_t('Plantation pine',17.6,-8.0,10.0,5.0,'Świerk pospolity'),_t('Bush',3.4,-1.7,3.6,2.6,'Krzew liściasty'),
 _t('Hazel',-1.6,-2.4,2.8,3.4,'Krzew liściasty'),_t('Bush',.4,-2.2,2.5,3.0,'Krzew liściasty'),_t('Bush',-3.4,-8.2,2.4,3.2,'Krzew liściasty'),_t('Hazel',-1.6,-8.9,2.8,3.0,'Krzew liściasty'),_t('Bush',-5.2,-7.4,1.8,2.6,'Krzew liściasty'),_t('Scrub',-.6,-9.2,1.4,2.4,'Krzew liściasty'),
 _t('Sapling',11.5,-3.6,5.2,3.6,'Jarząb'),_t('Sapling',13.2,-2.4,4.8,3.4,'Jarząb'),_t('Plantation pine',16.5,2.5,5.5,2.8,'Świerk pospolity'),_t('Hornbeam',21,8,6,5,'Drzewo liściaste')]
