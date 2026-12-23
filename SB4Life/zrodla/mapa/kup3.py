# Kupiecka, część 3: dom 79, skrzyżowanie z Zapłociem Małym, dom 13 z warsztatem (141) i halą wulkanizacji (24). Ściany niewidoczne na zdjęciach zgadnięte.
import numpy as np, dom62 as d, moduly as mo
from wsp import *
from kup_domy import U,pocz,siatka,skrzydlo,slupek,plaski,w_siatka
from kup2 import hedge
U79=U((65.7,39.4),(75.5,43.5));U13=U((58.7,100.9),(66.2,104.0));U141=U((48.4,121.9),(54.2,107.5));U24=U((35.7,115.2),(42.9,118.1));SW=U((0,0),(1,0))
def fala(P,g,m,ob,kier=0,k=.36,gr=.05):
    """połać z blachy lub eternitu falistego: P=(x0,x1,y0,y1), fale biegną wzdłuż spadku (kier 0: spadek w y, 1: w x)"""
    x0,x1,y0,y1=P;hull(m,[[x,y,g(x,y)+h] for x in (x0,x1) for y in (y0,y1) for h in (0,gr)]);l=(x1-x0) if kier==0 else (y1-y0);n=max(1,round(l/k))
    for i in range(n+1):
        t=l*i/n;R=[(x0+t,y0),(x0+t,y1)] if kier==0 else [(x0,y0+t),(x1,y0+t)]
        hull(ob if i%2 else m,[[x+(e if kier==0 else 0),y+(0 if kier==0 else e),g(x,y)+h] for x,y in R for e,h in ((-.07,gr-.01),(.07,gr-.01),(-.03,gr+.035),(.03,gr+.035))])
def deseczki(p,r,z,m='Drewno_79',h=.95,rz=(.12,.42,.72),sl=1.5):
    """balustrada z desek poziomych i słupków"""
    p,r=np.array(p,float),np.array(r,float);l=np.hypot(*(r-p));v=(r-p)/l;n=np.array([v[1],-v[0]]);k=max(1,round(l/sl))
    for a in rz: hull(m,[[*(q+n*e),z+a+b] for q in (p,r) for e in (-.015,.015) for b in (0,.17)])
    hull(m,[[*(q+n*e),z+h+b] for q in (p,r) for e in (-.06,.06) for b in (0,.05)])
    for i in range(k+1): q=p+v*l*i/k;hull(m,[[q[0]+a,q[1]+b,z+c] for a in (-.045,.045) for b in (-.045,.045) for c in (0,h)])
def opona(c,n=(0,0,1),r=.31,w=.19,felga=False):
    """opona: środek c, oś n"""
    c=np.array(c,float);n=np.array(n,float);n/=np.linalg.norm(n);u=np.cross(n,[0,0,1.]) if abs(n[2])<.9 else np.array([1.,0,0]);u/=np.linalg.norm(u);v=np.cross(n,u);K=14;T=np.linspace(0,2*np.pi,K+1);ri=r*.6;F=lambda t,q,h:c+(u*np.cos(t)+v*np.sin(t))*q+n*h
    prof=[(ri,-w*.4),(r*.9,-w/2),(r,-w*.32),(r,w*.32),(r*.9,w/2),(ri,w*.4)]
    for a,b in zip(T[:-1],T[1:]):
        for (q0,h0),(q1,h1) in zip(prof,prof[1:]+prof[:1]): d.quad('Guma',F(a,q0,h0),F(b,q0,h0),F(b,q1,h1),F(a,q1,h1))
    if felga: cyl_=d.cyl;cyl_('Felga',c-n*w*.3,c+n*w*.22,ri*1.02,12)
