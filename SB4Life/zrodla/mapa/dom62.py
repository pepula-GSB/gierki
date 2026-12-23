# Dom Bastuli: model wg zdjęć; układ lokalny: x wzdłuż ściany od Zapłocia (zach->wsch), y w głąb działki
import functools
import numpy as np, trimesh, cv2
from shapely.geometry import Polygon, box as sbox
from PIL import Image
Wd,Dp,Ex,Ey=10.98,9.9,5.0,12.33; Hm,He=7.3,6.3
FR=PAR='Drewno_ciemne'
G={}                                   # materiał -> lista (tri Nx3x3)
_CUR=None;_NR=[0]
def start(rodzaj,x,y,z):
    """od teraz wszystko trafia do osobnej rośliny o podstawie (x,y,z); zwraca jej klucz"""
    global _CUR
    _NR[0]+=1;_CUR='@%s~%04d~%.3f~%.3f~%.3f'%(rodzaj,_NR[0],x,y,z);return _CUR
def stop():
    global _CUR
    _CUR=None
def wroc(k):
    global _CUR
    _CUR=k
def roslina(rodzaj):
    """dekorator dla funkcji f(zr,x,y,...): cała roślina w jednym modelu"""
    def dek(f):
        @functools.wraps(f)
        def g(zr,x,y,*a,**k):
            if _CUR: return f(zr,x,y,*a,**k)
            start(rodzaj,x,y,zr(x,y))
            try: return f(zr,x,y,*a,**k)
            finally: stop()
        return g
    return dek
_SK=[0]
def skrzydlo(x,y,z,teraz,inaczej,w,ruch='obrot',zamk=True,srodek=None):
    """od teraz kształty trafiają do ruchomego skrzydła: (x,y,z) zawias, teraz/inaczej – kierunek skrzydła (albo przesunięcie dla 'suw'), w – szerokość, zamk – czy narysowane jest zamknięte"""
    global _CUR
    _SK[0]+=1;_CUR='#%d'%_SK[0];G.setdefault('SKRZ',[]).append(dict(id=_CUR,p=(float(x),float(y),float(z)),teraz=tuple(map(float,teraz)),inaczej=tuple(map(float,inaczej)),w=float(w),ruch=ruch,zamk=zamk))
def brama_modul(n,x,y,z,teraz,inaczej,w,ruch='obrot',zamk=True,s=1.,t=1.):
    """ruchome skrzydło z gotowego modułu"""
    G.setdefault('SKRZ',[]).append(dict(mod=n,p=(float(x),float(y),float(z)),teraz=tuple(map(float,teraz)),inaczej=tuple(map(float,inaczej)),w=float(w),ruch=ruch,zamk=zamk,s=s,t=t))
def add(mat,t): G.setdefault(mat+(_CUR or ''),[]).append(np.asarray(t,float).reshape(-1,3,3))
import os as _os
_PM=np.load(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'siatka_model.npz'))
def siatka_brama(a,b,c,d): add('Siatka',[a,b,c,a,c,d])      # skrzydło bramy zostaje częścią budynku
def quad(mat,a,b,c,d):
    if mat=='Siatka': add('PLOT',[a,b,c,a,c,d]);return          # segment płotu: osobny moduł, patrz ploty.py
    add(mat,[a,b,c,a,c,d])
def bx(mat,x0,x1,y0,y1,z0,z1):
    m=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]]); add(mat,m.vertices[m.faces])
def cyl(mat,p,q,r,s=10):
    m=trimesh.creation.cylinder(radius=r,segment=[p,q],sections=s); add(mat,m.vertices[m.faces])
def wall(o,d,L,H,z0,op,mat='Tynk_dom',prof=None):
    """ściana od punktu o w kierunku d (na zewnątrz po prawej), op: (środek, dół, szer, wys, rodzaj)"""
    o=np.array([*o,0.]);d=np.array([*d,0.]);n=np.array([d[1],-d[0],0]);up=np.array([0,0,1.])
    P=lambda s,z,k=0:o+d*s+up*z+n*k
    shp=Polygon(prof) if prof else sbox(0,z0,L,H)
    for c,b,w,h,k in op: shp=shp.difference(sbox(c-w/2,b,c+w/2,b+h))
    v,f=trimesh.creation.triangulate_polygon(shp,engine='earcut')
    t=np.array([[P(*v[i]) for i in q] for q in f]); 
    cr=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])@n; t[cr<0]=t[cr<0][:,::-1]; add(mat,t)
    def slab(mt,s0,s1,b0,b1,k0,k1):
        c=[P(s,z,k) for k in (k0,k1) for z in (b0,b1) for s in (s0,s1)]
        hull=trimesh.convex.convex_hull(np.array(c)); add(mt,hull.vertices[hull.faces])
    R=.14
    for c,b,w,h,k in op:
        a0,a1,b1=c-w/2,c+w/2,b+h
        quad(mat,P(a0,b),P(a0,b,-R),P(a0,b1,-R),P(a0,b1)); quad(mat,P(a1,b,-R),P(a1,b),P(a1,b1),P(a1,b1,-R))
        quad(mat,P(a0,b1),P(a0,b1,-R),P(a1,b1,-R),P(a1,b1)); quad(mat,P(a0,b,-R),P(a0,b),P(a1,b),P(a1,b,-R))
        fr=.07 if k!='lufcik' else .05; i,j=-R-.02,-R+.05
        if k=='drzwi':
            slab(FR,a0,a1,b,b1,-R-.03,-R+.02)
            for q in (.2,.55): slab('Drewno',a0+.15,a1-.15,b+h*q,b+h*(q+.27),-R+.015,-R+.035)
            slab('Metal',a1-.16,a1-.1,b+.95,b+1.12,-R+.02,-R+.07); continue
        if k=='wneka0': continue
        if k=='otwor': quad('Czern',P(a0,b,-R),P(a1,b,-R),P(a1,b1,-R),P(a0,b1,-R)); continue
        if k=='wneka':
            D=-1.3; quad('Drewno_ciemne',P(a0,b,D),P(a1,b,D),P(a1,b1,D),P(a0,b1,D)); quad(mat,P(a0,b),P(a0,b,D),P(a0,b1,D),P(a0,b1)); quad(mat,P(a1,b,D),P(a1,b),P(a1,b1),P(a1,b1,D)); quad('Drewno_ciemne',P(a0,b1),P(a0,b1,D),P(a1,b1,D),P(a1,b1)); quad('Beton',P(a0,b,D),P(a0,b),P(a1,b),P(a1,b,D)); slab('Szyba',a0+.5,a1-.5,b+.05,b1-.1,D,D+.03); continue
        quad('Szyba',P(a0,b,-R),P(a1,b,-R),P(a1,b1,-R),P(a0,b1,-R))
        for s0,s1,t0,t1 in [(a0,a0+fr,b,b1),(a1-fr,a1,b,b1),(a0,a1,b,b+fr),(a0,a1,b1-fr,b1)]: slab(FR,s0,s1,t0,t1,i,j)
        if k=='okno1': slab(PAR,a0-.06,a1+.06,b-.05,b,-R,.07)
        if k=='okienko': slab(mat,a0-.07,a1+.07,b-.06,b,-R,.05)
        if k=='okno':
            m=a0+w*.47; slab(FR,m-.05,m+.05,b,b1,i,j+.01)
            slab(PAR,a0-.06,a1+.06,b-.05,b,-R,.07)      # parapet
            [slab('Firanka',q0,q1,b+fr,b1-fr,-R-.0005,-R+.004) for q0,q1 in ((a0+fr,a0+fr+w*.13),(a1-fr-w*.13,a1-fr))]
        if k=='balkon': slab(FR,a0,a1,b+.75,b+.83,i,j)
