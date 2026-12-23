import numpy as np, json, trimesh, cv2, os
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter
from shapely.geometry import Polygon,LineString,Point,box,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity, prepared
import load
H=load.heights(); B=load.buildings(); R=load.roads(); A=load.areas()
R=[r_ for r_ in R if not (r_[0]=='service/driveway' and abs(r_[2][0][0]-29.2)<.2 and abs(r_[2][0][1]-77)<.2)]      # podjazd domu 59 jest zrobiony dokładniej w dom59.py
g=np.arange(53)*10.-260; spl=RectBivariateSpline(g,g,H,kx=3,ky=3)   # [N,E]
S=252; ax=np.arange(-S,S+1.); Z=spl(ax,ax)
W={'tertiary':7,'residential':4,'service':4,'service/driveway':3,'track':2.5,'footway':1.8}
area=box(-S,-S,S,S)
# --- jezdnie: teren wyrównany w poprzek drogi
EE,NN=np.meshgrid(ax,ax); Zs=gaussian_filter(Z,5)
sSm=RectBivariateSpline(ax,ax,Zs)
num=np.zeros_like(Z);den=np.zeros_like(Z);wmax=np.zeros_like(Z)
for t,n,p in R:
    if t=='footway': continue
    hw=W[t]/2
    for a,b in zip(p[:-1],p[1:]):
        d=b-a;L=np.hypot(*d)
        if L<.05: continue
        m=(EE>min(a[0],b[0])-12)&(EE<max(a[0],b[0])+12)&(NN>min(a[1],b[1])-12)&(NN<max(a[1],b[1])+12)
        if not m.any(): continue
        u=np.clip(((EE[m]-a[0])*d[0]+(NN[m]-a[1])*d[1])/L**2,0,1)
        qx=a[0]+u*d[0];qy=a[1]+u*d[1];dist=np.hypot(EE[m]-qx,NN[m]-qy)
        hz=sSm.ev(np.clip(qy,-S,S),np.clip(qx,-S,S))
        w=1/(dist+.5)**4*(W[t]**2); num[m]+=w*hz;den[m]+=w
        f=np.clip(1-(dist-hw-1)/5,0,1);f=f*f*(3-2*f);wmax[m]=np.maximum(wmax[m],f)
T=np.where(den>0,num/np.maximum(den,1e-12),Z); Z=Z*(1-wmax)+T*wmax
H0=float(Z[S,S]); Z=Z-H0
def zt(x,y):   # dokładnie jak Landscape: dwuliniowo
    x=np.clip(np.asarray(x,float)+S,0,2*S-1e-6);y=np.clip(np.asarray(y,float)+S,0,2*S-1e-6)
    i=x.astype(int);j=y.astype(int);u=x-i;v=y-j
    return (Z[j,i]*(1-u)+Z[j,i+1]*u)*(1-v)+(Z[j+1,i]*(1-u)+Z[j+1,i+1]*u)*v
os.makedirs('out',exist_ok=True)
import dom18;dom18.wyrownaj(Z,S,zt)
hm=np.round(32768+Z[::-1]*1024).astype(np.int64); assert hm.min()>0 and hm.max()<65535,(hm.min(),hm.max())
cv2.imwrite('out/SB4Life_heightmap_505.png',hm.astype(np.uint16))
# --- pomocnicze
def polys(g): return [] if g.is_empty else [g] if g.geom_type=='Polygon' else [q for q in getattr(g,'geoms',[]) if q.geom_type=='Polygon']
def tri(p): return trimesh.creation.triangulate_polygon(p,engine='earcut')
def up(v,f):
    a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]; s=np.cross(b-a,c-a)[:,2]<0; f=f.copy(); f[s]=f[s][:,::-1]; return f
def drape(geom,off,cell=1.):
    """kładzie wielokąt dokładnie na trójkątach terenu (siatka 1 m, przekątna jak w SB4Life_teren.glb)"""
    V=[];F=[];n=0;x0,y0,x1,y1=geom.bounds
    for i in range(int(np.floor(x0)),int(np.ceil(x1))):
        col=geom.intersection(box(i,y0-1,i+1,y1+1))
        for q in polys(col):
            pq=prepared.prep(q)
            for j in range(int(np.floor(q.bounds[1])),int(np.ceil(q.bounds[3]))):
                a,b_=min(max(i+S,0),2*S-1),min(max(j+S,0),2*S-1);A,B_,C,D=Z[b_,a],Z[b_,a+1],Z[b_+1,a+1],Z[b_+1,a]
                for t,f in ((((i,j),(i+1,j),(i+1,j+1)),lambda u,v:A+(B_-A)*u+(C-B_)*v),(((i,j),(i+1,j+1),(i,j+1)),lambda u,v:A+(C-D)*u+(D-A)*v)):
                    T=Polygon(t)
                    if pq.contains(T): P=[T]
                    else: P=polys(q.intersection(T))
                    for c in P:
                        if c.area<1e-4: continue
                        if c is T: v=np.array(t,float);fc=np.array([[0,1,2]])
                        else: v,fc=tri(c)
                        v3=np.column_stack([v,f(v[:,0]-i,v[:,1]-j)+off]);V.append(v3);F.append(up(v3,fc)+n);n+=len(v)
    m=trimesh.Trimesh(np.vstack(V),np.vstack(F),process=False); m.merge_vertices(); return m
def buf(t): return unary_union([LineString(p).buffer(W[t]/2,cap_style=1 if t!='footway' else 2) for k,n,p in R if k==t]).intersection(area)
main=unary_union([buf('tertiary'),buf('residential')]);main=main.union(main.buffer(2.6).buffer(-2.6)).intersection(area); serv=unary_union([buf('service'),buf('service/driveway')]).difference(main)
track=buf('track').difference(unary_union([main,serv])); foot=buf('footway').difference(unary_union([main,serv]))
M={}
mt=buf('tertiary');M['Droga_asfalt']=drape(mt,.07);M['Droga_osiedlowa']=drape(main.difference(mt),.07);M['Droga_dojazdy']=drape(serv,.06);M['Droga_gruntowa']=drape(track,.04);M['Chodniki']=drape(foot,.12)
sob=[LineString(p) for t,n,p in R if t=='tertiary']
marks=[]
for l in sob:
    s=0
    while s+3<l.length:
        marks.append(LineString([l.interpolate(s),l.interpolate(s+1.5),l.interpolate(s+3)]).buffer(.06,cap_style=2)); s+=9
zeb=[]
for c in [(145.1,-188.6),(91.2,-212.1)]:
    l=min(sob,key=lambda q:q.distance(Point(c))); s=l.project(Point(c)); a=l.interpolate(s-.5);b=l.interpolate(s+.5); d=np.array([b.x-a.x,b.y-a.y]);d/=np.hypot(*d);n=np.array([-d[1],d[0]]);o=l.interpolate(s);o=np.array([o.x,o.y])
    for k in np.arange(-3,3.01,1.): 
        q=o+n*k; zeb.append(Polygon([q+d*2+n*.25,q-d*2+n*.25,q-d*2-n*.25,q+d*2-n*.25]))
zz=unary_union(zeb); mk=unary_union([unary_union(marks).difference(zz.buffer(2)),zz]).intersection(main)
M['Oznakowanie']=drape(mk,.09)
# --- budynki
ost=[];info=[]
def building(poly,eave_h,pitch,flat,over,turn=False):
    poly=Polygon(poly.exterior.coords[:-1]) ; poly=poly if poly.exterior.is_ccw else Polygon(list(poly.exterior.coords)[::-1])
    r=np.array(poly.minimum_rotated_rectangle.exterior.coords)[:4];e=[r[1]-r[0],r[2]-r[1]];L=[np.hypot(*q) for q in e]
    k=int(np.argmax(L))^int(turn);d=e[k]/L[k];n=np.array([-d[1],d[0]]);c=r.mean(0);half=L[1-k]/2
    co=np.array(poly.exterior.coords)[:-1]; gr=zt(co[:,0],co[:,1]); g0=gr.mean();base=gr.min()-.6
    tp=0 if flat else np.tan(np.radians(pitch))
    ht=lambda P:g0+eave_h+np.maximum(0,(half-np.abs((P-c)@n)))*tp
    big=1e3; ridge=LineString([c-d*big,c+d*big])
    cut=[Polygon([c-d*big,c+d*big,c+d*big+s*n*big,c-d*big+s*n*big]) for s in (1,-1)]
    # ściany, krawędzie dzielone na kalenicy
    V=[];F=[]
    for a,b in zip(co,np.roll(co,-1,0)):
        sa,sb=(a-c)@n,(b-c)@n; pts=[a]+([a+(b-a)*sa/(sa-sb)] if sa*sb<-1e-9 and not flat else [])+[b]
        for p,q in zip(pts[:-1],pts[1:]):
            i=len(V);V+=[[*p,base],[*q,base],[*q,float(ht(q))-.02],[*p,float(ht(p))-.02]];F+=[[i,i+1,i+2],[i,i+2,i+3]]
    walls=trimesh.Trimesh(np.array(V),np.array(F),process=False)
    o=poly.buffer(over,join_style=2,mitre_limit=2.5) if over else poly
    if o.geom_type!='Polygon' or o.interiors: o=poly
    hr=lambda P:g0+eave_h+(half-np.abs((P-c)@n))*tp
    V=[];F=[];N=0;th=.18
    for s in ([o] if flat else [x for h in cut for x in polys(o.intersection(h))]):
        if s.area<.01: continue
        v,f=tri(s);v3=np.column_stack([v,hr(v)+th]);f=up(v3,f);V.append(v3);F.append(f+N);N+=len(v)
        v4=v3-[0,0,th];V.append(v4);F.append(f[:,::-1]+N);N+=len(v)
    oc=np.array(o.exterior.coords)[:-1]; 
    if not o.exterior.is_ccw: oc=oc[::-1]
    for a,b in zip(oc,np.roll(oc,-1,0)):
        sa,sb=(a-c)@n,(b-c)@n; pts=[a]+([a+(b-a)*sa/(sa-sb)] if sa*sb<-1e-9 and not flat else [])+[b]
        for p,q in zip(pts[:-1],pts[1:]):
            zp,zq=float(hr(p)),float(hr(q));V.append(np.array([[*p,zp],[*q,zq],[*q,zq+th],[*p,zp+th]]));F.append(np.array([[0,1,2],[0,2,3]])+N);N+=4
    roof=trimesh.Trimesh(np.vstack(V),np.vstack(F),process=False)
    return walls,roof,g0,float(roof.vertices[:,2].max()-g0)
