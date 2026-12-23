# Powtarzalne elementy: jeden model, wiele kopii na mapie. Początek modułu przy ziemi, x wzdłuż.
import numpy as np, trimesh, dom62 as d
L_={'Plot_zielony':2.0,'Plot_143':2.6,'Plot_panel':2.5,'Plot_77':2.0,'Plot_86':2.6,'Plot_88':2.0,'Plot_101':2.0,'Zywoplot':2.0}
def hull(m,P): d.add(m,trimesh.convex.convex_hull(np.array(P,float)).triangles)
def _leaf(*a):
    from dom85 import leaf;leaf(*a)
def kubel(m):
    d.bx(m,-.29,.29,-.32,.32,.05,.98);d.bx(m,-.32,.32,-.37,.35,.98,1.06);d.cyl('Metal_ciemny',[-.26,.31,.1],[.26,.31,.1],.1,10)
def lampa():
    H=8.6;d.cyl('Beton_slup2',[0,0,-.6],[0,0,H*.5],.17,12);d.cyl('Beton_slup2',[0,0,H*.5],[0,0,H],.135,12);E=[[0,0,H-.1],[.12,0,H+.7],[.5,0,H+1.2],[1.15,0,H+1.38]]
    for a,b in zip(E[:-1],E[1:]): d.cyl('Metal',a,b,.035,7)
    hull('Trafo_szary',[[1.1+a,b,H+1.36+c] for a,w in ((0,.07),(.3,.15),(.62,.11)) for b in (-w,w) for c in (0,.12)]);hull('Znak_bialy',[[1.1+a,b,H+1.33+c] for a in (.18,.55) for b in (-.09,.09) for c in (0,.03)])
    for h in (2.2,4.1,5.6,7.0,8.1): d.cyl('Metal',[0,0,h],[0,0,h+.05],.175,12)
def slup():
    d.cyl('Deski_ciemne',[0,0,0],[0,0,8.2],.135,9);d.cyl('Deski_ciemne',[-.75,0,7.65],[.75,0,7.65],.05,6)
    for s in (-.2,.2): d.bx('Beton_stary',s-.07,s+.07,-.11,.11,-.6,.95)
    for s in (-.65,-.25,.25,.65): d.cyl('Izolator',[s,0,7.7],[s,0,7.85],.04,6)
    d.bx('Metal_jasny',.13,.32,-.12,.1,3.2,3.55)
def zywoplot():
    rng=np.random.default_rng(5);w=.95;h=1.85;N=4
    S=[[(o*r*w/2*rng.uniform(.95,1.05),f+rng.uniform(-.02,.02)*(f>0)) for o in (-1,1) for f,r in ((-.2,.8),(h*.5,1.),(h*.93,.94),(h,.72))] for _ in range(N)];S.append(S[0])
    for i in range(N): hull('Zywoplot_77',[[2*(i+k)/N+e,y,z] for k,e in ((0,-.02),(1,.02)) for y,z in S[i+k]])
    for _ in range(64):
        o=rng.choice([-1,0,1]);x=rng.uniform(0,2);_leaf([x,o*w*.5,rng.uniform(.1,h*.95)] if o else [x,rng.uniform(-.4,.4)*w,h+.02],rng,.16,'Zywoplot_jasny' if rng.random()<.35 else 'Zywoplot_77',6,.07)
def s77():
    r=.07;d.bx('Slupek_77',-r,r,-r,r,-.5,1.55);d.bx('Slupek_77',-r-.015,r+.015,-r-.015,r+.015,1.55,1.58)
def p77():
    s77();L=2.0;N=15
    for i in range(N): x=.1+(L-.2)*(i+.5)/N;hull('Deski_77',[[x+s,o,f] for s in (-.046,.046) for o in (.06,.082) for f in (.02,1.46)]+[[x+s,o,1.46+f] for s,f in ((-.034,.035),(0,.05),(.034,.035)) for o in (.06,.082)])
    for h in (.35,1.15): d.cyl('Deski_77',[0,.035,h],[L,.035,h],.03,5)