# --- ściany
O=1.18;h1,h2,ha=(1.7,1.38),(4.5,1.38),(6.72,.36)
col=lambda c,w=O:[(c,h1[0],w,h1[1],'okno'),(c,h2[0],w,h2[1],'okno')]
att=lambda c:[(c,ha[0],1.25,ha[1],'lufcik')]
zb=-.8
wall((0,0),(1,0),Wd,Hm,zb,col(2.87)+col(8.0)+att(2.87)+att(8.0))                       # Zapłocie
wall((Wd,0),(0,1),Dp,Hm,zb,col(7.95,1.25)+att(7.95)+att(1.95))                          # Grawerska
wall((Wd,Dp),(-1,0),Wd-Ex,Hm,zb,[(5.4,3.35,.85,2.15,'balkon'),(3.1,1.75,.7,1.25,'okno1')],'Tynk_dom_zac')   # podwórko wg zdjęcia
wall((Ex,Dp),(-1,0),Ex,Hm,He-.1,[])
wall((Ex,Dp),(0,1),Ey-Dp,He,zb,[(.75,.3,.95,2.1,'drzwi')])
wall((Ex,Ey),(-1,0),Ex,He,zb,[(1.9,4.3,.95,1.45,'okno'),(.75,1.55,.85,1.35,'okno1'),(2.1,2.1,.35,.5,'okno1'),(3.5,.35,.95,2.1,'drzwi')])
wall((0,Ey),(0,-1),Ey-Dp,He,zb,[])
W_=lambda y,b,w,h,k:(Dp-y,b,w,h,k)
wall((0,Dp),(0,-1),Dp,.5,zb,[W_(4.15,-.22,.8,.56,'lufcik'),W_(2.2,-.22,.7,.48,'lufcik')],'Cokol')
wall((-.04,Dp),(0,-1),Dp,Hm,.5,[W_(2.0,4.85,.5,1.0,'okienko'),W_(3.5,4.45,1.0,1.5,'okno'),W_(6.23,1.87,.42,1.18,'okienko')],'Eternit')
bx('Metal_brazowy',-.07,.06,-.04,.1,.45,Hm);bx('Metal_brazowy',-.06,.02,Dp-.05,Dp+.03,.45,Hm);bx('Metal_brazowy',-.06,.0,0,Dp,.44,.5)
# --- cokół
k=.035
for x0,x1,y0,y1 in [(-k,Wd+k,-k,.02),(Wd-.02,Wd+k,-k,Dp+k),(Ex,5.82+.0,Dp-.02,Dp+k),(7.3,Wd+k,Dp-.02,Dp+k),(Ex-.02,Ex+k,Dp,Ey+k),(-k,Ex+k,Ey-.02,Ey+k),(-k,.02,Dp,Ey+k)]: bx('Cokol',x0,x1,y0,y1,zb,.5)
# --- dach kopertowy
ov=.65;x0,x1,y0,y1=-ov,Wd+ov,-ov,Dp+ov;hs=(y1-y0)/2;rise=hs*np.tan(np.radians(17));ze,zf=Hm+.02,Hm+.2
r0,r1=[x0+hs,(y0+y1)/2,zf+rise],[x1-hs,(y0+y1)/2,zf+rise]
a,b,c,d=[x0,y0,zf],[x1,y0,zf],[x1,y1,zf],[x0,y1,zf]
quad('Dach_dom',a,b,r1,r0);quad('Dach_dom',c,d,r0,r1);add('Dach_dom',[b,c,r1]);add('Dach_dom',[d,a,r0])
for p,q in [(a,b),(b,c),(c,d),(d,a)]: quad('Drewno_ciemne',[*p[:2],ze-.04],[*q[:2],ze-.04],q,p)
quad('Drewno_ciemne',[x0,y1,ze-.04],[x1,y1,ze-.04],[x1,y0,ze-.04],[x0,y0,ze-.04])
for p,q in [(r0,r1),(a,r0),(d,r0),(b,r1),(c,r1)]: cyl('Dach_dom',p,q,.07,6)
for p,q in [((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))]:
    cyl('Metal_brazowy',[*p,zf-.07],[*q,zf-.07],.075,8)
for px,py in [(-.13,.3),(-.13,Dp-.2)]:
    cyl('Metal_brazowy',[px,py,-.1],[px,py,Hm-.35],.05,8);cyl('Metal_brazowy',[px,py,Hm-.35],[px+np.sign(px-1)*.5,py,zf-.1],.05,8)
bx('Drewno_ciemne',-.35,Ex+.35,Dp+.005,Ey+.35,He,He+.2);bx('Papa',-.33,Ex+.33,Dp+.005,Ey+.33,He+.2,He+.24)
# --- kominy, antena, talerz
bx('Cegla',5.65,6.6,4.65,5.3,zf+.9,10.1);bx('Beton',5.58,6.67,4.58,5.37,10.1,10.2)
cyl('Metal',[1.15,4.4,8],[1.15,4.4,9.55],.09);cyl('Metal',[1.6,4.4,8],[1.6,4.4,10.0],.11);cyl('Metal',[1.6,4.4,9.95],[1.6,4.4,10.12],.17)
cyl('Metal',[5.35,4.95,8.6],[5.35,4.95,12.6],.025,6)
for z,l in [(12.3,.5),(12.0,.65),(11.7,.8)]: cyl('Metal',[5.35-l,4.95,z],[5.35+l,4.95,z],.012,5)
dc=np.array([.95,-.42,2.35]);nd=np.array([-.35,-.85,.38]);nd/=np.linalg.norm(nd)
e1=np.cross(nd,[0,0,1]);e1/=np.linalg.norm(e1);e2=np.cross(e1,nd)
rg=lambda r,i,h:dc+nd*(h)+(e1*np.cos(i*np.pi/10)+e2*np.sin(i*np.pi/10))*r
for i in range(20):
    for (ra,ha_),(rb,hb) in [((0,-.07),(.22,-.05)),((.22,-.05),(.42,.03))]:
        q=[rg(ra,i,ha_),rg(rb,i,hb),rg(rb,i+1,hb),rg(ra,i+1,ha_)];quad('Talerz',*q);quad('Talerz',*q[::-1])
cyl('Metal',dc-nd*.06,[.95,0,2.2],.025,6);cyl('Metal',dc-e2*.38,dc+nd*.42,.012,5);bx('Metal',*np.ravel(np.column_stack([dc+nd*.42-.04,dc+nd*.42+.04])))
# --- balkon i wejście
bx('Beton',Ex,8.3,Dp,12.45,3.12,3.3);bx('Metal_brazowy',8.16,8.26,12.3,12.4,-.5,3.12)
for p,q in [((8.25,Dp+.05),(8.25,12.4)),((Ex+.05,12.4),(8.25,12.4))]:
    for z in (3.42,4.3): cyl('Rdza',[*p,z],[*q,z],.025,6)
    n=int(np.hypot(q[0]-p[0],q[1]-p[1])/.13)
    for i in range(n+1):
        t=i/n; s=[p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t]; cyl('Rdza',[*s,3.3],[*s,4.3],.01,4)
bx('Drewno',8.3,8.48,10.3,12.1,4.05,4.22)
bx('Beton',Ex,8.5,Dp,12.6,-.7,.12);bx('Beton',6.0,7.6,Dp,11.1,.12,.3)
bx('Metal_ciemny',Wd,Wd+.06,9.45,9.7,3.2,3.4);bx('Metal_ciemny',Wd-.5,Wd-.15,Dp,Dp+.05,3.2,3.42);bx('Skrzynka_gaz',Wd,Wd+.35,5.9,7.0,1.0,1.6);bx('Metal_ciemny',Wd+.35,Wd+.36,6.1,6.8,1.1,1.45);bx('Cokol',Wd,Wd+.4,5.85,7.05,1.6,1.66)          # tabliczka bez numeru
# --- zieleń pod ścianami
rng=np.random.default_rng(4);ico=trimesh.creation.icosphere(subdivisions=2)
def blob(x,y,z,r,s):
    n=not _CUR
    if n: start('krzak',x,y,z-r*.5)
    v=ico.vertices*(1+.16*np.sin(ico.vertices@rng.normal(0,5,3))+.08*np.sin(ico.vertices@rng.normal(0,11,3)))[:,None]*np.array([r,r*.8,r*s]);add('Liscie_dom',(v+[x,y,z])[ico.faces])
    if n: stop()