# ---------------------------------------------------------------- 79
DR79=[('Podjazd_79','Kostka_szara',[(9.3,17.6),(15.6,15.0),(17.4,13.8),(18.0,17.4),(13.0,20.0),(9.5,21.4),(5.2,21.6),(5.0,18.2)]),('Chodnik_79','Plac',[(1.8,14.6),(9.5,14.6),(9.5,17.8),(8.4,17.8),(8.2,15.8),(1.8,15.8)])]
def d79(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(79);T='Tynk_79';zb=-1.2;L=10.63;XB=8.58;YS=5.97;YN=13.55;d.FR=d.PAR='Okno_79'
    fs=lambda y:5.55+.385*y;fn=lambda y:4.65+.36*(YN-y);fb=lambda y:4.25+.36*(11.7-y)
    # ściana południowa z łukiem na balkon
    w((0,0),(1,0),L,5.55,zb,[(2.6,.95,1.15,1.4,'okno'),(6.6,.15,1.9,2.2,'balkon'),(2.6,3.55,1.15,1.4,'okno'),(6.6,3.55,1.4,1.45,'okno'),(9.5,3.75,.9,1.35,'otwor')],T)
    hull(T,[[9.05,0,4.75],[9.05,.2,4.75],[9.05,0,5.12],[9.05,.2,5.12],[9.22,0,5.12],[9.22,.2,5.12]]);hull(T,[[9.95,0,4.75],[9.95,.2,4.75],[9.95,0,5.12],[9.95,.2,5.12],[9.78,0,5.12],[9.78,.2,5.12]])
    for x in (9.2,9.35,9.5,9.65,9.8): cyl('Metal_ciemny',[x,.1,3.75],[x,.1,4.3],.012,4)
    w((L,0),(0,1),YS,3.02,zb,[(3.2,.8,1.45,1.65,'okno')],T)                      # parter pod balkonem
    w((XB,0),(0,1),YS,0,3.0,[(1.35,3.15,1.5,2.1,'balkon'),(3.1,6.0,.75,.85,'okno1')],T,prof=[(0,3.0),(YS,3.0),(YS,fs(YS)),(0,fs(0))])
    bx(T,XB,L,YS-.22,YS,3.0,fs(YS-.2)+.0);hull('Czern',[[9.3+a,YS-.235,z] for a,z in ((0,3.9),(.65,3.9),(.65,4.75),(.5,5.05),(.15,5.05),(0,4.75))]+[[9.3+a,YS-.225,z] for a,z in ((0,3.9),(.65,3.9),(.65,4.75),(.15,5.05))]);bx(T,XB,L,0,.2,3.0,3.75);bx('Plyta',XB,L,0,YS,2.98,3.08)
    deseczki((L+.02,.1),(L+.02,YS-.1),3.08)
    # część północna
    pr=[(0,zb),(YN-YS,zb),(YN-YS,fn(YN)),(0,fn(YS))];w((XB,YS),(0,1),YN-YS,0,zb,[(2.6,.9,1.1,1.45,'okno'),(5.6,.9,1.2,1.45,'okno'),(3.6,3.6,1.1,1.3,'okno')],T,prof=pr);w((L,YS),(-1,0),L-XB,3.0,zb,[],T)
    w((XB,YN),(-1,0),XB,fn(YN),zb,[(2.1,3.35,1.2,.75,'okno1'),(6.2,3.35,1.5,.8,'okno1'),(6.2,.1,1.0,2.1,'drzwi')],T)
    w((0,YN),(0,-1),YN,0,zb,[(12.0,.95,1.2,1.4,'okno'),(12.0,3.55,1.2,1.4,'okno')],T,prof=[(0,zb),(YN,zb),(YN,fs(0)),(YN-YS,fs(YS)),(YN-YS,fn(YS)),(0,fn(YN))])
    w((0,YS-.02),(1,0),0.02,.1,0,[],T);hull(T,[[x,y,z] for x in (0,XB) for y in (YS-.2,YS) for z in (fn(YS)-.2,fs(YS)-.02)])
    # skrzydło zachodnie
    A=-3.0;w((0,11.7),(-1,0),3.0,fb(11.7),zb,[(1.9,.1,1.0,2.1,'drzwi'),(.65,1.0,.6,1.1,'okno1')],T);w((A,11.7),(0,-1),7.7,0,zb,[(2.0,.9,1.1,1.4,'okno'),(5.6,.9,1.1,1.4,'okno'),(4.0,4.1,1.1,1.2,'okno')],T,prof=[(0,zb),(7.7,zb),(7.7,fb(4.)),(0,fb(11.7))]);w((A,4.0),(1,0),3.0,fb(4.0),zb,[(1.5,3.4,1.2,1.4,'okno')],T);bx('Czern',-2.4,-1.4,11.69,11.76,.12,2.2)
    for x in (0,): w((x,13.5),(0,-1),.0+1.8,fb(11.7) if False else 4.6,zb,[],T)
    for a in ((-.0,L+.02,-.02,0),(L,L+.02,0,YS),(XB,XB+.02,YS,YN),(0,XB,YN,YN+.02),(A-.02,A,4,11.7),(A,0,3.98,4.0)): bx('Cokol_79',*a,zb,.12)
    M,O='Dach_79','Dach_79b';D_='Obrobka_79'
    fala((-.6,L+.7,-.6,6.75),lambda x,y:fs(y)+.07,M,O);fala((-.5,XB+.8,YS,YN+.65),lambda x,y:fn(y)+.07,M,O);fala((A-.6,-.02,3.5,12.3),lambda x,y:fb(y)+.07,M,O)
    for x in (-.6,L+.7): deska((x,-.6,fs(-.6)+.11),(x,6.75,fs(6.75)+.11),D_,.26,.04)
    deska((-.6,-.6,fs(-.6)+.1),(L+.7,-.6,fs(-.6)+.1),D_,.2,.04);deska((-.6,6.75,fs(6.75)+.1),(L+.7,6.75,fs(6.75)+.1),D_,.26,.04)
    for x in (-.5,XB+.8): deska((x,YS,fn(YS)+.11),(x,YN+.65,fn(YN+.65)+.11),D_,.26,.04)
    deska((-.5,YN+.65,fn(YN+.65)+.1),(XB+.8,YN+.65,fn(YN+.65)+.1),D_,.2,.04);deska((A-.6,3.5,fb(3.5)+.11),(A-.6,12.3,fb(12.3)+.11),D_,.26,.04);deska((A-.6,12.3,fb(12.3)+.1),(0,12.3,fb(12.3)+.1),D_,.2,.04)
    for x in (9.0,10.2): hull(D_,[[x+a,y,fs(y)+h] for a in (-.06,.06) for y in (.2,YS) for h in (-.16,-.02)])
    for a,b in (((-.5,YN+.73,fn(YN+.65)),(XB+.8,YN+.73,fn(YN+.65))),((-.6,-.68,fs(-.6)),(L+.7,-.68,fs(-.6))),((A-.6,12.38,fb(12.3)),(0,12.38,fb(12.3)))): cyl(D_,a,b,.065,8)
    for x,y,z in ((XB-.1,YN+.1,4.3),(.12,YN+.1,4.3),(.1,-.1,5.2),(A+.1,11.8,3.9)): cyl(D_,[x,y,z],[x,y,-.1],.05,8)
    for x,a in ((1.9,1.0),(5.2,1.0)): bx('Komin_79',x,x+a,7.9,8.6,fn(8.6)-.2,fn(7.9)+1.05);bx('Grafit',x-.06,x+a+.06,7.84,8.66,fn(7.9)+1.05,fn(7.9)+1.13)
    cyl('Metal',[6.9,7.6,fn(7.6)],[6.9,7.6,fn(7.6)+1.5],.018,5)
    # daszek nad drzwiami od północy, ganek z drewna
    bx('Dach_red79',1.55,3.25,YN,YN+.95,2.42,2.48);[cyl('Drewno_79',[x,YN+.02,1.6],[x,YN+.85,2.42],.04,6) for x in (1.65,3.15)]
    X0,X1,Y0,Y1=-3.1,-.05,11.7,13.75;zg=lambda x,y:2.75-.2*(y-Y0);fala((X0-.25,X1+.05,Y0,Y1+.35),lambda x,y:zg(x,y),'Dach_red79','Dach_red79b',0,.3,.03);bx('Plyta',X0-.1,X1,Y0,Y1+.1,zb,.1)
    for x in (X0,-1.55,X1-.08): bx('Drewno_79',x-.06,x+.06,Y1-.06,Y1+.06,.1,2.35)
    bx('Drewno_79',X0-.05,X1,Y1-.06,Y1+.06,2.22,2.36);deseczki((X0,Y1),(-1.55,Y1),.1);deseczki((X0,Y0),(X0,Y1),.1,h=.9)
    for s in np.arange(-.9,Y1-Y0,.22):
        for a,b in ((s,s+1.),(s+1.,s)):
            u,t=np.clip([a,b],0,Y1-Y0);z0,z1=[1.1+1.15*abs(r-a) for r in (u,t)];abs(u-t)>.05 and cyl('Drewno_79',[X0,Y0+u,z0],[X0,Y0+t,z1],.014,4)
    # taras od południa
    bx('Drewno_79',4.6,8.6,-1.9,0,-.05,.1);deseczki((4.6,-1.9),(8.6,-1.9),.1);deseczki((4.6,-1.9),(4.6,0),.1)
    # huśtawka z bali na ogrodzie od zachodu
    for x in (-6.0,-2.4): g=zr(x,17.);[cyl('Drewno_79',[x,17.+e,g-.1],[x,17.,g+2.05],.09,8) for e in (-.8,.8)]
    g=zr(-4.2,17.);cyl('Drewno_79',[-6.4,17.,g+2.05],[-2.0,17.,g+2.05],.1,8);bx('Drewno_79',-5.1,-3.3,16.75,17.2,g+.5,g+.55);[cyl('Metal_ciemny',[x,17.,g+.5],[x,17.,g+2.0],.01,4) for x in (-5.0,-3.4)]
    # żywopłoty (świat) i brama
    S=lambda *P:[U79.l(*p) for p in P];H=('Zywoplot_79','Liscie_jasne','Trawa_kepka')
    hedge(G,S((51.4,55.4),(58.0,64.9),(64.6,74.0),(66.6,75.2)),rng,1.35,.45,H,45);hedge(G,S((66.6,75.2),(69.0,74.0),(73.9,66.0),(76.9,59.6)),rng,1.35,.45,H,45);hedge(G,S((79.3,53.6),(83.0,44.6),(86.6,35.6)),rng,1.35,.45,H,45)
    a,b=S((77.2,58.7),(79.0,54.4));v=(b-a)/np.hypot(*(b-a));n=np.array([-v[1],v[0]]);n=n if n@(np.array([5,6])-a)>0 else -n
    for p in (a,a+v*1.15,b): slupek(G,p,'Zielony_slup' if p is a else 'Metal_ciemny',1.5,.045)
    skrzydlo(G,a+v*.05,v,n,1.04,w_siatka,'Zielony_slup',1.35,.1);skrzydlo(G,b-v*.06,-v,n,3.4,w_siatka,'Metal_ciemny',1.35,.1)
    for i,m in enumerate(('Grafit','Grafit','Kubel_braz')): p=a-v*(.75+i*.0)+n*(.2) if i==9 else a-v*.5-n*(.5+i*.68);g=G(p)[2];hull(m,[[*(p+v*e+n*f_),g+z] for e in (-.27,.27) for f_ in (-.28,.28) for z in (0,1.0)]+[[*(p+v*e),g+1.1] for e in (-.2,.2)])
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- skrzyżowanie Kupieckiej z Zapłociem Małym
ZWIR=[(62.6,81.4),(61.2,83.4),(56.4,86.0),(43.6,96.2),(30.2,109.6),(30.2,115),(46.4,98.2),(58.8,88.3),(64.6,86.3),(66.6,87.6),(68.6,90.3),(70.0,88.0),(67.2,83.6),(64.8,80.4)]
ZWIR2=[(55.6,74.8),(58.4,78.9),(59.6,82.2),(56.8,84.4),(63,84),(63,80)]
def skrzyz(zr):
    d.G={};bx,q,cyl=d.bx,d.quad,d.cyl;rng=np.random.default_rng(79105);G=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h]
    mo.postaw(zr,'Slup_beton',58.6,80.4,(.6,.8));g=G((58.6,80.4))[2];cyl('Metal',[58.6,80.4,g+8.0],[59.9,81.6,g+8.7],.03,6);hull('Talerz_jasny',[[59.9+a,81.6+b,g+8.65+e] for a in (-.1,.35) for b in (-.1,.3) for e in (0,.12)])
    # usypany piach przy słupie
    c=np.array([60.0,82.0]);R=[(1.,.01),(.7,.12),(.35,.22),(0.01,.26)];P=[[G(c+np.array([1.5*r*np.cos(t),.8*r*np.sin(t)]),h) for t in np.linspace(0,6.28,15)[:-1]] for r,h in R]
    for A,B in zip(P[:-1],P[1:]): [d.quad('Piasek_zolty',A[i],A[(i+1)%14],B[(i+1)%14],B[i]) for i in range(14)]
    for _ in range(170): p=np.array([rng.uniform(46,63),0]);p[1]=83.6-(p[0]-60)*.8+rng.normal(0,1.0);hull('Kamien_szary',np.array(G(p,.1))+rng.normal(0,.03,(6,3)))
    for P0,P1,n in (((57.0,78.2),(46.6,63.4),240),((55.2,83.4),(42.6,93.6),240)):                     # wysoka trawa pod brzozami
        for _ in range(n): t=rng.random();p=np.array(P0)+(np.array(P1)-P0)*t+rng.normal(0,.45,2);leaf(G(p,rng.uniform(.04,.28)),rng,rng.uniform(.14,.32),['Trawa_kepka','Liscie_jasne','Trawa_pobocze'][int(rng.integers(3))],6,.05)
    siatka(G,[(66.4,73.6),(66.6,74.4)]) if False else None
    return d.G