import dom144,dom62,dom143,dom85,dom81,dom91,dom92,dom80,dom78,dom60,las,skrz,dom18,dom6,dom73,dom82,dom68,dom86,rog,dom77,dom88,dom84,dom94,dom76,dom69,dom71,dom59,dom60b,dom61,dom30,dom72,dom133,podw97,kupiecka,gra,moduly
g62=float(np.mean([zt(*p) for p in dom62.FP])); dom62.site(lambda x,y:float(zt(*dom62.toW(x,y)))-g62)
yd=unary_union([Polygon([dom62.toW(*p) for p in l]).buffer(-.6).buffer(.6) for l in dom62.YARD]).difference(main).difference(Polygon(dom62.FP))
M['Podjazd_bastuli']=drape(yd,.05)
M['Pobocze_pepuli']=drape(Polygon([dom143.toW(*p) for p in dom143.SHOULDER]).buffer(-.3).buffer(.3).difference(main),.045)
g143=float(np.mean([zt(*dom143.toW(*p)) for p in [(2,-.5),(5,-.5),(8.5,-.5)]])); G143=dom143.build(lambda x,y:float(zt(*dom143.toW(x,y)))-g143)
G85=dom85.build(lambda x,y:float(zt(*dom143.toW(x,y)))-g143)
g81=float(np.mean([zt(*dom81.toW(*p)) for p in [(3,-.5),(7.5,-.5),(12,-.5)]]));G81=dom81.build(lambda x,y:float(zt(*dom81.toW(x,y)))-g81)
g145=float(np.mean([zt(*dom81.gW(*p)) for p in [(1,-.5),(3,-.5)]]));G145=dom81.garage(lambda x,y:float(zt(*dom81.gW(x,y)))-g145)
fr143=(dom143.Bp,dom143.ex,dom143.ey);fr81=(dom81.Bp,dom81.ex,dom81.ey);fr145=(dom81.gB,dom81.gx,dom81.gy)
AX=lambda px,py:((px/5-182)/4.6,(205-py/5)/4.6)          # piksele powiększonego zdjęcia lotniczego -> metry
ap=lambda *l:Polygon([AX(*q) for q in l])
bf=unary_union([Polygon(p).buffer(0) for k,p in B if Polygon(p).is_valid])
plc=ap((548,1405),(700,1720),(745,1830),(800,1990),(420,1990),(335,1800),(285,1625)).difference(main).difference(bf);M['Plac_beton']=drape(plc,.05);M['Droga_dojazdy']=drape(serv.difference(plc),.06)
M['Kostka']=drape(unary_union([ap((1185,815),(1365,640),(1425,690),(1390,745),(1430,870),(1300,935),(1185,905)),ap((880,1395),(985,1375),(1005,1540),(925,1565))]).difference(main).difference(bf),.05)
z62=lambda x,y:float(zt(*dom62.toW(x,y)))-g62
G91=dom91.build(z62);C91=dom91.corner(z62);[G91.setdefault(k,[]).extend(v) for k,v in C91.items()];fr62=(dom62.Bp,dom62.ex,dom62.ey)
M['Skarpa_bastuli']=drape(Polygon([dom62.toW(*p) for p in dom91.SKARPA]).buffer(-.4).buffer(.4).difference(main),.04)
G92=dom92.build(z62)
g80=float(np.mean([zt(*p) for p in dom80.FP]));G80=dom80.build(lambda x,y:float(zt(*dom80.toW(x,y)))-g80)
M['Podjazd_matewa']=drape(Polygon([dom80.toW(*p) for p in dom80.YARD]).buffer(-.5).buffer(.5).difference(main).difference(bf),.05)
z78=lambda x,y:float(zt(*dom78.toW(x,y)));g78=z78(-1,4);G78=dom78.build(lambda x,y:z78(x,y)-g78);fr78=(dom78.Bp,dom78.ex,dom78.ey)
M['Podjazd_lucyny']=drape(Polygon([dom78.toW(*p) for p in dom78.KOSTKA]).difference(main).difference(bf),.055)
M['Wiata_podloga']=drape(Polygon([dom78.toW(*p) for p in ((12.15,4),(17.8,4),(17.8,12.6),(12.15,12.2))]),.045)
g60=float(np.mean([zt(*dom60.toW(*p)) for p in ((2,-1),(6,-1),(10,-1))]));G60=dom60.build(lambda x,y:float(zt(*dom60.toW(x,y)))-g60)
GL=las.build(lambda x,y:float(zt(*dom143.toW(x,y)))-g143)
_T=M['Droga_osiedlowa'].triangles;_T=_T[(np.abs(_T[:,:,:2].mean(1))<9).all(1)]
def zd(x,y):
    a,b_,c=_T[:,0,:2],_T[:,1,:2],_T[:,2,:2];D=(b_[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b_[:,0])*(a[:,1]-c[:,1]);D=np.where(abs(D)<1e-9,1e-9,D)
    l=((b_[:,1]-c[:,1])*(x-c[:,0])+(c[:,0]-b_[:,0])*(y-c[:,1]))/D;m=((c[:,1]-a[:,1])*(x-c[:,0])+(a[:,0]-c[:,0])*(y-c[:,1]))/D;n=1-l-m
    k=int(np.argmax(np.minimum(np.minimum(l,m),n)));return float(l[k]*_T[k,0,2]+m[k]*_T[k,1,2]+n[k]*_T[k,2,2]) if min(l[k],m[k],n[k])>-.02 else float(zt(x,y))+.07
GS=skrz.build(lambda x,y:float(zt(x,y)),zd)
M['Lata_asfaltu']=drape(Polygon(skrz.LATA).buffer(0).difference(skrz.KRATKA).intersection(main),.09);M['Pobocze_trawa']=drape(Polygon(skrz.TRAWA).buffer(0).difference(Polygon(skrz.LATA).buffer(0)).intersection(main),.11)
g18=float(zt(*dom18.toW(28,-9)));G18=dom18.build(lambda x,y:float(zt(*dom18.toW(x,y)))-g18)
M['Podjazd_szklana']=drape(Polygon([dom18.toW(*p) for p in dom18.ZJAZD]).buffer(-.6).buffer(.6).difference(main).difference(bf),.05)
def _loc(mod,x,y):
    g=float(zt(*mod.toW(x,y)));return g,mod.build(lambda a,b:float(zt(*mod.toW(a,b)))-g)
g6,G6=_loc(dom6,24,0);G97=dom6.mur(lambda a,b:float(zt(*dom6.toW(a,b)))-g6);g73,G73=_loc(dom73,3.7,0);g82,G82=_loc(dom82,20,0)
from shapely.ops import transform as _tr
_wp=lambda mod,q:_tr(lambda x,y,z=None:tuple(np.array([mod.toW(a,c) for a,c in zip(np.atleast_1d(x),np.atleast_1d(y))]).T),q)
_pl=Polygon([dom6.toW(*p) for p in dom6.PLAC]).difference(main).difference(unary_union([Polygon(p).buffer(0) for k,p in B if Polygon(p).distance(Polygon([dom6.toW(x,y) for x,y in ((35,0),(45,0),(45,14),(35.5,14))]))<.5]))
_pl=_pl.difference(Polygon(rog.WYSPA).buffer(0));_bezch=unary_union([Polygon(kupiecka.BEZ)]+[Polygon(p).buffer(0) for p in rog.BEZ_CHODNIKA]);_ch=_wp(dom6,Polygon(dom6.CHODNIK));_ps=_wp(dom6,Polygon(dom6.PAS)).intersection(_pl).difference(_ch)
M['Plac_osp']=drape(_pl.difference(_ch).difference(_ps),.05);M['Plac_osp_pas']=drape(_ps,.05);M['Chodniki']=drape(foot.difference(_bezch).difference(_pl).difference(_ch.buffer(.1)),.12)
M['Podjazd_82']=drape(Polygon([dom82.toW(*p) for p in dom82.DROGA]).difference(main).difference(foot).difference(bf),.045)
g86=float(zt(*dom86.toW(11.5,-.5)))+.1;G86=dom86.build(lambda x,y:float(zt(*dom86.toW(x,y)))-g86)
g68=float(zt(*dom68.toW(12,-.5)))+.05;G68=dom68.build(lambda x,y:float(zt(*dom68.toW(x,y)))-g68)
_C=np.array([33.4,-128.9]);_cx=np.array([5.7,2.5])/np.hypot(5.7,2.5);_cy=np.array([-_cx[1],_cx[0]]);fr114=(_C,_cx,_cy);G114=dom68.stodola(lambda x,y:float(zt(*(_C+_cx*x+_cy*y))))
GR=rog.build(lambda x,y:float(zt(x,y)))
_P=lambda l,b=0:Polygon(l).buffer(0).buffer(-b).buffer(b)
_as=unary_union([_P(p,.3) for p in rog.ASFALT]).difference(main).difference(_P(rog.WYSPA));M['Rog_asfalt']=drape(_as,.068);_twarde=unary_union([main,_as])
M['Rog_chodnik']=drape(_P(rog.CHODNIK).difference(_twarde),.12);M['Rog_zwir']=drape(unary_union([_P(p,.3) for p in rog.ZWIR]).difference(_twarde),.05);M['Rog_ziemia']=drape(unary_union([_P(p,.4) for p in rog.KLEPISKO]).difference(_twarde),.045)
M['Rog_wjazd']=drape(_P(rog.WJAZD).difference(_twarde).difference(unary_union([_P(p,.3) for p in rog.ZWIR])).difference(bf),.05)
M['Podjazd_86']=drape(Polygon([dom86.toW(*p) for p in dom86.PODJAZD]).difference(_twarde),.06);M['Opaska_86']=drape(Polygon([dom86.toW(*p) for p in dom86.OPASKA]).buffer(0),.06);M['Kaluza_68']=drape(Polygon([dom68.toW(*p) for p in dom68.KALUZA]).buffer(-.8).buffer(.8),.06)
g77=float(zt(*dom77.toW(8,-.6)))+.12;G77=dom77.build(lambda x,y:float(zt(*dom77.toW(x,y)))-g77)
M['Podjazd_77']=drape(unary_union([Polygon([dom77.toW(*p) for p in l]) for l in (dom77.PODJAZD,dom77.KOSTKA)]).difference(_twarde).difference(bf),.06)
g88=float(zt(*dom88.toW(4,-.5)));_z88=lambda x,y:float(zt(*dom88.toW(x,y)))-g88;G88=dom88.build88(_z88);G101=dom88.build101(_z88);fr88=(dom88.Bp,dom88.ex,dom88.ey)
M['Podjazd_88']=drape(Polygon([dom88.toW(*p) for p in dom88.KOSTKA]).buffer(0).difference(_twarde).difference(unary_union([Polygon(p).buffer(0) for k,p in B if abs(np.array(p).mean(0)-[9,-58]).max()>9])),.06)
g84=float(zt(*dom84.toW(6,-.5)))+.05;G84=dom84.build(lambda x,y:float(zt(*dom84.toW(x,y)))-g84)
g94=float(zt(*dom94.toW(7.7,-.5)))+.05;G94=dom94.build(lambda x,y:float(zt(*dom94.toW(x,y)))-g94);M['Podjazd_94']=drape(Polygon([dom94.toW(*p) for p in dom94.DROGA]).buffer(-.5).buffer(.5).difference(_twarde).difference(bf),.05)
g76=float(zt(*dom76.toW(6.6,-.6)))+.05;G76=dom76.build(lambda x,y:float(zt(*dom76.toW(x,y)))-g76)
M['Podjazd_76']=drape(unary_union([Polygon([dom76.toW(*p) for p in dom76.WJAZD]).buffer(0),Polygon([dom76.toW(*p) for p in dom76.PODJ]).buffer(-.5).buffer(.5)]).difference(_twarde).difference(bf),.06)
g69=float(zt(*dom69.toW(1.5,-.6)))+.02;G69=dom69.build(lambda x,y:float(zt(*dom69.toW(x,y)))-g69)
ggr=float(zt(57.6,-114.));Ggr=gra.build(lambda x,y:float(zt(x,y))-ggr)
M['Podjazd_69']=drape(unary_union([Polygon([tuple(p) for p in l]).buffer(-.4).buffer(.4) for l in (gra.WJAZD_69,gra.DROGA_S)]).difference(_twarde).difference(bf),.05)
g71=float(zt(*dom71.toW(9.5,-.6)))+.05;G71=dom71.build(lambda x,y:float(zt(*dom71.toW(x,y)))-g71);M['Podjazd_71']=drape(Polygon(dom71.DROGA).buffer(-.6).buffer(.6).difference(_twarde).difference(bf),.06)
g59=float(zt(*dom59.toW(2,-.6)))+.05;G59=dom59.build(lambda x,y:float(zt(*dom59.toW(x,y)))-g59);M['Podjazd_59']=drape(Polygon([dom59.toW(*p) for p in dom59.PODJ]).buffer(-.5).buffer(.5).difference(_twarde).difference(bf),.06)
g61=float(zt(*dom61.toW(9,1.5)))+.05;G61=dom61.build(lambda x,y:float(zt(*dom61.toW(x,y)))-g61);M['Podjazd_61']=drape(unary_union([Polygon([dom61.toW(*p) for p in l]).buffer(0) for l in dom61.KOLEINY]).buffer(.1).buffer(-.1).difference(_twarde).difference(bf),.05)
g60b=float(zt(15,108));G60b=dom60b.build(lambda x,y:float(zt(x,y))-g60b);M['Podjazd_60']=drape(Polygon(dom60b.ZWIR).buffer(0).difference(LineString([dom60b.T0*.95+dom60b.T1*.05,dom60b.T1]).buffer(.4,cap_style=2)).difference(_twarde).difference(bf),.03);M['Plac_60']=drape(Polygon(dom60b.PLAC).buffer(-.5).buffer(.5).difference(Polygon(dom60b.ZWIR).buffer(0)).difference(bf),.05)
g144=float(zt(4.2,59.2))+.02;G144=dom144.szopa(lambda x,y:float(zt(*dom144.sW(x,y)))-g144);g112=float(zt(*dom144.wW(3,-.5)))+.05;G112=dom144.warsztat(lambda x,y:float(zt(*dom144.wW(x,y)))-g112)
g905=float(zt(4,55));G905=dom144.podworko(lambda x,y:float(zt(x,y))-g905);M['Podworko_ziemia']=drape(unary_union([Polygon(dom144.ZIEMIA),Polygon(dom144.ZIEMIA2)]).buffer(-.5).buffer(.5).difference(bf),.035)
G906=dom144.wejscie(lambda x,y:float(zt(*dom143.toW(x,y)))-g143)
g30=float(zt(*dom30.toW(5,-1)))+.2;G30=dom30.build(lambda x,y:float(zt(*dom30.toW(x,y)))-g30);M['Podjazd_30']=drape(Polygon([dom30.toW(*p) for p in dom30.PODJ]).buffer(-.5).buffer(.5).difference(_twarde).difference(bf),.06)
g72=float(zt(*dom72.toW(7,-.5)))-.05;G72=dom72.build(lambda x,y:float(zt(*dom72.toW(x,y)))-g72);g133=float(zt(*dom133.toW(5.2,2.7)))+.03;G133=dom133.build(lambda x,y:float(zt(*dom133.toW(x,y)))-g133)
g98=float(zt(*podw97.W98(12,-.5)))+.45;G98=podw97.hala98(lambda x,y:float(zt(*podw97.W98(x,y)))-g98);g96=float(zt(*podw97.W96(12,-.5)))+.06;G96=podw97.warsztat96(lambda x,y:float(zt(*podw97.W96(x,y)))-g96)
g907=-2.5;G907=podw97.podworko(lambda x,y:float(zt(x,y))-g907,float(zt(*dom6.toW(35.5,2)))+2.95-g907);g910=-3.5;G910=kupiecka.build(lambda x,y:float(zt(x,y))-g910)
_sw=(np.zeros(2),np.array([1.,0.]),np.array([0.,1.]));_zm=_twarde.union(bf)
for _n,_p in (('Podjazd_72',[dom72.toW(*p) for p in dom72.PODJ]),('Podjazd_133',[dom133.toW(*p) for p in dom133.PODJ]),('Podworko_97',podw97.PLAC[0]),('Wjazd_kupiecka',kupiecka.WJAZD)): M[_n]=drape(Polygon(_p).buffer(-.3).buffer(.3).difference(_zm),.055)
KD_dm={}
import kup_domy as KD,kup2 as K2,kup3 as K3,kup4 as K4,granice,dom58
_zu=lambda u,g:(lambda x,y:float(zt(*u.W(x,y)))-g)
g17=float(zt(*KD.U17.W(4.5,-1.)))+0.;G17=KD.d17(_zu(KD.U17,g17))
g70=float(zt(*KD.U70.W(5.,-1.)))+.1;G70=KD.d70(_zu(KD.U70,g70))
g67=float(zt(*KD.U67.W(5.,-1.)))+0.;G67=KD.d67(_zu(KD.U67,g67))
g64=float(zt(*KD.U64.W(4.6,-1.)))+.05;G64=KD.d64(_zu(KD.U64,g64))
g66=-1.55;G66=KD.d66(_zu(KD.U66,g66));g911=-3.4;G911=KD.p26(_zu(KD.SW,g911));g912=-.9;G912=KD.rondo(_zu(KD.SW,g912))
g16=float(zt(*K2.U16.W(5.6,-2.6)))+.05;G16=K2.d16(_zu(K2.U16,g16))
g7=float(zt(*K2.U7.W(4.5,-1.)))+.1;G7=K2.d7(_zu(K2.U7,g7))
g23=float(zt(*K2.U23.W(4.2,-1.)))+0.;G23=K2.d23(_zu(K2.U23,g23))
g138=float(zt(*K2.U138.W(2.7,-.5)))+.05;G138=K2.d138(_zu(K2.U138,g138))
g913=1.5;G913=K2.laka(_zu(K2.SW,g913))
g79=float(zt(*K3.U79.W(5.,-1.)))+.1;G79=K3.d79(_zu(K3.U79,g79))
g13=float(zt(*K3.U13.W(4.,-1.)))+.05;G13=K3.d13(_zu(K3.U13,g13))
g141=float(zt(*K3.U141.W(7.5,-1.)))+.03;G141=K3.d141(_zu(K3.U141,g141))
g24=float(zt(*K3.U24.W(5.5,-1.)))+.04;G24=K3.d24(_zu(K3.U24,g24))
g914=2.2;G914=K3.skrzyz(_zu(K3.SW,g914))
M['Zwir_zap']=drape(Polygon(K3.ZWIR).buffer(-.5).buffer(.5),.085);KD_dm['Zwir_zap']='Pobocze';M['Zwir_zap2']=drape(Polygon(K3.ZWIR2).buffer(-.3).buffer(.3).difference(_zm).difference(Polygon(K3.ZWIR)),.07);KD_dm['Zwir_zap2']='Pobocze'
g58=float(zt(*dom58.U58.W(1.5,-1.)))+.25;G58=dom58.d58(_zu(dom58.U58,g58))
g916=1.;G916=granice.build(_zu(K4.SW,g916))
g2=float(zt(*K4.U2.W(16.,-1.)))+.35;G2=K4.d2(_zu(K4.U2,g2))
g118=float(zt(*K4.U118.W(3.3,-1.)))+.25;G118=K4.d118(_zu(K4.U118,g118))
g915=.9;G915=K4.wjazd2(_zu(K4.SW,g915))
for _u_,_L in ((dom58.U58,dom58.DR58),(K4.SW,K4.DR2),(K3.U79,K3.DR79),(K3.SW,K3.DR24),(K2.U16,K2.DR16),(K2.U7,K2.DR7),(K2.U23,K2.DR23),(K2.SW,K2.DRL),(KD.U17,KD.DR17),(KD.U70,KD.DR70),(KD.U67,KD.DR67),(KD.SW,KD.DR26)):
    for _n,_m,_p in _L: M[_n]=drape(Polygon([_u_.W(*p) for p in _p]).buffer(-.25).buffer(.25).difference(_zm),.08 if _n[-2:]=='_b' else .06);KD_dm[_n]=_m
M['Rondo_kup']=drape(Polygon(KD.RONDO).buffer(-.8).buffer(.8).difference(_zm).difference(Polygon(KD.wyspa(.97))),.085);KD_dm['Rondo_kup']='Pobocze'
MOD={58:('Bud_058_',g58,G58,(dom58.U58.B,dom58.U58.ex,dom58.U58.ey),7.9),916:('Granice_',g916,G916,_sw,0),2:('Bud_002_',g2,G2,(K4.U2.B,K4.U2.ex,K4.U2.ey),8.9),118:('Bud_118_',g118,G118,(K4.U118.B,K4.U118.ex,K4.U118.ey),6.4),915:('Wjazd_grawerska43_',g915,G915,_sw,0),79:('Bud_079_',g79,G79,(K3.U79.B,K3.U79.ex,K3.U79.ey),8.2),13:('Bud_013_',g13,G13,(K3.U13.B,K3.U13.ex,K3.U13.ey),8.3),141:('Bud_141_warsztat_',g141,G141,(K3.U141.B,K3.U141.ex,K3.U141.ey),4.2),24:('Bud_024_wulkanizacja_',g24,G24,(K3.U24.B,K3.U24.ex,K3.U24.ey),5.0),914:('Skrzyzowanie_zaplocie_',g914,G914,_sw,0),16:('Bud_016_',g16,G16,(K2.U16.B,K2.U16.ex,K2.U16.ey),8.4),7:('Bud_007_',g7,G7,(K2.U7.B,K2.U7.ex,K2.U7.ey),8.6),23:('Bud_023_',g23,G23,(K2.U23.B,K2.U23.ex,K2.U23.ey),7.3),138:('Bud_138_garaz_',g138,G138,(K2.U138.B,K2.U138.ex,K2.U138.ey),3.3),913:('Laka_kupiecka_',g913,G913,_sw,0),17:('Bud_017_',g17,G17,(KD.U17.B,KD.U17.ex,KD.U17.ey),8.3),70:('Bud_070_',g70,G70,(KD.U70.B,KD.U70.ex,KD.U70.ey),6.4),67:('Bud_067_',g67,G67,(KD.U67.B,KD.U67.ex,KD.U67.ey),8.9),66:('Bud_066_stodola_',g66,G66,(KD.U66.B,KD.U66.ex,KD.U66.ey),8.3),64:('Bud_064_',g64,G64,(KD.U64.B,KD.U64.ex,KD.U64.ey),7.8),911:('Dzialka_26_',g911,G911,_sw,0),912:('Rondo_kupiecka_',g912,G912,_sw,0),72:('Bud_072_',g72,G72,(dom72.Bp,dom72.ex,dom72.ey),9.2),133:('Bud_133_wiata_',g133,G133,(dom133.Bp,dom133.ex,dom133.ey),3.7),98:('Bud_098_hala_',g98,G98,(podw97.B98,podw97.x98,podw97.y98),5.),96:('Bud_096_warsztat_',g96,G96,(podw97.B96,podw97.x96,podw97.y96),4.8),907:('Podworko_remizy_',g907,G907,_sw,0),910:('Skrzyzowanie_kupiecka_',g910,G910,_sw,0),30:('Bud_030_',g30,G30,(dom30.Bp,dom30.ex,dom30.ey),9.3),61:('Bud_061_',g61,G61,(dom61.Bp,dom61.ex,dom61.ey),7.7),906:('Wejscie_pepuli_',g143,G906,fr143,0),144:('Bud_144_szopa_pepuli_',g144,G144,(dom144.Sb,dom144.sx,dom144.sy),4.0),112:('Bud_112_warsztat_matewa_',g112,G112,(dom144.Wb,dom144.wx,dom144.wy),4.4),905:('Podworko_pepuli_',g905,G905,(dom144.Bp,dom144.ex,dom144.ey),0),904:('Podworko_kamyka_',g60b,G60b,(dom60b.Bp,dom60b.ex,dom60b.ey),0),59:('Bud_059_',g59,G59,(dom59.Bp,dom59.ex,dom59.ey),9.4),71:('Bud_071_',g71,G71,(dom71.Bp,dom71.ex,dom71.ey),8.4),76:('Bud_076_',g76,G76,(dom76.Bp,dom76.ex,dom76.ey),10.9),69:('Bud_069_',g69,G69,(dom69.Bp,dom69.ex,dom69.ey),9.9),903:('Ulica_grawerska_',ggr,Ggr,(gra.Bp,gra.ex,gra.ey),0),94:('Bud_094_garaz_',g94,G94,(dom94.Bp,dom94.ex,dom94.ey),5.8),84:('Bud_084_stodola_',g84,G84,(dom84.Bp,dom84.ex,dom84.ey),5.4),88:('Bud_088_dom_',g88,G88,fr88,7.3),101:('Bud_101_dom_',g88,G101,fr88,7.2),77:('Bud_077_dom_',g77,G77,(dom77.Bp,dom77.ex,dom77.ey),7.4),86:('Bud_086_dom_garaz_',g86,G86,(dom86.Bp,dom86.ex,dom86.ey),8.4),125:('Bud_125_',g86,{},(dom86.Bp,dom86.ex,dom86.ey),5.2),68:('Bud_068_stary_dom_',g68,G68,(dom68.Bp,dom68.ex,dom68.ey),8.9),114:('Bud_114_spalona_stodola_',0.,G114,fr114,5.7),902:('Rog_sobieskiego_',0.,GR,(rog.Bp,rog.ex,rog.ey),0),6:('Bud_006_remiza_osp_',g6,G6,(dom6.Bp,dom6.ex,dom6.ey),9.2),97:('Bud_097_mur_graffiti_',g6,G97,(dom6.Bp,dom6.ex,dom6.ey),3.0),121:('Bud_121_',g6,{},(dom6.Bp,dom6.ex,dom6.ey),3.0),73:('Bud_073_sklep_wieza_',g73,G73,(dom73.Bp,dom73.ex,dom73.ey),5.8),82:('Bud_082_dom_',g82,G82,(dom82.Bp,dom82.ex,dom82.ey),7.0),18:('Bud_018_hala_rampa_',g18,G18,(dom18.Bp,dom18.ex,dom18.ey),6.4),901:('Skrzyzowanie_',0.,GS,(skrz.Bp,skrz.ex,skrz.ey),0),900:('Zielen_zaplocie_',g143,GL,fr143,0),60:('Bud_060_dom_kamyka_',g60,G60,(dom60.Bp,dom60.ex,dom60.ey),8.3),78:('Bud_078_dom_lucyny_',g78,G78,fr78,10.1),128:('Bud_128_wiata_lucyny_',g78,{},fr78,3.4),80:('Bud_080_dom_matewa_',g80,G80,(dom80.Bp,dom80.ex,dom80.ey),7.9),92:('Bud_092_garaz_bastuli_',g62,G92,fr62,5.2),91:('Bud_091_bastula_',g62,G91,fr62,3.8),143:('Bud_143_dom_pepuli_',g143,G143,fr143,4.4),85:('Bud_085_dom_maryski_',g143,G85,fr143,8.4),81:('Bud_081_dom_bubunia_',g81,G81,fr81,6.4),145:('Bud_145_garaz_bubunia_',g145,G145,fr145,4.2)}
import blaszaki;_nb={}
for _i,(_k,_p) in enumerate([(k,p) for k,p in B if (lambda P:P.geom_type=='Polygon' and area.buffer(-1).contains(P))((lambda P:P if P.is_valid else P.buffer(0))(Polygon(p)))],1): _nb[_i]=list((lambda P:P if P.is_valid else P.buffer(0))(Polygon(_p)).exterior.coords)[:-1]
for _i,(_g,_G,_f,_t) in blaszaki.zrob(zt,_nb).items(): MOD[_i]=('Bud_%03d_garaz_'%_i,_g,_G,_f,_t)
def hip(poly,eave_h,pitch,over):
    poly=poly if poly.exterior.is_ccw else Polygon(list(poly.exterior.coords)[::-1]); co=np.array(poly.exterior.coords)[:-1]; gr=zt(co[:,0],co[:,1]);g0=gr.mean();base=gr.min()-.6;tp=np.tan(np.radians(pitch))
    rr=poly.minimum_rotated_rectangle.buffer(over,join_style=2);c=np.array(rr.exterior.coords)[:4];e=[c[1]-c[0],c[2]-c[1]];L=[np.hypot(*q) for q in e]
    if L[0]<L[1]: c=np.roll(c,-1,0);e=[c[1]-c[0],c[2]-c[1]];L=L[::-1]
    u=e[0]/L[0];v=e[1]/L[1];h=L[1]/2;r0=c[0]+u*h+v*h;r1=c[1]-u*h+v*h
    dist=lambda P:np.maximum(0,np.minimum(np.minimum((P-c[0])@v,L[1]-(P-c[0])@v),np.minimum((P-c[0])@u,L[0]-(P-c[0])@u)))
    hr=lambda P:g0+eave_h+(dist(P)-over)*tp
    reg=[Polygon([c[0],c[1],r1,r0]),Polygon([c[1],c[2],r1]),Polygon([c[2],c[3],r0,r1]),Polygon([c[3],c[0],r0])]
    o=poly.buffer(over,join_style=2,mitre_limit=2.5);V=[];F=[];N=0;th=.18
    def put(a,f):
        nonlocal N; V.append(a);F.append(f+N);N+=len(a)
    for g in reg:
        for q in polys(o.intersection(g)):
            if q.area<.01: continue
            a,f=tri(q);a3=np.column_stack([a,hr(a)+th]);f=up(a3,f);put(a3,f);put(a3-[0,0,th],f[:,::-1])
    def ring(cc,fn):
        for a,b in zip(cc,np.roll(cc,-1,0)):
            n=max(1,int(np.hypot(*(b-a))/.5)); P=[a+(b-a)*i/n for i in range(n+1)]
            for p,q in zip(P[:-1],P[1:]): fn(p,q)
    oc=np.array((o if o.exterior.is_ccw else Polygon(list(o.exterior.coords)[::-1])).exterior.coords)[:-1]
    ring(oc,lambda p,q:put(np.array([[*p,float(hr(p))],[*q,float(hr(q))],[*q,float(hr(q))+th],[*p,float(hr(p))+th]]),np.array([[0,1,2],[0,2,3]])))
    roof=trimesh.Trimesh(np.vstack(V),np.vstack(F),process=False);V=[];F=[];N=0
    ring(co,lambda p,q:put(np.array([[*p,base],[*q,base],[*q,float(hr(q))-.02],[*p,float(hr(p))-.02]]),np.array([[0,1,2],[0,2,3]])))
    return trimesh.Trimesh(np.vstack(V),np.vstack(F),process=False),roof,g0,float(roof.vertices[:,2].max()-g0)
HIP={30:(5.3,27),77:(5.9,24),112:(2.5,16),59:(3.3,30)}
RF={30:'Dach_malina',59:'Dach_malina',77:'Dach_grafit',112:'Dach_braz',89:'Dach_braz'}
blds=[];fire=Point(141.4,-221.1)
for k,p in B:
    P=Polygon(p); P=P if P.is_valid else P.buffer(0)
    if P.geom_type!='Polygon' or not area.buffer(-1).contains(P): continue
    a=P.area; lv=int(k[1:]) if k[1:] else 0; rr=P.minimum_rotated_rectangle; L=LineString(rr.exterior.coords[:3]); e=np.array(rr.exterior.coords);w=min(np.hypot(*(e[1]-e[0])),np.hypot(*(e[2]-e[1])))
    if P.distance(fire)<3 and a>100: cls,ev,pi,fl,ov='remiza',8.,0,True,0
    elif a<42: cls,ev,pi,fl,ov='garaz',2.5,8,a<20,.15
    elif a>450: cls,ev,pi,fl,ov='hala',5.5,9,w>28,.2
    elif k[0]=='o': cls,ev,pi,fl,ov='gospodarczy',3.2,25,False,.3
    else: cls='dom';ev=2.8*(lv or 2)+.2;pi=min(38,np.degrees(np.arctan(4.5/(w/2))));fl=False;ov=.5
    i=len(blds)+1
    wa,ro,g0,tot=building(P,ev,pi,fl,ov)
    if i in HIP: wa,ro,g0,tot=hip(P,*HIP[i],.55)
    if i in MOD: g0,tot=MOD[i][1],MOD[i][4]
    if i==62: tot=9.3
    nm=('Remiza_OSP' if cls=='remiza' else f'Bud_{i:03d}_{cls}'); blds.append((nm,cls,wa,ro)); c=P.centroid
    info.append(dict(nazwa=nm,typ=cls,x_cm=round(c.x*100),y_cm=round(-c.y*100),z_cm=round(g0*100),pow_m2=round(a),wys_m=round(tot,1)))
# --- drzewa (orientacyjne)
rng=np.random.default_rng(7);occ=unary_union([main.buffer(1.5),yd.buffer(1),serv.buffer(1),foot.buffer(.5)]+[Polygon(p).buffer(2.5) for k,p in B if Polygon(p).is_valid]);po=prepared.prep(occ)
TV=[];TF=[];TC=[];n=0;seen=[]
ico=trimesh.creation.icosphere(subdivisions=1)
AT=[(270,90,130),(430,60,95),(130,70,75),(40,330,60),(215,470,100),(475,290,95),(560,360,80),(720,330,50),(770,470,60),(815,640,60),(760,560,45),(1490,700,75),(1560,1150,85),(1380,1290,100),(1460,1250,70),(865,1330,70),(650,1320,60),(745,1265,55),(570,1385,45),(1235,1395,60),(1190,1570,70),(1280,1640,110),(1390,1700,80),(130,1240,42),(190,1340,66),(60,1630,75),(185,1490,45),(120,1030,80)]
from shapely.strtree import STRtree
mine=[dom62.toW(*q) for q in [(15,-1.4),(11.2,-8.7),(12.2,14.7),(7.4,15.6),(7.8,21.6),(8.4,25.4),(12.7,17.8)]]+[dom143.toW(*q) for q in [(3.85,-7.9),(2.7,-11.2),(2.5,-15.5),(3.5,-15.5),(-7.3,-17.4),(-11.7,-14.7),(-11.4,-6.3)]]
yards=unary_union([bf.buffer(1.1),main.buffer(.9),yd.buffer(.3)]);AER=[]
_l=lambda q:(np.array(q)-dom143.Bp)@np.array([dom143.ex,dom143.ey]).T
for px,py,rp in AT:
    r_=rp/23
    if r_<=0: continue
    c_=np.array(AX(px,py)); n_=1 if r_<3.2 else 3
    for j_ in range(n_):
        q=c_ if n_==1 else c_+r_*.5*np.array([np.cos(j_*2.1+px),np.sin(j_*2.1+px)]); rr_=r_ if n_==1 else r_*.62
        if (lambda t:-13<t[0]<19 and -21<t[1]<24)(_l(q)) or yards.contains(Point(q)) or any(np.hypot(*(q-m))<1.8 for m in mine): continue
        AER.append([*q,float(zt(*q)),float(np.clip(rr_/.31,3,10.5))])
trees=[];KOR=[];KON=[];rk=np.random.default_rng(44)
for x_,y_,z_,h_ in AER:
    R_=h_*.31;KON.append(trimesh.creation.cylinder(radius=.035*h_**.85,segment=[[x_,y_,z_-.3],[x_,y_,z_+h_*.55]],sections=6))
    for j_ in range(6):
        a_=j_*2.4+x_;rr_=0 if j_==0 else R_*.52;c_=np.array([x_+np.cos(a_)*rr_,y_+np.sin(a_)*rr_,z_+h_*(.72 if j_==0 else rk.uniform(.42,.68))]);q_=R_*(.72 if j_==0 else rk.uniform(.5,.68))
        if j_: KON.append(trimesh.creation.cylinder(radius=.012*h_**.8,segment=[[x_,y_,z_+h_*.34],c_],sections=4))
        v_=ico.vertices*(1+.16*np.sin(ico.vertices@rk.normal(0,5,3))+.12*np.sin(ico.vertices@rk.normal(0,9,3)))[:,None]*[q_,q_,q_*.86]; KOR.append(trimesh.Trimesh(v_+c_,ico.faces,process=False))
print('drzewa z lotu ptaka',len(AER))
for k,p in A:
    sp={'forest':6,'scrub':6.5,'orchard':7,'plant_nursery':9}.get(k)
    if not sp: continue
    P=Polygon(p).buffer(0).intersection(area.buffer(-3)); 
    if P.is_empty: continue
    pp=prepared.prep(P);x0,y0,x1,y1=P.bounds
    for x in np.arange(x0,x1,sp):
        for y in np.arange(y0,y1,sp):
            q=np.array([x,y])+(0 if k=='orchard' else 1)*rng.uniform(-.45,.45,2)*sp;pt=Point(q)
            if not pp.contains(pt) or po.contains(pt) or any(np.hypot(*(q-s))<4 for s in seen[-400:]): continue
            seen.append(q); h={'forest':rng.uniform(11,17),'scrub':rng.uniform(4,9),'orchard':rng.uniform(3.5,5),'plant_nursery':rng.uniform(2,3)}[k]; trees.append([*q,float(zt(*q)),h])
crown=[];trunk=[]
for x,y,z,h in trees:
    r=h*.3; m=ico.copy(); m.vertices=m.vertices*rng.uniform(.88,1.1,(len(m.vertices),1))*[r,r,h*.36]+[x,y,z+h*.64]; crown.append(m)
    c=trimesh.creation.cylinder(radius=.04*h**.8,height=h*.4+.4,sections=5); c.apply_translation([x,y,z+h*.2-.2]);trunk.append(c)
MT={'Plyta_szara':(.48,.47,.46),'Kostka_szara':(.50,.49,.48),'Ziemia_podw':(.235,.195,.16),'Tynk_pom':(.84,.52,.20),'Woda':(.27,.33,.35),'Asfalt_petla':(.29,.285,.285),'Trawa_pobocze':(.41,.485,.235),'Asfalt_lata':(.24,.235,.235),'Dach_malina':(.60,.15,.18),'Asfalt_stary':(.43,.42,.41),'Plac':(.62,.60,.56),'Kostka':(.60,.44,.37),'Dach_grafit':(.20,.215,.25),'Dach_braz':(.36,.25,.25),'Pobocze':(.50,.46,.39),'Asfalt':(.16,.16,.17),'Dojazd':(.42,.40,.37),'Grunt':(.40,.31,.21),'Chodnik':(.55,.54,.52),'Biala_farba':(.92,.92,.9),'Tynk':(.83,.79,.70),'Tynk_hala':(.70,.71,.71),'Tynk_remiza':(.70,.52,.47),'Dach_czerwony':(.48,.19,.13),'Dach_ciemny':(.23,.22,.22),'Dach_hala':(.44,.45,.45),'Liscie':(.22,.36,.14),'Pien':(.27,.19,.12),'Trawa':(.33,.44,.2)}
lin=lambda c:[*(np.array(c)**2.2),1.]
mats={k:trimesh.visual.material.PBRMaterial(name='M_'+k,baseColorFactor=(np.array(lin(c))*255).astype(np.uint8),metallicFactor=0.,roughnessFactor=.9,doubleSided=False) for k,c in MT.items()}
for k,c in MT.items(): mats[k].baseColorFactor=[int(v*255) for v in lin(c)]
RT=np.array([[1,0,0],[0,0,1],[0,-1,0]])   # ENU -> glTF (E, góra, południe)
def conv(m,mat,flat=True):
    v=m.vertices@RT.T; f=m.faces
    if flat: v=v[f].reshape(-1,3); f=np.arange(len(v)).reshape(-1,3)
    uv=np.column_stack([v[:,0],v[:,2]])
    t=trimesh.Trimesh(v,f,process=False); t.visual=trimesh.visual.TextureVisuals(uv=uv,material=mats[mat]); t.vertex_normals; return t
def save(fn,items,extra=()):
    s=trimesh.Scene()
    for node,parts in items:
        for i,(m,mat) in enumerate(parts):
            s.add_geometry(conv(m,mat),node_name=node+('' if len(parts)==1 else ['_sciany','_dach'][i]),geom_name=node+('' if len(parts)==1 else ['_sciany','_dach'][i]))
    for nm,t in extra: s.add_geometry(t,node_name=nm,geom_name=nm)
    open(fn,'wb').write(s.export(file_type='glb',include_normals=True)); return s
dm={**KD_dm,'Podjazd_72':'Plac','Podjazd_133':'Plac','Podworko_97':'Asfalt_stary','Wjazd_kupiecka':'Plac','Podjazd_30':'Plac','Podjazd_61':'Pobocze','Podworko_ziemia':'Ziemia_podw','Podjazd_60':'Pobocze','Plac_60':'Plac','Podjazd_59':'Plac','Podjazd_71':'Pobocze','Podjazd_76':'Plac','Podjazd_69':'Pobocze','Podjazd_94':'Pobocze','Podjazd_88':'Plac','Podjazd_77':'Kostka','Rog_asfalt':'Asfalt_stary','Rog_chodnik':'Chodnik','Rog_zwir':'Pobocze','Rog_ziemia':'Grunt','Rog_wjazd':'Plac','Podjazd_86':'Plac','Opaska_86':'Plac','Kaluza_68':'Woda','Plac_osp':'Asfalt_stary','Plac_osp_pas':'Plac','Podjazd_82':'Pobocze','Podjazd_szklana':'Pobocze','Lata_asfaltu':'Asfalt_lata','Pobocze_trawa':'Trawa_pobocze','Podjazd_matewa':'Plac','Podjazd_lucyny':'Kostka','Wiata_podloga':'Dojazd','Droga_osiedlowa':'Asfalt_stary','Plac_beton':'Plac','Kostka':'Kostka','Skarpa_bastuli':'Grunt','Podjazd_bastuli':'Dojazd','Pobocze_pepuli':'Pobocze','Droga_asfalt':'Asfalt','Droga_dojazdy':'Dojazd','Droga_gruntowa':'Grunt','Chodniki':'Chodnik','Oznakowanie':'Biala_farba'}
_n=Z.shape[0];_i=np.arange(_n*_n).reshape(_n,_n);_x=np.tile(np.arange(_n)-S,_n).astype(float);_y=np.repeat(np.arange(_n)-S,_n).astype(float);_A,_B,_C,_D=_i[:-1,:-1].ravel(),_i[:-1,1:].ravel(),_i[1:,1:].ravel(),_i[1:,:-1].ravel()
_tm=trimesh.Trimesh(np.column_stack([_x,Z.ravel(),-_y]),np.vstack([np.column_stack([_A,_B,_C]),np.column_stack([_A,_C,_D])]),process=False);_tm.visual=trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(name='M_Teren',baseColorFactor=[int(255*q**2.2) for q in (.38,.47,.22)]+[255],metallicFactor=0.,roughnessFactor=.95))
assert _tm.face_normals[:,1].min()>0;_sc=trimesh.Scene();_sc.add_geometry(_tm,node_name='Teren',geom_name='Teren');open('out/SB4Life_teren.glb','wb').write(_sc.export(file_type='glb',include_normals=True))
save('out/SB4Life_drogi.glb',[(k,[(m,dm[k])]) for k,m in M.items()])
import pickle;pickle.dump([(k,[np.array(g.exterior.coords) for g in getattr(u,'geoms',[u])]) for k,u in (('main',main),('tw',_twarde),('yd',yd))],open('/tmp/drogi.pkl','wb'))
its=[];USUN={108,26,136,105,107,110,104,127,106}      # budynki wyrzucone z mapy na stałe
for i,(nm,cls,w,r) in enumerate(blds):
    if i+1 in USUN: continue
    its.append((nm,[(w,'Tynk_pom' if i+1==30 else {'remiza':'Tynk_remiza','hala':'Tynk_hala'}.get(cls,'Tynk')),(r,RF.get(i+1,'Dach_hala' if cls in('hala','garaz','remiza') else ('Dach_czerwony' if i%3 else 'Dach_ciemny')))]))