def s86():
    m='Beton_ogr'
    for r,a,b in ((.2,-.6,1.55),(.26,1.55,1.64)): d.bx(m,-r,r,-r,r,a,b)
    hull(m,[[i*.2,j*.2,1.64] for i in (-1,1) for j in (-1,1)]+[[0,0,1.72]])
def p86():
    s86();L=2.6;d.bx('Beton_ogr',0,L,-.11,.11,-.6,.3);N=16
    for k in range(N): t=(k+.5)/N;x=.22+(L-.44)*t;h=1.22+.1*np.sin(np.pi*t);hull('Deski_ogr',[[x+e,j,f] for e in (-.05,.05) for j in (0,.022) for f in (.36,h)]+[[x,j,h+.06] for j in (0,.022)])
    for h in (.5,1.05): d.cyl('Deski_ogr',[0,-.03,h],[L,-.03,h],.028,5)
def s88(): d.bx('Plot_czarny',-.05,.05,-.05,.05,-.5,1.42);hull('Plot_czarny',[[i*.06,j*.06,1.42] for i in (-1,1) for j in (-1,1)]+[[0,0,1.49]])
def p88():
    s88();L=2.0
    for h in (.16,1.08): d.bx('Plot_czarny',0,L,-.015,.015,h-.02,h+.02)
    for x in np.arange(.14,L-.05,.125): d.bx('Plot_czarny',x-.008,x+.008,-.008,.008,.1,1.24)
def s101(): d.bx('Antracyt',-.05,.05,-.05,.05,-.5,1.5)
def p101():
    s101()
    for k in range(9): d.bx('Antracyt',.05,1.95,-.012,.012,.18+k*.145,.28+k*.145)
def woz():
    T='Deski_woz';P=lambda x,y,z:[x,y,z]
    for s in (-1,1):
        for k in range(4): z0,z1=.82+k*.2,.99+k*.2;y0,y1=.55+k*.09,.55+(k+.88)*.09;hull(T if k%2 else T+'2',[[x,s*(y+o),z] for x in (-1.55,1.55) for y,z in ((y0,z0),(y1,z1)) for o in (0,.035)])
        for x in (-1.3,0,1.3): hull('Deski_siwe2',[[x+e,s*(y+o),z] for e in (-.04,.04) for y,z in ((.58,.75),(.97,1.68)) for o in (.03,.08)])
    for x in (-1.55,1.55):
        for k in range(3): hull(T if k%2 else T+'2',[[x+o,s*(.55+k*.09),.82+k*.2+e] for s in (-1,1) for e in (0,.17) for o in (0,.035)])
    d.bx('Deski_siwe2',-1.55,1.55,-.55,.55,.74,.82)
    for x in (-1.0,1.0):
        d.cyl('Rdza',[x,-.85,.36],[x,.85,.36],.04,6);d.bx('Deski_siwe2',x-.07,x+.07,-.5,.5,.4,.74)
        for s in (-1,1): d.cyl('Opona',[x,s*.72,.36],[x,s*.9,.36],.36,18);d.cyl('Rdza',[x,s*.70,.36],[x,s*.92,.36],.17,12)
    d.cyl('Deski_siwe2',[1.5,0,.5],[3.3,0,.28],.05,6);rng=np.random.default_rng(3)
    for _ in range(260): x,y=rng.uniform(-1.45,1.45),rng.uniform(-.6,.6);_leaf([x,y,.95+.35*(1-(x/1.6)**2)*(1-(y/.8)**2)],rng,.35,'Siano' if rng.random()<.6 else 'Siano2',4,.035)
    hull('Siano2',[[x,y,z] for x,y,z in ((-1.5,-.55,.83),(1.5,-.55,.83),(-1.5,.55,.83),(1.5,.55,.83),(-.9,-.3,1.22),(.9,-.3,1.22),(-.9,.3,1.22),(.9,.3,1.22))])
