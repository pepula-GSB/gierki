# Dom Pepuli wg zdjęcia od Zapłocia. x: od ściany wspólnej (zach.) na wschód, y: w głąb
import numpy as np, trimesh, dom62 as d
Bp=np.array([4.5,36.5]);ex=np.array([8.4,2.9]);ex/=np.hypot(*ex);ey=np.array([-ex[1],ex[0]])
Wd,Dp,Lx,Ly=8.89,11.54,3.65,1.6; pt,top=1.1,4.15
FP=[Bp+ex*x+ey*y for x,y in [(0,0),(Wd,0),(Wd,Dp),(0,Dp)]]
toW=lambda x,y:Bp+ex*x+ey*y
def build(zr):
    d.G={}; d.FR='PCV_biale'; w,bx,cyl,quad=d.wall,d.bx,d.cyl,d.quad; T='Tynk_bialy';C='Bloczki';zb=-1.2
    # front
    w((Lx,0),(1,0),Wd-Lx,top,pt,[(6.12-Lx,pt+1.3,2.06,1.5,'okno')],T)
    w((Lx-.0,-.0),(1,0),Wd-Lx,pt,zb,[(5.55-Lx,.5,.75,.36,'lufcik')],C)
    # loggia
    w((0,Ly),(1,0),Lx,top-.1,pt,[(1.15,pt+.95,1.5,1.45,'okno'),(2.65,pt+.08,.9,2.32,'balkon')],T)
    w((Lx,Ly),(0,-1),Ly,top,pt,[],T); w((0,0),(0,1),Ly,top,pt,[],T)
    bx('Beton',0,Lx,-.12,Ly,pt-.16,pt); w((0,Ly),(1,0),Lx,pt,zb,[(2.2,.1,.9,.75,'lufcik')],C); w((Lx,Ly),(0,-1),Ly,pt,zb,[],C)
    for x in (.1,1.75): bx('Beton',x,x+.22,-.05,.17,zb,pt-.16)
    for z in (pt+.12,pt+.42,pt+.72,pt+1.02): bx('Deska_biala',.0,Lx,-.07,-.035,z,z+.17)
    for x in (.04,1.25,2.45,Lx-.1): bx('Deska_biala',x,x+.07,-.035,.03,pt,pt+1.2)
    bx('Drewno_ciemne',0,Lx,-.11,.05,pt+1.2,pt+1.25)
    z=zr(.5,.6)
    for i in range(7): bx('Cegla',.35,1.15,.35,.75,z+i*.1,z+.09+i*.1)
    # boki i tył (tył zgadnięty)
    wejscie(w,bx,cyl,quad,zb)
    w((Wd,Dp),(-1,0),Wd,top,zb,[(2.0,pt+1.15,1.5,1.4,'okno'),(6.6,pt+1.15,1.5,1.4,'okno')],'Tynk_143')
    # dach płaski
    x0,x1,y0,y1=0.0,Wd+.45,-.5,Dp+.4
    bx('Drewno_ciemne',x0,x1-.06,y0+.06,y1-.06,top,top+.07); bx('Papa_szara',x0,x1,y0,y1,top+.07,top+.27)
    for i in range(int((y1-y0)/.16)): bx('Drewno_ciemne',x1-.01,x1+.03,y0+i*.16,y0+i*.16+.09,top+.09,top+.2)
    cyl('Metal_brazowy',[x0,y0-.05,top+.06],[x1,y0-.05,top+.06],.06,8)
    cyl('Metal_brazowy',[8.48,-.07,-.1],[8.48,-.07,top-.3],.05,8); cyl('Metal_brazowy',[8.48,-.07,top-.3],[8.48,y0-.03,top+.03],.05,8)
    # komin z daszkiem, maszt
    r=top+.27; bx('Tynk_komin',5.7,7.9,4.6,5.25,r-.05,6.2); bx('Beton',5.0,8.0,4.45,5.4,6.2,6.34); bx('Metal_brazowy',5.0,8.0,4.43,4.46,6.18,6.26)
    for x in (7.1,7.4,7.7): bx('Metal_ciemny',x-.08,x+.08,4.58,4.61,5.92,6.06)
    cyl('Metal',[6.05,4.9,6.3],[6.05,4.9,6.62],.09); cyl('Metal',[6.05,4.9,6.62],[6.05,4.9,6.66],.2)
    cyl('Metal',[3.6,4,r-.05],[3.6,4,9.0],.03,6)
    for z,l in ((8.8,.45),(8.5,.6),(8.2,.35)): cyl('Metal',[3.6-l,4,z],[3.6+l,4,z],.012,5)
    # drobiazgi
    bx('PCV_biale',7.8,8.32,-.24,0,pt+.2,pt+.76); bx('Metal_ciemny',8.0,8.13,-.25,-.23,pt+.46,pt+.54); bx('Metal_ciemny',7.86,7.92,-.2,-.14,zb,pt+.2)
    bx('Metal_ciemny',4.2,4.32,-.16,0,top-.42,top-.2)
    z=zr(9.7,1.2); bx('Kubel',9.35,9.95,1.0,1.6,z+.08,z+1.0); bx('Kubel',9.31,9.99,.95,1.65,z+1.0,z+1.08); cyl('Metal_ciemny',[9.4,1.62,z+.1],[9.9,1.62,z+.1],.1,10)
    # zieleń: świerk, krzaki, gołe gałęzie
    rng=np.random.default_rng(3); spruce(zr,3.85,-7.9,12.5,3.4,rng,bare=.17)
    # sosna
    x,y=2.7,-11.2; z=zr(x,y); d.start('sosna',x,y,z); pr=np.array([x,y,z-.3])
    for k in range(5): nx=np.array([x+.25*np.sin(k*1.3),y+.2*np.cos(k),z+2*(k+1)]); cyl('Deski',pr,nx,.2-.03*k,8); pr=nx
    for k in range(26):
        h=rng.uniform(2.6,10.2); R=2.5*np.sin(np.clip((10.9-h)/8.3,0,1)*np.pi*.62)+.25; q=k*2.4; c=np.array([x+np.cos(q)*R*rng.uniform(.45,.95),y+np.sin(q)*R*rng.uniform(.45,.95),z+h])
        cyl('Deski',[x,y,c[2]-.5],c,.035,5); blobm('Swierk',*c,rng.uniform(.65,1.0),.55,rng)
    d.stop();fence(zr,rng)
    for bxx,by,r_,s_ in [(3.9,-1.3,.55,1.0),(4.8,-1.6,.6,.9),(9.9,-1.0,.6,1.2),(10.9,-.6,.75,1.3)]: d.blob(bxx,by,zr(bxx,by)+.3,r_,s_)
    for bxx,by,hh in [(2.3,-2.1,1.7),(5.9,-1.9,2.0),(8.9,-1.8,1.1)]:
        z=zr(bxx,by);d.start('krzew',bxx,by,z)
        for j in range(9):
            q=rng.uniform(0,6.28);l=rng.uniform(.35,.85);p=np.array([bxx,by,z-.1]);m=p+[np.cos(q)*l*.4,np.sin(q)*l*.4,hh*.5];e=p+[np.cos(q)*l,np.sin(q)*l,hh*rng.uniform(.8,1.05)]
            cyl('Deski',p,m,.022,5);cyl('Deski',m,e,.013,4)
            for u in (.35,.7): b=m+(e-m)*u;cyl('Deski',b,b+[rng.uniform(-.25,.25),rng.uniform(-.25,.25),.3],.008,4)
    d.stop()
    return d.G

