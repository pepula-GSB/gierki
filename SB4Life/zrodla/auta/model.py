# Bastillo: trzydrzwiowy hatchback, własny projekt. Układ: x do przodu, y w lewo, z w górę (cm), z=0 na jezdni.
import numpy as np, json, struct, sys, io, os, pickle
PEP=os.environ.get('AUTO')=='pepulot'
LAMPY=os.environ.get('LAMPY','b');LT=os.environ.get('LT','f')
_LP={'a':(lambda y:65.5+.13*(y-40)+.0015*(y-40)**2,lambda y:72.0+.16*(y-40)+.0008*(y-40)**2),
     'b':(lambda y:59.4+.22*(y-40)+.0012*(y-40)**2,lambda y:72.4+.07*(y-40)+.0006*(y-40)**2),
     'c':(lambda y:63.6+.10*(y-40),lambda y:76.0+.11*(y-40)),
     'd':(lambda y:66.0+.12*(y-40)+.0012*(y-40)**2,lambda y:72.4+.15*(y-40)+.0008*(y-40)**2)}
LDOL,LGOR=_LP[LAMPY]

OSP,OST,R_,TOR=122.,-138.,31.5,75.
S=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(v,float)-a)/(b-a),0,1));G=lambda v,m,s:np.exp(-((np.asarray(v,float)-m)/s)**2)
from scipy.interpolate import PchipInterpolator as PI
class Siat:
    """siatka z normalnymi; cięcie wzdłuż funkcji f=0"""
    def __init__(s,P,F,N=None):
        s.P=np.asarray(P,float);s.F=np.asarray(F,int).reshape(-1,3)
        if N is None:
            c=np.cross(s.P[s.F[:,1]]-s.P[s.F[:,0]],s.P[s.F[:,2]]-s.P[s.F[:,0]]);N=np.zeros_like(s.P)
            for k in range(3): np.add.at(N,s.F[:,k],c)
            N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
        s.N=N
    def tnij(s,fn):
        """(część z fn>0, część z fn<0)"""
        f=np.asarray(fn(s.P),float).copy();f[abs(f)<1e-7]=1e-7;pos=f>0;c=pos[s.F].sum(1);a=s.F[c==3];b=s.F[c==0];P=[s.P];N=[s.N];new=len(s.P);key={};X=[];Y=[]
        def mid(i,j):
            nonlocal new
            k=(i,j) if i<j else (j,i)
            if k not in key: t=f[k[0]]/(f[k[0]]-f[k[1]]);X.append(s.P[k[0]]*(1-t)+s.P[k[1]]*t);Y.append(s.N[k[0]]*(1-t)+s.N[k[1]]*t);key[k]=new;new+=1
            return key[k]
        A,B=[],[]
        for t in s.F[(c==1)|(c==2)]:
            p=pos[t];i=int(np.where(p==(p.sum()==1))[0][0]);q,r,w=t[i],t[(i+1)%3],t[(i+2)%3];u,v=mid(q,r),mid(q,w);jed=[[q,u,v]];dwa=[[u,r,w],[u,w,v]]
            if p.sum()==1: A+=jed;B+=dwa
            else: B+=jed;A+=dwa
        if X: P.append(np.array(X));Y=np.array(Y);N.append(Y/(np.linalg.norm(Y,axis=1,keepdims=True)+1e-12))
        P=np.vstack(P);N=np.vstack(N);z=lambda a,b:Siat(P,np.vstack([a,np.array(b,int).reshape(-1,3)]),N).czysc();return z(a,A),z(b,B)
    def zagesc(s,fn,cel=.62,it=7):
        """dzieli krawędzie blisko linii fn=0, żeby wąska szczelina miała z czego się wyciąć"""
        P,N,F=s.P,s.N,s.F
        for _ in range(it):
            f=abs(np.asarray(fn(P),float));e=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);u,iv=np.unique(e,axis=0,return_inverse=True);iv=iv.ravel().reshape(3,-1).T;l=np.linalg.norm(P[u[:,0]]-P[u[:,1]],axis=1);zn=(l>cel)&(np.minimum(f[u[:,0]],f[u[:,1]])<l*.72+.35)
            if not zn.any(): break
            # najdłuższa krawędź trójkąta z jakąś zaznaczoną też jest dzielona (ładniejsze trójkąty)
            for _ in range(3): t=zn[iv].any(1);d=iv[np.arange(len(F)),l[iv].argmax(1)];zn[d[t]]=True
            m=-np.ones(len(u),int);k=np.where(zn)[0];m[k]=len(P)+np.arange(len(k));P=np.vstack([P,(P[u[k,0]]+P[u[k,1]])/2]);q=N[u[k,0]]+N[u[k,1]];N=np.vstack([N,q/(np.linalg.norm(q,axis=1,keepdims=True)+1e-12)])
            M=m[iv];c=(M>=0).sum(1);O=[F[c==0]]
            for r in range(3):
                a,b,w=F[:,r],F[:,(r+1)%3],F[:,(r+2)%3];ab,bw,wa=M[:,r],M[:,(r+1)%3],M[:,(r+2)%3]
                i=(c==1)&(ab>=0);O+=[np.c_[a[i],ab[i],w[i]],np.c_[ab[i],b[i],w[i]]]
                i=(c==2)&(wa<0);O+=[np.c_[a[i],ab[i],w[i]],np.c_[ab[i],bw[i],w[i]],np.c_[ab[i],b[i],bw[i]]]
            i=c==3;a,b,w=F[i].T;ab,bw,wa=M[i].T;O+=[np.c_[a,ab,wa],np.c_[ab,b,bw],np.c_[wa,bw,w],np.c_[ab,bw,wa]];F=np.vstack(O)
        return Siat(P,F,N)
    def czysc(s):
        u,i=np.unique(s.F,return_inverse=True);return Siat(s.P[u],i.reshape(-1,3),s.N[u])
    def brzeg(s):
        e=np.concatenate([s.F[:,[0,1]],s.F[:,[1,2]],s.F[:,[2,0]]]);k=np.sort(e,1);_,i,c=np.unique(k,axis=0,return_index=True,return_counts=True);return e[i[c==1]]
    def odsun(s,h,sciana=True):
        """przesuwa wzdłuż normalnej o h; zwraca (przesunięta, ścianka po brzegu)"""
        Q=Siat(s.P+s.N*h,s.F,s.N);e=s.brzeg();W=[]
        if len(e): a,b=e.T;P=np.vstack([s.P[a],s.P[b],Q.P[b],Q.P[a]]);n=len(a);i=np.arange(n);F=np.vstack([np.c_[i,i+n,i+2*n],np.c_[i,i+2*n,i+3*n]]);F=F if h<0 else F[:,::-1];F=F[:,::-1];W=Siat(P,F)
        return Q,W
MAT={}
def dod(m,s):
    if isinstance(s,Siat) and len(s.F): MAT.setdefault(m,[]).append(s)
def hull(m,P,gl=False):
    import trimesh
    h=trimesh.convex.convex_hull(np.array(P,float));T=np.array(h.triangles);dod(m,Siat(T.reshape(-1,3),np.arange(len(T)*3)) if not gl else Siat(h.vertices,h.faces))
def obrot(m,prof,os=(0,1,0),c=(0,0,0),n=32,kat=None):
    """bryła obrotowa: prof [(promień, wzdłuż osi)]; ostre krawędzie = powtórzony punkt"""
    os=np.array(os,float);os/=np.linalg.norm(os);u=np.cross(os,[0,0,1.]) if abs(os[2])<.9 else np.array([1.,0,0]);u/=np.linalg.norm(u);v=np.cross(os,u);A=np.linspace(0,2*np.pi,n+1)
    for (r0,h0),(r1,h1) in zip(prof[:-1],prof[1:]):
        if abs(r0-r1)+abs(h0-h1)<1e-6: continue
        d=np.array([h1-h0,-(r1-r0)]);d/=np.hypot(*d);e=u[None]*np.cos(A)[:,None]+v[None]*np.sin(A)[:,None];P=np.vstack([c+e*r0+os*h0,c+e*r1+os*h1]);N=np.vstack([e*d[0]+os*d[1]]*2);i=np.arange(n);F=np.vstack([np.c_[i,i+1,i+n+2],np.c_[i,i+n+2,i+n+1]]);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
        if (f*N[F[:,0]]).sum()<0: F=F[:,::-1]
        dod(m,Siat(P,F,N))