for x in np.arange(-.2,Wd+.4,.62):
    r=rng.uniform(.5,.72);blob(x,-1.5+rng.uniform(-.2,.2),.45,r*1.1,1.45)
start('krzak',5.4,-.1,1.1)
for z in (1.5,1.9,2.3): blob(5.4+rng.uniform(-.1,.1),-.1,z,.42-.1*z/1.5,1.1)
stop()
for y in np.arange(.3,4.4,.75): blob(Wd+1.0+rng.uniform(-.2,.2),y,.45,rng.uniform(.6,.95),1.5)
# --- podwórko: płot, brama, deski
GATE=[(-6.5,-12.6),(-1.2,-10.8)]
LINES=[[(-1.2,-10.8),(5,-7.2),(12.6,-4.4),(13.6,2),(14.0,8.4)],[(14.0,13.3),(14.1,21)],[(-6.5,-12.6),(-6.9,-5)]]
YARD=[[(-6.5,-20.5),(-1.3,-19),(-1.2,-9),(-.6,-3),(-.5,13),(-1,17.5),(-6.8,17.5),(-6.6,0)],[(19.6,8.5),(19.6,13.2),(13.2,13.2),(10.4,13.4),(9.8,14.6),(5.6,14.8),(4.9,19.5),(.6,19.5),(-1,17),(-1,12.4),(5,12.4),(5,10),(11,10),(11.1,8.5)]]
def site(zr):
    H=1.45
    def post(x,y,h=H,r=.03): z=zr(x,y);cyl('Metal_ciemny',[x,y,z-.4],[x,y,z+h],r,6)
    def panel(p,q,h0=.0,h1=H,br=0):
        a,b=np.array(p),np.array(q);za,zb_=zr(*a),zr(*b)
        if not br: quad('Siatka',[*a,za+h0],[*b,zb_+h0],[*b,zb_+h1],[*a,za+h1]);return
        siatka_brama([*a,za+h0],[*b,zb_+h0],[*b,zb_+h1-.03],[*a,za+h1-.03])
        for h in (h0,h1-.03): cyl('Metal_ciemny',[*a,za+h],[*b,zb_+h],.008,4)
    for l in LINES:
        for a,b in zip(l[:-1],l[1:]):
            a,b=np.array(a,float),np.array(b,float);n=max(1,round(np.hypot(*(b-a))/2.9));P=[a+(b-a)*i/n for i in range(n+1)]
            for p,q in zip(P[:-1],P[1:]): panel(p,q)
    for (x,y),s in zip(GATE,(-1,1)):           # otwarte skrzydła bramy
        post(x,y,1.75,.05); q=(x+s*.15,y+2.55); z=min(zr(x,y),zr(*q));_o=[g for g in GATE if g!=(x,y)][0];skrzydlo(x,y,zr(x,y),(s*.15,2.55),(_o[0]-x,_o[1]-y),2.6,zamk=False)
        for h in (.12,1.5): cyl('Metal_ciemny',[x,y,zr(x,y)+h],[*q,zr(*q)+h],.022,6)
        for t in (0,.5,1): xx,yy=x+(q[0]-x)*t,y+(q[1]-y)*t;cyl('Metal_ciemny',[xx,yy,zr(xx,yy)+.1],[xx,yy,zr(xx,yy)+1.52],.02,6)
        panel((x,y),q,.12,1.5,1);stop()
    rg_=np.random.default_rng(11)
    z=zr(1.8,-4.6)-.03                          # stos desek
    for lv in range(9):
        for j in range(6):
            o=rg_.uniform(-.22,.22);ln=3.1-.12*lv;bx('Deski',.2+o,.2+ln+o,-5.2+j*.2,-5.02+j*.2+rg_.uniform(-.02,.01),z+.1+lv*.095,z+.175+lv*.095)
    for x in (.6,1.7,2.8): bx('Deski',x,x+.1,-5.25,-4.0,z-.1,z+.1)
    z=zr(4.4,-4.6)-.03                          # palety
    for lv in range(5):
        b=z+lv*.15;dx=rg_.uniform(-.05,.05)
        for j in range(7): bx('Deski',3.8+dx,5.0+dx,-5.1+j*.117,-5.02+j*.117,b+.12,b+.142)
        for j in (0,.36,.72): bx('Deski',3.8+dx,5.0+dx,-5.1+j,-5.0+j,b,b+.025)
        for xx in (0,.53,1.06):
            for j in (0,.36,.72): bx('Deski',3.8+dx+xx,3.94+dx+xx,-5.1+j,-5.0+j,b+.02,b+.12)
G62=G
toW=lambda x,y:Bp+ex*x+ey*y
# --- świat
Bp=np.array([-21.7,3.8]);ex=np.array([10.1,4.3]);ex/=np.hypot(*ex);ey=np.array([-ex[1],ex[0]])
def world(g0,G=None,Bp=Bp,ex=ex,ey=ey):
    G=G or G62
    return {m:np.concatenate(t)@np.array([[ex[0],ex[1],0],[ey[0],ey[1],0],[0,0,1]])+[*Bp,g0] for m,t in G.items()}
FP=[Bp+ex*x+ey*y for x,y in [(0,0),(Wd,0),(Wd,Dp),(Ex,Dp),(Ex,Ey),(0,Ey)]]
# --- tekstury
def noise(n,seed,octs=((4,1),(8,.6),(16,.4),(64,.25),(256,.25))):
    r=np.random.default_rng(seed);a=np.zeros((n,n),np.float32)
    for o,w in octs:
        t=r.normal(0,1,(o,o)).astype(np.float32);t=np.pad(t,2,mode='wrap');s=n//o;a+=w*cv2.resize(t,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)[2*s:2*s+n,2*s:2*s+n]
    return a/a.std()
def img(a): return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
mort_=lambda x,y:(((x*8+(np.floor(y*26)%2)*.5)%1)<.045)|(((y*26)%1)<.13)
import functools,io
@functools.lru_cache(1)
def tex():
    T=tex_raw()
    for k,(im,sc) in list(T.items()):
        if im.mode!='RGBA': b=io.BytesIO();im.convert('RGB').save(b,'JPEG',quality=86,subsampling=0);b.seek(0);j=Image.open(b);j.load();T[k]=(j,sc)
    return T