def wejscie(w,bx,cyl,quad,zb):
    """ściana od wschodu z wejściem, wg zdjęcia: surowy szary tynk z łatami"""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    from wsp import dziura,hull
    T='Tynk_143';rng=np.random.default_rng(143);D0,D1,DH=8.97,10.0,2.04;O0,O1,OZ=7.82,8.46,2.36
    d.FR='Ramy_braz';d.PAR='Metal_brazowy'
    w((Wd,0),(0,1),Dp,top,zb,[(3.2,pt+.75,.9,1.75,'okno'),(5.2,.45,.7,.36,'lufcik'),((O0+O1)/2,OZ,O1-O0,1.2,'okno1'),((D0+D1)/2,-.02,D1-D0,DH+.02,'wneka0')],T)
    d.FR='PCV_biale';d.PAR='Drewno_ciemne'
    X=Wd-.36
    for Q in (([X,D0,-.02],[Wd-.13,D0,-.02],[Wd-.13,D0,DH],[X,D0,DH]),([Wd-.13,D1,-.02],[X,D1,-.02],[X,D1,DH],[Wd-.13,D1,DH]),([X,D0,DH],[Wd-.13,D0,DH],[Wd-.13,D1,DH],[X,D1,DH])): quad(T,*Q);quad(T,*Q[::-1])
    bx('Beton_stary',X-.02,Wd+.12,D0-.05,D1+.05,-.25,-.005)
    bx('Drzwi_143',X-.06,X,D0,D1,-.01,DH);bx('Drzwi_143b',X,X+.025,D0,D0+.07,0,DH);bx('Drzwi_143b',X,X+.025,D1-.07,D1,0,DH);bx('Drzwi_143b',X,X+.025,D0,D1,DH-.06,DH)
    for a,b in ((.14,.62),(.72,1.25),(1.35,1.9)):
        for y0,y1 in ((D0+.15,(D0+D1)/2-.04),((D0+D1)/2+.04,D1-.15)): bx('Drzwi_143b',X,X+.014,y0,y1,a,b);bx('Drzwi_143',X+.01,X+.02,y0+.05,y1-.05,a+.05,b-.05)
    bx('Metal',X,X+.05,D0+.1,D0+.13,.95,1.15);cyl('Metal',[X+.05,D0+.115,1.06],[X+.05,D0+.23,1.06],.01,6)
    # łaty: szare, jaśniejsze, zacieki, goła ściana na dole
    S=Polygon([(0,-.6),(Dp,-.6),(Dp,top-.02),(0,top-.02)])
    for a,b,c,e in ((2.65,1.75,3.75,3.7),(4.8,.4,5.6,.86),(O0-.06,OZ-.06,O1+.06,OZ+1.22),(D0-.01,-.6,D1+.01,DH+.01)): S=S.difference(Polygon([(a,b),(c,b),(c,e),(a,e)]))
    def pl(x,z,a,b): f=rng.uniform(0,6.28,4);return Polygon([(x+a*np.cos(t)*(1+.16*np.sin(2*t+f[0])+.10*np.sin(5*t+f[1])),z+b*np.sin(t)*(1+.15*np.sin(3*t+f[2])+.09*np.sin(6*t+f[3]))) for t in np.linspace(0,6.28,37)[:-1]]).buffer(0)
    for m,P,k in (('Tynk_143c',[pl(rng.uniform(.3,Dp-.3),rng.uniform(.4,3.8),rng.uniform(.3,.9),rng.uniform(.25,.8)) for _ in range(11)],.01),
                  ('Tynk_143b',[pl(O0+.33,OZ-.55,.42,.75),pl(Dp-.35,1.2,.22,1.1),pl(Dp-.6,3.3,.5,.45),pl(2.1,1.1,.5,.4),pl(6.3,2.9,.5,.6)],.02),
                  ('Tynk_143d',[pl(O0+.45,OZ-.2,.28,.3),pl(D1+.35,.0,.4,.2),pl(7.1,.0,.5,.15),pl(4.0,-.05,.7,.2)],.03)):
        P=unary_union(P).intersection(S).simplify(.025)
        if not P.is_empty: dziura(m,(Wd,0),(0,1),P,k)
    G_=Polygon([(6.55,-.5),(7.72,-.5),(7.74,.82),(7.55,.80),(7.4,.74),(7.1,.72),(6.9,.6),(6.62,.5)]);dziura('Pustak_szary',(Wd,0),(0,1),G_,.034)
    for i in range(6):
        for j in range(4):
            y,z=6.68+j*.27+(i%2)*.06,-.25+i*.16
            if G_.contains(Polygon([(y,z),(y+.24,z),(y+.24,z+.13),(y,z+.13)])): bx('Pustak_szary2',Wd+.03,Wd+.045,y,y+.24,z,z+.13)
    bx('Metal_brazowy',Wd-.1,Wd+.08,O0-.05,O1+.05,OZ-.03,OZ);bx('PCV_biale',Wd,Wd+.025,8.72,8.80,1.30,1.43)
    for a in (O0+.14,): cyl('Doniczka',[Wd-.04,a,OZ],[Wd-.04,a,OZ+.14],.07,12)
    # daszek z blachy falistej
    y0,y1=8.68,10.42;Pn=[(0,2.60),(.35,2.555),(.7,2.47),(1.0,2.34)]
    for (a,za),(b,zb_) in zip(Pn[:-1],Pn[1:]):
        for i in range(22):
            u0,u1=y0+(y1-y0)*i/22,y0+(y1-y0)*(i+1)/22;k0,k1=(.018 if i%2 else 0),(0 if i%2 else .018);A=[[Wd+a,u0,za+k0],[Wd+b,u0,zb_+k0],[Wd+b,u1,zb_+k1],[Wd+a,u1,za+k1]];quad('Blacha_daszek',*A);quad('Blacha_daszek',*[[p[0],p[1],p[2]-.012] for p in A[::-1]])
    for y in (y0+.08,y1-.22):
        cyl('Metal_ciemny',[Wd,y,2.30],[Wd+.92,y,2.30],.014,6);cyl('Metal_ciemny',[Wd,y,2.56],[Wd+.95,y,2.34],.014,6);cyl('Metal_ciemny',[Wd+.02,y,2.30],[Wd+.02,y,2.57],.014,6);cyl('Metal_ciemny',[Wd+.45,y,2.30],[Wd+.45,y,2.5],.01,5)
    # rynna od wschodu i północy
    for a,b in (([Wd+.5,-.5,top+.06],[Wd+.5,Dp+.45,top+.06]),([0,Dp+.45,top+.06],[Wd+.5,Dp+.45,top+.06])): cyl('Metal_brazowy',a,b,.065,8)