def bela():
    rng=np.random.default_rng(6);d.cyl('Siano2',[-.6,0,.62],[.6,0,.62],.62,22)
    for s in (-1,1):
        for r in (.15,.3,.45): d.cyl('Siano',[s*.6,0,.62],[s*(.605+.004*(3-r*6)),0,.62],r+.02,18)
    for _ in range(170): a=rng.uniform(0,6.28);_leaf([rng.uniform(-.6,.6),.63*np.cos(a),.62+.63*np.sin(a)],rng,.3,'Siano' if rng.random()<.6 else 'Siano2',3,.03)
def gruz():
    rng=np.random.default_rng(9)
    for i in range(85):
        a,r=rng.uniform(0,6.28),rng.uniform(0,1)**.7;x,y=1.5*r*np.cos(a),.95*r*np.sin(a);z=.62*(1-r)**1.1+.02;s=rng.uniform(.10,.24);hull(['Kamien_jasny','Beton_jasny','Cegla_jasna'][int(rng.choice(3,p=[.55,.38,.07]))],np.array([x,y,z])+rng.normal(0,1,(9,3))*[s*.6,s*.6,s*.38])
def slup_beton():
    d.cyl('Beton_slup2',[0,0,-.6],[0,0,4.4],.17,12);d.cyl('Beton_slup2',[0,0,4.4],[0,0,8.6],.135,12);d.cyl('Metal',[-.35,0,8.25],[.35,0,8.25],.03,6)
    for s in (-.3,0,.3): d.cyl('Izolator',[s,0,8.28],[s,0,8.42],.04,6)
    for h in (2.2,4.1,7.0): d.cyl('Metal',[0,0,h],[0,0,h+.05],.175,12)
def brama_kuta():
    m='Plot_czarny';L=2.15;d.bx(m,-.07,.07,-.07,.07,-.5,1.75)
    for a,b in (((.1,.15),(L,.15)),((.1,1.6),(L,1.6)),((.1,.15),(.1,1.6)),((L,.15),(L,1.6)),((.1,.5),(L,.5))): d.cyl(m,[a[0],0,a[1]],[b[0],0,b[1]],.024,6)
    for x in np.arange(.22,L,.13): d.cyl(m,[x,0,.15],[x,0,1.68],.009,4)
    for c in (.62,1.12,1.62):
        for s in (-1,1): d.cyl(m,[c+s*.24,0,.55],[c,0,.95],.009,4);d.cyl(m,[c+s*.24,0,1.35],[c,0,.95],.009,4)
def krzew(a,b,sd,H=3.2,R=1.7):
    rng=np.random.default_rng(sd)
    for j in range(7): t=j*.9+rng.uniform(-.3,.3);d.cyl('Deski',[.12*np.cos(t),.12*np.sin(t),-.2],[np.cos(t)*R*.6,np.sin(t)*R*.6,H*rng.uniform(.5,.8)],.035,5)
    for _ in range(330): t=rng.uniform(0,6.28);u=rng.uniform(-.95,1);k=rng.uniform(.5,1)**.5;s=np.sqrt(1-u*u);_leaf([np.cos(t)*s*R*k,np.sin(t)*s*R*k,H*.55+u*k*H*.45],rng,rng.uniform(.3,.55),a if rng.random()<.6 else b,7,.12)
def _kula(m,c,r,w=0):
    v=d.ico.vertices*np.array(r,float);a=np.radians(w);R=np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]]);d.add(m,(v@R.T+np.array(c,float))[d.ico.faces])