ROS=[];KEYN={};SEG=[]
import ploty
def _segmenty(nr,g_,G_,f_):
    for t in G_.pop('PLOT',[]):
        a,b,c=t[0];d_=t[1][2];w=lambda p:np.array([*(p[:2]@np.array(f_[1:3])+f_[0]),p[2]+g_]);SEG.append((nr,w(a),w(b),float(((c-b)[2]+(d_-a)[2])/2)))
_segmenty(62,g62,dom62.G62,(dom62.Bp,dom62.ex,dom62.ey))
for n_,(_,g_,G_,f_,_t) in MOD.items():
    if G_: _segmenty(n_,g_,G_,f_)
MDL=[]
def _moduly(nr,g_,G_,f_):
    for i,(n,x,y,z,a,b,s,t) in enumerate(G_.pop('MODUL',[])):
        w=np.array([x,y])@np.array(f_[1:3])+f_[0];v=np.array([a,b])@np.array(f_[1:3]);MDL.append(dict(n='Modul_%03d_%02d_%s'%(nr,i+1,n),m='Modul_'+n,x=w[0],y=-w[1],z=z+g_,r=round(float(np.degrees(np.arctan2(-v[1],v[0]))),2),s=round(float(s),3),t=round(float(t),3)))
_moduly(62,g62,dom62.G62,(dom62.Bp,dom62.ex,dom62.ey))
for n_,(_,g_,G_,f_,_t) in MOD.items():
    if G_: _moduly(n_,g_,G_,f_)
