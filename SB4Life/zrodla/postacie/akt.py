import sys,io;sys.path.insert(0,'/home/claude/post')
from zap import *
from PIL import Image
rng=np.random.default_rng(185);nJ=len(NM);jn=lambda n:NM.index(n)
WD=np.zeros((n,nJ));np.add.at(WD,(np.repeat(np.arange(n),4).reshape(-1,4),JN[first]),W[first]);WD/=WD.sum(1,keepdims=True)
B0=U+.28*DG+.12*DB;bx_,by_,bz_=B0.T
class M:
    """siatka: pozycje, pełne wagi, suwaki (2), uv, trójkąty"""
    def __init__(s,P,W_,D,F,uv=None): s.P,s.W,s.D,s.F,s.uv=P,W_,D,F,uv
    def cut(s,f):
        """zostawia f>=0, przecina trójkąty na granicy"""
        X=np.c_[s.P,s.W,s.D.reshape(len(s.P),-1)];f=f.copy();f[abs(f)<1e-6]=1e-6;new=[];key={};base=len(X);O=[]
        def mid(a,b):
            k=(min(a,b),max(a,b))
            if k not in key: t=f[k[0]]/(f[k[0]]-f[k[1]]);key[k]=base+len(new);new.append(X[k[0]]*(1-t)+X[k[1]]*t)
            return key[k]
        for t in s.F:
            p=[f[i]>0 for i in t];c=sum(p)
            if c==3: O.append(t)
            elif c:
                i=p.index(c==1);a,b,d=t[i],t[(i+1)%3],t[(i+2)%3];u,v=mid(a,b),mid(a,d)
                O+= [[a,u,v]] if c==1 else [[u,b,d],[u,d,v]]
        X=np.vstack([X]+([np.array(new)] if new else []));O=np.array(O);us,iv=np.unique(O,return_inverse=True);X=X[us];return M(X[:,:3],X[:,3:3+nJ],X[:,3+nJ:].reshape(-1,2,3),iv.reshape(-1,3))
    def sub(s):
        e=np.sort(np.concatenate([s.F[:,[0,1]],s.F[:,[1,2]],s.F[:,[2,0]]]),1);ue,iv=np.unique(e,axis=0,return_inverse=True);iv=iv.ravel()+len(s.P);k=len(s.F);a,b,c=iv[:k],iv[k:2*k],iv[2*k:];A,B_,C=s.F.T
        h=lambda Q:np.concatenate([Q,(Q[ue[:,0]]+Q[ue[:,1]])/2]);return M(h(s.P),h(s.W),h(s.D),np.concatenate([np.c_[A,a,c],np.c_[a,B_,b],np.c_[c,b,C],np.c_[a,b,c]]))
    def N(s):
        c=np.cross(s.P[s.F[:,1]]-s.P[s.F[:,0]],s.P[s.F[:,2]]-s.P[s.F[:,0]]);q=np.zeros_like(s.P)
        for k in range(3): np.add.at(q,s.F[:,k],c)
        return q/(np.linalg.norm(q,axis=1,keepdims=True)+1e-9)
    def brzeg(s):
        e=np.concatenate([s.F[:,[0,1]],s.F[:,[1,2]],s.F[:,[2,0]]]);k=np.sort(e,1);_,i,c=np.unique(k,axis=0,return_index=True,return_counts=True);return e[i[c==1]]
    def gladz(s,it,l=.5):
        e=np.unique(np.sort(np.concatenate([s.F[:,[0,1]],s.F[:,[1,2]],s.F[:,[2,0]]]),1),axis=0);dg=np.bincount(e.ravel(),minlength=len(s.P));b=s.brzeg();fix=np.zeros(len(s.P),bool);fix[b.ravel()]=1;P=s.P.copy()
        for _ in range(it):
            S=np.zeros_like(P);np.add.at(S,e[:,0],P[e[:,1]]);np.add.at(S,e[:,1],P[e[:,0]]);Q=P+(S/np.maximum(dg,1)[:,None]-P)*l;P=np.where(fix[:,None],P,Q)
        s.P=P
    def brzegi(s,it=8):
        """wyrównuje poszarpane krawędzie"""
        b=s.brzeg();i=np.unique(b);dg=np.bincount(b.ravel(),minlength=len(s.P))
        for _ in range(it):
            Q=np.zeros_like(s.P);np.add.at(Q,b[:,0],s.P[b[:,1]]);np.add.at(Q,b[:,1],s.P[b[:,0]]);s.P[i]=s.P[i]*.4+.6*Q[i]/dg[i][:,None]
    def grubosc(s,g):
        """zawinięty brzeg tkaniny"""
        s.brzegi();b=s.brzeg();N_=s.N();i=np.unique(b);mp={v:len(s.P)+k for k,v in enumerate(i)};s.P=np.vstack([s.P,s.P[i]-N_[i]*g]);s.W=np.vstack([s.W,s.W[i]]);s.D=np.concatenate([s.D,s.D[i]]);s.F=np.vstack([s.F,[[b_,a,mp[a]] for a,b_ in b],[[b_,mp[a],mp[b_]] for a,b_ in b]])
    def przodtyl(s,box):
        """uv: przód i tył obok siebie"""
        T=s.P[s.F];nz=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])[:,2];bk=nz<0;ix=s.F+bk[:,None]*len(s.P);us,iv=np.unique(ix,return_inverse=True);o=us%len(s.P);b=us>=len(s.P);s.P,s.W,s.D=s.P[o],s.W[o],s.D[o];s.F=iv.reshape(-1,3);x0,x1,y0,y1=box;s.uv=np.c_[(s.P[:,0]-x0)/(x1-x0)*.5+b*.5,1-(s.P[:,1]-y0)/(y1-y0)]
