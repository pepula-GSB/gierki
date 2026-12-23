# Wiata 133 (przy Jana III Sobieskiego 306): drewniana wiata z dachem z wygiętych krokwi, ażurowe panele. x wzdłuż boku od ulicy, wjazd od końca x=L.
import numpy as np, dom62 as d
from wsp import *
Bp,ex,ey=rama((142.5,-174.8),(4.2,3.2));toW=lambda x,y:Bp+ex*x+ey*y
L,D=5.3,5.5
PODJ=[(5.0,-.2),(5.0,5.7),(8.5,5.9),(11.5,3.0),(10.8,-4.0),(9.6,-11.6),(5.6,-11.6),(6.2,-5.5),(6.6,-2.0)]
def build(zr):
    d.G={};bx,q,cyl=d.bx,d.quad,d.cyl;W,W2='Drewno_133','Drewno_133b';P=[.1,2.65,5.15];XL,XP=-.45,L+1.75;zb=-.5
    PR=[(-.45,2.42),(.35,2.95),(1.3,3.36),(2.2,3.6),(2.75,3.66)];PR=PR+[(D-a,b) for a,b in PR[:-1][::-1]];fz=lambda y:float(np.interp(y,[p[0] for p in PR],[p[1] for p in PR]))
    for x in P:
        for y in (.07,D-.07): bx(W,x-.07,x+.07,y-.07,y+.07,zb,2.5)
    for y in (.07,D-.07): bx(W,XL+.1,XP-.1,y-.06,y+.06,2.42,2.62)
    for (y0,z0),(y1,z1) in zip(PR[:-1],PR[1:]):
        k=(z1-z0)/(y1-y0);gont([(XL,y0),(XP,y0),(XP,y1),(XL,y1)],lambda x,y,k=k,y0=y0,z0=z0:z0+k*(y-y0),('Gont_133','Gont_133b'),(0,1 if k>0 else -1),.3,.012,W2,.07)
        for x in (XL,XP): hull(W,[[x+e,y,z+h] for e in (-.03,.03) for y,z in ((y0,z0),(y1,z1)) for h in (-.2,.03)])
        for x in np.linspace(XL+.5,XP-.5,8): hull(W2,[[x+e,y,z+h] for e in (-.035,.035) for y,z in ((y0,z0),(y1,z1)) for h in (-.19,-.06)])
    for y,s in ((-.45,-1),(D+.45,1)): cyl('Grafit',[XL,y+s*.07,2.4],[XP,y+s*.07,2.4],.06,8)
    for a,b in (((XL+.2,-.52,2.38),(.02,-.04,2.0)),((.02,-.04,2.0),(.02,-.04,0))): cyl('Grafit',a,b,.04,8)
    # zastrzały łukowe pod wysuniętym dachem
    for y in (.07,D-.07):
        A=[(L-.08+1.5*(1-np.cos(t)),1.15+1.28*np.sin(t)) for t in np.linspace(0,np.pi/2,9)]
        for (x0,z0),(x1,z1) in zip(A[:-1],A[1:]): v=np.array([x1-x0,z1-z0]);v/=np.hypot(*v);n=np.array([-v[1],v[0]])*.075;hull(W,[[x+s*n[0],y+e,z+s*n[1]] for x,z in ((x0,z0),(x1,z1)) for s in (-1,1) for e in (-.055,.055)])
    # panele: deski na przemian i kratka z łukiem
    def panel(p,r):
        p,r=np.array(p),np.array(r);l=np.hypot(*(r-p));v=(r-p)/l;n=np.array([v[1],-v[0]]);H=lambda s:1.78+.2*np.sin(np.pi*s/l);F=lambda s,k,z:[*(p+v*s+n*k),z]
        for i in range(10): z=.14+i*.125;hull(W if i%2 else W2,[F(s,k+(.012 if i%2 else 0),z+h) for s in (0,l) for k in (-.01,.012) for h in (0,.118)])
        for s in (l/2,): hull(W2,[F(s+a,k,z) for a in (-.03,.03) for k in (-.02,.03) for z in (.14,1.4)])
        hull(W,[F(s,k,z) for s in (0,l) for k in (-.03,.04) for z in (1.4,1.47)]);S=np.linspace(0,l,11)
        for a,b in zip(S[:-1],S[1:]): hull(W,[F(s,k,H(s)+h) for s in (a,b) for k in (-.03,.04) for h in (-.03,.03)])
        for g in (1,-1):
            for s in np.arange(-.6,l+.6,.16):
                T=[(s+g*(z-1.47),z) for z in np.linspace(1.47,2.0,12)];T=[(a,z) for a,z in T if 0<=a<=l and z<=H(a)]
                if len(T)>1: hull(W,[F(a+e,k,z) for a,z in (T[0],T[-1]) for e in (-.011,.011) for k in ((0,.012) if g>0 else (.012,.024))])
    for y,u in ((.07,1),(D-.07,-1)):
        for a,b in ((P[0],P[1]),(P[1],P[2])): panel((a+.07,y) if u>0 else (b-.07,y),(b-.07,y) if u>0 else (a+.07,y))
    for a,b in ((.14,D/2-.05),(D/2+.05,D-.14)): panel((P[0],b),(P[0],a))
    bx(W,P[0]-.07,P[0]+.07,D/2-.07,D/2+.07,zb,2.5);bx('Beton_jasny',0,L,0,.14,zb,.14);bx('Beton_jasny',0,L,D-.14,D,zb,.14);bx('Beton_jasny',0,.14,0,D,zb,.14);bx('Plac_ganek',.1,L+.1,.1,D-.1,zb,.02)
    # słupki i uchylona brama przy wjeździe
    G=lambda x,y,h=0:[float(x),float(y),zr(float(x),float(y))+h];A,B=np.array([5.5,-9.2]),np.array([9.9,-9.2])
    for p in (A,B): g=G(*p);bx('Grafit',p[0]-.15,p[0]+.15,p[1]-.15,p[1]+.15,g[2]-.4,g[2]+1.5);bx('Beton_jasny',p[0]-.2,p[0]+.2,p[1]-.2,p[1]+.2,g[2]+1.5,g[2]+1.58)
    for p,s in ((A,1),(B,-1)):
        o=p+np.array([s*.18,0]);t=np.array([s*.25,2.0]);d.skrzydlo(*G(*o),t,(s*2.02,0),2.02,zamk=False);v=t/np.hypot(*t)
        for i in range(15): k=i/14;c=o+v*2.0*k;cyl('Metal_ciemny',G(*c,.1),G(*c,1.05+.38*np.sin(np.pi/2*(1-k))),.011,4)
        for h0,h1 in ((.15,.15),(1.3,.95)): cyl('Metal_ciemny',G(*o,h0),G(*(o+v*2.0),h1),.02,5)
        d.stop()
    d.FR=d.PAR='Drewno_ciemne';return d.G
_t=lambda M_,x,y,h,w,o:(M_,*[float(v) for v in toW(x,y)],h,w,o,'133','Wiata 133')
DRZ=[_t('Juniper',-.6,-3.6,2.4,2.4,'Jałowiec'),_t('Bush',2.4,-4.2,1.5,2.0,'Krzew liściasty'),_t('Juniper',-2.2,-1.6,2.0,1.8,'Jałowiec złoty'),_t('Beech',-1.5,10.5,9.5,7.5,'Drzewo liściaste'),_t('Walnut',5.5,11.5,9.0,7,'Drzewo liściaste')]