def rura(m,C,r,n=10):
    C=np.array(C,float);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);u=np.cross(T[0],[.31,.5,.81]);u/=np.linalg.norm(u);P=[];r=np.broadcast_to(r,len(C))
    for i in range(len(C)): u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u);w=np.cross(T[i],u);P+=[C[i]+r[i]*(u*np.cos(a)+w*np.sin(a)) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
    F=[]
    for i in range(len(C)-1):
        for q in range(n): a,b=i*n+q,i*n+(q+1)%n;F+=[[a,b,b+n],[a,b+n,a+n]]
    P=np.array(P);P=np.vstack([P,C[0],C[-1]]);k=len(P);F+=[[k-2,(q+1)%n,q] for q in range(n)]+[[k-1,k-2-n+q,k-2-n+(q+1)%n] for q in range(n)];dod(m,Siat(P,F))
def kostka(nx,ny,nz):
    """powierzchnia sześcianu [-1,1]^3 jako jedna siatka; zagęszczenie wg list"""
    V={};P=[];F=[]
    def v(p):
        k=tuple(np.round(p,6))
        if k not in V: V[k]=len(P);P.append(p)
        return V[k]
    ax=[nx,ny,nz]
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3
        for s in (-1,1):
            U,W=ax[b],ax[c];I=np.empty((len(U),len(W)),int)
            for i,x in enumerate(U):
                for j,y in enumerate(W): p=[0,0,0];p[a]=s;p[b]=x;p[c]=y;I[i,j]=v(p)
            for i in range(len(U)-1):
                for j in range(len(W)-1): q=[I[i,j],I[i+1,j],I[i+1,j+1],I[i,j+1]];q=q if s>0 else q[::-1];F+=[[q[0],q[1],q[2]],[q[0],q[2],q[3]]]
    return np.array(P,float),np.array(F)
def zaokr(P,n):
    """łagodzi krawędzie sześcianu; n – osobny wykładnik dla każdej osi"""
    r=(abs(P)**n).sum(1)**(-1./np.mean(n));return P*r[:,None]
gest=lambda k:np.sign(np.linspace(-1,1,k))*(1-(1-abs(np.linspace(-1,1,k)))**1.35)
# ------------------------------------------------------------ bryła dolna
MASKA=PI([-212,-206,-180,-120,-40,40,84,100,130,160,184,198,207,212],[101,103.5,104,102,100,98.5,96,94,89,82,74.5,68,62,57.5] if PEP else [100.6,100.8,101.4,103,102,99,96.5,95,90.5,83.5,76,69.5,62,58]);DNO=PI([-212,-195,-150,-90,60,150,196,212],[35,31,26,21,20,21,25,30])
def szer(x,z):
    w=88.2-3.4*S(96,207,x)**1.4-4.6*S(168,212,x)**2-3.2*S(-120,-212,x)-(3. if PEP else .6)*S(-176,-212,x)**2
    t=1-.060*np.clip((z-70)/36,0,1)**1.5-.030*np.clip((46-z)/24,0,1)**1.3;k=1.9*S(79.2,83.0,z)*S(-196,-150,x)*(1-S(100,150,x))          # załamanie pod szybą
    l=1.7*(G(np.hypot(x-OSP,z-R_),42,9.)+G(np.hypot(x-OST,z-R_),42,9.))*S(28,44,z)*(1-S(76,92,z))          # poszerzone nadkola
    prog=1.6*(1-S(30,37,z))*S(-96,-84,x)*(1-S(72,84,x));return w*t-k+l+prog-.9*G(z,68.5,6.)*S(-112,-84,x)*(1-S(66,84,x))
P,F=kostka(gest(116),gest(48),gest(36));Q=zaokr(P,np.array([9.,9.,9.]))
if not PEP:      # ostrzejsze rogi z tyłu
    _w=S(-.62,-.95,Q[:,0]);Q[:,0]=np.sign(Q[:,0])*abs(Q[:,0])**(1-.72*_w);Q[:,1]=np.sign(Q[:,1])*abs(Q[:,1])**(1-.6*_w);Q[:,2]=np.where(Q[:,2]>0,abs(Q[:,2])**(1-.62*_w),Q[:,2])
x=Q[:,0]*211.;zt_,zb_=MASKA(np.clip(x,-212,212)),DNO(np.clip(x,-212,212))
c=(Q[:,2]+1)/2;kr=1-(abs(Q[:,1])**2.6);z=zb_+(zt_-zb_)*c+kr*c**6*(3.2*S(84,130,x)+1.2);y=Q[:,1]*szer(x,z)
fr,ti=S(150,211,x),S(-150,-211,x);x=x-fr*(4.5*(abs(y)/84)**2.4+11.*np.clip((z-57)/28,0,1)**1.3+2.5*np.clip((36-z)/14,0,1))+(ti*(5.*(abs(y)/84)**2.6+5.*np.clip((z-66)/40,0,1)**1.2+3.*np.clip((44-z)/14,0,1)) if PEP else ti*(1.2*(abs(y)/84)**4+3.*np.clip((44-z)/14,0,1))+S(-178,-211,x)*(21.*np.clip((z-62)/41,0,1)-1.7*np.exp(-((z-99.6)/1.4)**2)))
x=x+1.9*fr*G(z,50,9.)-2.2*ti*G(z,56,8.);body=Siat(np.c_[x,y,z],F)
# nadkola: wycięcie w boku i ciemne wnętrze
for X0,rr in ((OSP,37.2),(OST,37.0)):
    fk=lambda p,X0=X0,rr=rr:np.where(abs(p[:,1])>46,np.hypot(p[:,0]-X0,(p[:,2]-R_)*1.0)-rr,50.);body,_=body.tnij(fk)
    for s in (-1,1):
        A=np.linspace(-.02,np.pi+.02,30);e=np.c_[np.cos(A),0*A,np.sin(A)];o=np.array([X0,0,R_]);yy=[s*52.,s*86.];P0=np.vstack([o+e*(rr+.3)+[0,q,0] for q in yy]);n=len(A)
        P0[n:,1]=s*np.array([szer(a,b)-.2 for a,b in zip(P0[n:,0],np.clip(P0[n:,2],24,110))]);i=np.arange(n-1);Fk=np.vstack([np.c_[i,i+1,i+n+1],np.c_[i,i+n+1,i+n]]);Fk=Fk if s<0 else Fk[:,::-1];dod('Czarny',Siat(P0,Fk,np.vstack([-e,-e])));dod('Czarny',Siat(np.vstack([o+[0,s*52.,0],o+e*(rr+.3)+[0,s*52.,0]]),[[0,k+1,k+2] for k in range(n-1)]+[[0,k+2,k+1] for k in range(n-1)]))
        rura('Lakier',[[X0+np.cos(a)*(rr+.15),s*(szer(X0+np.cos(a)*rr,max(26,R_+np.sin(a)*rr))-.35),R_+np.sin(a)*(rr+.15)] for a in np.linspace(.07,np.pi-.07,34)],.62,6)
# ------------------------------------------------------------ kabina
P,F=kostka(gest(96),gest(44),np.unique(np.r_[np.linspace(-1,.5,24),np.linspace(.5,1,16)]));Q=zaokr(P,np.array([11.,11.,7.]));c=np.clip((Q[:,2]+1)/2,0,1);zp=lambda a:99-.0*a
XF=([0,.25,.5,.75,.9,1],[96,76,53,31,18,9] if PEP else [104,86,66.5,46.5,33.5,24]);XR=([0,.3,.6,.85,1],[-202,-190,-174,-158,-146] if PEP else [-180,-174,-164,-153,-145]);xf=np.interp(c,*XF);xr=np.interp(c,*XR);a=Q[:,0];x=xr+(xf-xr)*(a+1)/2
DACH=PI([-206,-176,-120,-60,0,40,70,110],[133,135.5,140.5,143.2,142.8,139.5,134,127] if PEP else [139,140.2,144.6,146.9,146.4,143.4,139,132]);zz=94+(DACH(np.clip(x,-206,110))-94)*c
yh=np.interp(c,[0,.2,.5,.8,.93,1],[82,79.5,72.5,64.5,60,55.5] if PEP else [82.2,80.2,74.0,66.6,62.4,57.6])-5.5*S(40,104,x)*(1-c*.3)-4.2*S(-120,-206,x);y=Q[:,1]*yh;fr=S(.72,1,a);x=x-fr*9.5*(abs(Q[:,1])**2.3)+S(.8,1,-a)*(6.5 if PEP else 2.)*abs(Q[:,1])**2.5;zz=zz+1.6*(1-Q[:,1]**2)*S(.8,1,c)
kab=Siat(np.c_[x,y,zz],F);kab,_=kab.tnij(lambda p:p[:,2]-95.4)
def wiel(pts,r=0.):
    """odległość ze znakiem od wypukłego wielokąta 2D (dodatnia w środku), rogi zaokrąglone promieniem r"""
    W=np.array(pts,float);A=sum(W[i-1][0]*W[i][1]-W[i][0]*W[i-1][1] for i in range(len(W)));W=W if A>0 else W[::-1];E=[]
    for p,q in zip(W,np.roll(W,-1,0)): d=(q-p)/np.hypot(*(q-p));E.append((p,np.array([-d[1],d[0]])))
    def f(U):
        D=np.stack([(U-p)@n for p,n in E],1)-r;m=D.min(1);return np.where(m>0,m+r,r-np.sqrt((np.clip(-D,0,None)**2).sum(1)))
    return f
bok=lambda p:p[:,[0,2]];NZ=kab.N
# szyby: boczne (drzwi i tył), przednia, tylna
DRZ=wiel([(88,101.2),(57,120.5),(27,136.2),(-54,138.6),(-56.5,101.8)],3.5);TYL=wiel([(-61.5,102),(-59.2,138.4),(-92,136.4),(-133,128.4),(-146,112),(-143,104)],6.)
jb=lambda p:np.where(abs(p[:,1])>.80*np.interp(p[:,2],[95,105,120,135,142],[80,78.6,72,64.8,60])-1.2*S(60,100,p[:,0])*8,1.,-1.)
def wytnij(s,f,mat,gl=-.55,rant='Uszczelka'):
    a,b=s.tnij(f);q,w=a.odsun(gl);dod(mat,q);dod(rant,w);return b
if PEP:
    def okno(x0,x1,tyl=19.):
        """szyba boczna między słupkami x0..x1, z przodu i z tyłu ograniczona słupkami kabiny"""
        def f(U):
            x,zz=U[:,0],U[:,1];cc=np.clip((zz-94)/(DACH(np.clip(x,-206,110))-94),0,1.2)
            return np.minimum.reduce([np.minimum(x1,np.interp(cc,*XF)-17.)-x,x-np.maximum(x0,np.interp(cc,*XR)+tyl),(.86-cc)*45,zz-101.8])
        return f
    DRZ=okno(-44.6,999);TYL=okno(-118.2,-50.4);QW=okno(-999,-123.8,33.)
for fw in ((DRZ,TYL,QW) if PEP else (DRZ,TYL)): kab=wytnij(kab,lambda p,fw=fw:np.minimum(fw(bok(p)),np.where(abs(p[:,1])>38,60,-60)+0*p[:,0]) if 0 else np.minimum(fw(bok(p)),(abs(p[:,1])-(np.interp(p[:,2],[95.4,103,118,132,139,142],[82.2,80.0,73.9,66.6,62.4,58.])-5.*S(40,104,p[:,0])-4.2*S(-120,-206,p[:,0])-4.2))*1.),'Szyba')
# przednia: pas między słupkami, liczony w (y, wysokość wzdłuż szyby)
def przednia(p): t=(p[:,2]-95)/46;w=np.interp(t,[0,.5,1],[68.5,63.5,54.5]);return np.where(p[:,0]>0,np.minimum.reduce([w-abs(p[:,1]),(p[:,2]-96.4)*1.2,((134.6 if PEP else 138.6)-.0011*p[:,1]**2*1.2-p[:,2])*1.4]),-9.)
kab=wytnij(kab,przednia,'Szyba')
def tylna(p): t=(p[:,2]-100)/38;w=np.interp(t,[0,.5,1],[64,59,52] if PEP else [65.5,63,58.5]);q=np.minimum.reduce([w-abs(p[:,1]),(p[:,2]-(103.5 if PEP else 109.)-(.0010 if PEP else .0003)*p[:,1]**2)*1.1,((130.5 if PEP else 134.8)-p[:,2])*1.2]);return np.where(p[:,0]<(-128 if PEP else -138),q,-9.)
kab=wytnij(kab,tylna,'Szyba')
# czarny słupek między szybami bocznymi, uszczelki
def pasek(s,f,w,m,h=0.): 
    a,b=s.tnij(lambda p:w-abs(f(p)));q,_=a.odsun(h) if h else (a,0);dod(m,q);return b
kab,sl=(lambda t:(t[1],t[0]))(kab.tnij(lambda p:np.where((abs(p[:,1])>44),np.minimum.reduce([2.8-np.min([abs(p[:,0]-q_+.06*(p[:,2]-102)) for q_ in ((-47.5,-121.) if PEP else (-58.6,))],0),p[:,2]-101.4,138.8-p[:,2]]),-9.)));dod('Uszczelka',sl)
dod('Lakier',kab)
# ------------------------------------------------------------ podziały nadwozia
def linia(pts):
    """odległość od łamanej w 2D"""
    W=np.array(pts,float)
    def f(U):
        D=[]
        for p,q in zip(W[:-1],W[1:]): d=q-p;t=np.clip(((U-p)@d)/(d@d),0,1);D.append(np.hypot(*(U-p-t[:,None]*d).T))
        return np.min(D,0)
    return f
def szczelina(s,f,war,w=.34):
    s=s.zagesc(lambda p:np.where(war(p),f(p),99.));a,b=s.tnij(lambda p:np.where(war(p),w-f(p),-5.));q,_=a.odsun(-.5);dod('Szczelina',q);return b
bk=lambda p:abs(p[:,1])>62
drzwi=linia([(87,104),(79,84),(73,60),(69,36),(64,33.4),(-75,33.4),(-82,37),(-86,52),(-85,74),(-76,92),(-62,104)]) if not PEP else linia([(67,104),(64.5,88),(62,60),(60,36),(56,33.4),(-47,33.4),(-47.5,104)]);body=szczelina(body,lambda p:drzwi(bok(p)),bk)
if PEP: drzwi2=linia([(-47,33.4),(-97,33.4),(-100.5,41),(-102.5,55),(-110,64.5),(-124,69.5),(-137,71),(-138,88),(-136,104)]);body=szczelina(body,lambda p:drzwi2(bok(p)),bk)
body=szczelina(body,lambda p:linia([(OSP-37,52),(94,64),(90,88),(91,98)])(bok(p)),bk,.22)
gora=lambda p:p[:,2]>60
maska_=linia([(96,72.8),(130,72.5),(149,73.6)] if PEP else [(96,72.8),(130,71.8),(160,68.5),(182,61)]);body=szczelina(body,lambda p:maska_(np.c_[p[:,0],abs(p[:,1])]),lambda p:(p[:,0]>93)&(p[:,0]<(150 if PEP else 183))&(p[:,2]>70))
if PEP:     # przednia krawędź maski: nad grillem i dalej po górze lamp
    def _linia_maski(y): y=abs(y);return np.where(y<41.,73.6-.0011*y**2,LGOR(y)+1.1)
    body=szczelina(body,lambda p:abs(p[:,2]-_linia_maski(p[:,1])),lambda p:(p[:,0]>148)&(abs(p[:,1])<76.5))
else: body=szczelina(body,lambda p:np.where(p[:,0]>160,abs(p[:,0]-(189.5-.0030*p[:,1]**2)),9.),lambda p:(p[:,2]>64)&(abs(p[:,1])<61.5))
klapa=lambda p:linia([(-55.,131),(-59.8,125),(-61.8,119),(-64.2,110),(-66.4,101.5),(-60.5,98.2),(-60.5,64.5),(60.5,64.5),(60.5,98.2),(66.4,101.5),(64.2,110),(61.8,119),(59.8,125),(55.,131)] if PEP and LT=='f' else [(-57.5,134),(-61.5,126),(-64.5,117),(-66.5,108),(-66.8,101.5),(-63.2,99.6),(-60.,86),(-57.2,71),(57.2,71),(60.,86),(63.2,99.6),(66.8,101.5),(66.5,108),(64.5,117),(61.5,126),(57.5,134)])(p[:,[1,2]]);body=szczelina(body,klapa,(lambda p:(p[:,0]<-140)&(p[:,0]<np.interp(np.clip((p[:,2]-94)/(DACH(np.clip(p[:,0],-206,110))-94),0,1),*XR)+9.)) if (PEP and LT=='f') or not PEP else (lambda p:p[:,0]<-188))
zd_t=linia([(-175,62.5),(-196,61.2)]);body=szczelina(body,lambda p:zd_t(bok(p)),lambda p:(p[:,0]<-174)&(abs(p[:,1])>60),.26)
zd_p=linia([(158,60),(176,62.5),(186,63.5)]);body=szczelina(body,lambda p:zd_p(bok(p)),lambda p:(p[:,0]>157)&(abs(p[:,1])>64),.26)
# klapka wlewu po prawej
body=szczelina(body,lambda p:abs(np.hypot(p[:,0]+160,p[:,2]-88)-8.2),lambda p:(p[:,1]<-60)&(p[:,0]<-140),.22)
# ------------------------------------------------------------ przód
# reflektory: zaokrąglony klin zachodzący na bok, ciemny wkład i dwie okrągłe soczewki
def refl(p):
    y=abs(p[:,1])
    if PEP: dol,gor=LDOL(y),LGOR(y);return np.where(p[:,0]>140,np.minimum.reduce([p[:,2]-dol,gor-p[:,2],(y-41.)*.9,(p[:,0]-152.)*.6+.1*(p[:,2]-66)]),-9.)
    dol=62.8+.085*(y-46)+.0022*(y-46)**2;gor=76.8+.035*(y-46)-.0012*(y-46)**2-.0;return np.where(p[:,0]>150,np.minimum.reduce([p[:,2]-dol,gor-p[:,2],(y-39.5)*.9+.25*(p[:,2]-62),(p[:,0]-166.5)*.75+.12*(p[:,2]-66)]),-9.)
ra,body=body.tnij(refl);q,w=ra.odsun(-1.2);dod('Czarny_pol',w);ro,ri=q.tnij(lambda p:refl(p)-1.1);dod('Reflektor_tlo',ro);dod('Chrom_ciemny',ri)
def gladko(pts,dx=0.):
    """punkty (y,z) położone na przodzie, x wygładzone wielomianem"""
    pts=np.array(pts,float);X=np.array([traf(1,y,zz)[0][0] for y,zz in pts]);c=np.polyfit(pts[:,0],X,min(4,len(pts)-2));return [[np.polyval(c,y)+dx,y,zz] for y,zz in pts]
def traf(s_,y0,z0):
    """punkt na karoserii z przodu/tyłu dla (y,z)"""
    d=(body0.P[:,1]-y0)**2+(body0.P[:,2]-z0)**2+np.where(body0.P[:,0]*s_>0,0,1e6);i=np.argsort(d)[:6];w=1/(d[i]+.05);w/=w.sum();return (body0.P[i]*w[:,None]).sum(0),(body0.N[i]*w[:,None]).sum(0)
body0=Siat(np.vstack([ra.P,body.P]),np.vstack([ra.F,body.F+len(ra.P)]),np.vstack([ra.N,body.N]))
for s in (-1,1):
    if PEP:
        def soczewka(yy,zz,r,cofn=3.2):
            p,n=traf(1,s*yy,zz);n=np.array([1,.2*s,.05]);n/=np.linalg.norm(n);c0=p-n*cofn;obrot('Chrom_ciemny',[(r,-1.),(r,.5),(r*.87,.7)],n,c0,24);obrot('Szklo_lampy',[(r*.87,.7),(r*.55,1.1),(.01,1.25)],n,c0,24)
        if LAMPY=='a':
            rura('Szklo_lampy',gladko([(s*yy,LDOL(yy)+1.7) for yy in np.linspace(43,74,22)],-.5),.9,8);soczewka(56,72.4,3.0)
        elif LAMPY=='b':      # bumerang: LED wzdłuż dołu i w górę przy grillu, duża soczewka
            rura('Szklo_lampy',gladko([(s*44.3,zz) for zz in np.linspace(LGOR(44)-2.2,LDOL(44)+2.0,6)]+[(s*yy,LDOL(yy)+1.8) for yy in np.linspace(46,75,16)],-.5),.85,8);soczewka(57,(LDOL(57)+LGOR(57))/2+.6,3.6,3.6)
        elif LAMPY=='c':      # dwa kwadratowe moduły LED i brew na górze
            rura('Szklo_lampy',gladko([(s*yy,LGOR(yy)-1.7) for yy in np.linspace(43,75,18)],-.5),.8,8)
            for yy in (50.,61.):
                zc=(LDOL(yy)+LGOR(yy))/2-.6;p,_=traf(1,s*yy,zc);c0=p-np.array([2.6,0,0]);hull('Chrom_ciemny',[c0+[e,s*a,b] for e in (-1.5,.6) for a in (-3.8,3.8) for b in (-3.4,3.4)]);hull('Szklo_lampy',[c0+[e,s*a,b] for e in (.6,1.3) for a in (-2.9,2.9) for b in (-2.5,2.5)])
        else:                 # wąska lampa i LED-owy kieł w dół do zderzaka
            rura('Szklo_lampy',gladko([(s*yy,LDOL(yy)+1.6) for yy in np.linspace(44,74,18)],-.5),.8,8);soczewka(58,(LDOL(58)+LGOR(58))/2,2.8)
            C=[traf(1,s*(44.5+(66-zz)*.42),zz)[0]+[-1.2,0,0] for zz in np.linspace(66,51,8)];rura('Szklo_lampy',C,1.05,8)
    for yy,zz_,r in (() if PEP else ((51.5,69.9,5.0),(65.0,70.6,4.5))):
        p,n=traf(1,s*yy,zz_);n=np.array([1,0.30*np.sign(n[1])*(yy>60),.06]);n/=np.linalg.norm(n);c0=p-n*2.0;obrot('Chrom',[(r+.8,-1.4),(r+.8,1.0),(r+.25,1.3),(r,.5),(r*.6,-.6)],n,c0,28);obrot('Chrom_ciemny',[(r+.1,.2),(r*.62,-.9),(r*.6,-.3)],n,c0,28);obrot('Szklo_lampy',[(r*.6,-.3),(r*.5,.35),(r*.3,.75),(0.01,.9)],n,c0,28)
# wlot: szczelina między lampami z jedną listwą, znaczek, dolny wlot z kratką, halogeny
def wlot(p): return np.where(p[:,0]>176,np.minimum.reduce([p[:,2]-63.2,75.8-p[:,2],(39.5-1.3-.28*(p[:,2]-62))-abs(p[:,1])]),-9.)      # grill na wysokość lamp, od lampy do lampy
if PEP:
    def wlot(p): zc=np.clip(p[:,2],45,72);return np.where(p[:,0]>170,np.minimum.reduce([p[:,2]-45.,71.9-p[:,2]-.0011*p[:,1]**2,(35.5+(zc-45)*.16)-abs(p[:,1])]),-9.)
a,body=body.tnij(wlot);q,w=a.odsun(-2.6);dod('Czarny',q);dod('Czarny_pol',w)
if PEP and LAMPY=='d':
    def kiel(p): y=abs(p[:,1]);yl=44.5+(66-p[:,2])*.42;return np.where(p[:,0]>170,np.minimum.reduce([1.9-abs(y-yl),p[:,2]-49.5,LDOL(44.)+1.5-p[:,2]]),-9.)
    a,body=body.tnij(kiel);q,w=a.odsun(-1.0);dod('Czarny_pol',q);dod('Czarny_pol',w)
if PEP:
    for zl in (49.,53.5,58.):
        _y=np.linspace(-(34.3+(zl-45)*.16),34.3+(zl-45)*.16,21);rura('Chrom',gladko([(yy,zl) for yy in _y],-1.6),.55,6)
def wlot2(p): return np.where(p[:,0]>185,np.minimum(5.6-abs(p[:,2]-37.2),(50-abs(p[:,1]))*.8-.55*(p[:,2]-37.2)),-9.)
a,body=body.tnij(wlot2);q,w=a.odsun(-3.2);dod('Czarny',q);dod('Czarny_pol',w)
for yy in np.arange(-44,45,5.5): p,n=traf(1,yy,37.2);rura('Czarny_pol',[p+[-1.6,-2.6,-5.],p+[-1.6,2.6,5.]],.42,5);rura('Czarny_pol',[p+[-1.6,2.6,-5.],p+[-1.6,-2.6,5.]],.42,5)
if not PEP: _y=np.linspace(-36.5,36.5,25);_q=np.polyfit(_y**2,[traf(1,yy,69.2)[0][0] for yy in _y],2);rura('Chrom',[[np.polyval(_q,yy**2)-1.6,yy,69.2] for yy in _y],.95,8)
P_,n_=traf(1,0,65.6 if PEP else 69.2)
ZN=[(P_+np.array([1.75,0,.2]),(1,0,.12),8.6 if PEP else 7.0)]
for s in (-1,1):
    if PEP:
        def hal(p,s=s): y=abs(p[:,1]);return np.where((p[:,0]>160)&(p[:,1]*s>0),np.minimum.reduce([y-55.-(p[:,2]-30)*.32,73.5-y-(52-p[:,2])*.1,p[:,2]-29.,53.-p[:,2]]),-9.)
        a,body=body.tnij(hal);q,w=a.odsun(-2.4);dod('Czarny',q);dod('Czarny_pol',w)
        C=[traf(1,s*(57.5+(zz-30)*.32),zz)[0]+[-.6,0,0] for zz in np.linspace(33,50,8)];rura('Chrom',C,.7,6);C=[traf(1,s*(70.5),zz)[0]+[-.5,0,0] for zz in np.linspace(36,48,6)];rura('Szklo_lampy',C,.6,6)
        continue
    def hal(p,s=s): return np.where((p[:,0]>165)&(p[:,1]*s>0),8.2-np.hypot((abs(p[:,1])-66.)*.80,(p[:,2]-37.5)*1.30),-9.)
    a,body=body.tnij(hal);q,w=a.odsun(-1.8);dod('Czarny_pol',q);dod('Czarny_pol',w);p,n=traf(1,s*64.5,37.4);n=np.array([1,.28*s,0]);n/=np.linalg.norm(n);obrot('Chrom',[(4.3,-2.5),(4.3,-.6),(3.8,-.4)],n,p-n*.6,24);obrot('Szklo_lampy',[(3.9,-.5),(2.4,.1),(.01,.35)],n,p-n*.6,24)
# czarne nakładki zderzaków i listwy boczne
def nak(p): y=abs(p[:,1]);return np.where(p[:,0]>150,np.minimum.reduce([1.9-abs(p[:,2]-51.8),y-(46. if PEP else 27.),(p[:,0]-164)*.6]),-9.)
if not PEP: a,body=body.tnij(nak);q,w=a.odsun(.9);dod('Plastik',q);dod('Plastik',w)
def nakt(p): return np.where(p[:,0]<-150,np.minimum(2.1-abs(p[:,2]-56.),(-168-p[:,0])*.6),-9.)
if not PEP: a,body=body.tnij(nakt);q,w=a.odsun(.9);dod('Plastik',q);dod('Plastik',w)
for lo,hi in (() if PEP else ((-80.5,66.),(-98.5,-91.5))):
    def lis(p,lo=lo,hi=hi): h=1.7+.9*S(-97,66,p[:,0]);return np.where(abs(p[:,1])>62,np.minimum.reduce([h-abs(p[:,2]-57.2-.014*p[:,0]),(p[:,0]-lo)*.9,(hi-p[:,0])*.35]),-9.)
    a,body=body.tnij(lis);q,w=a.odsun(1.5);dod('Plastik',q);dod('Plastik',w)
# ------------------------------------------------------------ tył: pionowe klosze z trzema okrągłymi lampami
def kl(p):
    y=abs(p[:,1])
    if PEP:
        zz=p[:,2];X=(-171.-p[:,0])*.8
        if LT=='b': return np.where(p[:,0]<-165,np.minimum.reduce([y-47.,97.5-zz,zz-(97.5-(y-47)*.52),X]),-9.)
        if LT=='c': return np.where(p[:,0]<-165,np.minimum.reduce([y-49.,97.5-zz,np.maximum(zz-90.,np.minimum(zz-74.,y-66.)),X]),-9.)
        if LT in 'ef': return np.where(p[:,0]<-165,np.minimum.reduce([y-49.,97.5-zz,np.maximum(zz-90.,np.minimum(zz-76.,y-63.5)),(-183.5-p[:,0])*.8]+([(-191.5-p[:,0])*.8,74.5-y] if LT=='f' else [])),-9.)
        if LT=='d': return np.where(p[:,0]<-165,np.minimum.reduce([y-44.-.3*(99.5-zz),zz-91.5,99.5-zz,X]),-9.)
        return np.where(p[:,0]<-165,np.minimum.reduce([y-43.-.3*(97-p[:,2]),p[:,2]-83.5-.02*(y-43),97.5-p[:,2],(-171.-p[:,0])*.8]),-9.)
    return np.where(p[:,0]<-165,np.minimum.reduce([y-(59.9+.214*(p[:,2]-72.5)),99.6-p[:,2],p[:,2]-72.5,(-200.5+21.*np.clip((p[:,2]-62)/41,0,1)-p[:,0])*.8]),-9.)
body1=body;a,body=body.tnij(kl);q,w=a.odsun(.55);dod('Czarny_pol',w);d1,d2=q.tnij(lambda p:kl(p)-.9);dod('Klosz_czerw',d1);dod('Czarny_pol',d2)
for s in (-1,1):
    def pow_(y0,z0,o=1.0):
        d=(body1.P[:,1]-y0)**2+(body1.P[:,2]-z0)**2+np.where(body1.P[:,0]<-150,0,1e6);i=np.argsort(d)[:6];return body1.P[i].mean(0)+body1.N[i].mean(0)*o
    if PEP and LT=='b':
        for k in range(3): y0=52+k*7.5;rura('Klosz_czerw2',[pow_(s*(y0+t*3.2),96-t*(4+k*3.4),1.2) for t in np.linspace(0,1,6)],.75,6)
        rura('Klosz_jasny',[pow_(s*yy,96.6,1.2) for yy in np.linspace(49,76,10)],.5,6)
    if PEP and LT=='c':
        rura('Klosz_czerw2',[pow_(s*yy,93.8,1.2) for yy in np.linspace(52,70,8)]+[pow_(s*71.5,zz,1.2) for zz in np.linspace(91,77,7)],.85,6)
    if PEP and LT in 'ef':
        if LT=='f': rura('Szczelina',[pow_(s*60.5,zz,1.25) for zz in np.linspace(89.4,97.8,6)],.3,5)
        rura('Klosz_czerw2',[pow_(s*yy,93.8,1.2) for yy in np.linspace(51.5,66.5,7)]+[pow_(s*68.,zz,1.2) for zz in np.linspace(91.5,79.5,6)],.8,6)
    if PEP and LT=='d':
        rura('Klosz_czerw2',[pow_(s*yy,95.5,1.2) for yy in np.linspace(47,75,10)],.7,6)
    if PEP and LT=='a':
        for zz_ in (87.,90.5,94.):
            C=[]
            for yy in np.linspace(52,66,6):
                d=(a.P[:,2]-zz_-(yy-52)*.12)**2+(abs(a.P[:,1])-yy)**2+np.where(a.P[:,1]*s>0,0,1e6);i=np.argsort(d)[:8];C.append(a.P[i].mean(0))
            C=np.array(C);k=np.polyfit(C[:,1],C[:,0],2);C[:,0]=np.polyval(k,C[:,1])-.1;rura('Klosz_czerw2',C,.6,6)
    for zz_,r,m in (() if PEP else ((94.6,4.4,'Klosz_jasny'),(86.0,4.6,'Klosz_czerw2'),(77.6,4.0,'Klosz_pom'))):
        d=(a.P[:,2]-zz_)**2+(abs(a.P[:,1])-(73.8 if zz_>90 else 75.0))**2+np.where(a.P[:,1]*s>0,0,1e6);i=np.argsort(d)[:5];p=a.P[i].mean(0);n=np.array([-1,.55*s,0 if PEP else .42]);n/=np.linalg.norm(n);obrot('Chrom',[(r+.7,-1.5),(r+.7,.9),(r,1.1)],n,p-n*.2,26);obrot(m,[(r+.05,1.0),(r*.7,1.55),(.01,1.8)],n,p-n*.2,26)
# wnęka tablicy, tablice z napisem z gry
if PEP and LT in 'de':
    def pas(p): return np.where(p[:,0]<-180,np.minimum.reduce([(99. if LT=='d' else 96.3)-p[:,2],p[:,2]-(92.5 if LT=='d' else 93.4),(47. if LT=='d' else 50.)-abs(p[:,1])]),-9.)
    a2,body=body.tnij(pas);q2,w2=a2.odsun(-.6);dod('Klosz_czerw',q2);dod('Czarny_pol',w2)
    rura('Klosz_czerw2',[obrpt(yy,95.8)+np.array([-.4,0,0]) for yy in np.linspace(-45,45,19)],.35,6) if 0 else None
def wnk(p): zc=77. if PEP else 80.2;hh=7.4 if PEP else 6.4;return np.where(p[:,0]<-188,np.minimum(hh-abs(p[:,2]-zc),33.-abs(p[:,1])-.5*abs(p[:,2]-zc)),-9.)
if PEP:     # przetłoczenie pod tablicę: od linii lamp w dół, między lampami
    def wnk(p): y=p[:,1];return np.where(p[:,0]<-185,np.minimum.reduce([88.8+1.6*np.exp(-(y/26.)**2)-p[:,2],p[:,2]-67.8,57.8-abs(y)]),-9.)
    a,body=body.tnij(wnk);q,w=a.odsun(-1.3);dod('Lakier',q);dod('Lakier',w)
else: body=body.zagesc(lambda p:np.where(p[:,0]<-185,wnk(p),99.),.5,8);a,body=body.tnij(wnk);q,w=a.odsun(-1.6);dod('Lakier',q);dod('Lakier',w)
def tabl(c0,s,h=11.4,l=52.):
    """tablica: s=1 przód, -1 tył"""
    c0=np.array(c0,float);hull('Plastik',[c0+[s*e,y_,z_] for e in (-.8,.25) for y_ in (-l/2-.8,l/2+.8) for z_ in (-h/2-.8,h/2+.8)]);hull('Tablica',[c0+[s*e,y_,z_] for e in (.1,.6) for y_ in (-l/2,l/2) for z_ in (-h/2,h/2)]);hull('Tablica_pas',[c0+[s*e,y_,z_] for e in (.1,.66) for y_ in ((-l/2+4.4)*s,(-l/2)*s) for z_ in (-h/2,h/2)]);NAP.append(('SB 4LIFE',c0+[s*.72,2.2*s,0],s,h*.68,'Litery'));NAP.append(('PL',c0+[s*.72,(-l/2+2.2)*s,-h*.28],s,h*.17,'Tablica'))
NAP=[]
def obrpt(y0,z0): i=np.argmin((body1.P[:,1]-y0)**2+(body1.P[:,2]-z0)**2+np.where(body1.P[:,0]<0,0,1e6));return body1.P[i]
KLN=[];p=obrpt(0,95.6) if PEP else obrpt(0,94)
if True:
    _PP=np.vstack([body1.P,kab.P]) if PEP else body1.P;_NN=np.vstack([body1.N,kab.N]) if PEP else body1.N;_d=(_PP[:,1])**2+(_PP[:,2]-(95.6 if PEP else 92.5))**2+np.where(_PP[:,0]<-120,0,1e6)+(_PP[:,0]+250)*.0;_d=_d+np.where(_NN[:,0]<-.3,0,1e6);_i=np.argsort(_d)[:8];_n=_NN[_i].mean(0);_n/=np.linalg.norm(_n);ZN.append((_PP[_i].mean(0)+_n*1.75,tuple(_n),10.0 if PEP else 7.2))
def dyf(p): return np.where(p[:,0]<-180,np.minimum(4.6-abs(p[:,2]-36.5),(52-abs(p[:,1]))*.8-.3*abs(p[:,2]-36)),-9.)
a,body=body.tnij(dyf);q,w=a.odsun(-.9);dod('Plastik',q);dod('Plastik',w);obrot('Chrom_ciemny',[(2.6,-22),(2.6,2.4),(2.2,2.4),(2.2,-6)],(-1,0,-.05),[-206,44,31.0],20);obrot('Czarny',[(2.25,-5),(.01,-5)],(-1,0,-.05),[-206,44,31.0],20)
if not PEP:      # druga końcówka wydechu, grubsze chromowane
    for _y in (44.,-44.): obrot('Chrom',[(3.6,-24),(3.6,1.2),(3.1,1.4),(3.1,-3)],(-1,0,-.05),[-207,_y,31.0],24);obrot('Czarny',[(3.15,-2.8),(.01,-2.8)],(-1,0,-.05),[-207,_y,31.0],24)
dod('Lakier',body)
# ------------------------------------------------------------ drobiazgi
# spoiler na klapie, wycieraczki, antena, podszybie
SP=[]
for yy in np.linspace(-57,57,25): u=abs(yy)/57;X=(-147. if PEP else -149.)+3.5*u**2;Z=(136.6 if PEP else 138.2)-2.4*u**2;SP.append([[X+13,yy,Z+1.3],[X-8,yy,Z+1.9],[X-11.5,yy,Z+.9],[X-11.,yy,Z-.5],[X-4,yy,Z-1.2]])
SP=np.array(SP);k=SP.shape[1];i=np.array([a*k+b for a in range(24) for b in range(k-1)]);sp=Siat(SP.reshape(-1,3),np.vstack([np.c_[i,i+k,i+k+1],np.c_[i,i+k+1,i+1]]));
if (sp.N[:,2]*(sp.P[:,2]>138)).sum()<0: sp=Siat(sp.P,sp.F[:,::-1])
T=sp.P[sp.F];dod('Lakier',sp);[hull('Lakier',[q+[0,e,0] for q in SP[j] for e in (0,.3*s)]) for j,s in ((0,-1),(-1,1))];hull('Klosz_czerw2',[[(-158.4 if PEP else -160.4)+e,yy,140.2+z_] for e in (0,.5) for yy in (-11,11) for z_ in (-.5,.5)])
hull('Czarny_pol',[[x_,y_,z_] for x_,z_ in ((92,97.4),(104,95.6),(92,94),(104,93.5)) for y_ in (-66,66)]+[[99,0,97.6]])
kz=lambda x_,y_:(lambda Q:Q[np.argmin((Q[:,0]-x_)**2+(Q[:,1]-y_)**2),2])(np.vstack([s.P for s in MAT['Szyba']]))
for y0,y1 in ((4,62),(-56,2)):
    a_=np.array([97.,y0 if y0>0 else -56,98.2]);pts=[[96,y1-4 if y0>0 else y1,98.2]]
    C=[]
    for t in np.linspace(0,1,7): yy=y0+(y1-y0)*t;xx=90-7*np.sin(t*1.3);C.append([xx,yy,kz(xx,yy)+1.1])
    rura('Plastik',C,.55,6);rura('Plastik',[[98,y0+2,98.4],C[0+2]],.7,6)
_wz,_wx,_wk=(106.,-196.,.0945) if PEP else (111.,-172.5,.75)
p=np.array([_wx,0,_wz]);C=[[_wx-1.2+_wk*(zc-_wz),yy,zc] for yy,zc in zip(np.linspace(0,34,6),np.linspace(_wz+.5,_wz+3,6))];rura('Plastik',[[c[0]-1.6,c[1],c[2]] for c in C],.6,6);obrot('Plastik',[(2.4,-1),(2.4,2.2),(1.6,2.8),(.01,2.9)],(-1,0,.3) if PEP else (-.7,0,.7),[_wx-1.5,0,_wz],16)
_ax,_az=(-118.,140.4) if PEP else (-122.,144.4);rura('Plastik',[[_ax,0,_az],[_ax-6,0,_az+6.6],[_ax-24,0,_az+24.6]],[.8,.45,.2],6);hull('Plastik',[[_ax+a*3.4,b*1.8,_az-.8] for a in (-1,1) for b in (-1,1)]+[[_ax-1.5,0,_az+2]])
for s in (-1,1):
    # lusterka
    c0=np.array([74.,s*92.5,105.]);U,V=np.meshgrid(np.linspace(0,np.pi,15),np.linspace(0,2*np.pi,25));e=lambda t,k:np.sign(t)*abs(t)**k;X=np.cos(U)*6.2;X=np.where(X<0,X*.45,X);M=np.c_[(c0[0]+X).ravel(),(c0[1]+e(np.sin(U),.8)*e(np.cos(V),.8)*10.2).ravel(),(c0[2]+e(np.sin(U),.8)*e(np.sin(V),.8)*6.6).ravel()];n=15;i=np.array([a*n+b for a in range(24) for b in range(14)]);m=Siat(M,np.vstack([np.c_[i,i+n,i+n+1],np.c_[i,i+n+1,i+1]]))
    if ((m.P-c0)*m.N).sum()<0: m=Siat(m.P,m.F[:,::-1])
    dod('Lakier',m);hull('Lustro',[[c0[0]-2.9,c0[1]+8.8*np.cos(t),c0[2]+5.2*np.sin(t)] for t in np.linspace(0,6.28,17)]+[[c0[0]-2.6,c0[1],c0[2]]]);hull('Plastik',[[74+a,s*yy,z_] for a in (-3,3) for yy,z_ in ((79,101.4),(79,104.),(86,101.),(86,103.6))])
    # klamka, kierunkowskaz boczny, próg
    for xk in ((-30.,-120.) if PEP else (-68.,)):
      yk=szer(xk,87.5);hull('Lakier',[[xk+a,s*(yk+b),88.+c_] for a,b in ((-9.5,.2),(9.5,.2),(-8.2,2.5),(8.2,2.5)) for c_ in (-1.5,1.5)]);hull('Szczelina',[[xk+a*6.2,s*(yk+.35),85.6+c_*2.6] for a in (-1,1) for c_ in (-.6,.3)]+[[xk+a*6.2,s*(yk-.5),85.6+c_*2.6] for a in (-1,1) for c_ in (-.6,.3)])
    yk=szer(100.,74.);hull('Klosz_pom',[[99.5+3.4*np.cos(t),s*(yk+b),75.5+1.35*np.sin(t)] for t in np.linspace(0,6.28,15) for b in (-.3,.7)])
hull('Czarny',[[a,b,c_] for a,b in ((-172,50),(-172,-50),(176,50),(176,-50),(80,74),(80,-74),(-95,74),(-95,-74)) for c_ in (27,34)])
# ------------------------------------------------------------ koło (środek w zerze, zewnętrzna strona = +y), 6 ramion
KOLO={}
def kolo():
    global MAT;st=MAT;MAT=KOLO;W2=10.2
    obrot('Guma',[(20.6,-W2+.8),(23.5,-W2),(28.2,-W2),(30.6,-W2+1.6),(31.5,-W2+3.4),(31.5,W2-3.4),(30.6,W2-1.6),(28.2,W2),(23.5,W2),(20.6,W2-.8)],(0,1,0),(0,0,0),48)
    for q in (-5,-1.7,1.7,5): obrot('Czarny',[(31.54,q-.28),(31.54,q+.28)],(0,1,0),(0,0,0),48)
    obrot('Felga',[(20.7,W2-.9),(21.2,W2-.1),(20.5,W2+.2),(19.6,W2-.6),(19.0,W2-2.2),(18.6,-W2+2),(20.6,-W2+1)],(0,1,0),(0,0,0),48);obrot('Tarcza',[(14.2,1.),(14.2,2.2),(6,2.2)],(0,1,0),(0,0,0),36);obrot('Czarny',[(18.7,-2.5),(.01,-2.5)],(0,1,0),(0,0,0),36)
    NR,SZ=(10,.62) if PEP else (5,1.55)
    for k in range(NR):
        a=k*2*np.pi/NR
        for o in (-.15,.15):
            b=a+o*.0;u=np.array([np.cos(a),0,np.sin(a)]);v=np.array([-np.sin(a),0,np.cos(a)]);q=np.sign(o);P=[]
            for r,w0,w1,h in ((5.,.5,2.5,W2-1.4),(12.,.9,2.9,W2-1.0),(19.8,2.0,4.9,W2-.9)):
                for w_ in (w0*SZ,w1*SZ): P+=[u*r+v*q*w_+np.array([0,h,0]),u*r+v*q*(w_*.9)+np.array([0,h-2.6,0])]
            hull('Felga',P)
    obrot('Felga',[(6.2,W2-4),(6.2,W2-1.5),(5.4,W2-.8),(3.6,W2-.7)],(0,1,0),(0,0,0),30);obrot('Znaczek',[(3.6,W2-.75),(.01,W2-.45)],(0,1,0),(0,0,0),24)
    for k in range(5): a=k*2*np.pi/5+.3;obrot('Chrom_ciemny',[(.8,W2-1.5),(.8,W2-.4),(.01,W2-.35)],(0,1,0),(4.7*np.cos(a),0,4.7*np.sin(a)),8)
    MAT=st
kolo()
# ------------------------------------------------------------ logo marki z obrazka (tarcza z B, napis)
_LG={}
def logo_poly(czesc):
    if czesc in _LG: return _LG[czesc]
    import cv2;from shapely.geometry import Polygon
    if PEP:
        g=cv2.cvtColor(cv2.imread('/home/claude/auto/logo_pep.png'),cv2.COLOR_BGR2GRAY);x0,y0,x1,y1=dict(tarcza=(598,178,942,556),napis=(80,505,1460,740),pelna=(598,178,942,556))[czesc];G=g[y0:y1,x0:x1]
        ciem=(G<150).astype(np.uint8)*255;C0,_=cv2.findContours(cv2.morphologyEx(ciem,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);tar=np.zeros_like(ciem);cv2.drawContours(tar,[max(C0,key=cv2.contourArea)],-1,255,-1)
        ciem2=ciem.copy()
        if czesc=='napis': ciem2[:560-y0,690-x0:850-x0]=0
        m={'pelna':tar,'napis':ciem2,'tarcza':((G>175)&(cv2.erode(tar,np.ones((5,5),np.uint8))>0)).astype(np.uint8)*255}[czesc]
    else:
        g=cv2.cvtColor(cv2.imread('/home/claude/auto/logo_src.png'),cv2.COLOR_BGR2GRAY);x0,y0,x1,y1=dict(tarcza=(300,160,1245,605),napis=(70,630,1495,785),pelna=(300,160,1245,605))[czesc]
        m=(g[y0:y1,x0:x1]>70).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    if czesc=='pelna': m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));C,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);C=[max(C,key=cv2.contourArea)];H=None
    else: C,H=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
    P=[]
    for i,c in enumerate(C):
        if H is not None and H[0][i][3]>=0: continue
        if cv2.contourArea(c)<60: continue
        dz=[]
        if H is not None:
            j=H[0][i][2]
            while j>=0:
                if cv2.contourArea(C[j])>30: dz.append(cv2.approxPolyDP(C[j],1.2,True)[:,0])
                j=H[0][j][0]
        q=Polygon(cv2.approxPolyDP(c,1.2,True)[:,0],[d for d in dz if len(d)>2]).buffer(0)
        if not q.is_empty: P.append(q)
    _LG[czesc]=(P,y1-y0,x1-x0);return _LG[czesc]