def one(P,F,j,uv=None,w2=None,D=None):
    W_=np.zeros((len(P),nJ))
    if w2 is None: W_[:,jn(j)]=1
    else:
        for q,v in w2.items(): W_[:,jn(q)]=v
    return M(np.asarray(P,float),W_,np.zeros((len(P),2,3)) if D is None else D,np.asarray(F),uv)
def blisko(P):
    """suwaki przejęte z najbliższego punktu ciała"""
    d=((P[:,None]-B0[None])**2).sum(2);i=np.argsort(d,1)[:,:6];w=1/(np.take_along_axis(d,i,1)+.5);w/=w.sum(1,keepdims=True);return np.stack([(DG[i]*w[...,None]).sum(1),(DB[i]*w[...,None]).sum(1)],1)
base=M(B0,WD,np.stack([DG,DB],1),FU);S=lambda a,b,v:st(v,a,b)
def szum(P,sc,seed):
    r=np.random.default_rng(seed);o=np.zeros(len(P))
    for k in range(6): d=r.normal(0,1,3);d/=np.linalg.norm(d);o+=np.sin(P@d*sc*r.uniform(.6,1.5)+r.uniform(0,6.28))
    return o/6
def ranta(m_,q_):
    """wierzch podeszwy: pasek do środka, żeby nie było szpary"""
    b=m_.brzeg();i=np.unique(b);mp={v:len(m_.P)+k for k,v in enumerate(i)};m_.P=np.vstack([m_.P,m_.P[i]-q_[i]*2.8]);m_.W=np.vstack([m_.W,m_.W[i]]);m_.D=np.concatenate([m_.D,m_.D[i]]);m_.F=np.vstack([m_.F,[[b_,a,mp[a]] for a,b_ in b],[[b_,mp[a],mp[b_]] for a,b_ in b]])
# ---------- bluza
h=base.cut(by_-89.5);h=h.cut(55-abs(h.P[:,0]));h=h.cut(151-h.P[:,1]);h=h.cut(np.maximum(147.6-h.P[:,1],(np.hypot(h.P[:,0],h.P[:,2]+3)-7.6)));h=h.sub();h.gladz(2);X,Y,Z_=h.P.T;ax=abs(X);arm=S(19,27,ax)*(Y>125);tor=1-arm
of=1.5+tor*(.9*G(Y,99,4.5)-.5*(1-S(93.5,96,Y))+.35)+arm*(1.15*S(24,34,ax)*(1-S(51.2,52.6,ax))+.55*G(ax,48.5,3.2))
fo=tor*(.34*np.sin(Y*.85+X*.22+1.4*np.sin(X*.33))*G(Y,101,7)+.26*szum(h.P,.55,3))+arm*(.42*np.sin(ax*1.55+Z_*.5+.7*np.sin(Y*1.1))*G(ax,46,7)+.3*np.sin(ax*.9+Y*.8)*G(ax,24,6))
pk=((ax<11)&(Z_>0)&(Y>95.5)&(Y<108.5))*.45
nn=h.N();rd=np.c_[X,0*X,(Z_+1.5)*1.15];rd/=np.linalg.norm(rd,axis=1,keepdims=True)+1e-9;q_=(tor*(1-S(92,100,Y)))[:,None];nn=nn*(1-q_)+rd*q_;nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;h.P=h.P+nn*(of+fo*S(94,96,Y)+pk)[:,None];h.gladz(1,.35);h.grubosc(1.1);h.przodtyl((-58,58,86,154))
# ---------- spodnie
j=base.cut(97.5-by_);j=j.cut(j.P[:,1]-5.5);j=j.sub();j.gladz(2);X,Y,Z_=j.P.T;s_=np.sign(X);lx=X-s_*(8+4*np.clip((98-Y)/88,0,1))
of=.55+.45*(1-S(82,90,Y))+.75*(1-S(20,52,Y));fo=.36*np.sin(Y*1.25+lx*.5)*(1-S(13,24,Y))+.28*np.sin(Y*1.3+lx*.7+1)*G(Y,56,5)*(Z_<0)+.22*np.sin((Y-abs(X)*.8)*1.1)*G(Y,86,5)*(Z_>0)+.18*szum(j.P,.5,9)
j.P=j.P+j.N()*(of+fo)[:,None];j.grubosc(.7);j.przodtyl((-26,26,2,100))
# ---------- buty
f=base.cut(11.5-by_);bu=f.cut(f.P[:,1]-1.7);po=f.cut(1.9-f.P[:,1])
bu=bu.sub();X,Y,Z_=bu.P.T;bu.P=bu.P+bu.N()*(.85+.5*G(Y,3,2)+.35*S(6,11,Z_))[:,None];bu.grubosc(.5);q=po.N();q[:,1]=0;q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9;po.P=po.P+q*1.75;po.P[:,1]=np.where(po.P[:,1]<.9,-.9,1.9);ranta(po,q);bu.P[:,1]=np.maximum(bu.P[:,1],1.75)
# ---------- dłonie i przedramiona
sk_=base.cut(abs(bx_)-51)
# ---------- głowa
KY=np.array([145,148,150.6,152.2,153.2,154.2,156,158.5,161,164,167,170,172.8,174.8,176,176.5]);KW=np.array([6.2,5.4,5.05,4.95,4.95,5.1,5.75,6.4,6.85,7.1,7.25,7.2,6.4,4.6,2.5,.02]);KF=np.array([1.2,2.0,2.9,4.6,7.5,8.7,8.8,8.4,8.3,8.15,8.75,8.5,7.2,4.9,2.2,-1.7]);KB=np.array([-10.2,-9.5,-9.2,-9.2,-9.3,-9.5,-10,-10.7,-11.3,-11.8,-11.9,-11.5,-10.2,-8,-5,-1.75])
from scipy.interpolate import PchipInterpolator as PI
fW,fF,fB=PI(KY,KW),PI(KY,KF),PI(KY,KB)
def rzezba(x,y):
    a=abs(x);g=lambda v,m,s:np.exp(-((v-m)/s)**2/2);o=0
    o=o-1.05*g(a,3.0,1.35)*g(y,164.7,1.15)-.35*g(a,1.6,.6)*g(y,165,1.0)
    o=o+.62*g(a,3.15,1.05)*g(y,164.55,.62)+.10*g(a,3.2,1.3)*g(y,165.35,.22)
    o=o+.55*g(a,2.9,2.1)*g(y,166.75,.75)-.12*g(a,0,.8)*g(y,166.6,.9)
    t=np.clip((165.9-y)/(165.9-160.3),0,1);hn=(.55+2.35*t**1.25)*S(166.9,165.4,0*y+y) if 0 else (.6+2.2*t**1.1)*(1-S(165.6,167.2,y))*S(159.0,160.05,y);o=o+hn*np.exp(-(a/(.66+.46*t))**2/1.6)
    o=o+1.05*g(a,1.32,.44)*g(y,160.15,.55)+.30*g(a,0,.8)*g(y,160.6,.6)-.15*g(a,1.75,.3)*g(y,160.6,.6)
    o=o-.18*g(a,0,.25)*g(y,159.1,.5)+.48*g(a,0,1.75)*g(y,158.15,.36)+.60*g(a,0,1.5)*g(y,156.98,.42)-.42*g(a,0,2.0)*g(y,157.55,.17)-.25*g(a,2.45,.45)*g(y,157.5,.5)
    o=o+.5*g(a,0,2.2)*g(y,157.6,1.0)-.30*g(a,0,1.0)*g(y,160.9,.3)*0
    o=o-.40*g(a,0,1.8)*g(y,155.95,.42)+.42*g(a,0,1.7)*g(y,154.5,.85)+.40*g(a,4.7,1.3)*g(y,162.1,1.2)-.22*g(a,4.4,1.1)*g(y,159,1.2)
    o=o-.16*g(a-1.75-(159.9-y)*.42,0,.28)*S(157.2,158,y)*(1-S(159.6,160.6,y));return o
