# Skrzyżowanie Kupieckiej i Jana III Sobieskiego: słupy, znak, tablica, ogrodzenia narożników i zieleń. Układ świata (x wschód, y północ), według czterech zdjęć.
import numpy as np, dom62 as d, moduly as mo
from wsp import *
BEZ=[(150,-201),(240,-156),(240,-120),(150,-171)]        # na tym odcinku nie ma chodników
WJAZD=[(185.2,-159.4),(190.6,-160.6),(192.6,-153.6),(190.2,-149.5),(187.4,-150.2),(187.6,-154.4)]
SP,SL,SD=(184.9,-174.4),(193.3,-159.9),(157.3,-176.4)     # słup drewniany, lampa na narożniku, lampa przy domu 72
def build(zr):
    d.G={};bx,q,cyl=d.bx,d.quad,d.cyl;rng=np.random.default_rng(187);G=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h]
    mo.postaw(zr,'Slup_drewniany',*SP,(.89,.45),1.,1.02);mo.postaw(zr,'Slup_lampa',*SL,(-.55,-.84),1.,1.);mo.postaw(zr,'Slup_lampa',*SD,(.6,-.8),1.,1.)
    for s in (-1,1): p=np.array(SP)+np.array([.89,.45])*s*.2;g=G(p);bx('Beton_stary',p[0]-.07,p[0]+.07,p[1]-.14,p[1]+.14,g[2]-.4,g[2]+1.25)
    def drut(a,b,s=.5,r=.014):
        P=[np.array(a)+(np.array(b)-a)*t-[0,0,4*s*t*(1-t)] for t in np.linspace(0,1,9)]
        for u,v in zip(P[:-1],P[1:]): cyl('Kabel',u,v,r,4)
    a,b,c=G(SP,8.0),G(SL,8.0),G(SD,8.0)
    for k in (-.2,.2): drut([a[0]+k,a[1],a[2]],[b[0]+k,b[1],b[2]],.3);drut([a[0]+k,a[1],a[2]-.1],[c[0]+k,c[1],c[2]],.8);drut([b[0]+k,b[1],b[2]],[223.0+k,-143.6,zr(223.,-143.6)+8],1.)
    # tablica na słupkach przed halą 98
    def tab(A,B,h0,h1,m,nog,wys=0.):
        """tablica od A do B (z lewej na prawo patrzącego); zwraca funkcję do napisów"""
        A,B=np.array(A,float),np.array(B,float);t=(B-A)/np.hypot(*(B-A));n=np.array([t[1],-t[0]]);l=np.hypot(*(B-A));z=min(G(A)[2],G(B)[2])
        for k in (l*.15,l*.85): p=A+t*k-n*.06;cyl(nog,[*p,z-.5],[*p,z+h1+wys],.045,8)
        hull(m,[[*(A+t*k+n*e),z+h] for k in (0,l) for e in (-.015,.015) for h in (h0,h1)])
        def T(mt,s,h,zz,x=None): napis(mt,s,h,(*(A+t*(l/2 if x is None else x)),z+zz),t,n,.02)
        def P(mt,k0,k1,z0,z1): hull(mt,[[*(A+t*k+n*e),z+h] for k in (k0,k1) for e in (.015,.022) for h in (z0,z1)])
        return T,P,l
    T,P,l=tab((187.7,-177.0),(185.4,-175.6),.95,2.15,'Baner','Metal_brazowy');T('Farba_niebieska','REKLAMA',.3,1.86);T('Znak_czerwony','miejsce na Twoją',.15,1.5);T('Znak_czerwony','reklamę',.15,1.24)
    # tablica informacyjna przy wjeździe od północy
    T,P,l=tab((196.0,-157.5),(199.1,-155.9),.95,3.1,'Znak_bialy','Znak_niebieski',.15);T('Grafit','GOSPODARKA WODNO-ŚCIEKOWA',.13,2.6);T('Grafit','STARE BIELSKO',.16,2.32)
    for i in range(7): P('Beton_stary',.35,l-.35-.5*(i%3)*.6,1.95-i*.1,1.975-i*.1)
    P('Zielony_jasny',0,l,.95,1.08);P('Znak_niebieski',.3,.62,2.78,2.98);P('Znak_czerwony',l-.62,l-.3,2.78,2.98)
    # znak: zakaz dla pojazdów ponad 2,5 t
    p=np.array([191.3,-160.4]);g=G(p)[2];n=np.array([-.3,-.95]);t=np.array([.95,-.3]);cyl('Metal_jasny',[*p,g-.3],[*p,g+2.55],.03,8)
    for m,r,k in (('Znak_czerwony',.36,.05),('Znak_bialy',.28,.06)): R=[[*(p+n*k+t*r*np.cos(a)),g+2.3+r*np.sin(a)] for a in np.linspace(0,2*np.pi,25)[:-1]];hull(m,R+[[*(np.array(v[:2])-n*.02),v[2]] for v in R])
    napis('Farba_czarna','2,5t',.2,(*p,g+2.3),t,n,.065)
    # płoty narożników: ciemny od południowego wschodu, zielony od północnego
    def plot(L,m,h=1.35,sl=.035,siatka='Siatka'):
        for a,b in zip(L[:-1],L[1:]):
            a,b=np.array(a,float),np.array(b,float);k=max(1,round(np.hypot(*(b-a))/2.6))
            for i in range(k):
                p,s=a+(b-a)*i/k,a+(b-a)*(i+1)/k
                if siatka=='Siatka': q(siatka,G(p,.05),G(s,.05),G(s,h),G(p,h))
                else: Q=[G(p,.05),G(s,.05),G(s,h),G(p,h)];q(siatka,*Q);q(siatka,*Q[::-1]);cyl(m,G(p,h),G(s,h),.012,4);cyl(m,G(p,-.3),G(p,h+.06),sl,8)
            if siatka!='Siatka': cyl(m,G(b,-.3),G(b,h+.06),sl,8)
    plot([(214.0,-160.0),(204.0,-165.4),(194.6,-170.6),(198.6,-184.0),(203.4,-194.4)],'Metal_ciemny')
    plot([(213.0,-149.8),(204.5,-154.6),(197.6,-158.2)],'Zielony',1.4,.045,'Siatka_zielona');plot([(190.9,-158.6),(192.9,-153.4)],'Zielony',1.4,.045,'Siatka_zielona');plot([(187.1,-149.6),(184.6,-140.8)],'Zielony',1.4,.045,'Siatka_zielona')
    for p,r in (((197.6,-158.2),(198.6,-157.2)),((190.9,-158.6),(191.6,-157.2))): cyl('Zielony',G(p,1.2),G(r,0),.035,6)
    for p in ((188.5,-153.6),(191.2,-154.6)): g=G(p);cyl('Beton_jasny',[*p,g[2]-.2],[*p,g[2]+.95],.11,12);cyl('Beton_jasny',[*p,g[2]+.95],[*p,g[2]+1.02],.14,12)
    for p,t,o in (((187.4,-151.4),(-.2,1.9),(2.0,-.5)),((192.3,-152.6),(.3,1.9),(-2.0,.5))):
        g=G(p);cyl('Zielony',[*p,g[2]-.3],[*p,g[2]+1.5],.06,8);d.skrzydlo(*g,t,o,2.0,zamk=False);v=np.array(t)/np.hypot(*t);F=lambda k,h:[*(np.array(p)+v*k),g[2]+h]
        for h in (.12,1.38): cyl('Zielony',F(.06,h),F(1.95,h),.022,6)
        for k in np.linspace(.08,1.93,13): cyl('Zielony',F(k,.12),F(k,1.38),.01,4)
        d.stop()
    # krzewy ozdobne, trawy i zarośla przy krawędziach
    for p,s in (((196.6,-172.4),.75),((199.8,-170.2),.6),((197.9,-176.6),.55)): mo.postaw(zr,'Krzew_zloty',*p,(rng.uniform(-1,1),.6),s,s)
    for A,B,N in (((182.6,-176.6),(166.5,-184.6),230),((186.6,-175.8),(193.2,-188.2),200),((193.6,-171.6),(208.0,-163.9),130),((181.0,-165.6),(165.5,-173.2),150),((190.5,-160.6),(206.0,-153.0),120)):
        A,B=np.array(A),np.array(B)
        for _ in range(N): p=A+(B-A)*rng.random()+rng.normal(0,.45,2);leaf(G(p,rng.uniform(.08,.26)),rng,rng.uniform(.16,.36),['Trawa_kepka','Liscie_jasne','Trawa_pobocze'][int(rng.integers(3))],7,.08)
    return d.G
