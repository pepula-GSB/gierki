# Grawerska między Zapłociem Małym a Sobieskiego: płoty z siatki, słupy, pobocza, sady. Układ świata (x wschód, y północ).
import numpy as np, dom62 as d, moduly as mo
from wsp import *
Bp,ex,ey=np.zeros(2),np.array([1.,0.]),np.array([0.,1.])
OS=np.array([(0.8,.34),(2.4,-6.6),(15.0,-34.4),(22.4,-52.4),(27.1,-61.8),(57.6,-114.),(62.6,-121.3),(77.3,-140.),(80.7,-145.4),(83.4,-151.2),(85.1,-157.1),(89.2,-179.9),(90.9,-185.5),(101.5,-208.6)])
def P(y,o=0.):
    """punkt przy ulicy: y na osi, o metrów na wschód (ujemne: zachód)"""
    i=int(np.clip(np.searchsorted(-OS[:,1],-y)-1,0,len(OS)-2));a,b=OS[i],OS[i+1];t=(y-a[1])/(b[1]-a[1]);p=a+(b-a)*t;s=[]
    for j in (i-1,i,i+1):
        j=min(max(j,0),len(OS)-2);v=OS[j+1]-OS[j];s.append(v/np.hypot(*v))
    v=s[1]+(s[0]*(1-t)+s[2]*t)*.8;v/=np.hypot(*v);return p+np.array([-v[1],v[0]])*o
WJAZD_69=[P(-126.6,1.),P(-131.8,1.),P(-132.4,4.5),P(-131.6,9.5),(82.2,-126.0),(80.0,-122.4),P(-125.6,9.),P(-126.0,4.5)]
DROGA_S=[P(-157.6,1.),P(-161.8,1.),P(-161.6,6),(97.5,-152.5),(99.5,-143),(97.0,-134.5),(94.2,-135.4),(96.3,-143.5),(94.6,-150.6),P(-157.4,6)]
def build(zr):
    d.G={};q,cyl,bx=d.quad,d.cyl,d.bx;rng=np.random.default_rng(903);Z=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h]
    def siatka(y0,y1,o,o1=None,s=2.9,h=1.45):
        o1=o if o1 is None else o1;n=max(1,round(np.hypot(*(P(y1,o1)-P(y0,o)))/s));S=[P(y0+(y1-y0)*i/n,o+(o1-o)*i/n) for i in range(n+1)]
        for a,b in zip(S[:-1],S[1:]): q('Siatka',Z(a),Z(b),Z(b,h),Z(a,h))
    siatka(-64.5,-124.2,3.5);siatka(-133.0,-156.6,3.4);siatka(-41.8,-47.2,3.6)
    siatka(-105.0,-112.6,-4.6,-12.0);siatka(-155.5,-173.5,-3.4)
    for y in (-163.5,-166.8,-170.2,-173.6):                      # stare, pochylone słupki
        a=P(y,3.6);k=rng.uniform(-.28,.28,2);z=Z(a,-.3);cyl('Deski_ciemne',z,[z[0]+k[0],z[1]+k[1],z[2]+1.5],.055,6)
    # słupy
    for y,o in ((-125.4,3.9),(-84.0,4.6)): mo.postaw(zr,'Slup_beton',*P(y,o),(1,0))
    mo.postaw(zr,'Slup_lampa',*P(-76.0,-3.0),-(P(-76,-3)-P(-76,0))/3.,1.,1.);mo.postaw(zr,'Slup_drewniany',*P(-165.0,4.4),(.95,.3))
    mo.postaw(zr,'Slup_beton',*P(-136.2,4.3),(1,0))
    v=lambda a,b:(np.array(b)-np.array(a))/np.hypot(*(np.array(b)-np.array(a)))
    # zielony słupek i zielona rama po stronie domu 68
    a=P(-124.7,3.45);cyl('Zielony',Z(a,-.3),Z(a,1.55),.05,8)
    a,b=P(-113.0,-12.5),P(-116.2,-12.5)
    for p in (a,b,(a+b)/2): cyl('Zielony_jasny2',Z(p,-.2),Z(p,1.6),.035,6)
    for h in (.15,1.55): cyl('Zielony_jasny2',Z(a,h),Z(b,h),.03,6)
    # brama z siatki przy drodze od strony remizy
    for A,B in ((P(-157.2,3.4),P(-157.0,5.6)),(P(-162.0,3.4),P(-162.3,5.6))):
        _o=P(-162.0,3.4) if A[1]>P(-160,3.4)[1] else P(-157.2,3.4);cyl('Zielony',Z(A,-.3),Z(A,1.55),.035,6);d.skrzydlo(*Z(A),B-A,_o-A,np.hypot(*(B-A)),zamk=False);d.siatka_brama(Z(A,.12),Z(B,.12),Z(B,1.45),Z(A,1.45))
        cyl('Zielony',Z(B,-.05),Z(B,1.55),.035,6)
        for h in (.12,1.45): cyl('Zielony',Z(A,h),Z(B,h),.022,6)
        d.stop()
    d.brama_modul('Brama_kuta',*Z(P(-99.6,3.6)),v(P(-99.6,3.6),P(-100.6,5.6)),v(P(-99.6,3.6),P(-101.8,3.6)),2.2,zamk=False)
    # płyty betonowe w poboczu
    for y,o in ((-127.6,2.5),(-128.7,2.55),(-129.8,2.5),(-130.8,2.6),(-67.5,2.7)): a=P(y,o);u=v(P(y,o),P(y-1,o));n=np.array([-u[1],u[0]]);hull('Plyta2',[Z(a+u*s+n*t,h) for s in (-.5,.5) for t in (-.45,.45) for h in (-.08,.075)])
    # kępy trawy wzdłuż krawędzi asfaltu i pod siatką
    for y0,y1,o in ((-57,-124,2.5),(-133,-156,2.5),(-163,-176,2.5),(-74,-122,-2.6),(-152,-174,-2.6),(-64,-124,3.5),(-133,-156,3.4)):
        for _ in range(int(abs(y1-y0)*4.2)): a=P(rng.uniform(y1,y0),o+rng.normal(0,.16));leaf(Z(a,.1),rng,rng.uniform(.14,.3),'Trawa_kepka' if rng.random()<.82 else 'Trawa_sucha',5,.07)
    return d.G