def glowa(a,y):
    """a: kąt od przodu (dodatni w stronę +x)"""
    w,zf,zb=fW(y),fF(y),fB(y);zc=-1.7;c,s=np.cos(a),np.sin(a);p=np.interp(y,[150,153.5,156,161,168,176],[1,1.16,1.1,.98,.88,1]);f=c>0;pp=np.where(f,p,1.)
    x=w*np.sign(s)*abs(s)**np.where(f,np.where(p>1,1/p**.4,p),1.);z=zc+np.where(f,(zf-zc)*abs(c)**pp,-(zc-zb)*abs(c));z=z+np.where(f,S(.05,.45,c)*rzezba(x,y),0)
    x=x*(1+.0*c);return x,z
na=88;t_=np.linspace(-1,1,na+1);A_=np.pi*(t_*.62+.38*t_**3);YY=np.unique(np.r_[np.arange(145,153,.6),np.arange(153,168.6,.27),np.arange(168.6,176.5,.45),176.5]);AA,Yg=np.meshgrid(A_,YY);gx,gz=glowa(AA,Yg);HP=np.c_[gx.ravel(),Yg.ravel(),gz.ravel()];k=na+1;i=np.arange((len(YY)-1)*k).reshape(-1,k)[:,:-1].ravel();HF=np.r_[np.c_[i,i+1,i+k+1],np.c_[i,i+k+1,i+k]]
Huv=np.c_[(AA.ravel()/np.pi+1)/2,1-(Yg.ravel()-145)/31.5];gl=one(HP,HF,'Head',Huv);ne=1-S(149,153.5,HP[:,1]);gl.W[:]=0;gl.W[:,jn('Head')]=1-ne;gl.W[:,jn('Neck')]=ne;gl.D=blisko(HP)*(1-S(157,163,HP[:,1]))[:,None,None]
def spojne(m_,ob):
    c=np.cross(m_.P[m_.F[:,1]]-m_.P[m_.F[:,0]],m_.P[m_.F[:,2]]-m_.P[m_.F[:,0]]);q=m_.P[m_.F].mean(1)-ob
    if (np.einsum('ij,ij->i',c,q)>0).mean()<.5: m_.F=m_.F[:,::-1]
