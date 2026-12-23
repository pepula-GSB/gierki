# Dom 72 (Jana III Sobieskiego 304): stary dom z ciemną dachówką, naczółkami i facjatą z ozdobą. x wzdłuż ściany od Sobieskiego (z zachodu na wschód), y w głąb.
import numpy as np, dom62 as d, moduly as mo
from wsp import *
from shapely.geometry import Polygon as Po
Bp,ex,ey=rama((157.0,-170.6),(11.1,8.4));toW=lambda x,y:Bp+ex*x+ey*y
loc=lambda X,Y:((np.array([X,Y],float)-Bp)@ex,(np.array([X,Y],float)-Bp)@ey)
L,D=13.92,8.2;XL,XP,YL,YP=-.45,14.37,-.55,8.75;ZO,ZN=4.5,7.9;YK=4.1;ZK=ZO+YK-YL
PODJ=[(10.9,-7.4),(12.2,-7.4),(12.1,-3.2),(9.2,-1.4),(6.6,-1.2),(6.6,-2.6),(9.0,-2.8),(10.9,-4.0)]
def build(zr):
    d.G={};w,bx,q,cyl=d.wall,d.bx,d.quad,d.cyl;rng=np.random.default_rng(72);zb=-1.3;T='Tynk_72';O='Obw_72';d.FR=d.PAR='PCV_biale'
    fS=lambda x,y:ZO+y-YL;fN=lambda x,y:ZO+YP-y;fW=lambda x,y:ZN+x-XL;fE=lambda x,y:ZN+XP-x
    def rama_okna(P,u,n,c,b,sz,h,g=.17):
        """opaska: czerwonobrązowa, szersza i jasna pod spodem"""
        P=np.array(P,float);u=np.array(u,float);n=np.array(n,float)
        for m,g_,k in (('Opaska_72',g+.07,.025),(O,g,.05)):
            for a0,a1,z0,z1 in ((c-sz/2-g_,c-sz/2,b-.02,b+h+g_),(c+sz/2,c+sz/2+g_,b-.02,b+h+g_),(c-sz/2-g_,c+sz/2+g_,b+h,b+h+g_)): hull(m,[[*(P+u*a+n*e),z] for a in (a0,a1) for e in (0,k) for z in (z0,z1)])
        hull('Beton_jasny',[[*(P+u*a+n*e),z] for a in (c-sz/2-g-.05,c+sz/2+g+.05) for e in (0,.12) for z in (b-.09,b-.02)])
        for a in (-.25,.25): hull('PCV_biale',[[*(P+u*(c+a*sz+s*.018)+n*e),z] for s in (-1,1) for e in (-.14,-.08) for z in (b+h*.68,b+h)])
        hull('PCV_biale',[[*(P+u*(c+a)+n*e),z] for a in (-sz/2,sz/2) for e in (-.14,-.08) for z in (b+h*.68-.02,b+h*.68+.02)])       # szprosy górnych skrzydeł
    W1=((0,0),(1,0),(0,-1))
    w((0,0),(1,0),L,4.6,zb,[(3.43,1.65,1.6,1.85,'okno'),(7.65,.95,1.1,2.55,'drzwi'),(11.4,1.65,1.6,1.85,'okno')],T)
    for c in (3.43,11.4): rama_okna(*W1,c,1.65,1.6,1.85)
    rama_okna(*W1,7.65,.95,1.1,2.55,.1)
    bx(O,7.12,8.18,-.012,.12,.97,3.48);bx('Szyba_jasna',7.3,8.0,-.02,-.01,2.35,3.15);bx('Obw_72b',7.3,8.0,-.02,-.01,1.15,2.1)
    # drzwi z przeszklonym rombem i żaluzjowe płyciny po bokach
    for a,b in (((7.25,2.75),(7.65,3.2)),((7.65,3.2),(8.05,2.75)),((8.05,2.75),(7.65,2.3)),((7.65,2.3),(7.25,2.75))): hull(O,[[p[0]+s,-.02+e,p[1]+t] for p in (a,b) for s in (-.02,.02) for e in (-.06,0) for t in (-.02,.02)])
    for s in (-1,1):
        for i in range(17): bx('Opaska_72',*sorted((7.65+s*.82,7.65+s*1.28)),-.03,0,1.75+i*.105,1.75+i*.105+.07)
    for i in range(5): bx('Plyta',6.85-.0,8.45,-.35-.27*(4-i),0,zb,.2+i*.18)
    for c in (1.7,5.2,9.4,12.3): bx('Czern',c-.35,c+.35,-.012,.01,.25,.6);bx('Opaska_72',c-.42,c+.42,-.02,0,.6,.66)
    bx('Tynk_72b',-.03,L+.03,-.035,0,zb,.9);bx('Opaska_72',-.04,L+.04,-.06,0,.88,.94);bx('Opaska_72',-.05,L+.05,-.09,0,4.22,4.34);bx('Tynk_72b',-.08,L+.08,-.14,0,4.34,4.55)
    # szczyty z naczółkami
    gp=[(0,zb),(D,zb),(D,fN(0,D)-.14),(YK+ZK-fW(0,0),fW(0,0)-.14),(YK-ZK+fW(0,0),fW(0,0)-.14),(0,fS(0,0)-.14)]
    w((L,0),(0,1),D,0,zb,[(2.3,1.55,1.1,2.0,'okno'),(5.9,1.55,1.1,2.0,'okno'),(4.2,5.35,1.5,1.5,'okno')],T,prof=gp)
    w((0,D),(0,-1),D,0,zb,[(D-2.3,1.55,1.1,2.0,'okno'),(D-4.3,5.35,1.5,1.5,'okno')],T,prof=[(D-a,b) for a,b in gp][::-1])
    for P,u,n,S in (((L,0),(0,1),(1,0),((2.3,1.55,1.1,2.0),(5.9,1.55,1.1,2.0),(4.2,5.35,1.5,1.5))),((0,D),(0,-1),(-1,0),((D-2.3,1.55,1.1,2.0),(D-4.3,5.35,1.5,1.5)))):
        for c in S: rama_okna(P,u,n,*c[:2],*c[2:])
    for x,s in ((0,-1),(L,1)):
        bx('Tynk_72b',*sorted((x,x+s*.03)),0,D,zb,.9);hull('Dach_72',[[x+s*a,y,z] for y in (-.1,D+.1) for a,z in ((0,4.62),(0,4.86),(.34,4.6),(.34,4.66))])
        for y in (1.65,6.55): hull('Metal_ciemny',[[x+s*e,y+a,5.75+b] for e in (0,.02) for a,b in ((0,.24),(.17,0),(0,-.24),(-.17,0))])
    # tył z przybudówką (zgadnięte)
    w((L,D),(-1,0),L,4.6,zb,[(2.6,1.65,1.4,1.7,'okno'),(6.2,1.65,1.4,1.7,'okno'),(8.6,1.65,1.4,1.7,'okno')],T)
    a0,a1,ya=*sorted((loc(155.9,-161.2)[0],loc(158.5,-159.2)[0])),float(loc(155.8,-158.3)[1]);w((a1,D),(0,1),ya-D,3.1,zb,[],T);w((a0,ya),(0,-1),ya-D,3.1,zb,[(.0+(ya-D)/2,.4,1.0,2.1,'drzwi')],T);w((a1,ya),(-1,0),a1-a0,3.1,zb,[(1.6,1.5,1.0,1.2,'okno')],T)
    gont([(a0-.3,D-.1),(a1+.3,D-.1),(a1+.3,ya+.35),(a0-.3,ya+.35)],lambda x,y:3.15+(ya+.35-y)*.4,('Dach_72','Dach_72b'),(0,-1))
    # --- dach
    CI=('Dach_72','Dach_72b');c1,c2=(1,0,ZN-XL),(-1,0,ZN+XP)
    gont(pol([(XL,YL),(XP,YL),(XP,YK),(XL,YK)],(1,-1,ZN-XL-ZO+YL),(-1,-1,ZN+XP-ZO+YL)),fS,CI,(0,1),.31)
    gont(pol([(XL,YK),(XP,YK),(XP,YP),(XL,YP)],(1,1,ZN-XL-ZO-YP),(-1,1,ZN+XP-ZO-YP)),fN,CI,(0,-1),.31)
    r=ZK-ZN;hw=ZK-ZN
    gont([(XL,YK-hw),(XL+r,YK),(XL,YK+hw)],fW,CI,(1,0),.31);gont([(XP,YK+hw),(XP-r,YK),(XP,YK-hw)],fE,CI,(-1,0),.31)
    listwa((XL+r,YK,ZK+.03),(XP-r,YK,ZK+.03),'Dach_72')
    for x,s in ((XL,1),(XP,-1)):
        for y in (-1,1): listwa((x,YK+y*hw,ZN+.03),(x+s*r,YK,ZK+.03),'Dach_72',.11);deska((x,YL if y<0 else YP,ZO),(x,YK+y*hw,ZN),'Drewno_72')
        deska((x,YK-hw,ZN),(x,YK+hw,ZN),'Drewno_72',.16)
        for y in (YL,YP): hull('Drewno_72',[[x+s*a,y+(YK-y)*t,z] for a in (.02,.45) for t,z in ((0,ZO-.16),(.14,ZO-.16),(.14,ZO+.46))])
    for y,s in ((YL,-1),(YP,1)): deska((XL,y,ZO),(XP,y,ZO),'Drewno_72',.17);cyl('PCV_biale',[XL,y+s*.08,ZO-.03],[XP,y+s*.08,ZO-.03],.075,8)
    for y,y1 in ((YL-.08,-.08),(YP+.08,D+.08)):
        for a,b in (((XP-.1,y,ZO-.08),(L+.07,y1,ZO-.6)),((L+.07,y1,ZO-.6),(L+.07,y1,0))): cyl('PCV_biale',a,b,.05,8)
    # --- facjata
    c,hb,yf=7.6,1.5,.3;ow=1.95;z0=6.9;k=(8.5-z0)/ow;y1=-.12;zh=7.85
    fl=lambda x,y:z0+k*(x-(c-ow));fr=lambda x,y:z0+k*((c+ow)-x);ff=lambda x,y:zh+(y-y1)*1.2
    gz=lambda u:z0+k*(ow-abs(u))-.12
    w((c-hb,yf),(1,0),2*hb,0,4.9,[(hb,5.3,1.0,1.55,'okno1')],T,prof=[(0,4.9),(2*hb,4.9),(2*hb,gz(hb)),(hb+(8.5-zh)/k*1.0,min(gz((8.5-zh)/k),zh+.35)),(hb-(8.5-zh)/k*1.0,min(gz((8.5-zh)/k),zh+.35)),(0,gz(hb))])
    rama_okna((c-hb,yf),(1,0),(0,-1),hb,5.3,1.0,1.55)
    for s in (-1,1):
        zt_=gz(hb);P=Po([(yf,fS(0,yf)-.1),(yf,zt_),(zt_-ZO+YL,zt_)]);x=c+s*hb
        if s<0: dziura(T,(x,0),(0,-1),Po([(-a,b) for a,b in P.exterior.coords]))
        else: dziura(T,(x,0),(0,1),P)
        hull('Drewno_72',[[c+s*(hb+a),y,z] for y in (y1+.05,yf) for a,z in ((0,z0-.15),(.43,z0-.15),(.43,z0-.08),(0,z0+.3))])
    Ld=[(c-ow,y1),(c,y1),(c,8.5-ZO+YL),(c-ow,z0-ZO+YL)];Rd=[(c,y1),(c+ow,y1),(c+ow,z0-ZO+YL),(c,8.5-ZO+YL)]
    gont(pol(Ld,(-k,1.2,zh-1.2*y1-z0+k*(c-ow))),fl,CI,(1,0),.31);gont(pol(Rd,(k,1.2,zh-1.2*y1-z0-k*(c+ow))),fr,CI,(-1,0),.31)
    u=(8.5-zh)/k;yh=y1+(8.5-zh)/1.2;gont([(c-u,y1),(c+u,y1),(c,yh)],ff,CI,(0,1),.31);listwa((c,yh,8.53),(c,8.5-ZO+YL,8.53),'Dach_72')
    for s in (-1,1): listwa((c+s*u,y1,zh+.03),(c,yh,8.53),'Dach_72',.1);deska((c+s*ow,y1,z0),(c+s*u,y1,zh),'Drewno_72',.17);deska((c+s*ow,y1,z0),(c+s*ow,z0-ZO+YL,z0),'Drewno_72',.14)
    deska((c-u,y1,zh),(c+u,y1,zh),'Drewno_72',.16)
    # ozdoba nad oknem: wstęga z datą budowy domu
    Y=yf-.03
    for a,b in (((-.62,7.18),(-.3,7.42)),((.62,7.18),(.3,7.42)),((-.62,7.18),(-.45,7.5)),((.62,7.18),(.45,7.5)),((-.3,7.42),(.3,7.42)),((-.34,7.74),(.34,7.74)),((-.3,7.42),(-.34,7.74)),((.3,7.42),(.34,7.74))): hull(O,[[c+p[0]+s,Y+e,p[1]+t] for p in (a,b) for s in (-.035,.035) for e in (0,.03) for t in (-.035,.035)])
    napis(O,'1897',.17,(c,yf,7.58),(1,0),(0,-1),.02)
    # kominy, talerz
    for x in (5.4,8.9): bx('Klinkier',x-.36,x+.36,YK-.28,YK+.28,ZK-.7,ZK+1.0);bx('Klinkier_jasny',x-.42,x+.42,YK-.34,YK+.34,ZK+1.0,ZK+1.1);[bx('Klinkier_fuga',x-.364,x+.364,YK-.284,YK+.284,ZK-.1+i*.14,ZK-.088+i*.14) for i in range(8)]
    cc=np.array([4.6,YK-.1,ZK+.85]);n=np.array([-.4,-.85,.35]);n/=np.linalg.norm(n);uu=np.cross(n,[0,0,1]);uu/=np.linalg.norm(uu);v_=np.cross(uu,n);R_=[cc+.36*(uu*np.cos(t)+v_*np.sin(t))+n*.07 for t in np.linspace(0,2*np.pi,19)]
    for a,b in zip(R_[:-1],R_[1:]): d.add('Talerz_jasny',[cc,a,b]);d.add('Talerz_jasny',[cc,b,a])
    cyl('Metal',[4.6,YK,ZK-.1],cc,.025,6)
    # bluszcz na szczycie od zachodu
    for _ in range(1500): y=rng.uniform(4.2,D+.1);z=rng.uniform(.3,3.6+.9*np.sin(y*1.7));leaf([-.06-abs(rng.normal(0,.06)),y,z],rng,rng.uniform(.14,.26),['Liscie_dom','Liscie_jasne','Pnacze'][int(rng.choice(3,p=[.6,.25,.15]))],5,.06)
    # furtka z łukiem, skrzynka na listy, siatka w żywopłocie
    G=lambda x,y,h=0:[float(x),float(y),zr(float(x),float(y))+h];YF=-6.6
    for x in (10.85,12.35): cyl('Metal_ciemny',G(x,YF,-.3),G(x,YF,1.55),.055,8)
    d.skrzydlo(10.92,YF,zr(10.92,YF),(1,0),(0,1),1.36)
    for x in np.linspace(11.0,12.22,9): t=(x-11.61)/.68;cyl('Metal_ciemny',G(x,YF,.1),G(x,YF,1.15+.32*np.sqrt(max(0,1-t*t))+.1),.012,5);hull('Metal_ciemny',[[x+a,YF+b,G(x,YF)[2]+1.25+.32*np.sqrt(max(0,1-t*t))+e] for a,b,e in ((-.03,0,0),(.03,0,0),(0,.02,0),(0,-.02,0),(0,0,.14))])
    for h in (.15,.75): cyl('Metal_ciemny',G(10.95,YF,h),G(12.28,YF,h),.02,5)
    d.stop();p=G(12.75,YF);bx('Metal_ciemny',12.55,12.95,YF-.12,YF+.1,p[2]+.85,p[2]+1.3);cyl('Metal_ciemny',G(12.75,YF,-.2),G(12.75,YF,.9),.03,6)
    for a,b in (((-3.2,YF),(10.85,YF)),((12.35,YF),(19.5,YF)),((19.5,YF),(23.0,-3.0))):
        a,b=np.array(a),np.array(b);k_=max(1,round(np.hypot(*(b-a))/2.6))
        for i in range(k_): p,s=a+(b-a)*i/k_,a+(b-a)*(i+1)/k_;q('Siatka',G(*p,.08),G(*s,.08),G(*s,1.3),G(*p,1.3))
    d.FR=d.PAR='Drewno_ciemne';return d.G
_r=np.random.default_rng(720);_t=lambda M_,x,y,h,w,o:(M_,*[float(v) for v in toW(x,y)],h,w,o,'072','Dom 72')
DRZ=[_t(['Bush','Hazel','Bush','Scrub'][i%4],x,-5.6+_r.normal(0,.25),float(_r.uniform(2.1,2.7)),float(_r.uniform(2.2,2.7)),'Krzew liściasty (żywopłot)') for i,x in enumerate(np.r_[np.arange(-2.6,10.4,1.75),np.arange(13.8,21,1.8)])]
DRZ+=[_t('Beech',21.6,-2.2,12.5,8.5,'Jesion'),_t('Walnut',20.2,4.8,10.5,7.5,'Drzewo liściaste'),_t('Hazel',-2.6,1.8,3.2,3.0,'Krzew liściasty'),_t('Hornbeam',-4.2,6.5,6.0,4.6,'Drzewo owocowe'),_t('Fruit tree',6.5,14.0,5.0,4.4,'Drzewo owocowe'),_t('Beech',13.5,15.0,9.5,7,'Drzewo liściaste')]