print('moduly',len(MDL),'kopii',len({p['m'] for p in MDL}),'modeli')
PLM,_kl=ploty.ustaw(SEG);print('ploty',len(SEG),len(PLM),'spadki',_kl,'proporcje',np.round(np.percentile([p['s']/p['t'] for p in PLM if 'siatka' in p['m']],[0,10,50,90,100])*2,2))
SKM=[];SKB=[];SKW={}
def _skrzydla(nr,g_,G_,f_):
    """ruchome skrzydła bram i furtek: osobne siatki z początkiem w zawiasie"""
    R=np.array(f_[1:3])
    for i,e in enumerate(G_.pop('SKRZ',[])):
        n='Brama_%03d_%02d'%(nr,i+1);x,y,z=e['p'];w=np.array([x,y])@R+f_[0];o=np.array([w[0],z+g_,-w[1]]);T,I=[np.array(e[k])@R for k in ('teraz','inaczej')];ang=lambda v:float(np.degrees(np.arctan2(-v[1],v[0])));r=ang(T) if 'mod' in e else 0.
        b=dict(l=[0,0,0],o=[0,0,0]);T_=T/np.hypot(*T);c=T_*e['w']/2
        if e['ruch']=='obrot':
            k=(ang(I)-ang(T)+180)%360-180;b['o']=[0,0,round(float(k),1)]
            if not e['zamk']: c=I/np.hypot(*I)*e['w']/2
        elif e['ruch']=='suw': b['l']=[round(float(I[0])*100,1),round(float(-I[1])*100,1),0]
        else: b['o']=[88,0,0]
        c=np.array([c[0],-c[1]]);a=np.radians(-r);c=np.array([c[0]*np.cos(a)-c[1]*np.sin(a),c[0]*np.sin(a)+c[1]*np.cos(a)])
        b['c']=[round(float(c[0])*100,1),round(float(c[1])*100,1),-90 if e['ruch']=='uchyl' else 115];b['zas']=round(e['w']*50+150)
        if 'mod' in e: m='Modul_'+e['mod']
        else:
            m=n;Gt={k[:-len(e['id'])]:v for k,v in G_.items() if k.endswith(e['id']) and k[-len(e['id'])]=='#'};[G_.pop(k+e['id']) for k in Gt];assert Gt,n
            SKW[m]={k:(v.reshape(-1,3)@RT.T)-o for k,v in dom62.world(g_,Gt,*f_).items()}
            for k,t in dom62.meshes(g_,Gt,*f_): t.apply_translation(-o);SKM.append((m+'|'+k,t))
        SKB.append(dict(n=n,m=m,x=o[0],y=o[2],z=o[1],r=round(r,2),s=e.get('s',1.),t=e.get('t',1.),b=b))