spojne(gl,np.array([0,163,-1.7]))
# ---------- uszy
def ucho(s):
    R,Ph=np.meshgrid(np.linspace(0,1,9),np.linspace(0,2*np.pi,29));e=1+.10*np.cos(Ph)+.06*np.sin(Ph);yy=2.95*R*np.sin(Ph)*e;zz=-1.75*R*np.cos(Ph)*(1+.16*np.sin(Ph));o=.55+.9*R**2+.35*np.exp(-((R-.9)/.1)**2)-.55*np.exp(-((R-.62)/.16)**2)*(yy>-1.6)+.5*np.clip(-np.cos(Ph),0,1)*0
    tl=np.where(zz<0,-zz,0)*.30;P=np.c_[(s*(6.65+o*.72+tl)).ravel(),(163.0+yy-.12*zz).ravel(),(-2.5+zz+.22*yy).ravel()];k=9;i=np.array([a*k+b for a in range(28) for b in range(8)]);F_=np.r_[np.c_[i,i+1,i+k+1],np.c_[i,i+k+1,i+k]]
    uv=np.c_[(.02+.03*R).ravel(),(.985-.0*R).ravel()];P2=P-[s*.55,0,0];P2[:,0]-=s*(.55*(1-R.ravel()));nn=len(P);F2=F_[:,::-1]+nn;ed=np.array([a*k+8 for a in range(28)]);F3=np.r_[np.c_[ed,ed+nn,ed+k],np.c_[ed+k,ed+nn,ed+k+nn]]
    m_=one(np.r_[P,P2],np.r_[F_,F2,F3],'Head',np.r_[uv,uv]);c=np.cross(P[F_[:,1]]-P[F_[:,0]],P[F_[:,2]]-P[F_[:,0]])[:,0].sum()
    if c*s<0: m_.F=m_.F[:,::-1]
    return m_
# ---------- kaptur i sznurki
def kaptur():
    k1,k2=64,18;o=[];fi=np.linspace(0,2*np.pi,k1,endpoint=False);te=np.linspace(0,2*np.pi,k2,endpoint=False)
    for a in fi:
        b=.5-.5*np.cos(a);c=np.array([8.3*np.sin(a)*(1-.10*b),148.9+1.1*np.sin(a)**2+.9*b-3.4*(1-b)**3,-4.0+np.cos(a)*(9.0 if np.cos(a)>0 else 7.8)]);u=np.array([np.sin(a),0,np.cos(a)]);rr=1.55+1.4*b;rh=1.9+1.2*b
        for t in te: q=1+.07*np.sin(3*t+5*a)+.05*np.sin(9*a+t);o.append(c+u*np.cos(t)*rr*q+np.array([0,1,0])*np.sin(t)*rh*q+u*.5*np.sin(t)*b)
    F_=[[i*k2+j_,((i+1)%k1)*k2+j_,((i+1)%k1)*k2+(j_+1)%k2] for i in range(k1) for j_ in range(k2)]+[[i*k2+j_,((i+1)%k1)*k2+(j_+1)%k2,i*k2+(j_+1)%k2] for i in range(k1) for j_ in range(k2)]
    P=np.array(o);m1=one(P,F_,'',None,{'Spine2':.75,'Neck':.25},blisko(P))
    T=np.cross(P[m1.F[0][1]]-P[m1.F[0][0]],P[m1.F[0][2]]-P[m1.F[0][0]]);cc=P[:k2].mean(0)
    if T@(P[m1.F[0]].mean(0)-cc)<0: m1.F=m1.F[:,::-1]
    # worek kaptura na plecach
    G1,G2=np.meshgrid(np.linspace(-1,1,27),np.linspace(0,1,17));xx=10.2*G1*(1-.42*G2**2.2);yy=147.5-15.5*G2-1.8*G2*(1-G1**2);zz=-11.6-3.6*np.sqrt(np.clip(1-G1**2,0,1))*np.sin(np.pi*np.clip(G2*.9+.12,0,1))**.8-1.1*G2*(1-G2)+.3*np.sin(yy*1.1+xx*.4);P=np.c_[xx.ravel(),yy.ravel(),zz.ravel()];k=27;i=np.array([a*k+b for a in range(16) for b in range(26)]);F_=np.r_[np.c_[i,i+1,i+k+1],np.c_[i,i+k+1,i+k]];m2=one(P,F_,'Spine2',None,None,blisko(P));c=np.cross(P[F_[:,1]]-P[F_[:,0]],P[F_[:,2]]-P[F_[:,0]])[:,2].sum()
    if c>0: m2.F=m2.F[:,::-1]
    return [m1,m2]
def rurka(C,r,ns=5):
    C=np.asarray(C,float);n_=len(C);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;u=np.cross(T[0],[.3,.8,.5]);u/=np.linalg.norm(u);P=[];r=np.broadcast_to(r,n_)
    for i in range(n_): u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u)+1e-9;w=np.cross(T[i],u);P+=[C[i]+r[i]*(u*np.cos(a)+w*np.sin(a)) for a in np.linspace(0,2*np.pi,ns,endpoint=False)]
    F_=[]
    for i in range(n_-1):
        for q in range(ns): a,b=i*ns+q,i*ns+(q+1)%ns;F_+=[[a,b,b+ns],[a,b+ns,a+ns]]
    return np.array(P),np.array(F_),np.repeat(np.linspace(0,1,n_),ns)
sznur=[]
hz=lambda x_,y_:(lambda d:h.P[np.argmin(d),2])(((h.P[:,0]-x_)**2+(h.P[:,1]-y_)**2)+(h.P[:,2]<0)*1e4)
for s,dl in ((1,17),(-1,15.5)):
    yy=np.linspace(144.2,144.2-dl,16);C=np.c_[s*(2.6+.35*np.sin((yy-140)*.35)+.06*(145.6-yy)),yy,[hz(s*2.8,v)+.35 for v in yy]];C[:3,2]=np.maximum(C[:3,2],4.9);C[:,2]=np.convolve(np.r_[C[0,2],C[:,2],C[-1,2]],[.25,.5,.25],'valid');P,F_,_=rurka(C,.23,6);sznur.append(one(P,F_,'Spine2',None,None,blisko(P)));P,F_,_=rurka([C[-1]+[0,.2,0],C[-1]-[0,1.4,0]],.3,6);sznur.append(one(P,F_,'Spine2',None,None,blisko(P)))