# ---------------------------------------------------------------- 13
def d13(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(13);T='Tynk_13';zb=-1.1;L,D=8.12,10.2;H=7.1;HW=6.35;d.FR=d.PAR='PCV_biale'
    W4=lambda a,b:[(a,1.1,1.3,1.4,'okno'),(b,1.1,1.3,1.4,'okno'),(a,4.1,1.3,1.4,'okno'),(b,4.1,1.3,1.4,'okno')]
    w((0,0),(1,0),L,H,zb,W4(2.1,5.95)+[(2.1,6.2,.85,.55,'okno1'),(5.95,6.2,.85,.55,'okno1')],T);w((L,0),(0,1),D,H,zb,W4(2.6,7.2),T);w((L,D),(-1,0),3.05,H,zb,[],T);w((5.07,D),(0,-1),2.4,H,zb,[],T);w((5.07,7.8),(-1,0),5.07,H,zb,[(2.5,4.1,1.3,1.4,'okno')],T);w((0,7.8),(0,-1),7.8,H,zb,[(6.4,5.0,.45,.75,'okno1')],T)
    w((-4.68,3.2),(1,0),4.68,HW,zb,[(1.25,1.1,1.2,1.4,'okno'),(3.3,.95,1.0,2.1,'drzwi'),(1.25,4.1,1.2,1.4,'okno'),(3.3,3.4,.95,2.15,'balkon')],T);w((-4.68,7.85),(0,-1),4.65,HW,zb,[(2.5,1.1,1.35,1.4,'okno'),(2.5,4.1,1.35,1.4,'okno')],T);w((0,7.85),(-1,0),4.68,HW,zb,[],T);bx('Drewno_rude',-1.87,-.9,3.17,3.24,.97,3.03)
    for a in ((-.03,L+.03,-.03,0),(L,L+.03,0,D),(-.03,0,0,3.2),(-4.71,0,3.17,3.2),(-4.71,-4.68,3.2,7.85)): bx('Cokol_13',*a,zb,.62)
    bx('Czern',-4.72,-4.7,5.0,5.9,.1,.45)
    # dach: niski, czterospadowy; skrzydło z jednospadowym
    e=.65;z0=H+.02;zk=H+1.15;x0,x1,y0,y1=-e,L+e,-e,D+e;c=L/2;r=c+e
    for P,f,g in (([(x0,y0),(c,y0+r),(c,y1-r),(x0,y1)],lambda x,y:z0+(x-x0)/r*(zk-z0),(1,0)),([(x1,y0),(x1,y1),(c,y1-r),(c,y0+r)],lambda x,y:z0+(x1-x)/r*(zk-z0),(-1,0)),([(x0,y0),(x1,y0),(c,y0+r)],lambda x,y:z0+(y-y0)/r*(zk-z0),(0,1)),([(x0,y1),(c,y1-r),(x1,y1)],lambda x,y:z0+(y1-y)/r*(zk-z0),(0,-1))): gont(P,f,('Dach_13','Dach_13b'),g,.42,.02,'Podbitka_ciemna',.12)
    for a,b in (((x0,y0),(c,y0+r)),((x1,y0),(c,y0+r)),((x0,y1),(c,y1-r)),((x1,y1),(c,y1-r)),((c,y0+r),(c,y1-r))): listwa((*a,z0+.03 if a[1] in (y0,y1) else zk+.03),(*b,zk+.03),'Dach_13',.09)
    for a,b in (((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))): deska((*a,z0),(*b,z0),'Obrobka_23',.2);a_,b_=np.array(a),np.array(b);cyl('Obrobka_23',[*a_,z0-.02],[*b_,z0-.02],.065,8)
    fw=lambda x,y:HW+.08+.035*(x+4.7);hull('Dach_13',[[x,y,fw(x,y)+h] for x in (-5.2,0) for y in (2.75,8.3) for h in (0,.1)]);[deska((*a,fw(*a)+.06),(*b,fw(*b)+.06),'Obrobka_23',.2) for a,b in (((-5.2,2.75),(0,2.75)),((-5.2,2.75),(-5.2,8.3)),((-5.2,8.3),(0,8.3)))]
    for x,y,h in ((-4.6,7.95,6.3),(L-.1,-.1,7.0),(-4.78,3.1,6.3)): cyl('Obrobka_23',[x,y,h],[x,y,0],.055,8)
    # balkon na słupie, schody
    bx('Beton_stary',-3.0,-.02,1.9,3.2,3.2,3.36);bx('Deski_13',-3.06,-3.0,1.86,3.2,3.14,4.35);bx('Cokol_13',-2.95,-2.8,1.98,2.13,-.3,3.2)
    for i in range(20): x=-3.0+i*.15;bx('Deski_13',x,x+.13,1.84,1.87,3.2,4.36)
    bx('Deski_13',-3.06,0,1.82,1.9,4.34,4.4)
    for i in range(16): x=-2.95+i*.19;[leaf([x+rng.normal(0,.05),1.8,4.45+rng.uniform(-.1,.1)],rng,.16,['Liscie_dom','Kwiat_petunia'][int(rng.random()<.4)],5,.05) for _ in range(3)]
    for i in range(5): bx('Cokol_13',-2.05-.0,-.1,3.2-.3*(i+1)-.9,3.2,zb,.92-.19*i)
    for x in (-2.1,): cyl('Metal_brazowy',[x,3.1,1.85],[x,.9,1.0],.02,6);[cyl('Metal_brazowy',[x,y,.0],[x,y,1.0+(y-.9)*.386],.018,5) for y in (.9,2.0,3.1)]
    bx('Klinkier',4.8,5.4,5.2,5.8,H+.8,H+1.9);n=np.array([.1,-1,.25]);n/=np.linalg.norm(n);u=np.cross(n,[0,0,1]);u/=np.linalg.norm(u);v=np.cross(u,n);C=np.array([6.75,-.28,6.35]);R=[C+.36*(u*np.cos(t)+v*np.sin(t))+n*.06 for t in np.linspace(0,6.2832,17)]
    for a,b in zip(R[:-1],R[1:]): d.add('Talerz_jasny',[C,a,b]);d.add('Talerz_jasny',[C,b,a])
    cyl('Metal',[5.1,5.5,H+1.9],[5.1,5.5,H+3.4],.02,5);[cyl('Metal',[4.8,5.5,H+2.7+i*.13],[5.4,5.5,H+2.7+i*.13],.007,4) for i in range(5)]
    # ogrodzenie od drogi: brama z promieniami, furtka z szyldem, siatka
    S=lambda *P:[U13.l(*p) for p in P];a,b,c_=S((59.6,91.0),(63.0,89.1),(64.2,88.9));v=(b-a)/np.hypot(*(b-a));n=np.array([-v[1],v[0]]);n=n if n[1]>0 else -n
    def w_prom(F,w_,dol,h):
        for i in range(1,round(w_/.11)): F_=w_*i/round(w_/.11);hull('Brama_13',[F(F_+x,z,k) for x in (-.04,.04) for z in (.1,dol+.35) for k in (-.008,.008)])
        for t in np.linspace(.12,1.45,9): l=min((h-dol-.35)/max(np.sin(t),.05),(w_-.05)/max(np.cos(t),.05));cyl('Brama_13',F(.03,dol+.35),F(.03+l*np.cos(t),dol+.35+l*np.sin(t)),.011,4)
    for p in (a,b,c_): slupek(G,p,'Brama_13',1.6,.07)
    l=np.hypot(*(b-a))/2-.08;skrzydlo(G,a+v*.08,n-.2*v,v,l,w_prom,'Brama_13',1.4,.3);skrzydlo(G,b-v*.08,n+.2*v,-v,l,w_prom,'Brama_13',1.4,.3);v2=(c_-b)/np.hypot(*(c_-b));skrzydlo(G,c_-v2*.08,-v2,n,np.hypot(*(c_-b))-.16,w_prom,'Brama_13',1.4,.3)
    p=c_+v2*.65-n*.05;g=G(p)[2];hull('Graf_zolty',[[*(p+v2*e+n*f_),g+z] for e in (-.5,.5) for f_ in (0,.03) for z in (1.15,1.42)])
    siatka(G,[c_+v2*.1]+S((67.8,92.6),(74.0,99.4),(79.4,104.2)));siatka(G,[a-v*.1]+S((52.4,96.8),(47.6,101.6)))
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- 141
def d141(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(141);L,D=15.52,6.7;ZE,ZK=2.85,4.2;zb=-1.2;f=lambda y:ZK-(ZK-ZE)*abs(y-D/2)/(D/2);O='Plyta_osb';S_='Tynk_141';d.FR=d.PAR='PCV_biale'
    w((0,0),(1,0),8.6,ZE,zb,[(2.0,.0,2.6,2.45,'otwor'),(6.15,.0,3.0,2.5,'otwor')],O);w((8.6,0),(1,0),L-8.6,ZE,zb,[(1.35,1.0,.9,.85,'okno'),(4.0,.05,1.25,2.0,'drzwi'),(5.75,1.0,1.0,.85,'okno')],S_)
    for x0,x1 in ((.7,3.3),(4.65,7.65)):
        bx('Brama_141',x0,x1,.03,.09,.0,2.0);bx('Szyba_jasna',x0,x1,.05,.09,2.02,2.4);bx('Czern',(x0+x1)/2-.012,(x0+x1)/2+.012,.02,.09,0,2.45);[bx('Brama_141',x-.02,x+.02,.02,.1,2.0,2.45) for x in np.linspace(x0,x1,7)];bx('Brama_141',x0,x1,.02,.1,1.98,2.05)
    bx('Brama_141',11.97,13.23,-.03,.06,.05,2.05);bx('Czern',13.0,13.1,-.05,-.03,1.0,1.1)
    for _ in range(14): x,z=rng.uniform(8.9,15.3),rng.uniform(.05,2.5);a,b=rng.uniform(.15,.5),rng.uniform(.1,.35);hull('Beton_plama',[[x+a*np.cos(t)*(1+.15*np.sin(3*t)),-e,z+b*np.sin(t)] for t in np.linspace(0,6.28,17)[:-1] for e in (.001,.003)])
    for x,y,s in ((3.75,1.4,1),(4.05,1.75,-1),(3.8,2.1,1),(4.1,.9,-1)): hull('Grafit',[[x+s*.05+.05*np.cos(t),-.006,y+.13*np.sin(t)] for t in np.linspace(0,6.28,9)[:-1]]+[[x+s*.05,-.002,y]])
    bx('Drzwi_rdzawe',8.15,8.3,-.1,0,1.2,1.55)
    w((L,0),(0,1),D,0,zb,[],S_,prof=[(0,zb),(D,zb),(D,ZE),(D/2,ZK-.04),(0,ZE)]);w((L,D),(-1,0),L,ZE,zb,[(3,1.0,1.0,.8,'okno1'),(9,1.0,1.0,.8,'okno1')],S_);w((0,D),(0,-1),D,0,zb,[],S_,prof=[(0,zb),(D,zb),(D,ZE),(D/2,ZK-.04),(0,ZE)])
    for a,b,m,o in ((-.4,3.9,'Dach_141r','Dach_141s'),(3.9,L+.05,'Dach_141','Dach_141b')):
        for y0,y1 in ((-.5,D/2),(D/2,D+.5)): fala((a,b,y0,y1),lambda x,y:f(y)+.04,m,o,0,.3,.04)
        listwa((a,D/2,ZK+.09),(b,D/2,ZK+.09),m,.16)
    deska((-.4,-.5,f(-.5)+.05),(L,-.5,f(-.5)+.05),'Obrobka_23',.14);cyl('Obrobka_23',[-.4,-.58,f(-.5)],[L,-.58,f(-.5)],.055,8);cyl('Metal_ciemny',[14.2,2.2,f(2.2)],[14.2,2.2,f(2.2)+1.6],.07,8)
    for p in ((-.4,-.5),(-.4,D+.5)): deska((*p,f(p[1])+.06),(-.4,D/2,ZK+.06),'Obrobka_23',.16)
    # opony przy ścianie i płotek ze sztachet z banerem
    for i,(x,y) in enumerate(((8.95,-.5),(9.6,-.55))): g=zr(x,y);[opona([x+rng.normal(0,.02),y,g+.1+.2*j]) for j in range(2+(i==0))]
    for i in range(22): x=-.2+i*.17;p=G((x,-2.6));hull('Deski_13',[[x+a,-2.6+b,p[2]+z] for a in (-.065,.065) for b in (-.012,.012) for z in (.06,1.55)]+[[x,-2.6+b,p[2]+1.62] for b in (-.012,.012)])
    g=zr(1.2,-2.7);[bx('Deski_13',-.3,3.6,-2.58,-2.53,g+z,g+z+.1) for z in (.35,1.2)]
    bx('Baner_nieb',-2.6,.0,-2.72,-2.69,g+.35,g+1.5);napis('PCV_biale','OPONY',.36,(-1.25,-2.725,g+1.12),(1,0),(0,-1),.004);napis('Graf_zolty','WYMIANA  NAPRAWA',.15,(-1.3,-2.725,g+.7),(1,0),(0,-1),.004);opona([-2.25,-2.8,g+1.12],(0,1,0),.2,.06);[bx('Metal_brazowy',x-.03,x+.03,-2.69,-2.63,g-.3,g+1.6) for x in (-2.6,0)]
    for i in range(4): opona([-2.3+i*.65,-3.0,g+.3],(.15,1,.12))
    d.FR=d.PAR='Drewno_ciemne';return d.G
# ---------------------------------------------------------------- 24 wulkanizacja i plac
DR24=[('Plac_wulk','Pobocze',[(36.6,112.8),(43.6,115.4),(44.6,119.5),(47.6,121.2),(53.4,107.1),(50.6,106.0),(52.4,101.4),(57.2,103.2),(60.2,97.2),(60.6,92.8),(59.6,91.2),(52.6,97.2),(47.6,101.8),(41.8,106.6)]),('Plac_wulk_b','Plac',[(38.6,113.2),(44.6,115.6),(48.6,108.6),(45.8,106.6),(42.4,109.4)]),('Podjazd_13','Pobocze',[(60.6,92.8),(60.2,97.2),(57.2,103.0),(58.5,100.7),(62.0,97.6),(63.2,92.0),(63.2,89.4),(59.8,91.0)])]
def d24(zr):
    w,bx,q,cyl,G=pocz(zr);rng=np.random.default_rng(24);T='Tynk_13';L,D=7.76,6.87;zb=-1.0;ZE,ZK=3.75,4.95;f=lambda y:ZK-(ZK-ZE)*abs(y-D/2)/(D/2)
    w((0,0),(1,0),L,ZE,zb,[(2.1,.02,3.3,2.6,'otwor'),(5.75,.02,2.3,2.6,'otwor'),(2.1,3.05,1.0,.4,'okno1'),(5.6,3.05,.9,.4,'okno1')],T)
    bx('Roleta_24',.45,3.75,.06,.12,.02,2.62);[bx('Roleta_24b',.45,3.75,.045,.07,z,z+.02) for z in np.arange(.1,2.6,.11)];bx('Roleta_24b',.35,3.85,-.22,.02,2.62,2.95)
    bx('Czern',4.6,6.9,1.2,1.25,.02,2.62);bx('Beton_jasny',4.6,6.9,.1,1.2,-.1,.04);bx('Brama_141',4.6,5.6,.05,.1,.02,2.62);bx('Graf_zolty',5.0,5.2,.03,.05,1.0,1.35);hull('Brama_141',[[6.9+a*.8+e,-a*.75,z] for a in (0,1.2) for e in (0,.04) for z in (.05,2.6)])
    for i in range(14): a=.2+.12*(i%6);hull(['PCV_biale','Graf_zolty','Talerz_jasny'][i%3],[[6.9+t*.8-.02,-t*.75-.02,z] for t in (a,a+.1) for z in (1.1+.3*(i//6),1.32+.3*(i//6))]+[[6.9+(a+.05)*.8-.03,-(a+.05)*.75-.03,1.2+.3*(i//6)]])
    bx('Graf_czerw',4.02,4.28,-.04,.0,.5,2.5);opona([4.15,-.08,2.3],(0,1,0),.12,.05)
    w((L,0),(0,1),D,0,zb,[(4.6,1.3,1.1,.9,'okno1')],T,prof=[(0,zb),(D,zb),(D,ZE),(D/2,ZK-.04),(0,ZE)]);w((L,D),(-1,0),L,ZE,zb,[],'Tynk_141');w((0,D),(0,-1),D,0,zb,[],'Tynk_141',prof=[(0,zb),(D,zb),(D,ZE),(D/2,ZK-.04),(0,ZE)])
    for y0,y1 in ((-.7,D/2),(D/2,D+.5)): fala((-.4,L+.5,y0,y1),lambda x,y:f(y)+.04,'Eternit_24','Eternit_24b',0,.26,.04)
    listwa((-.4,D/2,ZK+.09),(L+.5,D/2,ZK+.09),'Eternit_24',.15)
    for x in (-.4,L+.5):
        for y in (-.7,D+.5): deska((x,y,f(y)+.06),(x,D/2,ZK+.06),'Obrobka_23',.16)
    deska((-.4,-.7,f(-.7)+.05),(L+.5,-.7,f(-.7)+.05),'Obrobka_23',.16);cyl('Obrobka_23',[-.4,-.78,f(-.7)],[L+.5,-.78,f(-.7)],.06,8)
    # stosy opon i felg
    for x,y,n in ((.3,-.7,5),(.95,-.65,6),(1.6,-.7,4),(2.3,-.75,6),(2.95,-.7,5),(.1,-1.4,4),(.75,-1.4,5),(1.45,-1.45,3),(3.6,-.8,3)):
        g=zr(x,y)+.12
        for j in range(n): opona([x+rng.normal(0,.035),y+rng.normal(0,.035),g+j*.195],(rng.normal(0,.03),rng.normal(0,.03),1),.3,.19)
    for x,y in ((2.3,-1.6),(3.1,-1.9),(3.9,-2.0),(5.0,-2.7)): opona([x,y,zr(x,y)+.12],(rng.normal(0,.08),rng.normal(0,.08),1))
    for x in (-.9,-.35): opona([x,-1.0,zr(x,-1)+.3],(.3,1,.15))
    for i,(x,y,n) in enumerate(((-.6,-3.3,4),(.05,-3.5,5),(.75,-3.6,3),(1.45,-3.75,5),(2.1,-3.9,4))):
        g=zr(x,y)+.1
        for j in range(n): c=[x+rng.normal(0,.03),y+rng.normal(0,.03),g+j*.17];cyl('Felga' if (i+j)%3 else 'Felga_rdza',[c[0],c[1],c[2]-.07],[c[0],c[1],c[2]+.07],.21,12);cyl('Felga_rdza',[c[0],c[1],c[2]+.04],[c[0],c[1],c[2]+.08],.235,12)
    # podnośnik dwukolumnowy
    for x,m in ((5.2,'Graf_czerw'),(8.0,'Graf_czerw')):
        g=zr(x,-4.2);bx('Metal_ciemny',x-.13,x+.13,-4.33,-4.07,g,g+2.75);bx(m,x-.17,x+.17,-4.37,-4.03,g+.2,g+.95);bx(m,x-.45,x+.45,-4.5,-3.9,g-.05,g+.06);cyl('Metal',[x,-4.2,g+2.75],[x,-4.2,g+3.05],.06,8)
        for s in (-1,1): hull('Pom_138',[[x+(.1 if x<6 else -.1)+t*(.9 if x<6 else -.9),-4.2+s*t*.55+e,g+z] for t in (0,1) for e in (-.05,.05) for z in (.28,.38)])
    # ogrodzenie: siatka na murku, brama ze sztachet (jedno skrzydło)
    S=lambda *P:[U24.l(*p) for p in P];a,b=S((47.4,101.7),(44.2,104.6));P=S((40.6,107.6),(35.0,112.6));siatka(G,[b]+P)
    for p,r in zip([b]+P[:-1],P): hull('Beton_stary',[G(np.array(q_)+o,z) for q_ in (p,r) for o in (np.array([-.08,-.08]),np.array([.08,.08])) for z in (-.3,.1)])
    v=(a-b)/np.hypot(*(a-b));n=np.array([-v[1],v[0]]);n=n if n[1]>0 else -n
    def w_des(F,w_,dol,h):
        k=max(3,round(w_/.2))
        for i in range(k): x=w_*(i+.5)/k;t=h-.06-.12*abs(i-(k-1)/2)/(k/2);hull('Deski_13',[F(x+e,z,-.03-o) for e in (-.055,.055) for z in (.06,t) for o in (0,.02)]+[F(x-.055,t+.07,-.03),F(x-.055,t+.07,-.05)])
    for p in (a,b): slupek(G,p,'Metal_brazowy',1.55,.05)
    skrzydlo(G,b+v*.07,v,n,1.95,w_des,'Deski_13',1.35,.2,False);skrzydlo(G,a-v*.07,-v,n,1.95,w_des,'Deski_13',1.35,.2,False)
    for i in range(330): t=rng.random();p=np.array(b)+(P[0]-np.array(b))*t+rng.normal(0,.35,2)+n*(-.3);z=rng.uniform(.1,1.35);leaf(G(p,z),rng,rng.uniform(.18,.42),['Sumak','Liscie_jasne','Sumak_cz'][int(rng.choice(3,p=[.5,.33,.17]))],7,.1)
    d.FR=d.PAR='Drewno_ciemne';return d.G
_r=np.random.default_rng(13079)
_t=lambda g,op:(lambda M_,x,y,h,w,o:(M_,float(x),float(y),float(h),float(w),o,g,op))
a,b,c=_t('079','Dom 79'),_t('106','Skrzyżowanie Kupiecka × Zapłocie'),_t('013','Dom 13 i warsztat')
DRZ=[a('Birch',82.4,48.8,9.5,4.4,'Brzoza brodawkowata'),a('Cypress',77.6,46.0,3.0,1.1,'Żywotnik (tuja)'),a('Cypress',68.6,37.4,2.6,1.0,'Jałowiec'),a('Plantation pine',80.6,41.2,8.5,4.8,'Świerk pospolity'),a('Fruit tree',54.6,54.4,4.6,4.4,'Jabłoń'),a('Bush',70.2,57.4,1.4,2.2,'Krzew liściasty'),a('Bush',72.6,56.4,1.3,2.0,'Krzew liściasty')]
DRZ+=[a('Beech',x,y,_r.uniform(11,13.5),5.2,'Jesion') for x,y in ((62.2,73.6),(59.2,69.4),(56.2,65.0),(53.4,60.8))]+[a('Beech',67.6,73.0,11.5,5.0,'Jesion')]
DRZ+=[b('Birch',58.2-i*1.95+_r.normal(0,.2),77.5-i*2.75+_r.normal(0,.2),_r.uniform(7.5,9.5),4.2,'Brzoza brodawkowata') for i in range(4)]+[b('Birch',55.2-i*1.85+_r.normal(0,.2),84.0+i*1.45+_r.normal(0,.2),_r.uniform(7.0,9.4),4.0,'Brzoza brodawkowata') for i in range(8)]+[b('Hazel',53.4-i*3.4,82.6+i*2.7,_r.uniform(3.2,4.4),4.0,'Zarośla') for i in range(4)]
DRZ+=[c('Walnut',65.2,94.6,9.5,9.0,'Orzech włoski'),c('Plantation pine',70.6,101.0,5.4,2.8,'Świerk srebrny'),c('Plantation pine',73.6,104.6,11.5,5.6,'Świerk pospolity'),c('Walnut',71.8,98.8,6.4,6.0,'Wiśnia'),c('Bush',66.9,99.6,1.9,2.1,'Bukszpan'),c('Bush',63.6,98.0,1.8,2.0,'Bukszpan'),c('Pine',57.0,94.4,7.0,3.6,'Sosna zwyczajna'),c('Beech',54.2,97.0,9.8,5.0,'Lipa'),c('Fruit tree',57.8,93.4,3.6,3.2,'Jarząb'),c('Walnut',36.4,108.6,7.4,6.8,'Orzech włoski'),c('Hazel',41.8,106.0,2.4,3.0,'Sumak octowiec'),c('Hazel',43.6,104.4,2.0,2.6,'Sumak octowiec'),c('Beech',53.5,128.5,9.5,7.5,'Drzewo liściaste'),c('Beech',45.5,127.5,9,7.5,'Drzewo liściaste'),c('Walnut',60.5,118.0,8.5,7.5,'Drzewo owocowe')]