_skrzydla(62,g62,dom62.G62,(dom62.Bp,dom62.ex,dom62.ey))
for n_,(_,g_,G_,f_,_t) in MOD.items():
    if G_: _skrzydla(n_,g_,G_,f_)
print('bramy',len(SKB),'modeli',len({p['m'] for p in SKB}));assert not any('#' in k for _,_,G_,_,_ in MOD.values() for k in G_)
def _wyjmij(nr,g_,G_,f_):
    A,B=dom62.podziel(G_)
    for i,(k,Gt) in enumerate(B.items()):
        kind,_,x,y,z=k.split('~');w=np.array([float(x),float(y)])@np.array(f_[1:3])+f_[0];o=np.array([w[0],float(z)+g_,-w[1]])
        ms=dom62.meshes(g_,Gt,*f_)
        for m,t in ms: t.apply_translation(-o)
        KEYN['Drzewo_%03d_%s_%02d'%(nr,kind,i+1)]=k;ROS.append(('Drzewo_%03d_%s_%02d'%(nr,kind,i+1),o,ms))
    return A
_f62=(dom62.Bp,dom62.ex,dom62.ey);_s62=_wyjmij(62,g62,dom62.G62,_f62)
_MS={n:(pf,g_,_wyjmij(n,g_,G_,f_) if G_ else G_,f_,t_) for n,(pf,g_,G_,f_,t_) in MOD.items()}
d62=dom62.meshes(g62,_s62,*_f62); it62=[i for i,(n,_) in enumerate(its) if n.startswith('Bud_062')][0]; its.pop(it62); its=[t for t in its if t[0]!='Remiza_OSP' and not (t[0][:4]=='Bud_' and int(t[0][4:7]) in MOD)]; dmod=[(pf+m,t) for pf,g_,G_,f_,_ in _MS.values() for m,t in (dom62.meshes(g_,G_,*f_) if G_ else [])]
_al=[('Bud_062_dom_bastuli_'+m,t) for m,t in d62]+dmod;_al=[(n[:-len(t.visual.material.name[2:])-1]+'|'+t.visual.material.name[2:],t) for n,t in _al];_pf=sorted({n.split('|')[0] for n,t in _al});_gr={p:i%5 for i,p in enumerate(_pf)};print('grupy',_gr)
ITS=[(nm+'|'+mat,conv(m,mat)) for nm,p in its for m,mat in p]
if 1: print('modele',{n:round(g_,2) for n,(_,g_,*_r) in MOD.items()},sum(len(t.faces) for _,t in dmod)); sc=trimesh.Scene();[sc.add_geometry(t,node_name=m,geom_name=m) for m,t in dmod]; open('Modele.glb','wb').write(sc.export(file_type='glb',include_normals=True)); print('dom62 poziom',g62,[round(float(zt(*p)),2) for p in dom62.FP],sum(len(t.faces) for _,t in d62))
sc=trimesh.Scene();[sc.add_geometry(t,node_name='Dom_Bastuli_'+m,geom_name='Dom_Bastuli_'+m) for m,t in d62];open('Dom_Bastuli.glb','wb').write(sc.export(file_type='glb',include_normals=True))
# --- drzewa: każde osobno, podstawa w (0,0,0); położenia w SB4Life_drzewa.json
def _mat(n): return mats[n]
def _siatka(T,n):
    m=trimesh.util.concatenate(T);m=conv(m,n);return m