# ---------- włosy: czapka i loki
def linia(a):
    """dolna krawędź włosów zależnie od kąta (0 = czoło, pi = kark)"""
    a=abs(a);return np.interp(a,[0,.5,.95,1.25,1.45,1.75,2.1,2.5,np.pi],[169.6,169.5,168.6,166.6,165.4,165.6,160.5,155.2,154.4])
def objet(a,y):
    """grubość włosów nad głową"""
    a=abs(a);return np.interp(a,[0,1.0,1.5,2.0,2.6,np.pi],[2.6,2.0,1.2,1.2,1.7,1.9])*S(0,4.5,y-linia(a)+.8)+2.6*S(168,173,y)
Ya=np.linspace(0,1,26);Aa=np.linspace(-np.pi,np.pi,73);AG,TG=np.meshgrid(Aa,Ya);yy=linia(AG)-.2+(176.45-linia(AG)+.2)*TG**.8;cx,cz=glowa(AG,yy);nr=np.c_[cx.ravel(),(yy.ravel()-165)*1.0,(cz.ravel()+1.7)];nr/=np.linalg.norm(nr,axis=1,keepdims=True);P=np.c_[cx.ravel(),yy.ravel(),cz.ravel()];ob=objet(AG,yy).ravel()*.62+.10;P=P+nr*(ob*(1+.16*np.sin(P[:,0]*2.3+P[:,1]*1.7)*np.sin(P[:,2]*2.1+P[:,1])))[:,None]
k=73;i=np.array([a*k+b for a in range(25) for b in range(72)]);cap=one(P,np.r_[np.c_[i,i+1,i+k+1],np.c_[i,i+k+1,i+k]],'Head',np.c_[np.full(len(P),.5),np.full(len(P),.2)]);spojne(cap,np.array([0,166,-1.7]))
wl=[]
KD=rng.normal(0,1,(60000,3));KD/=np.linalg.norm(KD,axis=1,keepdims=True);ki=0;GR=[]
while len(wl)<560 and ki<59999:
    ki+=1;v_=KD[ki];a=np.arctan2(v_[0],v_[2]);y0=165.2+11.2*v_[1];L0=linia(a)
    if y0<L0+.15 or y0>176.4 or any(((v_-g_)**2).sum()<(.0195 if y0>168 else .012) for g_ in GR): continue
    GR.append(v_)
    x0,z0=glowa(np.array(a),np.array(y0));nrm=np.array([x0,(y0-165.5)*1.15,z0+1.7]);nrm/=np.linalg.norm(nrm);p0=np.array([float(x0),y0,float(z0)])+nrm*float(objet(np.array(a),np.array(y0)))*.55
    top=float(S(167,172,np.array(y0)));bok=abs(abs(a)-1.55)<.45 and y0<169;ln=(1.1 if bok else 2.2+2.2*top+(.9 if abs(a)>2.3 else 0))*rng.uniform(.75,1.2);r=(.42 if bok else rng.uniform(.75,1.2));tu=rng.uniform(1.0,1.7)
    d=nrm*.75+rng.normal(0,.5,3)+np.array([0,.15*top-.25*(1-top),.35*top*(abs(a)<1.2)]);d/=np.linalg.norm(d);u=np.cross(d,rng.normal(0,1,3));u/=np.linalg.norm(u);w=np.cross(d,u);ph=rng.uniform(0,6.28);t=np.linspace(0,1,13);q=ph+t*tu*2*np.pi
    C=p0+d*ln*(t[:,None]*.62)+np.outer(np.array(t)**2,[0,-1,0])*ln*(.45 if not bok else .2)+(np.outer(np.cos(q)-np.cos(ph),u)+np.outer(np.sin(q)-np.sin(ph),w))*r*(1-.25*t)[:,None]
    e=np.hypot(C[:,0]/7.6,(C[:,1]-165)/11.8);C[:,2]=np.where((C[:,2]>4)&(C[:,1]<168.3)&(abs(C[:,0])<5.5),C[:,2]+.6,C[:,2]);C[:,1]=np.where((C[:,2]>3),np.maximum(C[:,1],167.3+.3*np.sin(C[:,0]*3)),C[:,1])
    P,F_,v=rurka(C,np.interp(t,[0,.15,.7,1],[.5,.66,.5,.07])*(.62 if bok else 1.08),5);tone=rng.uniform(0,1);wl.append((P,F_,np.c_[np.full(len(P),tone),.1+.85*v]))