def kura(a,b,ogon=None,s=1.,dziob=False):
    """kura: tułów a, skrzydła i szyja b; dziobie albo stoi"""
    k=lambda *p:[q*s for q in p];_kula(a,k(0,0,.27),k(.17,.11,.12),12);_kula(b,k(-.02,.085,.28),k(.12,.035,.075),14);_kula(b,k(-.02,-.085,.28),k(.12,.035,.075),14)
    hull(ogon or b,[k(-.11,y,z) for y in (-.04,.04) for z in (.26,.36)]+[k(-.30,y,z) for y in (-.015,.015) for z in (.38,.50)]+[k(-.20,0,.50)])
    h=k(.27,0,.14) if dziob else k(.17,0,.47);d.cyl(b,k(.10,0,.31),h,.045*s,8);_kula(b,h,k(.048,.038,.045));e=np.array(h);u=np.array([.5,0,-.85]) if dziob else np.array([1,0,-.1])
    hull('Dziob',[e+u*.035*s+[0,y,z] for y in (-.012*s,.012*s) for z in (-.01*s,.012*s)]+[e+u*.085*s]);n=np.array([-u[2],0,u[0]]);hull('Grzebien',[e+n*q*s+u*p*s+[0,y,0] for q,p in ((.03,-.03),(.03,.035),(.085,-.02),(.08,.02)) for y in (-.007*s,.007*s)]);_kula('Grzebien',e+u*.02*s-n*.05*s,k(.014,.014,.028))
    for y in (-.045,.045):
        d.cyl('Dziob',k(0,y,.18),k(.01,y,.01),.009*s,5)
        for w in (-.035,0,.035): d.cyl('Dziob',k(.01,y,.012),k(.07,y+w,.008),.006*s,4)
def ges(a,b):
    _kula(a,[0,0,.36],[.30,.17,.17],8);hull(a,[[-.22,y,z] for y in (-.08,.08) for z in (.34,.44)]+[[-.42,y,.46] for y in (-.03,.03)])
    for y in (-1,1): _kula(b,[-.04,y*.135,.39],[.23,.045,.11],10)
    P=[[.20,0,.42],[.29,0,.58],[.29,0,.74],[.33,0,.86]]
    for p,q,r in zip(P[:-1],P[1:],(.062,.048,.042)): d.cyl(a,p,q,r,10);_kula(a,q,[r*1.02]*3)
    _kula(a,[.35,0,.87],[.065,.045,.047]);hull('Dziob_ges',[[.39,y,z] for y in (-.025,.025) for z in (.845,.885)]+[[.485,y,.85] for y in (-.014,.014)])
    for y in (-.07,.07): d.cyl('Dziob_ges',[0,y,.22],[.01,y,.02],.014,6);hull('Dziob_ges',[[-.02,y,0],[-.02,y,.02],[.11,y-.05,0],[.11,y+.05,0],[.11,y,.012]])
    for y in (-.036,.036): _kula('Metal_ciemny',[.37,y,.885],[.007]*3)
def s143(): d.bx('Deski_143c',-.05,.05,-.05,.05,-.5,1.86)
def p143():
    s143();L=2.6;N=19;rng=np.random.default_rng(143)
    for i in range(N): x=(i+.5)*L/N;h=1.96+rng.uniform(-.02,.02);hull(['Deski_143','Deski_143b'][int(rng.random()<.35)],[[x+s,o,f] for s in (-.0655,.0655) for o in (.05,.072) for f in (.05,h)])
    for h in (.42,1.05,1.62): d.bx('Deski_143c',0,L,.015,.05,h-.05,h+.05)
    d.bx('Deski_143b',0,L,.0,.095,1.80,1.90)
def spanel(): d.bx('Plot_czarny',-.03,.03,-.03,.03,-.5,1.58)
def ppanel():
    """ogrodzenie panelowe 3D: pionowe druty i przetłoczenia"""
    spanel();L=2.5
    for x in np.arange(.06,L-.02,.0605):
        pr=[(.04,0),(.22,0),(.27,.03),(.32,0),(1.18,0),(1.23,.03),(1.28,0),(1.53,0)]
        for (a,p),(b,q) in zip(pr[:-1],pr[1:]): hull('Plot_czarny',[[x+e,p+o,a] for e in (-.0028,.0028) for o in (-.0028,.0028)]+[[x+e,q+o,b] for e in (-.0028,.0028) for o in (-.0028,.0028)])
    for h,o in ((.2,0),(.27,.033),(.34,0),(.75,0),(1.16,0),(1.23,.033),(1.30,0)): d.bx('Plot_czarny',.03,L-.03,o-.004,o+.004,h-.003,h+.003)