MIEJ=[dict(n=n,m=n,x=o[0],y=o[2],z=o[1],r=0,s=1) for n,o,_ in ROS];CZ=[(n+'|'+m,t) for n,_,ms in ROS for m,t in ms]
k_=0
for i,(x_,y_,z_,h_) in enumerate(AER):
    n_='Drzewo_aleja_%02d'%(i+1);K=KOR[i*6:i*6+6];P_=KON[i*6:i*6+6]
    for T,m in ((K,'Liscie'),(P_,'Pien')):
        c=trimesh.util.concatenate([t.copy() for t in T]);c.apply_translation([-x_,-y_,-z_]);CZ.append((n_+'|'+m,conv(c,m)))
    MIEJ.append(dict(n=n_,m=n_,x=x_,y=-y_,z=z_,r=0,s=1))
rv=np.random.default_rng(12);WZ=8
for w in range(WZ):
    T=[]
    for j in range(6):
        a_=j*2.4+w;rr_=0 if j==0 else 1.55;c_=np.array([np.cos(a_)*rr_,np.sin(a_)*rr_,7.3 if j==0 else rv.uniform(4.4,6.9)]);q_=rv.uniform(1.9,2.3) if j==0 else rv.uniform(1.45,2.0)
        v_=ico.vertices*(1+.16*np.sin(ico.vertices@rv.normal(0,5,3))+.12*np.sin(ico.vertices@rv.normal(0,9,3)))[:,None]*[q_,q_,q_*(1.15 if w%3==0 else .9)];T.append(trimesh.Trimesh(v_+c_,ico.faces,process=False))
    CZ.append(('Drzewo_las_%s|Liscie'%'ABCDEFGH'[w],conv(trimesh.util.concatenate(T),'Liscie')));CZ.append(('Drzewo_las_%s|Pien'%'ABCDEFGH'[w],conv(trimesh.creation.cylinder(radius=.23,segment=[[0,0,-.4],[0,0,5.6]],sections=7),'Pien')))