P=np.vstack([w[0] for w in wl]);o=np.cumsum([0]+[len(w[0]) for w in wl]);loki=one(P,np.vstack([w[1]+o[i] for i,w in enumerate(wl)]),'Head',np.vstack([w[2] for w in wl]))
# ---------- tekstury
def img(a): return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def sz(w,h_,s,seed): r=np.random.default_rng(seed);a=cv2.GaussianBlur(r.normal(0,1,(h_,w)).astype(np.float32),(0,0),s);return a/a.std()
def mix(T,c,a): return T*(1-a[...,None])+np.array(c,float)*a[...,None]
def tex_glowa():
    R=2048;a=(np.arange(R)+.5)/R*2*np.pi-np.pi;y=145+31.5*(1-(np.arange(R)+.5)/R);A,Y=np.meshgrid(a,y);X,Zq=glowa(A,Y);ax=abs(X);fr=np.cos(A)>0;g=lambda v,m,s:np.exp(-((v-m)/s)**2/2)
    T=np.full((R,R,3),(222,178,156.));n1,n2=sz(R,R,14,1),sz(R,R,1.3,2);T+=n1[...,None]*[2.2,2.6,2.4]+n2[...,None]*1.4
    ro=fr*(.42*g(ax,4.6,1.7)*g(Y,161,1.6)+.40*g(ax,0,1.1)*g(Y,160.7,.8)+.16*g(ax,0,1.6)*g(Y,154.5,1.1));T=mix(T,(208,128,114),ro)
    T=mix(T,(150,104,92),fr*(.38*g(ax,1.75,.35)*g(Y,165.2,.7)+.26*g(ax,3.1,1.4)*g(Y,163.5,.35)+.30*g(ax,3.2,1.5)*g(Y,165.75,.28)))
    T=mix(T,(150,108,94),fr*(.22*g(ax,1.45,.14)*S(161,163,Y)*(1-S(164.5,166,Y))+.30*g(ax,1.9,.14)*g(Y,160.3,.45)))
    T=mix(T,(70,32,28),fr*np.clip(1.1*g(ax,.78,.33)*g(Y,159.4,.2),0,.85));T=mix(T,(150,104,92),fr*.5*g(ax,0,.9)*g(Y,159.2,.16))
    # zarost
    za=np.clip(S(160.2,158.6,Y*0+Y) if 0 else (1-S(158.4,160.6,Y)),0,1)*S(150.6,152.2,Y)*np.where(ax<2.3,1-.75*g(Y,157.5,1.0)*(ax<2.4),1)*np.clip(S(-.35,.15,np.cos(A)),0,1)+fr*.9*g(ax,1.1,1.1)*g(Y,159.05,.35);kr=(sz(R,R,.9,5)>.5);T=mix(T,(122,98,86),np.clip(za,0,1)*(.20+.26*kr))
    # usta
    ug=157.55+.08*np.cos(ax*1.6)-.04*ax;top=158.32+.12*g(ax,.55,.35)-.14*g(ax,0,.2)-.10*ax**2.2;dol=156.38+.115*ax**2.4;lm=S(-.12,.14,np.minimum(top-Y,Y-dol))*fr*(ax<2.7);T=mix(T,(188,112,104),lm*.72);T=mix(T,(206,134,124),lm*.55*g(Y,156.95,.22)*g(ax,0,1.2));T=mix(T,(98,50,48),fr*g(Y,ug,.07)*(1-S(1.9,2.4,ax))*.9)
    # oczy
    ex_=ax-3.15;gp=164.98+.02*ex_-.21*ex_**2-.03*ex_**3;dp=164.02+.10*ex_**2;em=S(-.03,.04,np.minimum(gp-Y,Y-dp))*fr*(abs(ex_)<1.62);T=mix(T,(226,220,214),em);ir=np.hypot(ex_+.02,(Y-164.62));T=mix(T,(62,76,88),em*(1-S(.60,.66,ir)));T=mix(T,(118,142,156),em*(1-S(.48,.56,ir))*(.75+.25*np.sin(np.arctan2(Y-164.62,ex_)*17)));T=mix(T,(14,14,16),em*(1-S(.22,.26,ir)));T=mix(T,(60,50,50),em*.55*S(gp-.42,gp,Y) if 0 else em*.55*np.clip((Y-gp+.38)/.38,0,1))
    sgn=np.sign(X);T=mix(T,(250,250,250),em*(1-S(.09,.13,np.hypot(X-sgn*3.15-.2,Y-164.85))));T=mix(T,(196,132,122),em*(1-S(.1,.22,np.hypot(ex_+1.5,Y-164.45))))
    lz=np.exp(-((Y-gp-.04)/.075)**2)*(abs(ex_)<1.66)*fr;T=mix(T,(44,28,24),np.clip(lz,0,1)*.95);T=mix(T,(150,98,88),fr*.5*np.exp(-((Y-dp+.05)/.07)**2)*(abs(ex_)<1.5));T=mix(T,(140,92,80),fr*.6*np.exp(-((Y-gp-.48+.03*ex_**2)/.08)**2)*(abs(ex_)<1.6))
    # brwi: włoski
    b=(ax-1.35)/4.1;sr=166.35+.48*np.sin(np.clip(b,0,1)*2.1)-.55*np.clip(b-.62,0,1);hw_=.52*np.clip(1-((b-.35)/.75)**2,0,1)**.6;bm=S(0,.22,hw_-abs(Y-sr))*(b>-.03)*(b<1.03)*fr;wl_=np.sin((ax*.75-(Y-sr)*.95)*22+2.2*sz(R,R,8,7));T=mix(T,(58,38,28),np.clip(bm*(.74+.26*wl_),0,1))
    # skóra pod włosami i cieniowane boki
    L_=linia(A);T=mix(T,(64,46,38),np.clip(S(-2.6,.6,Y-L_)*(.62+.38*(sz(R,R,1.2,11)>-.2))*np.where(abs(A)<1.05,S(-.2,.6,Y-L_),1),0,1));bk=np.exp(-((abs(A)-1.33)/.12)**4)*S(161.6,165.2,Y)*(Y<167.5);T=mix(T,(78,56,46),bk*(.45+.4*(sz(R,R,1.1,13)>-.1)))
    T=mix(T,(150,104,88),(1-S(151,153.2,Y))*.35*fr)
    T[int(R*.975):,:int(R*.06)]=np.array([206,148,132.])+0*T[int(R*.975):,:int(R*.06)]
    w0=int(.02*R);w1=int(.05*R);gr=np.linspace(0,1,w1-w0);T[int(R*.975):,w0:w1]=np.array([168,98,86.])+gr[:,None]*[50,62,56];return img(T)