def logo(m,czesc,o,u,n,h,gl=.3):
    import trimesh
    P,H,Wd=logo_poly(czesc);f=h/H;o,u,n=[np.array(q,float) for q in (o,u,n)];n/=np.linalg.norm(n);u/=np.linalg.norm(u);w=np.cross(n,u)
    for q in P:
        for g in getattr(q,'geoms',[q]):
            e=trimesh.creation.extrude_polygon(g,gl/f,engine='earcut');V=e.vertices;X=o+np.outer((V[:,0]-Wd/2)*f,u)+np.outer((H/2-V[:,1])*f,w)+np.outer(V[:,2]*f,n);T=X[e.faces[:,::-1]];dod(m,Siat(T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3)))
def znak(o,u,n,h):
    """tarcza Bastillo: czarne tło i chromowany relief"""
    n=np.array(n,float);n/=np.linalg.norm(n);logo('Znaczek' if PEP else 'Czarny_pol','pelna',np.array(o)-n*.2,u,n,h,.35);logo('Chrom','tarcza',np.array(o)+n*.1,u,n,h,.3)
# ------------------------------------------------------------ napisy
def napis(m,t,o,u,n,h,k=.0,kur=False):
    from matplotlib.textpath import TextPath;from matplotlib.font_manager import FontProperties;from shapely.geometry import Polygon;import trimesh
    tp=TextPath((0,0),t,size=1,prop=FontProperties(family='DejaVu Sans',weight='bold',style='oblique' if kur else 'normal'));P=[Polygon(q).buffer(0) for q in tp.to_polygons() if len(q)>3];g=None
    for q in sorted(P,key=lambda q:-q.area): g=q if g is None else g.symmetric_difference(q)
    x0,y0,x1,y1=g.bounds;f=h/(y1-y0);o,u,n=[np.array(q,float) for q in (o,u,n)];n/=np.linalg.norm(n);w=np.cross(n,u)
    for q in getattr(g,'geoms',[g]):
        e=trimesh.creation.extrude_polygon(q,.35/f,engine='earcut');V=e.vertices;X=o+np.outer((V[:,0]-(x0+x1)/2)*f,u)+np.outer((V[:,1]-(y0+y1)/2)*f,w)+np.outer(V[:,2]*f,n);T=X[e.faces];F=np.arange(len(T)*3).reshape(-1,3);c=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);dod(m,Siat(T.reshape(-1,3),F))