for i,(x,y,z,h) in enumerate(trees): MIEJ.append(dict(n='Drzewo_las_%03d'%(i+1),m='Drzewo_las_'+'ABCDEFGH'[i%WZ],x=x,y=-y,z=z,r=round(float(rv.uniform(0,360)),1),s=round(h/10,3)))
def glb_scal(fn,czesci):
    """części 'nazwa|materiał' łączy w jedną siatkę z kilkoma materiałami (sama zmiana opisu glTF)"""
    import struct
    s=trimesh.Scene()
    for n,t in czesci: s.add_geometry(t,node_name=n,geom_name=n)
    d_=s.export(file_type='glb',include_normals=True);L=struct.unpack('<I',d_[12:16])[0];J=json.loads(d_[20:20+L]);R_=d_[20+L:];M_={}
    for m in J['meshes']: M_.setdefault(m['name'].split('|')[0],[]).extend(m['primitives'])
    J['meshes']=[dict(name=n,primitives=p) for n,p in M_.items()];J['nodes']=[dict(name=n,mesh=i) for i,n in enumerate(M_)];J['scenes']=[dict(nodes=list(range(len(M_))))];J['scene']=0
    js=json.dumps(J,separators=(',',':')).encode();js+=b' '*(-len(js)%4);o=b'glTF'+struct.pack('<II',2,20+len(js)+len(R_))+struct.pack('<I',len(js))+b'JSON'+js+R_;open(fn,'wb').write(o);return list(M_)
glb_scal('out/SB4Life_budynki.glb',ITS)
for _k in range(5): glb_scal('out/SB4Life_modele_%d.glb'%(_k+1),[(n,t) for n,t in _al if _gr[n.split('|')[0]]==_k])
# podmiana na modele z paczki; wysokość i szerokość jak w katalogu
import paczka,katalog
_wym={}
for n,t in CZ:
    a,m=n.split('|');q=_wym.setdefault(a,[np.full(3,9e9),np.full(3,-9e9),[]]);q[0]=np.minimum(q[0],t.bounds[0]);q[1]=np.maximum(q[1],t.bounds[1]);q[2].append(m)
_sc=dom62.toW(5.4,-.1);KAT=[];ZOST=set();NM=[];rr_=np.random.default_rng(8)
for i,p in enumerate(MIEJ):
    lo,hi,mt_=_wym[p['m']];h=float(hi[1])*p['s'];w=float(max(hi[0]-lo[0],hi[2]-lo[2]))*p['s'];o,g,c=katalog.opis(p['n'],mt_,h);x,y=float(p['x']),-float(p['y'])
    if '_jemiolowe_' in p['n'] or np.hypot(x-_sc[0],y-_sc[1])<.4: ZOST.add(p['n']);NM.append(dict(p,t=p['s']));KAT.append([p['n'],o,g,c,round(h,1),round(w,1),round(x,1),round(-y,1),'mój']);continue
    l='_las_' in p['n'];M_=paczka.las(h,i) if l else paczka.dobierz(g,h,w,i);H_,W_=paczka.wymiar(M_);sh=h/H_;sw=sh if l else float(np.clip(w/W_,sh*.65,sh*1.5))
    NM.append(dict(n=p['n'],m='Drzewo_'+M_.replace(' ','_'),x=x,y=-y,z=float(zt(x,y))-.05*min(1,sh),r=round(float(rr_.uniform(0,360)),1),s=round(sw,3),t=round(sh,3)));KAT.append([p['n'],o,g,c,round(h,1),round(sw*W_,1),round(x,1),round(-y,1),M_])