def pole(box,R=(1024,1024)):
    x0,x1,y0,y1=box;return np.meshgrid(x0+(np.arange(R[0])+.5)/R[0]*(x1-x0),y1-(np.arange(R[1])+.5)/R[1]*(y1-y0))
def tex_bluza():
    X,Y=pole((-58,58,86,154),(1536,1024));ax=abs(X);o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(29,44,98.));f1,f2,f3=sz(1536,1024,40,20+t),sz(1536,1024,9,22+t),sz(1536,1024,.8,24+t);T*=(1+.07*f1+.035*f2+.03*f3)[...,None];T*=(1-.16*np.clip(np.sin(Y*.85+X*.22+1.4*np.sin(X*.33)),0,1)*G(Y,101,7)*(ax<22)-.20*np.clip(np.sin(ax*1.55+.7*np.sin(Y*1.1)),0,1)*G(ax,46,7)*(Y>125))[...,None]
        ln=lambda d,w=.16:np.exp(-(d/w)**2);sz_=ln(ax-20.5-.06*(Y-140),.18)*(Y>118);rb=(Y<94.6);T=mix(T,(24,38,88),sz_*.8+ln(Y-94.6)*.9*(ax<26)+ln(ax-52)*.9*(Y>120));T*=(1-.10*rb*(np.sin(X*9)>0))[...,None];T*=(1-.10*(ax>52)*(Y>120)*(np.sin(Y*9)>0))[...,None]
        if t==0:
            kr=np.where(Y>100,ax-(11-(Y-100)*.62),ax-11);T=mix(T,(22,34,80),np.clip(ln(kr)*((Y>95)&(Y<108.3))+ln(Y-108.3)*(ax<5.9),0,1)*.9);T=mix(T,(26,40,92),.35*np.exp(-np.clip(kr,0,9)/.8)*(kr>0)*((Y>95)&(Y<108)))
        o.append(T)
    return img(np.hstack(o))
def tex_spodnie():
    X,Y=pole((-26,26,2,100),(768,1536));ax=abs(X);o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(66,65,66.));f1,f2,f3=sz(768,1536,30,40+t),sz(768,1536,6,42+t),sz(768,1536,.7,44+t);c_=8.5+3.2*np.clip((98-Y)/88,0,1);T*=(1+.07*f1+.04*f2+.07*f3+.05*np.sin(X*26+Y*26)*.6)[...,None];T=mix(T,(118,116,114),np.clip(.42*G(ax,c_,3.0)*(G(Y,74,14)+.7*G(Y,52,7))+.05*f2,0,.6));ln=lambda d,w=.13:np.exp(-(d/w)**2)
        T=mix(T,(34,34,36),np.clip(ln(ax-c_-6.2,.2)*(Y<92)+ln(X,.14)*(Y>84 if t==0 else Y>80),0,1)*.8)
        T*=(1-.22*np.clip(np.sin(Y*1.25+ax*.5),0,1)*(1-S(13,24,Y)))[...,None]
        if t==0:
            T=mix(T,(30,30,32),ln(np.hypot((ax-16.5)/1.25,Y-95)-6.2,.22)*(ax<16.5)*(Y<95)*.9);T=mix(T,(34,34,36),ln(X-2.0,.12)*(Y>86)*.7);r=np.random.default_rng(4)
            for _ in range(15):
                s=r.choice([-1,1]);yy=r.choice([r.uniform(66,86),r.uniform(46,60)]);xx=s*(8.5+3.2*(98-yy)/88+r.uniform(-3,3));w_,h_=r.uniform(.5,1.6),r.uniform(.3,1.0);d=np.hypot((X-xx)/w_,(Y-yy)/h_)+.16*f2;T=mix(T,(172,170,166),np.clip(1-S(.75,1.05,d),0,1)*(.55+.4*(np.sin(Y*22)>0)));T=mix(T,(44,43,44),np.exp(-((d-1.12)/.12)**2)*.6)
        else:
            for s in (-1,1): k_=np.maximum(abs(X-s*8.2)/5.6,abs(Y-86)/6.4);T=mix(T,(34,34,36),ln((k_-1)*6,.16)*.8)
        o.append(T)
    return img(np.hstack(o))
def tex_wlosy():
    v=np.linspace(0,1,64)[:,None,None];u=np.linspace(0,1,32)[None,:,None];T=np.array([30,20,15.])+v*np.array([62,43,28.])+u*v*np.array([44,32,20.]);return img(np.broadcast_to(T,(64,32,3)))
NAZWA='Sordyl'
KAW=[('Glowa',[gl,ucho(1),ucho(-1)],tex_glowa(),None),('Bluza',[h],tex_bluza(),None),('Kaptur',kaptur(),None,(28,42,94)),('Sznurki',sznur,None,(20,30,70)),('Spodnie',[j],tex_spodnie(),None),('Buty',[bu],None,(34,34,37)),('Podeszwa',[po],None,(214,212,206)),('Skora',[sk_],None,(221,177,155)),('Wlosy',[cap,loki],tex_wlosy(),None)]
def zloz(L):
    o=np.cumsum([0]+[len(m_.P) for m_ in L]);return M(np.vstack([m_.P for m_ in L]),np.vstack([m_.W for m_ in L]),np.concatenate([m_.D for m_ in L]),np.vstack([np.asarray(m_.F)+o[i] for i,m_ in enumerate(L)]),np.vstack([m_.uv if m_.uv is not None else np.zeros((len(m_.P),2)) for m_ in L]))