def blobm(m,x,y,z,r,sc,rng):
    v=d.ico.vertices;v=v*(1+.22*np.sin(v@rng.normal(0,7,3))+.12*np.sin(v@rng.normal(0,15,3)))[:,None]*np.array([r,r,r*sc]);d.add(m,(v+[x,y,z])[d.ico.faces])
# ogrodzenie od Zapłocia: t = metry wzdłuż płotu (w lewo, czyli na zachód), o = odsunięcie w stronę domu
Gt=np.array([13.1,-12.9]);U=np.array([-.878,-.479]);Nn=np.array([-.479,.878]);L=lambda t,o=0:Gt+U*t+Nn*o
POSTS=[.72,3.95]+[3.95+2.5*i for i in range(1,4)]+[13.2]
SHOULDER=[tuple(L(t,o)) for t,o in ((15,-3.2),(14.5,-1.6),(12,-1.4),(3.5,-1.3),(.9,-.6),(.5,.3),(-.6,.3),(-1.0,-.9),(-2.6,-1.0),(-3.0,.2),(-6.3,.2),(-7.5,-1),(-9,-1.5),(-9,-3.4))]
def obox(m,t0,t1,o0,o1,f0,f1):
    """słupek/deska w układzie płotu; f0,f1: wysokości"""
    p=[[*L(t,o),z] for z in (f0,f1) for o in (o0,o1) for t in (t0,t1)]; h=trimesh.convex.convex_hull(np.array(p)); d.add(m,h.vertices[h.faces])