def skrzynia():
    """podwyższona grządka 1,2 x 1,0"""
    for a,b,c,e in ((0,1.2,0,.03),(0,1.2,.97,1.),(0,.03,.03,.97),(1.17,1.2,.03,.97)):
        for k in range(2): d.bx('Deski_skrz' if k else 'Deski_skrzb',a,b,c,e,-.1+k*.25,.14+k*.25)
    d.bx('Ziemia_143',.03,1.17,.03,.97,-.1,.27)
def wiadro(m='Wiadro'):
    n=14;f=lambda r,z,i:[r*np.cos(i*2*np.pi/n),r*np.sin(i*2*np.pi/n),z]
    for i in range(n):
        q=[f(.125,0,i),f(.125,0,i+1),f(.165,.36,i+1),f(.165,.36,i)];d.quad(m,*q);q=[f(.115,.02,i),f(.115,.02,i+1),f(.155,.36,i+1),f(.155,.36,i)];d.quad(m,*q[::-1]);d.quad(m,f(.175,.35,i),f(.175,.35,i+1),f(.155,.365,i+1),f(.155,.365,i));d.quad(m,f(.165,.32,i),f(.165,.32,i+1),f(.175,.35,i+1),f(.175,.35,i));d.add('Woda_wiadro',[f(0,.3,0),f(.15,.3,i),f(.15,.3,i+1)])
def hortensja():
    rng=np.random.default_rng(12)
    for j in range(26):
        a=rng.uniform(0,6.28);r=rng.uniform(.1,.65);h=rng.uniform(.6,1.12);e=np.array([r*np.cos(a),r*np.sin(a),h]);d.cyl('Galazki',[e[0]*.2,e[1]*.2,-.05],e,.007,4);q=rng.uniform(.075,.125);v=d.ico.vertices*(1+.2*np.sin(d.ico.vertices@rng.normal(0,9,3)))[:,None]*[q,q,q*.75];d.add('Kwiat_hort' if rng.random()<.6 else 'Kwiat_hort2',(v+e)[d.ico.faces])
        _leaf(e*[.7,.7,.55],rng,.25,'Liscie_jasne',4,.07)
def opony():
    for k in range(4):
        n=20;c=np.random.default_rng(k).uniform(-.03,.03,2);p=[(.19,.02),(.30,.0),(.33,.05),(.33,.15),(.30,.2),(.19,.18)]
        for i in range(n):
            f=lambda r,z,t:[c[0]+r*np.cos(t*2*np.pi/n),c[1]+r*np.sin(t*2*np.pi/n),k*.2+z]
            for (r0,z0),(r1,z1) in zip(p,p[1:]+p[:1]): d.quad('Opona',f(r0,z0,i),f(r0,z0,i+1),f(r1,z1,i+1),f(r1,z1,i))
def sziel(): d.bx('Zielen_ramka',-.025,.025,-.025,.025,-.5,1.62)
def pziel():
    """niska siatka ogrodowa: druty i zielona siatka z tworzywa"""
    sziel();L=2.0
    for x in np.arange(.1,L,.1): d.bx('Siatka_ogr',x-.0025,x+.0025,-.0025,.0025,.03,1.55)
    for z in np.arange(.05,1.56,.15): d.bx('Siatka_ogr',0,L,-.003,.003,z-.0025,z+.0025)
    for x in np.arange(.05,L,.05): d.bx('Siatka_ogrz',x-.002,x+.002,.012,.016,.02,.55)
    for z in np.arange(.02,.56,.05): d.bx('Siatka_ogrz',0,L,.012,.016,z-.002,z+.002)
def polano(kora='Kora'):
    rng=np.random.default_rng(4);n=10;R=[.1*(1+rng.uniform(-.1,.1)) for _ in range(n)];f=lambda x,i,k=1:[x,R[i%n]*k*np.cos(i*2*np.pi/n),.1+R[i%n]*k*np.sin(i*2*np.pi/n)]
    for i in range(n):
        d.quad(kora,f(0,i),f(1,i),f(1,i+1),f(0,i+1));d.quad(kora,f(0,i+1),f(1,i+1),f(1,i),f(0,i))
        for x,s in ((0,1),(1,-1)): T=[[x,0,.1],f(x,i+1),f(x,i)];d.add('Drewno_ciete',T[::s])