def tex_raw():
    n=1024;T={}
    c=np.array([226,187,136.]);a=noise(n,1);f=np.random.default_rng(2).normal(0,1,(n,n));T['Tynk_dom']=(img(c*(1+.011*a+.02*f)[...,None]),4.)
    mo_=np.clip(noise(n,51,((4,1),(8,.9),(32,.8),(128,.7),(256,.5)))-.35,0,1.6)[...,None];T['Tynk_dom_zac']=(img(c*(1+.011*a+.02*f)[...,None]*(1-mo_*np.array([.27,.29,.32]))),4.)
    y,x=np.mgrid[:n,:n]/n;b=noise(n,3);wave=.5+.5*np.cos(x*2*np.pi*10);row=(y*6)%1
    T['Dach_dom']=(img(np.array([142,62,48.])*((.78+.3*wave)*(1-.35*np.exp(-((row)/.05)**2))*(1+.05*b))[...,None]),2.)
    r=np.floor(y*16);u=(x*8+(r%2)*.5)%1;v=(y*16)%1;mort=(u<.04)|(v<.1);tone=np.random.default_rng(5).normal(1,.1,(16,9));q=tone[r.astype(int),np.floor((x*8+(r%2)*.5)%8).astype(int)]
    T['Cegla']=(img(np.where(mort[...,None],np.array([170,160,150.]),np.array([158,84,58.])*q[...,None])*(1+.03*b)[...,None]),2.)
    e=1024;Y,X=np.mgrid[:e,:e]/e;p_,q_=(X*5+Y*5),(X*5-Y*5);u,v=p_%1,q_%1;edge=np.minimum(u,v);t2=np.random.default_rng(9).normal(1,.045,(16,16));tn=t2[(np.floor(p_).astype(int))%10,(np.floor(q_).astype(int))%5]
    T['Eternit']=(img(np.array([139,143,138.])*(tn*(1-.42*np.exp(-(edge/.035)**2))*(1-.10*v)*(1+.03*b))[...,None]),2.)
    w=noise(n,12,((256,1),(512,.5)));w=cv2.GaussianBlur(w,(61,1),0);w/=w.std();T['Deski']=(img(np.array([168,134,94.])*(1+.09*w+.05*b)[...,None]),1.)
    m=256;Y,X=np.mgrid[:m,:m]/m;g=np.minimum(np.minimum((X*4+Y*4)%1,1-(X*4+Y*4)%1),np.minimum((X*4-Y*4)%1,1-(X*4-Y*4)%1));rg=np.zeros((m,m,4),np.uint8);rg[...,:3]=105;rg[...,3]=np.where(g<.045,255,0);T['Siatka_zielona']=(Image.fromarray(np.dstack([np.full((m,m),40,np.uint8),np.full((m,m),120,np.uint8),np.full((m,m),75,np.uint8),np.where(g<.07,255,0).astype(np.uint8)]),'RGBA'),.16);k_=_PM['kafel'];T['Siatka']=(Image.fromarray(np.dstack([np.full(k_.shape,v_,np.uint8) for v_ in (17,17,18)]+[k_]),'RGBA'),.2)
    st=cv2.GaussianBlur(np.random.default_rng(21).normal(0,1,(n,n)).astype(np.float32),(0,0),sigmaX=6,sigmaY=90);st/=st.std()
    T['Tynk_bialy']=(img(np.array([232,231,225.])*(1+.008*a-.009*np.maximum(st,0)+.014*f)[...,None]),4.)
    rust=np.clip(st-1,0,2)[...,None];T['Tynk_komin']=(img(np.array([226,222,212.])*(1+.02*a)[...,None]*(1-rust*np.array([.1,.24,.36]))),2.)
    r_=np.floor(y*8);u=(x*4+(r_%2)*.5)%1;v=(y*8)%1;mo=(u<.025)|(v<.06);to=np.random.default_rng(6).normal(1,.06,(8,5));qq=to[r_.astype(int),np.floor(u*0+(x*4+(r_%2)*.5)%4).astype(int)]
    cr=noise(n,31,((8,1),(16,.8),(32,.5),(128,.5)));T['Tynk_szary']=(img(np.array([176,172,160.])*(1+.026*cr-.02*np.maximum(st,0)+.02*f)[...,None]),4.)
    yy=(y*6)%1;xx=x*8;T['Dachowka']=(img(np.array([88,68,60.])*((.82+.28*np.abs(np.sin(xx*np.pi)))*(1-.45*np.exp(-(yy/.06)**2))*(1+.05*b))[...,None]),2.)
    br=np.zeros((512,512),np.uint8);R_=np.random.default_rng(14)
    for _ in range(70): cx,cy,l=R_.integers(0,512),R_.integers(0,512),int(R_.integers(8,60));cv2.ellipse(br,(int(cx),int(cy)),(l,int(R_.integers(2,6))),0,0,360,255,-1)
    br=cv2.GaussianBlur(br,(0,0),1.2)[...,None]/255.;T['Brzoza']=(img(np.array([226,222,212.])*(1-br)+np.array([52,46,42.])*br),1.)
    w2=noise(n,41,((256,1),(512,.6)));w2=cv2.GaussianBlur(w2,(1,61),0);w2/=w2.std();T['Sztachety']=(img(np.array([84,62,48.])*(1+.14*w2)[...,None]),.8);T['Deski_szare']=(img(np.array([96,84,74.])*(1+.14*w2)[...,None]),.8);T['Deski_ciemne']=(img(np.array([58,44,35.])*(1+.14*w2)[...,None]),.8);T['Sztachety_jasne']=(img(np.array([146,126,102.])*(1+.14*w2)[...,None]),.8)
    ma=noise(n,33,((256,1),(512,.6)));ma=cv2.GaussianBlur(ma,(1,81),0);ma/=ma.std();T['Mata']=(img(np.array([104,82,60.])*(1+.16*ma)[...,None]),1.5)
    T['Tynk_krem']=(img(np.array([236,231,216.])*(1+.006*a-.004*np.maximum(st,0)+.012*f)[...,None]),4.)
    yy=(y*6)%1;T['Dachowka_cz']=(img(np.array([196,96,68.])*((.84+.26*np.abs(np.sin(x*8*np.pi)))*(1-.42*np.exp(-(yy/.06)**2))*(1+.04*b))[...,None]),2.)
    ks=np.random.default_rng(61).normal(1,.16,(14,7));rw=np.floor(y*14);ux=(x*7+(rw%2)*.5);mk=((ux%1)<.06)|(((y*14)%1)<.13);T['Kamien']=(img(np.where(mk[...,None],np.array([150,136,118.]),np.array([158,124,92.])*ks[rw.astype(int),np.floor(ux%7).astype(int)][...,None])*(1+.05*b)[...,None]),1.4)
    T['Cegla_plot']=(img(np.where(mort_(x,y)[...,None],np.array([186,172,158.]),np.array([168,82,62.])*(1+.07*b)[...,None])),2.)
    for nm_,cl_ in (('Tynk_brzosk',(206,160,108)),('Tynk_kremowy2',(224,206,164))): T[nm_]=(img(np.array(cl_,float)*(1+.008*a-.005*np.maximum(st,0)+.014*f)[...,None]),4.)
    for nm_,cl_ in (('Dachowka_grafit',(66,64,68)),('Dachowka_ciemny_braz',(72,54,48))): T[nm_]=(img(np.array(cl_,float)*((.8+.4*np.abs(np.sin(x*8*np.pi)))*(1-.45*np.exp(-(((y*6)%1)/.06)**2))*(1+.05*b))[...,None]),2.)
    for nm_,cl_ in (('Tynk_popiel',(203,203,198)),('Tynk_cokol',(176,181,184)),('Tynk_roz',(178,148,128))): T[nm_]=(img(np.array(cl_,float)*(1+.012*a-.012*np.maximum(st,0)+.014*f)[...,None]),4.)
    T['Bloczki']=(img(np.array([122,126,122.])*(np.where(mo,.66,qq)*(1+.05*b))[...,None]),2.)
    T['Liscie_dom']=(img(np.array([72,104,40.])*(1+.2*noise(n,8,((32,1),(64,1),(128,1))))[...,None]),2.)
    return T