_r=np.random.default_rng(188);_t=lambda M_,x,y,h,w,o:(M_,float(x),float(y),float(h),float(w),o,'910','Skrzyżowanie Kupieckiej i Sobieskiego')
DRZ=[_t('Beech',181.6,-176.0,13.5,7.5,'Jesion'),_t('Walnut',178.0,-177.7,14.5,8,'Jesion'),_t('Beech',174.2,-179.6,13.0,7.5,'Jesion'),_t('Locust',170.2,-181.8,11.5,7,'Jesion')]
DRZ+=[_t('Beech',200.5,-174.5,10.5,7.5,'Olsza'),_t('Walnut',205.2,-170.0,11.5,8,'Olsza'),_t('Hornbeam',210.8,-166.2,9.5,7,'Drzewo liściaste'),_t('Beech',203.6,-181.2,11,8,'Drzewo liściaste'),_t('Hornbeam',208.0,-189.0,10,7.5,'Drzewo liściaste'),_t('Bush',194.9,-177.6,2.4,2.8,'Krzew liściasty'),_t('Hazel',201.6,-168.0,3.0,3.2,'Krzew liściasty')]
DRZ+=[_t('Plantation pine',203.5,-149.0,9.5,4.8,'Świerk pospolity'),_t('Walnut',197.5,-149.5,7.5,7,'Orzech'),_t('Hornbeam',208.5,-146.5,7,6,'Drzewo owocowe'),_t('Hazel',203.0,-155.0,2.8,2.8,'Krzew liściasty'),_t('Beech',216.5,-146.5,12,8,'Drzewo liściaste')]
DRZ+=[_t('Beech',178.9,-153.0,13,8.5,'Jesion'),_t('Walnut',176.6,-144.5,12.5,8,'Jesion'),_t('Beech',172.2,-133.0,12,8,'Jesion'),_t('Hazel',180.6,-159.6,3.4,3.4,'Krzew liściasty'),_t('Bush',179.6,-155.2,2.8,3.0,'Krzew liściasty')]