def szew(m_,P):
    """normalne wspólne dla punktów w tym samym miejscu (szwy uv)"""
    c=np.cross(P[m_.F[:,1]]-P[m_.F[:,0]],P[m_.F[:,2]]-P[m_.F[:,0]]);_,iv=np.unique(np.round(m_.P,3),axis=0,return_inverse=True);iv=iv.ravel();q=np.zeros((iv.max()+1,3))
    for k in range(3): np.add.at(q,iv[m_.F[:,k]],c)
    q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9;return q[iv]
def zapisz(fn,wzrost):
    JJ=json.loads(json.dumps(J));D=bytearray();bv,ac=[],[]
    def put(a,ty,ct,tg=None,mm=False):
        while len(D)%4: D.append(0)
        o=len(D);D.extend(a.tobytes());v=dict(buffer=0,byteOffset=o,byteLength=len(D)-o)
        if tg: v['target']=tg
        bv.append(v);d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=ty)
        if mm: d['min']=a.reshape(len(a),-1).min(0).astype(float).tolist();d['max']=a.reshape(len(a),-1).max(0).astype(float).tolist()
        ac.append(d);return len(ac)-1
    kop={}
    def stary(i):
        if i not in kop: a=J['accessors'][i];kop[i]=put(acc(i).astype('<f4'),a['type'],5126,mm=a['type']=='SCALAR')
        return kop[i]
    JJ['skins'][0]['inverseBindMatrices']=stary(SK['inverseBindMatrices'])
    for a in JJ['animations']:
        for s in a['samplers']: s['input']=stary(s['input']);s['output']=stary(s['output'])
    im,tx,mt,pr=[],[],[],[];tr=0
    for nm,L,t,c in KAW:
        m_=zloz(L);tr+=len(m_.F);n0=szew(m_,m_.P);o=np.argsort(-m_.W,1)[:,:4];w=np.take_along_axis(m_.W,o,1);w/=w.sum(1,keepdims=True);d=dict(name='M_'+NAZWA+'_'+nm,pbrMetallicRoughness=dict(metallicFactor=.9 if nm in('Lancuch','Okulary_druty') else 0.,roughnessFactor=.12 if nm=='Okulary_szkla' else .35 if nm in('Lancuch','Okulary_druty') else .55 if nm in('Glowa','Skora','Wlosy') else .9),doubleSided=nm in('Bluza','Tshirt','Zamek_tasma','Spodnie','Kaptur','Wlosy','Koszulka','Spodenki','Broda','Skarpety','Buty','Buty_panele','Podeszwa'))
        if t is not None:
            f=io.BytesIO();t.save(f,'PNG');
            while len(D)%4: D.append(0)
            off=len(D);D.extend(f.getvalue());bv.append(dict(buffer=0,byteOffset=off,byteLength=len(f.getvalue())));im.append(dict(bufferView=len(bv)-1,mimeType='image/png',name='T_'+NAZWA+'_'+nm));tx.append(dict(source=len(im)-1,sampler=0));d['pbrMetallicRoughness']['baseColorTexture']=dict(index=len(tx)-1)
        else: d['pbrMetallicRoughness']['baseColorFactor']=[round(float((v/255)**2.2),4) for v in c]+[1.]
        mt.append(d);T_=[]
        for k in (0,1): T_.append(dict(POSITION=put(m_.D[:,k].astype('<f4'),'VEC3',5126,34962,True),NORMAL=put((szew(m_,m_.P+m_.D[:,k])-n0).astype('<f4'),'VEC3',5126,34962,True)))
        pr.append(dict(attributes=dict(POSITION=put(m_.P.astype('<f4'),'VEC3',5126,34962,True),NORMAL=put(n0.astype('<f4'),'VEC3',5126,34962),TEXCOORD_0=put(m_.uv.astype('<f4'),'VEC2',5126,34962),JOINTS_0=put(o.astype('<u2'),'VEC4',5123,34962),WEIGHTS_0=put(w.astype('<f4'),'VEC4',5126,34962)),indices=put(m_.F.astype('<u4').ravel(),'SCALAR',5125,34963),material=len(mt)-1,targets=T_))
    JJ['meshes']=[dict(name='SB4Life_'+NAZWA,primitives=pr,weights=[0,0],extras=dict(targetNames=['Gruby','Brzuch']))];JJ.update(materials=mt,textures=tx,images=im,samplers=[dict(wrapS=33071,wrapT=33071,magFilter=9729,minFilter=9987)],accessors=ac,bufferViews=bv);m0=np.array(JJ['nodes'][0]['matrix']);k=m0[0];s=.01*wzrost/176.5;JJ['nodes'][0]['matrix']=[float(v/k*s) if i<12 else float(v) for i,v in enumerate(m0)];JJ['asset']['extras']['changes']='Nowa głowa, włosy, ubranie i suwaki dla SB4Life'
    while len(D)%4: D.append(0)
    JJ['buffers']=[dict(byteLength=len(D))];js=json.dumps(JJ,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(fn,'wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(D))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(D))+b'BIN\0'+bytes(D));print(fn,'trojkaty',tr,'MB',round(len(D)/1e6,1))
if __name__=='__main__': zapisz('/home/claude/post/sordyl.glb',185)