COL={'Tynk_58':(.50,.485,.455),'Tynk_58b':(.40,.39,.375),'Tynk_58c':(.565,.56,.54),'Drzwi_58':(.155,.10,.085),'Deski_58':(.285,.145,.095),'Deski_58b':(.225,.115,.08),'Drewno_58':(.50,.335,.20),'Podbitka_58':(.42,.29,.18),'Dach_58':(.265,.26,.255),'Dach_58b':(.225,.22,.22),'Szyba_mleczna':(.62,.62,.58),'Skrzynka_jasna':(.72,.72,.70),'Kamien_58':(.52,.49,.43),'Kamien_58b':(.40,.375,.34),'Kamien_spoina':(.46,.44,.41),'Tynk_2':(.79,.78,.765),'Tynk_2b':(.68,.675,.665),'Cokol_2':(.47,.49,.53),'Dach_2':(.215,.20,.205),'Dach_2b':(.18,.17,.175),'Czarny_2':(.085,.08,.085),'Roleta_2':(.86,.86,.85),'Brama_2':(.89,.89,.88),'Drzwi_2':(.72,.73,.74),'Komin_2':(.25,.235,.23),'Grafit_jasny':(.47,.47,.48),'Daszek_2':(.62,.565,.50),'Daszek_2b':(.42,.27,.19),'Zolta_skrz':(.86,.66,.10),'Ziemia_kopiec':(.36,.28,.19),'Tynk_118':(.71,.715,.70),'Tynk_niebb':(.62,.70,.80),'Deski_118':(.60,.28,.13),'Dach_118':(.50,.25,.17),'Dach_118b':(.43,.215,.15),'Szklarnia':(.70,.76,.74),'Brama_43':(.36,.60,.40),'Kostka_szara2':(.5,.5,.5),'Guma':(.10,.10,.105),'Felga':(.36,.36,.37),'Felga_rdza':(.30,.17,.11),'Tynk_79':(.86,.545,.315),'Okno_79':(.38,.18,.09),'Cokol_79':(.31,.15,.11),'Dach_79':(.46,.335,.28),'Dach_79b':(.405,.29,.24),'Obrobka_79':(.19,.125,.095),'Drewno_79':(.30,.155,.085),'Dach_red79':(.50,.17,.15),'Dach_red79b':(.43,.14,.125),'Komin_79':(.24,.185,.165),'Kostka_szara':(.52,.51,.50),'Zywoplot_79':(.28,.46,.10),'Zielony_slup':(.07,.30,.17),'Piasek_zolty':(.70,.57,.37),'Tynk_13':(.70,.73,.47),'Cokol_13':(.30,.15,.12),'Dach_13':(.43,.21,.17),'Dach_13b':(.375,.185,.15),'Deski_13':(.42,.16,.115),'Brama_13':(.36,.15,.12),'Plyta_osb':(.70,.53,.33),'Tynk_141':(.50,.51,.52),'Brama_141':(.33,.165,.135),'Dach_141':(.40,.13,.115),'Dach_141b':(.335,.11,.10),'Dach_141r':(.56,.25,.15),'Dach_141s':(.48,.205,.125),'Baner_nieb':(.09,.35,.68),'Roleta_24':(.31,.18,.15),'Roleta_24b':(.23,.13,.11),'Eternit_24':(.52,.515,.50),'Eternit_24b':(.43,.425,.415),'Sumak':(.44,.50,.14),'Sumak_cz':(.62,.30,.13),'Skrzynka_cz':(.10,.10,.11),'Kubel_nieb':(.10,.30,.56),'Kwiat_bialy':(.88,.88,.82),'Tynk_16':(.80,.785,.73),'Cokol_16':(.27,.21,.18),'Dach_16':(.40,.22,.165),'Dach_16b':(.30,.165,.13),'Obw_16':(.42,.16,.12),'Gont_16':(.46,.155,.125),'Gont_16b':(.39,.13,.11),'Deski_16':(.30,.19,.13),'Brama_16':(.30,.165,.115),'Zywoplot_16':(.30,.36,.10),'Tynk_7':(.74,.68,.57),'Tynk_7b':(.60,.54,.45),'Tynk_7r':(.70,.585,.50),'Tynk_7f':(.70,.53,.47),'Dach_7':(.27,.245,.235),'Dach_7b':(.235,.215,.21),'Obw_7':(.33,.15,.105),'Brama_7':(.145,.095,.075),'Brama_7r':(.52,.11,.09),'Krzak_srebrny':(.70,.70,.62),'Kwiat_fiolet':(.36,.22,.62),'Zielona_tab':(.06,.30,.16),'Worek_bialy':(.80,.79,.76),'Tynk_23':(.46,.405,.355),'Tynk_23b':(.38,.34,.31),'Beton_23':(.56,.545,.52),'Obrobka_23':(.24,.12,.095),'Papa_czerw':(.36,.17,.13),'Cegla_23':(.50,.33,.26),'Roz_23':(.62,.40,.36),'Brama_23':(.40,.075,.10),'Srebro_23':(.70,.69,.68),'Tynk_138':(.70,.67,.62),'Pom_138':(.80,.30,.08),'Graf_nieb':(.14,.42,.78),'Graf_biel':(.84,.86,.88),'Graf_czerw':(.62,.12,.10),'Graf_ziel':(.20,.58,.16),'Graf_zolty':(.86,.68,.12),'Beton_slup':(.46,.45,.43),'Izolator':(.30,.20,.15),'Trafo_szary':(.44,.47,.48),'Trafo_jasny':(.80,.80,.77),'Woda':(.36,.36,.33),'Obw_72b':(.29,.115,.095),'Tynk_17':(.43,.385,.325),'Tynk_17b':(.385,.34,.285),'Obrobka_17':(.25,.17,.13),'Deski_17':(.20,.13,.095),'Blacha_17':(.33,.095,.085),'Brama_17r':(.24,.145,.115),'Brama_17':(.235,.125,.105),'Obw_17':(.50,.10,.09),'Zolta_17':(.74,.58,.24),'Wegiel':(.085,.08,.08),'Tynk_70':(.86,.735,.47),'Tynk_70b':(.62,.55,.42),'Tynk_70c':(.87,.81,.68),'Okap_70':(.25,.205,.18),'Drzwi_70':(.13,.085,.07),'Brama_67':(.31,.18,.155),'Tynk_67':(.60,.75,.54),'Cokol_67':(.255,.135,.13),'Okno_67':(.19,.115,.095),'Drewno_67':(.18,.115,.09),'Dach_67':(.235,.16,.14),'Dach_67b':(.205,.14,.125),'Dach_67t':(.40,.22,.18),'Dach_67u':(.35,.19,.155),'Brama_26':(.30,.095,.085),'Tynk_66':(.83,.82,.79),'Tynk_66b':(.89,.88,.855),'Tynk_66c':(.66,.62,.54),'Cegla_66':(.56,.39,.28),'Deski_66':(.165,.105,.08),'Deski_66b':(.125,.08,.06),'Okno_66':(.22,.15,.12),'Dach_66':(.30,.235,.215),'Dach_66b':(.235,.18,.165),'Dach_czerw66':(.42,.25,.20),'Dach_brudny66':(.36,.235,.195),'Tynk_64':(.40,.385,.365),'Tynk_64c':(.29,.275,.26),'Tynk_64j':(.56,.525,.46),'Tynk_64n':(.64,.565,.45),'Dach_64':(.285,.17,.15),'Dach_64b':(.25,.145,.13),'Darn_rondo':(.335,.46,.15),'Tynk_72':(.52,.47,.395),'Tynk_72b':(.42,.375,.31),'Obw_72':(.36,.15,.125),'Opaska_72':(.56,.45,.375),'Dach_72':(.175,.168,.17),'Dach_72b':(.15,.145,.15),'Drewno_72':(.58,.33,.20),'Drewno_133':(.66,.36,.17),'Drewno_133b':(.58,.31,.145),'Gont_133':(.40,.395,.385),'Gont_133b':(.355,.35,.345),'Tynk_98':(.50,.47,.455),'Tynk_98b':(.50,.51,.50),'Tynk_98c':(.62,.53,.48),'Tynk_98d':(.66,.60,.48),'Okap_98':(.30,.36,.37),'Dach_98':(.46,.47,.46),'Wrota_98':(.40,.40,.385),'Wrota_98b':(.52,.49,.42),'Blacha_zolta98':(.80,.60,.16),'Tynk_96':(.62,.58,.49),'Tynk_96b':(.68,.60,.46),'Wrota_96':(.47,.23,.12),'Wrota_96n':(.22,.28,.36),'Dach_96':(.42,.23,.21),'Dach_96b':(.37,.20,.185),'Tynk_121':(.555,.53,.475),'Tynk_97':(.60,.55,.48),'Wrota_97':(.42,.15,.12),'Plyty_gar':(.56,.54,.49),'Wrota_gar':(.56,.50,.33),'Tynk_30':(.71,.425,.15),'Tynk_30b':(.60,.34,.11),'Cokol_30':(.20,.165,.14),'Rynna_30':(.33,.13,.12),'Obrobka_30':(.66,.43,.40),'Podbitka_30':(.17,.11,.09),'Dach_30':(.47,.19,.17),'Dach_30b':(.43,.17,.155),'Dach_30n':(.245,.215,.195),'Dach_30m':(.215,.19,.175),'Deski_30':(.17,.12,.10),'Deski_30b':(.14,.10,.085),'Sadza_30':(.30,.19,.10),'Plyta_61':(.70,.69,.66),'Tynk_61':(0.85, 0.755, 0.565),'Tynk_61b':(0.76, 0.75, 0.72),'Ramy_61':(0.17, 0.11, 0.1),'Deski_61':(0.24, 0.15, 0.125),'Deski_61b':(0.18, 0.115, 0.1),'Podbitka_61':(0.13, 0.095, 0.09),'Blacha_61':(0.52, 0.17, 0.2),'Blacha_61b':(0.47, 0.145, 0.175),'Rynna_61':(0.15, 0.1, 0.095),'Talerz_61':(0.8, 0.8, 0.79),'Szopka_61':(0.2, 0.235, 0.21),'Szopka_61b':(0.12, 0.14, 0.13),'Ocynk':(.66,.675,.68),'Ocynk_b':(.615,.63,.64),'Ocynk_rama':(.50,.515,.53),'Ocynk_brama':(.575,.595,.61),'Ocynk_rdza':(.43,.335,.26),'Tynk_143':(.70,.69,.67),'Tynk_143b':(.645,.63,.60),'Tynk_143c':(.725,.717,.70),'Tynk_143d':(.765,.755,.735),'Drzwi_143':(.115,.085,.08),'Drzwi_143b':(.15,.115,.10),'Pustak_szary':(.43,.41,.385),'Pustak_szary2':(.52,.495,.465),'Doniczka':(.25,.36,.27),'Blacha_daszek':(.155,.15,.155),'Turkus':(.14,.44,.44),'Turkus2':(.10,.36,.37),'Kosz_czerw':(.74,.13,.13),'Konewka':(.86,.68,.12),'Worek_zolty':(.82,.68,.14),'Kalosz':(.60,.24,.34),'Kalosz2':(.40,.10,.17),'Zielen_ramka':(.09,.27,.20),'Siatka_ogr':(.16,.20,.18),'Siatka_ogrz':(.16,.45,.36),'Skrz_ziel':(.12,.28,.22),'Kora':(.40,.37,.30),'Drewno_ciete':(.78,.58,.34),'Drewno_ciete2':(.84,.70,.49),'Lisc_juka':(.36,.42,.30),'Dziob':(.80,.58,.28),'Dziob_ges':(.88,.45,.16),'Grzebien':(.74,.12,.10),'Pioro_rude':(.47,.27,.17),'Pioro_rude2':(.60,.38,.21),'Pioro_czarne':(.09,.10,.10),'Pioro_biale':(.90,.88,.83),'Pioro_biale2':(.82,.80,.75),'Pioro_szare':(.45,.44,.43),'Pioro_szare2':(.31,.31,.31),'Deski_143':(.385,.27,.205),'Deski_143b':(.34,.24,.185),'Deski_143c':(.225,.19,.17),'Deski_skrz':(.43,.39,.34),'Deski_skrzb':(.35,.32,.28),'Ziemia_143':(.20,.165,.135),'Wiadro':(.78,.77,.72),'Woda_wiadro':(.30,.34,.36),'Galazki':(.42,.32,.22),'Kwiat_hort':(.80,.64,.44),'Kwiat_hort2':(.69,.48,.31),'Tynk_144':(.715,.69,.625),'Tynk_144b':(.665,.64,.585),'Tynk_144c':(.75,.71,.61),'Tynk_144d':(.60,.575,.525),'Obrob_144':(.70,.69,.65),'Obrob_144b':(.50,.24,.17),'Niebieski_144':(.48,.57,.62),'Maska_144':(.44,.22,.22),'Siatka_ziel':(.42,.60,.53),'Pnacze_144':(.36,.25,.18),'Lisc_pnacze':(.27,.40,.15),'Blacha_112':(.225,.195,.19),'Blacha_112b':(.27,.235,.23),'Deski_112':(.29,.215,.175),'Deski_112b':(.235,.175,.145),'Mata_112':(.44,.33,.20),'Mata2':(.55,.43,.27),'Mata3':(.34,.25,.16),'Sauna':(.27,.295,.29),'Sauna_b':(.235,.255,.25),'Waz':(.86,.36,.12),'Plandeka':(.10,.27,.28),'Plandeka2':(.08,.22,.235),'Niebieska_sk':(.25,.35,.46),'Kompost':(.70,.52,.28),'Kompost2':(.72,.74,.52),'Kora_brzoza':(.82,.80,.75),'Eko_kratka':(.55,.55,.54),'Kabel':(.05,.05,.05),'Husta_60':(.13,.42,.40),'Tynk_59':(.645,.625,.585),'Tynk_59c':(.60,.555,.48),'Tynk_59z':(.60,.57,.47),'Tynk_59z2':(.56,.525,.425),'Ramy_59':(.20,.12,.11),'Glif_59':(.52,.22,.20),'Blacha_bordo':(.42,.20,.215),'Blacha_bordo2':(.355,.16,.175),'Blacha_bordo3':(.31,.13,.145),'Podbitka_59':(.17,.12,.105),'Dach_rudy':(.55,.30,.22),'Dach_rudy2':(.46,.27,.20),'Dach_rudy3':(.38,.29,.23),'Brama_59':(.24,.13,.135),'Buda_59':(.42,.13,.15),'Lisc_czerw':(.33,.11,.14),'Lisc_czerw2':(.24,.085,.115),'Lisc_zloty':(.78,.72,.25),'Lisc_zloty2':(.64,.62,.22),'Tynk_71':(.90,.86,.71),'Tynk_71b':(.62,.57,.47),'Ramy_71':(.21,.145,.115),'Brama_71':(.41,.245,.145),'Cegla_71':(.74,.61,.46),'Cegla_71b':(.60,.49,.38),'Dachowka_71':(.265,.245,.225),'Dachowka_71b':(.225,.21,.195),'Dachowka_71c':(.305,.28,.255),'Kwiat_petunia':(.62,.32,.60),'Zielony_71':(.16,.30,.27),'Tynk_76':(.70,.68,.62),'Cokol_76':(.45,.39,.32),'Ramy_76':(.20,.13,.10),'Brama_76':(.22,.15,.12),'Dach_76':(.27,.195,.175),'Dach_76b':(.21,.15,.135),'Tynk_komin76':(.60,.58,.52),'Cegla_muru':(.66,.255,.175),'Cegla_muru2':(.72,.31,.21),'Cegla_muru3':(.56,.205,.15),'Fuga_muru':(.62,.44,.36),'Daszek_muru':(.70,.33,.26),'Daszek_muru2':(.76,.47,.40),'Kwiat_lilia':(.90,.42,.12),'Pustak':(.60,.32,.235),'Pustak2':(.68,.385,.285),'Pustak3':(.51,.265,.20),'Spoina':(.66,.565,.49),'Dachowka_69':(.70,.335,.26),'Dachowka_69b':(.655,.30,.235),'Dachowka_69c':(.61,.275,.215),'Podbitka_69':(.22,.14,.11),'Tynk_garaz':(.665,.645,.595),'Tynk_garaz2':(.59,.57,.525),'Tynk_garaz3':(.73,.71,.66),'Blacha_ocynk':(.55,.565,.575),'Rdza_jasna':(.50,.26,.17),'Papa_stara':(.235,.225,.215),'Papa_stara2':(.29,.275,.26),'Papa_stara3':(.36,.32,.29),'Tynk_stodola':(.60,.555,.48),'Tynk_stodola2':(.70,.64,.53),'Tynk_stodola3':(.645,.60,.53),'Tynk_glina2':(.55,.495,.42),'Deski_stodola':(.36,.26,.19),'Deski_stodola2':(.29,.215,.165),'Deski_woz':(.50,.34,.22),'Deski_woz2':(.42,.29,.20),'Opona':(.10,.10,.10),'Siano':(.74,.66,.45),'Siano2':(.63,.55,.36),'Drzwi_ganek':(.40,.19,.11),'Drzwi_ganek2':(.47,.24,.14),'Antracyt':(.235,.255,.28),'Tynk_88':(.885,.865,.855),'Tynk_88b':(.80,.74,.66),'Tynk_101':(.80,.70,.655),'Cokol_roz':(.72,.53,.49),'Cokol_braz':(.60,.50,.42),'Pas_bez':(.78,.67,.55),'Pas_fuga':(.88,.80,.71),'Dach_ciemny2':(.17,.17,.175),'Krawez_braz':(.55,.41,.32),'Tynk_77':(.875,.80,.60),'Dachowka_grafit2':(.235,.235,.24),'Dachowka_grafit3':(.20,.20,.205),'Dachowka_grafit4':(.275,.275,.28),'Ramy_grafit':(.17,.175,.185),'Brama_drewno':(.47,.27,.14),'Szyba_jasna':(.62,.70,.76),'Klinkier_ciemny':(.36,.19,.16),'Slup_ganek':(.63,.50,.41),'Plac_ganek':(.58,.50,.44),'Deski_77':(.25,.185,.155),'Slupek_77':(.33,.20,.16),'Zywoplot_77':(.185,.26,.09),'Siatka_brama':(.07,.07,.075),'Plot_czarny':(.065,.065,.07),'Szopa':(.66,.78,.84),'Siding':(.91,.885,.82),'Siding_cien':(.70,.68,.62),'Siding_bialy':(.94,.93,.90),'Klinkier':(.55,.33,.25),'Klinkier_fuga':(.72,.64,.57),'Klinkier_jasny':(.66,.44,.33),'Blacha_czerw':(.54,.21,.185),'Blacha_czerw2':(.60,.29,.25),'Ramy_braz':(.235,.145,.12),'Brama_garaz':(.33,.23,.20),'Tynk_stary':(.885,.88,.86),'Tynk_stary2':(.77,.76,.73),'Tynk_glina':(.66,.47,.30),'Cegla_ruda':(.50,.235,.185),'Cegla_ruda2':(.60,.30,.22),'Cegla_ruda3':(.40,.185,.16),'Ramy_stare':(.66,.69,.71),'Drzwi_stare':(.55,.37,.18),'Deski_siwe':(.45,.43,.41),'Deski_siwe2':(.37,.355,.34),'Brama_sliwka':(.36,.24,.25),'Dachowka_stara':(.365,.335,.30),'Dachowka_stara2':(.43,.385,.34),'Dachowka_stara3':(.30,.275,.25),'Dachowka_mech':(.39,.38,.28),'Farba_gwiazda':(.63,.53,.72),'Farba_niebieska':(.25,.33,.60),'Farba_szara':(.55,.56,.58),'Farba_turkus2':(.28,.50,.58),'Zaslona':(.66,.22,.24),'Zaslona2':(.80,.50,.50),'Trawa_sucha':(.62,.56,.36),'Tynk_szary2':(.62,.615,.60),'Znak_zolty':(.95,.75,.08),'Znak_bialy':(.94,.94,.93),'Hydrant':(.07,.25,.66),'Beton_ogr':(.74,.68,.55),'Deski_ogr':(.215,.16,.135),'Beton_slup2':(.60,.59,.56),'Dachowka_rudobraz':(.40,.265,.24),'Dachowka_rudobraz2':(.47,.31,.28),'Dachowka_rudobraz3':(.34,.225,.21),'Baner_bialy':(.93,.92,.90),'Cegla_filar':(.53,.22,.19),'Pnacze':(.40,.52,.20),'Rysa':(.17,.165,.16),'Plyta':(.60,.585,.55),'Plyta2':(.52,.51,.485),'Pojemnik':(.40,.43,.42),'Beton_mur':(.555,.54,.505),'Tynk_osp':(.70,.52,.46),'Tynk_osp2':(.82,.74,.65),'Cegla_osp':(.44,.17,.15),'Ramy_osp':(.25,.11,.09),'Brama_osp':(.24,.24,.25),'Syrena':(.55,.10,.16),'Kostka_peron':(.56,.54,.50),'Wiata_zolta':(.90,.52,.10),'Wiata_dach':(.74,.44,.13),'Lawka':(.45,.14,.13),'Kosz_zolty':(.88,.72,.12),'Tynk_sklep':(.36,.60,.50),'Cegla_sklep':(.47,.27,.23),'Cegla_jasna':(.76,.52,.37),'Dach_sklep':(.33,.19,.17),'Baner':(.89,.50,.20),'Szyld':(.94,.89,.42),'Wieza_zielona':(.13,.41,.23),'Wieza_jasna':(.20,.53,.31),'Wieza_dach':(.10,.31,.19),'Tynk_zolty':(.87,.60,.22),'Cegla_czarna':(.13,.14,.19),'Fuga':(.74,.74,.72),'Dachowka_pom':(.83,.40,.24),'Dachowka_pom2':(.67,.33,.22),'Zielony_jasny2':(.36,.60,.50),'Beton_plama':(.60,.58,.53),'Beton_plama2':(.515,.495,.45),'Kwiaty_zolte':(.93,.80,.14),'Tynk_hala_bialy':(.87,.87,.85),'Tynk_hala_brud':(.76,.68,.58),'Blacha_jasna':(.80,.80,.78),'Blacha_brazowa':(.30,.19,.14),'Blacha_szara':(.45,.47,.47),'Blacha_zielona':(.10,.66,.33),'Blacha_zielona2':(.09,.47,.27),'Metal_jasny':(.66,.69,.71),'Zweglone':(.09,.08,.075),'Eternit_falisty':(.50,.50,.47),'Cegla_ciemna':(.36,.20,.16),'Beton_rampa':(.56,.54,.49),'Beton_rampa2':(.63,.62,.58),'Beton_zaciek':(.40,.385,.35),'Beton_rdzawy':(.60,.48,.33),'Beton_lata':(.70,.67,.60),'Beton_slup':(.52,.50,.46),'Trawa_kepka':(.33,.47,.16),'Trawa_pobocze':(.41,.485,.235),'Grunt_kopiec':(.42,.31,.22),'Farba_czarna':(.06,.06,.07),'Farba_biala':(.94,.94,.93),'Farba_fiolet':(.36,.36,.66),'Farba_turkus':(.12,.50,.52),'Trafo_niebieski':(.14,.46,.56),'Trafo_szary':(.62,.65,.66),'Izolator':(.16,.12,.11),'Tynk_dom':(.886,.733,.533),'Dach_dom':(.52,.23,.18),'Cegla':(.6,.33,.23),'Liscie_dom':(.28,.41,.16),'Drewno_ciemne':(.20,.12,.09),'Drewno':(.42,.25,.15),'Szyba':(.13,.17,.21),'Firanka':(.86,.86,.83),'Cokol':(.47,.25,.22),'Metal':(.6,.61,.62),'Metal_brazowy':(.24,.15,.12),'Metal_ciemny':(.1,.1,.11),'Papa':(.2,.2,.2),'Beton':(.6,.59,.56),'Talerz':(.42,.43,.45),'Eternit':(.54,.56,.54),'Deski':(.64,.51,.36),'Siatka':(.07,.07,.075),'Tynk_bialy':(.91,.905,.88),'Tynk_komin':(.86,.83,.78),'Bloczki':(.47,.49,.47),'PCV_biale':(.93,.93,.92),'Deska_biala':(.86,.85,.81),'Papa_szara':(.42,.45,.45),'Kubel':(.82,.64,.1),'Swierk':(.13,.24,.12),'Tynk_szary':(.69,.675,.63),'Dachowka':(.345,.265,.235),'Drewno_rude':(.40,.21,.12),'Drewno_schody':(.33,.17,.12),'Rynna':(.40,.15,.12),'Brzoza':(.84,.82,.78),'Mata':(.41,.32,.235),'Tynk_listwa':(.72,.71,.69),'Drzwi_morskie':(.16,.47,.43),'Skrzynka':(.12,.55,.3),'Swierk_jasny':(.17,.30,.14),'Znak_niebieski':(.06,.28,.62),'Znak_czerwony':(.78,.09,.09),'Deski_ciemne':(.16,.115,.085),'Tabliczka':(.86,.52,.12),'Tynk_dom_zac':(.80,.66,.48),'Zielony':(.11,.42,.26),'Zielony_jasny':(.22,.72,.22),'Siatka_zielona':(.16,.47,.3),'Rdza':(.33,.19,.14),'Blacha':(.47,.23,.18),'Beton_stary':(.36,.37,.35),'Czern':(.03,.03,.03),'Deski_szare':(.30,.26,.23),'Kwiaty_biale':(.95,.93,.88),'Skrzynka_gaz':(.72,.56,.30),'Tynk_krem':(.92,.90,.84),'Kamien':(.55,.44,.33),'Dachowka_cz':(.72,.33,.23),'Dachowka_ciemna':(.48,.21,.16),'Podbitka':(.33,.17,.12),'Drewno_szare':(.45,.41,.38),'Cegla_dach':(.60,.26,.19),'Cegla_plot':(.60,.28,.21),'Drewno_balkon':(.30,.21,.17),'Talerz_jasny':(.74,.75,.75),'Liscie_zolte':(.46,.50,.16),'Swierk_rdzawy':(.30,.31,.16),'Sztachety_rude':(.38,.17,.12),'Tynk_brzosk':(.80,.62,.42),'Tynk_kremowy2':(.87,.80,.63),'Dachowka_grafit':(.25,.24,.255),'Grafit':(.13,.14,.15),'Podbitka_ciemna':(.15,.12,.11),'Dachowka_ciemny_braz':(.27,.20,.18),'Drzwi_rdzawe':(.40,.20,.15),'Cegla_ciemna':(.33,.20,.18),'Szklo_kosz':(.70,.74,.76),'Drzwi_pomar':(.78,.30,.12),'Dach_papa_braz':(.28,.17,.14),'Zywoplot':(.20,.33,.09),'Zywoplot_jasny':(.42,.58,.14),'Gabion':(.30,.30,.30),'Kamien_jasny':(.62,.61,.58),'Kamien_szary':(.42,.42,.41),'Skrzynka_szara':(.40,.43,.46),'Tynk_popiel':(.79,.79,.77),'Tynk_cokol':(.69,.71,.72),'Tynk_roz':(.70,.58,.50),'Miedz':(.55,.30,.22),'Brama_braz':(.29,.20,.16),'Dach_mech':(.36,.35,.26),'Galezie':(.30,.23,.18),'Beton_jasny':(.70,.68,.64),'Zeliwo_dno':(.10,.085,.075),'Zeliwo':(.31,.26,.225),'Zeliwo_rdza':(.43,.31,.23),'Lustro':(.62,.72,.80),'Liscie_wiosna':(.63,.68,.20),'Mlecz':(.92,.80,.12),'Fiolet':(.50,.36,.55),'Galezie_szare':(.45,.41,.35),'Kora_szara':(.38,.33,.27),'Kora_sosny':(.45,.29,.20),'Sosna':(.27,.38,.22),'Jemiola':(.47,.46,.15),'Liscie_blade':(.62,.66,.42),'Dach_malina':(.66,.17,.20),'Sztachety':(.23,.155,.11),'Sztachety_jasne':(.46,.39,.30),'Skrzynka_br':(.30,.12,.09),'Kubel_braz':(.40,.21,.14),'Liscie_jasne':(.36,.50,.17),'Kubel_niebieski':(.10,.27,.58),'Kwiaty':(.88,.45,.55)}
@functools.lru_cache(None)
def mat_(m): return material(m,tex())
def material(m,T):
    pb=trimesh.visual.material.PBRMaterial(name='M_'+m,metallicFactor=1. if m=='Lustro' else .7 if m.startswith('Metal')and'braz' not in m else 0.,roughnessFactor={'Szyba':.06,'Lustro':.03,'Dach_dom':.65}.get(m,.45 if m.startswith('Metal') else .9))
    if m in T: pb.baseColorTexture=T[m][0]
    else: pb.baseColorFactor=[int(255*q**2.2) for q in COL[m]]+[255]
    if m.startswith('Siatka'): pb.alphaMode='MASK';pb.alphaCutoff=.5;pb.doubleSided=True
    return pb