for t,o,s,h,m in NAP: napis(m,t,o,(0,float(s),0),(float(s),0,0),h,kur=t=='Bastillo')
for t,yc,zc,h in KLN:
    a,b,c0,d0=obrpt(yc+9,zc),obrpt(yc-9,zc),obrpt(yc,zc+3.5),obrpt(yc,zc-3.5);u=b-a;u[2]=0;u/=np.linalg.norm(u);n=np.cross(u,(c0-d0)/np.linalg.norm(c0-d0));n=n if n[0]<0 else -n;m=max(((obrpt(yc+q,zc+w)-obrpt(yc,zc))@n) for q in (-12,-6,0,6,12) for w in (-3,3));napis('Chrom_ciemny' if PEP else 'Chrom',t,obrpt(yc,zc)+n*(m+.05),u,n,h,kur=len(t)>3)
LIT='P' if PEP else 'B'
for o,n,h in ZN:
    znak(np.array(o)-np.array(n)*1.2,(0,np.sign(n[0]),0),n,h*.95)
if False:      # napis marki na klapie, po krzywiźnie
    yc,zc=(0.,82.) if PEP else (36.,84.5);a,b,c0,d0=obrpt(yc+12,zc),obrpt(yc-12,zc),obrpt(yc,zc+3),obrpt(yc,zc-3);u=b-a;u[2]=0;u/=np.linalg.norm(u);n=np.cross(u,(c0-d0)/np.linalg.norm(c0-d0));n=n if n[0]<0 else -n
    mx=max(((obrpt(yc+q,zc+w)-obrpt(yc,zc))@n) for q in (-14,-7,0,7,14) for w in (-2,2));logo('Chrom_ciemny' if PEP else 'Chrom','napis',obrpt(yc,zc)+n*(mx+.05),u,n,4.6 if PEP else 3.2,.3)