_t=lambda M_,y,o,h,w,n:(M_,*P(y,o),h,w,n,'903','Ulica Grawerska')
r=np.random.default_rng(5)
DRZ=[_t('Hedge cypress',y,4.3,1.15+.35*r.random(),.65,'Żywotnik (tuja), młody') for y in np.arange(-137.6,-156,-1.75)]
# wschód: krzaki przy siatce, sad na łące
DRZ+=[_t(*a) for a in (('Bush',-65.5,5.2,3.6,3.8,'Krzew liściasty'),('Hornbeam',-68.6,5.6,5.4,4.4,'Drzewo owocowe'),('Hazel',-72.0,5.4,4.0,4.2,'Krzew liściasty'),('Hornbeam',-75.4,6.2,5.0,4.2,'Jabłoń'),('Bush',-78.6,5.2,2.8,3.2,'Krzew liściasty'),
 ('Bare oak',-76.5,12.5,4.6,5.0,'Stara jabłoń'),('Hornbeam',-84.5,11.5,5.6,4.6,'Jabłoń'),('Sapling',-72.5,15.0,4.4,3.6,'Jabłoń'),('Hornbeam',-92.0,16.0,5.4,5.0,'Jabłoń'),('Hazel',-88.5,21.0,4.6,4.8,'Jabłoń'),('Hornbeam',-98.5,13.0,5.8,5.0,'Jabłoń'),('Walnut',-101.0,23.0,7.5,6.5,'Drzewo liściaste'),('Hazel',-107.5,17.0,4.0,4.4,'Krzew liściasty'),('Bush',-110.5,22.0,3.4,4.4,'Krzew liściasty'),('Bush',-105.0,26.5,3.6,4.6,'Krzew liściasty'),('Hazel',-115.0,19.0,3.6,4.2,'Krzew liściasty'),('Scrub',-95.5,4.6,1.6,2.6,'Krzew liściasty'),('Bush',-104.0,5.0,2.0,2.6,'Krzew liściasty'),
 ('Bush',-134.6,5.2,4.6,4.8,'Krzew liściasty'),('Hazel',-133.0,6.0,3.8,3.6,'Krzew liściasty'),
 # zachód między 84 a 68
 ('Walnut',-92.5,-7.2,8.5,7.0,'Orzech włoski'),('Hornbeam',-97.5,-7.0,7.0,5.6,'Drzewo owocowe'),('Walnut',-102.5,-8.0,8.0,6.8,'Orzech włoski'),('Hornbeam',-107.0,-8.6,6.6,5.4,'Drzewo owocowe'),('Locust',-100.0,-13.5,9.0,6.5,'Drzewo liściaste'),('Hazel',-112.0,-7.8,3.8,4.0,'Krzew liściasty'),('Bush',-95.0,-5.4,2.4,3.0,'Krzew liściasty'),('Birch',-108.5,-17.0,10.0,5.0,'Brzoza brodawkowata'),
 # zachód za domem 68, do płotu 86
 ('Walnut',-154.0,-6.0,10.5,9.0,'Orzech włoski'),('Walnut',-160.5,-6.4,9.5,8.0,'Orzech włoski'),('Hazel',-157.4,-4.8,3.6,4.0,'Krzew liściasty'),('Hornbeam',-165.5,-5.6,6.5,5.2,'Drzewo liściaste'),('Bush',-163.0,-4.8,3.2,3.6,'Krzew liściasty'),('Hazel',-168.5,-4.8,4.0,4.0,'Krzew liściasty'),('Bush',-172.0,-5.0,3.4,3.6,'Krzew liściasty'),('Birch',-171.0,-9.0,9.0,4.6,'Brzoza brodawkowata'),('Plantation pine',-176.5,-9.5,9.5,4.8,'Świerk pospolity'),('Hedge cypress',-178.5,-13.0,3.4,1.8,'Żywotnik (tuja)'),('Hedge cypress',-177.4,-15.0,3.6,1.8,'Żywotnik (tuja)'),('Hedge cypress',-176.4,-17.0,3.4,1.8,'Żywotnik (tuja)'),
 # wschód przy zakręcie
 ('Locust',-167.5,7.5,13.0,9.5,'Robinia akacjowa'),('Locust',-174.0,9.0,12.0,9.0,'Robinia akacjowa'),('Oak',-160.5,14.0,11.0,8.0,'Drzewo liściaste'))]