def fence(zr,rng):
    g=lambda t,o=0:zr(*L(t,o))
    def pickets(m,a,b,h,w=.085,gap=.055,top=.13,rails=(.3,1.0),bot=.06):
        n=int((b-a)/(w+gap)); st=(b-a)/n
        for i in range(n):
            t=a+st*(i+.5); z=g(t); hh=h+rng.uniform(-.035,.03); k=rng.uniform(-.012,.012)
            P=[(t-w/2,z+bot),(t+w/2,z+bot),(t+w/2+k,z+hh-top),(t+k,z+hh),(t-w/2+k,z+hh-top)]
            F=np.array([[*L(u,-.035),v] for u,v in P]+[[*L(u,-.012),v] for u,v in P]); H=trimesh.convex.convex_hull(F); d.add(m,H.vertices[H.faces])
        for r in rails:
            A,B=np.array([*L(a,.02),g(a)+r]),np.array([*L(b,.02),g(b)+r]); d.cyl(m,A,B,.032,6)
    def post(t,w=.26,h=1.5,o=0): z=g(t); obox('Beton',t-w/2,t+w/2,o-.1,o+.1,z-.5,z+h)
    for t in POSTS: post(t,.3 if t<1 else .24,1.62 if t<1 else 1.42)
    for a,b in zip(POSTS[:-1],POSTS[1:]): pickets('Sztachety',a+.16,b-.13,1.32)
    post(-.75,.34,1.66); d.skrzydlo(*L(-.57),g(-.57),U,Nn,1.12);pickets('Sztachety',-.55,.54,1.4,rails=(.35,1.1));d.stop(); z=g(-.5); d.bx('Metal',*np.ravel([[*(L(-.5,-.06)+s*.03)] for s in (-1,1)],'F')[[0,1,2,3]],z+.95,z+1.0)
    # skrzynka na listy
    z=g(1.08); obox('Skrzynka_br',.92,1.24,-.2,-.04,z+.98,z+1.22); obox('Skrzynka_br',.89,1.27,-.23,-.02,z+1.22,z+1.26); obox('Metal_ciemny',.99,1.17,-.205,-.2,z+1.14,z+1.16)
    # jaśniejszy kawałek, słup energetyczny, brama z poziomych desek
    pickets('Sztachety_jasne',-2.4,-.95,1.3); z=g(-2.5,-.35)
    p=np.array([[*L(-2.5+s*w,-.35+q*w*.8),z+h] for h,w in ((-.6,.17),(7.0,.11)) for s in (-1,1) for q in (-1,1)]); H=trimesh.convex.convex_hull(p); d.add('Beton',H.vertices[H.faces])
    for i in range(4): obox('Metal_ciemny',-2.55,-2.45,-.50+.005*i,-.49+.006*i,z+2+i*.9,z+2.25+i*.9)
    [obox('PCV_biale',-2.5+s-.04,-2.5+s+.04,-.39,-.31,z+k,z+k+.1) for s in (-.16,.16) for k in (5.6,6.5)]
    obox('Drewno_ciemne',-2.86,-2.74,-.05,.07,g(-2.8)-.3,g(-2.8)+1.4); post(-6.45,.32,1.5)
    d.skrzydlo(*L(-6.25),g(-6.25),U,Nn,3.3)
    for i in range(7):
        h=.14+i*.165; A,B=g(-2.95),g(-6.2); t0,t1=-6.2,-2.95
        P=np.array([[*L(t,o),(A if t==t1 else B)+h+v+rng.uniform(-.015,.015)] for t in (t0,t1) for o in (-.02,.02) for v in (0,.1)]); H=trimesh.convex.convex_hull(P); d.add('Sztachety_jasne' if i%3==1 else 'Sztachety',H.vertices[H.faces])
    for t in (-3.1,-4.6,-6.05): obox('Sztachety',t-.05,t+.05,.02,.07,g(t)+.08,g(t)+1.26)
    d.stop()
    # kubły przed płotem
    for t,o,m in ((1.75,-1.75,'Kubel_braz'),(.75,-1.5,'Kubel_niebieski')):
        z=g(t,o); p=np.array([[*L(t+s*w,o+q*w*1.1),z+h] for h,w in ((.06,.22),(.95,.28)) for s in (-1,1) for q in (-1,1)]); H=trimesh.convex.convex_hull(p); d.add(m,H.vertices[H.faces]); obox(m,t-.31,t+.31,o-.36,o+.36,z+.95,z+1.03); obox('PCV_biale',t-.13,t+.13,o-.31,o-.29,z+.55,z+.78)
        d.cyl('Metal_ciemny',[*L(t-.25,o+.3),z+.1],[*L(t+.25,o+.3),z+.1],.1,10)
    # zieleń: krzaki za płotem i trawa pod nim
    from dom85 import leaf
    for t,o,h in ((2.6,1.3,2.5),(4.4,1.5,3.1),(6.0,1.2,2.6),(8.3,1.6,2.9),(-2.0,.7,1.5)):
        z=g(t,o); d.start('krzew',*L(t,o),z); b=np.array([*L(t,o),z-.1])
        for j in range(8):
            q=j*.8+rng.uniform(-.3,.3);l=rng.uniform(.5,1.15);e=b+[np.cos(q)*l,np.sin(q)*l,h*rng.uniform(.65,1)]; cyl=d.cyl; cyl('Deski',b,e,.016,4)
            for u in (.3,.5,.7,.88,1.04): leaf(b+(e-b)*u,rng,.42,'Liscie_jasne',17,.1)
    d.stop()
    for t in np.arange(-2.2,13.4,.4):
        if -.7<t<.7: continue
        z=g(t,-.45); b=np.array([*L(t+rng.uniform(-.2,.2),rng.uniform(-.75,-.2)),z])
        for j in range(9):
            q=rng.uniform(0,6.28);l=rng.uniform(.1,.3);w=np.array([-np.sin(q),np.cos(q),0])*.018;tip=b+[np.cos(q)*l,np.sin(q)*l,rng.uniform(.18,.42)]; T=[b-w,b+w,tip]; d.add('Liscie_jasne',T); d.add('Liscie_jasne',T[::-1])

@d.roslina('swierk')
def spruce(zr,x,y,H,R0,rng,m='Swierk',bare=.14):
    z=zr(x,y); d.cyl('Deski',[x,y,z-.3],[x,y,z+H*.95],.014*H,7); K=int(6+H*1.4)
    for k in range(K):
        t=k/(K-1); h=z+H*bare+t*H*(.97-bare); R=R0*(1-t)**.85+.14; n=13; a=rng.uniform(0,6.28)
        for j in range(n):
            q=a+j*2*np.pi/n+rng.uniform(-.2,.2); rr=R*rng.uniform(.7,1.15); v=np.array([np.cos(q),np.sin(q),0]); s=np.array([-v[1],v[0],0])*rr*.32; o=np.array([x,y,h+rng.uniform(-.1,.1)])
            a0,tip,l,w=o+[0,0,.3],o+v*rr-[0,0,.3*rr],o+v*rr*.55+s-[0,0,.12*rr],o+v*rr*.55-s-[0,0,.12*rr]; d.add(m,[a0,w,tip,a0,tip,l, a0,tip,w,a0,l,tip])