def podziel(G):
    """(G bez roślin, {klucz: G rośliny})"""
    A,B={},{}
    for m,t in G.items():
        if '@' in m: a,k=m.split('@',1);B.setdefault(k,{})[a]=t
        else: A[m]=t
    return A,B
def meshes(g0,G=None,*fr):
    G=G or G62
    T=tex();out=[];RT=np.array([[1,0,0],[0,0,1],[0,-1,0]]);L=world(g0,G,*fr);loc={m:np.concatenate(t) for m,t in G.items()}
    for m,v in L.items():
        l=loc[m].reshape(-1,3,3);nr=np.abs(np.cross(l[:,1]-l[:,0],l[:,2]-l[:,0]));keep=nr.max(1)>1e-9;l,nr,vv=l[keep],nr[keep],v.reshape(-1,3,3)[keep];ax=nr.argmax(1);s=T[m][1] if m in T else 1.
        uv=np.where((ax==0)[:,None,None],l[:,:,[1,2]],np.where((ax==1)[:,None,None],l[:,:,[0,2]],l[:,:,[0,1]]))/s
        if m in('Dach_dom','Dachowka','Dachowka_cz','Dachowka_grafit','Dachowka_ciemny_braz'): side=(nr[:,0]>nr[:,1]); uv=np.where(side[:,None,None],l[:,:,[1,0]],l[:,:,[0,1]])/s
        t=trimesh.Trimesh((vv.reshape(-1,3)@RT.T),np.arange(len(vv)*3).reshape(-1,3),process=False);t.visual=trimesh.visual.TextureVisuals(uv=uv.reshape(-1,2),material=mat_(m));t.vertex_normals;out.append((m,t))
    return out