_u={}
MIEJ_=[(p,k_) for p,k_ in zip(NM,KAT) if not (p['n'].startswith('Drzewo_aleja') and Polygon([(-13.5,-20),(-2,-11),(3,-13),(6,-34),(-8,-34)]).contains(Point(p['x'],-p['y']))) and not p['n'] in ('Drzewo_006_krzak_02','Drzewo_006_lisciaste_06','Drzewo_006_lisciaste_07','Drzewo_006_lisciaste_08','Drzewo_006_lisciaste_09')];NM=[a for a,_ in MIEJ_];KAT=[b for _,b in MIEJ_]
for (M_,x,y,h,w,o),_g in [(t_[:6],t_[6:]) for t_ in rog.DRZEWA+[('Pine',x,y,h,h*.52,'Sosna zwyczajna') for x,y,h in dom77.SOSNY]+[('Fruit tree',*dom77.toW(12.9,-2.6),3.8,3.6,'Drzewo owocowe'),('Hedge cypress',*dom88.toW(14.3,-.9),4.4,2.6,'Świerk lub jałowiec'),('Birch',*dom88.toW(-13.6,-7.0),7.5,4.2,'Brzoza brodawkowata')]+dom84.DRZ+dom94.DRZ+dom76.DRZ+dom69.DRZ+gra.DRZ+dom71.DRZ+dom59.DRZ+dom60b.DRZ+dom144.DRZ+dom61.DRZ+dom30.DRZ+dom72.DRZ+dom133.DRZ+podw97.DRZ+kupiecka.DRZ+KD.DRZ+K2.DRZ+K3.DRZ+K4.DRZ+dom58.DRZ]:
    o2='Dom 77' if y>-45 else 'Domy 84, 88 i 101' if y>-105 else 'Dom 68' if y>-155 else 'Róg Grawerskiej i Sobieskiego';p_='077' if y>-45 else '084' if y>-105 else '068' if y>-155 else '902';p_,o2=_g or (p_,o2);_u[p_]=_u.get(p_,0)+1;n_='Drzewo_%s_%s_%02d'%(p_,M_.split()[-1].lower(),_u[p_]);H_,W_=paczka.wymiar(M_);sh=h/H_;sw=float(np.clip(w/W_,sh*.6,sh*1.7))
    NM.append(dict(n=n_,m='Drzewo_'+M_.replace(' ','_'),x=x,y=-y,z=float(zt(x,y))-(1.0 if M_=='Cypress' else .05),r=round(float(rr_.uniform(0,360)),1),s=round(sw,3),t=round(sh,3)));KAT.append([n_,o2,o,'prawdopodobny',round(float(h),1),round(sw*W_,1),round(float(x),1),round(float(-y),1),M_])
glb_scal('out/SB4Life_ploty.glb',ploty.moduly(_kl)+moduly.glb_czesci({p['m'][6:] for p in MDL+SKB if p['m'].startswith('Modul_')}))
MIEJ=NM;json.dump(KAT,open('katalog.json','w'),ensure_ascii=False);CZ=[(n,t) for n,t in CZ if n.split('|')[0] in ZOST]
GAT=sorted({k[8] for k in KAT}-{'mój'});open('out/SB4Life_drzewa_paczka.glb','wb').write(paczka.glb(*paczka.zapisz('',GAT)));PNM=['Drzewo_'+g.replace(' ','_') for g in GAT]
_nz=glb_scal('out/SB4Life_drzewa.glb',CZ)+PNM;assert {p['m'] for p in MIEJ}==set(_nz);assert len({p['n'] for p in MIEJ})==len(MIEJ)
json.dump([dict(n=p['n'],m=p['m'],x=round(float(p['x'])*100,1),y=round(float(p['y'])*100,1),z=round(float(p['z'])*100,1),r=p['r'],s=p['s'],t=p['t']) for p in MIEJ+PLM+MDL]+[dict(n=p['n'],m=p['m'],x=round(float(p['x'])*100,1),y=round(float(p['y'])*100,1),z=round(float(p['z'])*100,1),r=p['r'],s=p['s'],t=p['t'],b=p['b']) for p in SKB],open('out/SB4Life_drzewa.json','w'),indent=0);print('rosliny',len(ROS),'miejsc',len(MIEJ),'siatek',len(_nz))
ax2=np.arange(0,505,2);n=len(ax2);VV=np.column_stack([np.tile(ax[ax2],n),np.repeat(ax[ax2],n),Z[np.ix_(ax2,ax2)].ravel()])
np.savez('prev.npz',Z=Z,trees=np.array(trees));json.dump([b_ for b_ in info if int(b_['nazwa'][4:7] if b_['nazwa'][:4]=='Bud_' else 0) not in USUN],open('budynki.json','w'),ensure_ascii=False)
rep={k:(len(m.faces),m.bounds.round(1).tolist()) for k,m in M.items()}
print('H0',H0,'Z',Z.min().round(2),Z.max().round(2));print(rep);print(len(blds),'bud',len(trees),'drzew');
from collections import Counter;print(Counter(b[1] for b in blds))
bad=[b[0] for b in blds if not np.isfinite(b[3].vertices).all()];print('bad',bad)
# --- dane podglądu
import base64
q=lambda a:base64.b64encode(np.round(np.asarray(a)*100).astype('<i2').tobytes()).decode()
def soup(ms): return np.vstack([ (m.vertices@RT.T)[m.faces].reshape(-1,3) for m in ms])
grp={}
for k,m in M.items(): grp.setdefault(dm[k],[]).append(m)
for nm,its2 in its:
    for m,mat in its2: grp.setdefault(mat,[]).append(m)
def _plain(W):
    o={}
    for k,v in W.items(): o.setdefault(k.split('@')[0],[]).append(v.reshape(-1,3))
    return {k:np.concatenate(v) for k,v in o.items()}
_kz={KEYN[n] for n in ZOST};glb_scal('out/SB4Life_bramy.glb',SKM)
_bez=lambda G:{k:v for k,v in G.items() if '@' not in k or k.split('@',1)[1] in _kz}
W62=_plain(dom62.world(g62,_bez(dom62.G62)))
for _,g_,G_,f_,_t in MOD.values():
  for k,v in (_plain(dom62.world(g_,_bez(G_),*f_)) if G_ else {}).items(): W62[k]=np.concatenate([W62[k].reshape(-1,3),v.reshape(-1,3)]) if k in W62 else v
_bl=[p for p in MIEJ if p['m'] in PNM and '_las_' not in p['n']];_pg=sorted({p['m'] for p in _bl});_pk=paczka.glb(*paczka.zapisz('',[g for g in GAT if 'Drzewo_'+g.replace(' ','_') in _pg],True));print('podglad drzew',len(_bl),len(_pk)/1e6)
_pc,_ps=ploty.podglad(PLM);W62['Plot_czarny']=np.concatenate([np.asarray(W62.get('Plot_czarny',np.zeros((0,3)))).reshape(-1,3),_pc.reshape(-1,3)]);W62['Siatka_plot']=_ps.reshape(-1,3);dom62.COL['Siatka_plot']=(.05,.05,.055)
import io;from PIL import Image as _I;_b=io.BytesIO();_K=ploty._K;_I.fromarray(np.dstack([np.full(_K.shape,v,np.uint8) for v in (16,16,17)]+[_K]),'RGBA').save(_b,'PNG');[W62.__setitem__(k,np.concatenate([W62[k].reshape(-1,3),v]) if k in W62 else v) for k,v in moduly.podglad(MDL).items()]
for p in SKB:
    if p['m'].startswith('Modul_') and p['m'] not in SKW: SKW[p['m']]={k:np.asarray(v).reshape(-1,3)@RT.T for k,v in moduly.bryla(p['m'][6:]).items()}
_bn=sorted(SKW)
D=dict(bg=[[[dom62.COL[k],q(v)] for k,v in SKW[n].items() if k not in('Siatka','Siatka_zielona')] for n in _bn],br=[[p['n'],_bn.index(p['m']),round(float(p['x']),2),round(float(p['z']),2),round(float(p['y']),2),p['r'],p['s'],p['t'],p['b']['l'],p['b']['o']] for p in SKB],kf=base64.b64encode(_b.getvalue()).decode(),pg=base64.b64encode(_pk).decode(),pd=[[_pg.index(p['m']),round(p['x'],2),round(p['z'],2),round(p['y'],2),p['r'],p['s'],p['t']] for p in _bl],pn=_pg,m={**{k:dict(c=MT[k],v=q(soup(v))) for k,v in grp.items()},**{k:dict(c=dom62.COL[k],v=q(v@RT.T)) for k,v in W62.items() if k not in('Siatka','Siatka_zielona')}},t=q(Z[::-1][::2,::2]),n=253,tr=[[round(float(v),1) for v in t] for t in trees],
 lab=[[n,round(float(x),1),round(float(zt(x,y))+o,1),round(float(-y),1),c] for n,x,y,o,c in [('Zapłocie Małe × Grawerska',0,0,9,'key'),('Remiza OSP',141,-221,14,'key'),('Dom Bastuli',-17.5,10.5,12.5,'key'),('Sobieskiego',-60,-224,3,''),('Sobieskiego',196,-134,3,''),('Zapłocie Małe',-125,-95,3,''),('Zapłocie Małe',100,117,3,''),('Grawerska',-39,133,3,''),('Grawerska',62,-130,3,''),('Kupiecka',122,-30,3,''),('Przystanek',125.5,-198.1,5,'bus'),('Przystanek',107.7,-206.2,5,'bus')]])
json.dump(D,open('view.json','w'),separators=(',',':'),ensure_ascii=False);print(os.path.getsize('view.json'))