def szczapa(): hull('Drewno_ciete2',[[x,y,z] for x in (0,.4) for y,z in ((-.07,0),(.07,0),(.01,.11))]);hull('Kora',[[x,y,z] for x in (.002,.398) for y,z in ((-.072,-.004),(.072,-.004),(.06,.02),(-.06,.02))])
def blaszak(dach=None):
    """garaż blaszany 3,4 x 5,6: front z bramą uchylną wzdłuż osi x (y=0), tył y=5,6, dach spada do tyłu; dwa obok siebie = garaż podwójny"""
    W,D,HF,HB,O=3.4,5.6,2.42,2.08,'Ocynk';x0,x1,y0,y1=.03,W-.03,.10,D-.06;top=lambda y:HF+(HB-HF)*(y-y0)/(y1-y0);rng=np.random.default_rng(31)
    d.bx('Beton_stary',0,W,0,D,-.9,.03)
    def dwa(m,*q): d.quad(m,*q);d.quad(m,*q[::-1])
    PR=((0,0),(.085,0),(.11,.022),(.175,.022),(.2,0))          # trapez blachy: co 20 cm
    def sciana(L,f,ht,od=0.,zl=.04):
        """pionowa blacha trapezowa; f(s,k) -> (x,y), k – wysunięcie na zewnątrz"""
        n=max(1,round(L/.2));u=L/n/.2
        for i in range(n):
            m=O if (i//5)%2 else O+'_b'
            for (a,k),(b,l) in zip(PR[:-1],PR[1:]):
                a,b=(i*.2+a)*u+od,(i*.2+b)*u+od;p,q=f(a,k),f(b,l);zp=zl if not callable(zl) else zl(a)
                dwa(m,[*p,zp],[*q,zp],[*q,ht(q[1])],[*p,ht(p[1])]);dwa('Ocynk_rdza',*([c[0]+e[0],c[1]+e[1],z] for (c,z) in ((p,.035),(q,.035),(q,.07+.04*abs(np.sin(7*b+L))),(p,.07+.04*abs(np.sin(7*a+L)))) for e in [f.n]))
    class F:
        def __init__(s,g,n): s.g=g;s.n=n
        def __call__(s,a,k): return s.g(a,k)
    sciana(y1-y0,F(lambda s,k:(x0-k+.022,y0+s),(-.006,0)),top);sciana(y1-y0,F(lambda s,k:(x1+k-.022,y0+s),(.006,0)),top);sciana(x1-x0,F(lambda s,k:(x0+s,y1+k),(0,.006)),top)
    # front: wąskie pasy po bokach, nadproże, brama
    B0,B1,BH=.42,W-.42,2.06
    sciana(B0-x0,F(lambda s,k:(x0+s,y0-k),(0,-.006)),top);sciana(x1-B1,F(lambda s,k:(B1+s,y0-k),(0,-.006)),top)
    dwa(O+'_b',[B0,y0-.012,BH],[B1,y0-.012,BH],[B1,y0-.012,HF],[B0,y0-.012,HF])
    for a,b in ((B0-.05,B0+.01),(B1-.01,B1+.05)): d.bx('Ocynk_rama',a,b,y0-.05,y0+.02,.03,BH+.05)
    d.bx('Ocynk_rama',B0-.05,B1+.05,y0-.05,y0+.02,BH,BH+.06)
    d.bx('Metal_ciemny',B0,B1,y0+.02,y0+.05,BH-.02,BH+.02)
    DA,DB,DR=dach or (O,O+'_b','Ocynk_rama');ya,yb=-.12+.1,D;r=lambda y,k:top(y)+.015+k;N=17;u=W/N
    for i in range(N):
        m=DA if (i//5)%2 else DB
        for (a,k),(b,l) in zip(PR[:-1],PR[1:]): a,b=(i+a/.2)*u,(i+b/.2)*u;k,l=k*1.4,l*1.4;dwa(m,[a,ya,r(ya,k)],[b,ya,r(ya,l)],[b,yb,r(yb,l)],[a,yb,r(yb,k)])
    hull(DR,[[x,y,z] for x in (0,W) for y,z in ((ya-.012,r(ya,0)-.09),(ya-.012,r(ya,0)+.04),(ya,r(ya,0)-.09),(ya,r(ya,0)+.04))])
    for x in (0,W-.012): hull(DR,[[x+e,y,r(y,0)+z] for e in (0,.012) for y in (ya,yb) for z in (-.07,.036)])
    for x in (x0,x1):
        for y in (y0,y1): d.bx('Ocynk_rama',x-.028,x+.028,y-.028,y+.028,.03,top(y))
    for _ in range(9):                                            # zacieki rdzy z dachu
        s=rng.uniform(y0+.3,y1-.3);l=rng.uniform(.12,.4);w=rng.uniform(.012,.03)
        for x in (x0-.004,x1+.004): dwa('Ocynk_rdza',[x,s-w,top(s)-l],[x,s+w,top(s)-l],[x,s+w,top(s)-.02],[x,s-w,top(s)-.02])
def blaszak_brama():
    """skrzydło uchylne; początek w osi górnej krawędzi (y=0,08, z=2,06 garażu)"""
    W,y0=3.4,.02;B0,B1,BH=.42,W-.42,2.06
    def dwa(m,*q): d.quad(m,*q);d.quad(m,*q[::-1])
    n=13;h=(BH-.06)/n
    for i in range(n):                                            # skrzydło: poziome przetłoczenia
        z=.05+i*h
        for (a,k),(b,l) in zip(((0,0),(.35,0),(.5,.02),(.85,.02),(1,0))[:-1],((0,0),(.35,0),(.5,.02),(.85,.02),(1,0))[1:]): dwa('Ocynk_brama',[B0+.01,y0-.02-k,z+a*h],[B1-.01,y0-.02-k,z+a*h],[B1-.01,y0-.02-l,z+b*h],[B0+.01,y0-.02-l,z+b*h])
    c=W/2
    for a,b in ((B0+.01,B0+.06),(B1-.06,B1-.01),(c-.025,c+.025)): d.bx('Ocynk_rama',a,b,y0-.052,y0-.02,.04,BH-.01)
    d.bx('Ocynk_rama',B0+.01,B1-.01,y0-.052,y0-.02,.04,.09)
    d.bx('Metal_ciemny',c-.05,c+.05,y0-.066,y0-.05,.90,1.06);d.cyl('Metal_ciemny',[c,y0-.06,1.0],[c,y0-.12,1.0],.011,6);d.cyl('Metal_ciemny',[c-.065,y0-.12,1.0],[c+.065,y0-.12,1.0],.011,6)
    c_=d.G
    for m in c_: c_[m]=[np.asarray(t)-[0,0,BH] for t in c_[m]]
KAT={'Blaszak':blaszak,'Blaszak_czerwony':lambda:blaszak(('Blacha_61','Blacha_61b','Blacha_61b')),'Blaszak_brama':blaszak_brama,'Plot_zielony':pziel,'Plot_zielony_slupek':sziel,'Polano':polano,'Polano_brzoza':lambda:polano('Kora_brzoza'),'Szczapa':szczapa,'Plot_143':p143,'Plot_143_slupek':s143,'Plot_panel':ppanel,'Plot_panel_slupek':spanel,'Skrzynia':skrzynia,'Wiadro':wiadro,'Wiadro_czarne':lambda:wiadro('Opona'),'Hortensja':hortensja,'Opony':opony,'Kura_ruda':lambda:kura('Pioro_rude','Pioro_rude2','Pioro_czarne'),'Kura_ruda_dziobie':lambda:kura('Pioro_rude','Pioro_rude2','Pioro_czarne',1.,True),'Kura_biala':lambda:kura('Pioro_biale','Pioro_biale',None,1.,True),'Kura_szara':lambda:kura('Pioro_szare','Pioro_szare2'),'Kogut':lambda:kura('Pioro_rude2','Pioro_rude','Pioro_czarne',1.35),'Ges_biala':lambda:ges('Pioro_biale','Pioro_biale2'),'Ges_szara':lambda:ges('Pioro_szare2','Pioro_szare'),'Krzew_czerwony':lambda:krzew('Lisc_czerw','Lisc_czerw2',1),'Krzew_zloty':lambda:krzew('Lisc_zloty','Lisc_zloty2',2),'Krzew_bialy':lambda:krzew('Liscie_jasne','Kwiaty_biale',3),'Slup_beton':slup_beton,'Brama_kuta':brama_kuta,'Gruz':gruz,'Woz':woz,'Bela':bela,'Kubel_niebieski':lambda:kubel('Kubel_niebieski'),'Kubel_braz':lambda:kubel('Kubel_braz'),'Kubel_czarny':lambda:kubel('Plot_czarny'),'Kubel_zolty':lambda:kubel('Kubel'),'Slup_lampa':lampa,'Slup_drewniany':slup,'Zywoplot':zywoplot,'Plot_77':p77,'Plot_77_slupek':s77,'Plot_86':p86,'Plot_86_slupek':s86,'Plot_88':p88,'Plot_88_slupek':s88,'Plot_101':p101,'Plot_101_slupek':s101}
_C={}
def bryla(n):
    if n not in _C:
        G0,c=d.G,d._CUR;d.G={};d._CUR=None;KAT[n]();_C[n]={m:np.concatenate(v) for m,v in d.G.items()};d.G=G0;d._CUR=c
    return _C[n]
def postaw(zr,n,x,y,v=(1,0),s=1.,t=1.):
    """kopia modułu n w punkcie (x,y) układu lokalnego, v – kierunek osi x modułu"""
    d.G.setdefault('MODUL',[]).append((n,float(x),float(y),float(zr(float(x),float(y))),float(v[0]),float(v[1]),s,t))
def skrzydlo_z(zr,n,a,b,ile=None,t=1.,bez=()):
    """przęsła modułu n od a do b jako kształt ruchomego skrzydła (po d.skrzydlo)"""
    a,b=np.array(a,float),np.array(b,float);l=np.hypot(*(b-a));v=(b-a)/l;k=ile or max(1,round(l/L_[n]));z=(zr(*a)+zr(*b))/2
    for i in range(k):
        p=a+(b-a)*i/k
        for m,T in bryla(n).items():
            if m in bez: continue
            U=T.reshape(-1,3);s=l/k/L_[n];d.add(m,np.column_stack([p[0]+(U[:,0]*v[0]-U[:,1]*v[1])*s,p[1]+(U[:,0]*v[1]+U[:,1]*v[0])*s,z+U[:,2]*t]))
def ciag(zr,n,P,kon=True,t=1.):
    """przęsła wzdłuż łamanej; na spadku schodkami"""
    for a,b in zip(P[:-1],P[1:]):
        a,b=np.array(a,float),np.array(b,float);l=np.hypot(*(b-a));k=max(1,round(l/L_[n]));v=(b-a)/l
        for i in range(k):
            p,q=a+(b-a)*i/k,a+(b-a)*(i+1)/k;z=(zr(*p)+zr(*q))/2;d.G.setdefault('MODUL',[]).append((n,p[0],p[1],float(z),v[0],v[1],l/k/L_[n],t))
    if kon and n+'_slupek' in KAT: postaw(zr,n+'_slupek',*P[-1],v,1.,t)
def glb_czesci(uzyte):
    """siatki do pliku z modułami"""
    o=[]
    for n in sorted(uzyte): o+=[('Modul_'+n+'|'+m,t) for m,t in d.meshes(0.,{m:[v] for m,v in bryla(n).items()},np.zeros(2),np.array([1.,0.]),np.array([0.,1.]))]
    return o
def podglad(M):
    o={}
    for p in M:
        a=np.radians(-p['r']);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
        for m,T in bryla(p['m'][6:]).items(): o.setdefault(m,[]).append(((T*[p['s'],p['s'],p['t']])@R.T+[p['x'],-p['y'],p['z']]).reshape(-1,3))
    return {m:np.concatenate(v) for m,v in o.items()}