_s=MAT;MAT=KOLO
znak((0,10.2-.55,0),(-1,0,0),(0,1,0),3.4)
MAT=_s
# ------------------------------------------------------------ zapis glb
def mat(k,c,me,ro): return dict(name='M_Auto_'+k,doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=[*[float(x) for x in c],1.],metallicFactor=me,roughnessFactor=ro))
KOL=dict(Lakier=((.008,.008,.009),.35,.16),Szyba=((.012,.016,.019),.2,.05),Uszczelka=((.012,.012,.013),0,.55),Szczelina=((.002,.002,.002),0,.9),Czarny=((.004,.004,.004),0,.95),Czarny_pol=((.012,.012,.013),0,.3),Plastik=((.022,.022,.024),0,.6),Chrom=((.62,.63,.65),1.,.14),Chrom_ciemny=((.16,.165,.175),1.,.3),Reflektor_tlo=((.10,.105,.115),.7,.25),Szklo_lampy=((.60,.65,.70),.25,.05),Klosz_czerw=((.25,.006,.008),0,.10),Klosz_czerw2=((.55,.010,.012),0,.08),Klosz_jasny=((.62,.60,.58),0,.10),Klosz_pom=((.80,.22,.015),0,.12),Znaczek=((.20,.008,.02),.2,.2),Tablica=((.82,.83,.82),0,.5),Tablica_pas=((.01,.06,.40),0,.5),Litery=((.01,.01,.01),0,.5),Lustro=((.75,.78,.82),1.,.03),Guma=((.014,.014,.015),0,.85),Felga=((.46,.47,.49),.9,.28),Tarcza=((.22,.22,.23),.9,.4))
def glb(fn,siatki,kol=None):
    """siatki: {nazwa: (MAT, przesunięcie)}"""
    D=bytearray();bv=[];ac=[];me=[];no=[];mt=[];ix={};RT=np.array([[1,0,0],[0,0,1],[0,-1,0.]])
    def put(a,ty,ct,tg,mm=False):
        while len(D)%4: D.append(0)
        bv.append(dict(buffer=0,byteOffset=len(D),byteLength=a.nbytes,target=tg));D.extend(a.tobytes());d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=ty)
        if mm: d['min']=a.min(0).astype(float).tolist();d['max']=a.max(0).astype(float).tolist()
        ac.append(d);return len(ac)-1
    tr=0
    for nm,(M,miejsca) in siatki.items():
        pr=[]
        for k,L in M.items():
            if k not in ix: ix[k]=len(mt);mt.append(mat(k,*((kol or {}).get(k,KOL[k]))))
            o=np.cumsum([0]+[len(s.P) for s in L]);P=np.vstack([s.P for s in L]);N=np.vstack([s.N for s in L]);F=np.vstack([s.F+o[i] for i,s in enumerate(L)]);T=P[F];ok=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)>1e-6;F=F[ok];tr+=len(F);pr.append(dict(attributes=dict(POSITION=put((P@RT.T*.01).astype('<f4'),'VEC3',5126,34962,True),NORMAL=put((N@RT.T).astype('<f4'),'VEC3',5126,34962),TEXCOORD_0=put((P[:,[0,2]]*.01).astype('<f4'),'VEC2',5126,34962)),indices=put(F.astype('<u4').ravel().reshape(-1,1),'SCALAR',5125,34963),material=ix[k]))
        me.append(dict(name=nm,primitives=pr))
        for t,ob in miejsca: n=dict(name=nm,mesh=len(me)-1,translation=[t[0]*.01,t[2]*.01,-t[1]*.01]);ob and n.update(rotation=[0,1,0,0]);no.append(n)
    while len(D)%4: D.append(0)
    J=dict(asset=dict(version='2.0',generator='SB4Life'),scene=0,scenes=[dict(nodes=list(range(len(no))))],nodes=no,meshes=me,materials=mt,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=len(D))]);js=json.dumps(J,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(fn,'wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(D))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(D))+b'BIN\0'+bytes(D));print(fn,'trójkąty',tr,'MB',round(len(D)/1e6,1))
KO=[((OSP,TOR,R_),0),((OSP,-TOR,R_),1),((OST,TOR,R_),0),((OST,-TOR,R_),1)]
if PEP: KOL['Lakier']=((.50,.515,.53),.85,.28);KOL['Znaczek']=((.006,.006,.007),.3,.18)
if __name__=='__main__':
    pickle.dump(dict(MAT={k:[(q.P,q.F) for q in L] for k,L in MAT.items()},KOLO={k:[(q.P,q.F) for q in L] for k,L in KOLO.items()},KO=KO,KOL=KOL),open('pepulot.pkl' if PEP else 'bastillo.pkl','wb'))
    if PEP:
        glb('SB4Life_Pepulot.glb',dict(Pepulot_nadwozie=(MAT,[((0,0,0),0)]),Pepulot_kolo=(KOLO,[((0,0,0),0)])));glb('pepulot_srebrny.glb',dict(Pepulot_nadwozie=(MAT,[((0,0,0),0)]),Pepulot_kolo=(KOLO,KO)));sys.exit()
    ALL=np.vstack([s.P for L in MAT.values() for s in L]);print('wymiary',ALL.min(0).round(1),ALL.max(0).round(1))
    glb('bastillo_czarny.glb',dict(Bastillo_nadwozie=(MAT,[((0,0,0),0)]),Bastillo_kolo=(KOLO,KO)))
    glb('SB4Life_Bastillo.glb',dict(Bastillo_nadwozie=(MAT,[((0,0,0),0)]),Bastillo_kolo=(KOLO,[((0,0,0),0)])))      # do Unreala: każda siatka raz, w środku układu
    glb('bastillo_zolty.glb',dict(Bastillo_nadwozie=(MAT,[((0,0,0),0)]),Bastillo_kolo=(KOLO,KO)),dict(Lakier=((.82,.50,.012),.0,.2)))
