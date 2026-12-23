import sys,inspect;sys.path.insert(0,'/home/claude/post')
import akt
from akt import *
import kam
from kam import wlos,zbior,rurka,tex_w
import akt as KX
from PIL import ImageDraw,ImageFont
rng=np.random.default_rng(180)
B0=U+.04*DG+0*DB;KX.B0=B0;bx_,by_,bz_=B0.T;base=M(B0,WD,np.stack([DG,DB],1),FU);ln=lambda d,w=.16:np.exp(-(d/w)**2)
def radial(m_,of,lim):
    X,Y,Z_=m_.P.T;nn=m_.N();rd=np.c_[X,0*X,(Z_+1.5)*1.15];rd/=np.linalg.norm(rd,axis=1,keepdims=True)+1e-9;q_=lim[:,None];nn=nn*(1-q_)+rd*q_;nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;m_.P=m_.P+nn*of[:,None]
# ---------- biały t-shirt (widać go w rozpięciu)
ts=base.cut(by_-112);ts=ts.cut(17-abs(ts.P[:,0]));ts=ts.cut(151-ts.P[:,1]);ts=ts.cut(np.maximum(146.2-ts.P[:,1],np.hypot(ts.P[:,0],ts.P[:,2]+3)-8.0));ts=ts.cut(ts.P[:,2]+3);ts=ts.sub();ts.gladz(2);ts.P=ts.P+ts.N()*(.75+.12*szum(ts.P,.5,5))[:,None];ts.brzegi(10);ts.grubosc(.35)
# ---------- bluza na zamek, rozpięta u góry
YZ=127.5;wyc=lambda X,Y:np.interp(Y,[YZ,134,141,147,151],[0,2.9,5.6,8.4,9.6])
h=base.cut(by_-88.4);h=h.cut(70.5-abs(h.P[:,0]));h=h.cut(151-h.P[:,1]);h=h.cut(np.maximum(146.8-h.P[:,1],np.hypot(h.P[:,0],h.P[:,2]+3)-8.6));h=h.sub();X,Y,Z_=h.P.T;h=h.cut(np.where((Z_>0)&(Y>YZ),abs(X)-wyc(X,Y),np.where(Z_>0,np.hypot(X*.9,YZ-Y)+.02,9)));h.gladz(2);X,Y,Z_=h.P.T;ax=abs(X);arm=S(19,27,ax)*(Y>122);tor=1-arm
th=np.arctan2(X/21.0,(Z_+1.5)/14.2);cel=1/(abs(np.sin(th)/20.0)**2.8+abs(np.cos(th)/13.0)**2.8+1e-9)**.357;th_=np.arctan2(X,Z_+1.5);cel=1/(abs(np.sin(th_)/20.0)**2.8+abs(np.cos(th_)/13.0)**2.8)**.357
luz=np.clip(cel-np.hypot(X,Z_+1.5),0,12)*(1-S(123,137,Y))*(1-.10*(1-S(90,94.5,Y)))
of=1.9+tor*(1.7*S(4,11,Z_)*(1-S(94,112,Y))+luz+.8*(Y>96)+.5*S(120,138,Y)*(ax>9))+arm*(2.5*S(19,26,ax)*(1-S(65.3,67.3,ax))+1.0*G(ax,59,6)-1.2*G(ax,20,7)*S(136,143,Y))
fo=tor*(.40*np.sin(Y*.72+X*.16+1.4*np.sin(X*.27))*G(Y,101,8)+.28*szum(h.P,.45,13)+.26*np.sin(Y*.5+ax*.6)*G(ax,15,5)*G(Y,120,10))+arm*(.32*np.sin(ax*1.15+Z_*.5+.8*np.sin(Y*1.1))*G(ax,60,6)+.26*np.sin(ax*.85+Y*.8)*G(ax,46,5)+.12*np.sin(ax*.75+Y*.8)*G(ax,25,6));pk=((ax>1.2)&(ax<14.5)&(Z_>0)&(Y>94.5)&(Y<111)&(ax<14.5-(np.clip(Y-101,0,20))*.45))*.55
radial(h,of+(fo*(1-S(66.5,67.5,ax)*arm)+pk)*S(93,95.5,Y),tor*(1-S(114,134,Y)));h.gladz(2,.4);X,Y,Z_=h.P.T;ax=abs(X);h.P[:,1]=Y-(2.6*S(10,20,ax)*(1-S(30,44,ax))*S(128,143,Y));
import scipy.sparse as sp
E=np.vstack([h.F[:,[0,1]],h.F[:,[1,2]],h.F[:,[2,0]]]);E=np.vstack([E,E[:,::-1]]);_,kl=np.unique(np.round(h.P,3),axis=0,return_inverse=True);kl=kl.ravel();nk=kl.max()+1;Q_=sp.csr_matrix((np.ones(len(kl)),(kl,np.arange(len(kl)))),(nk,len(kl)));Q_=sp.diags(1/np.asarray(Q_.sum(1)).ravel())@Q_;A_k=sp.csr_matrix((np.ones(len(E)),(kl[E[:,0]],kl[E[:,1]])),(nk,nk));A_k.data[:]=1;A_k=sp.diags(1/np.maximum(np.asarray(A_k.sum(1)).ravel(),1))@A_k
Wk=Q_@h.W;Pk=Q_@h.P;ak=abs(Pk[:,0]);mk=(S(6,15,ak)*(1-S(34,46,ak))*S(112,124,Pk[:,1]))[:,None]
for _ in range(60): Wk=Wk*(1-mk)+mk*(.4*Wk+.6*(A_k@Wk))

for s_ in ('LeftUpLeg','RightUpLeg'): d_=Wk[:,jn(s_)]*.45*(abs(Pk[:,0])<30);Wk[:,jn(s_)]-=d_;Wk[:,jn('Hips')]+=d_
mt_=((ak<24)*(1-S(118,130,Pk[:,1])))[:,None]
for _ in range(25): Wk=Wk*(1-mt_)+mt_*(.4*Wk+.6*(A_k@Wk))
def wagi(P,k=14):
    d=((P[:,None]-Pk[None])**2).sum(2);i=np.argsort(d,1)[:,:k];w=1/(np.take_along_axis(d,i,1)+.6);w/=w.sum(1,keepdims=True);q=(Wk[i]*w[...,None]).sum(1);return q/q.sum(1,keepdims=True)
h.W=Wk[kl];h.W/=h.W.sum(1,keepdims=True)
h.brzegi(12);HB=h.P.copy();h.grubosc(.75);h.przodtyl((-76,76,84,154))
# ---------- zamek: zapięty środek i dwa rozpięte brzegi
def przod(x_,y_,k): i=np.argsort((HB[:,0]-x_)**2+(HB[:,1]-y_)**2+(HB[:,2]<0)*1e4)[:5];return HB[i,2].max()+k
zam=[];yy=np.linspace(YZ+.3,89.0,40);C=np.array([[0,v,przod(0,v,.18)] for v in yy]);C[1:-1,2]=.5*C[1:-1,2]+.25*(C[2:,2]+C[:-2,2]);C[1:-1,2]=.5*C[1:-1,2]+.25*(C[2:,2]+C[:-2,2])
def tasma(C,w,g):
    """płaska taśma wzdłuż krzywej, w poprzek osi x"""
    P=[];n_=len(C)
    for c in C: P+=[c+[-w,0,-.15],c+[-w,0,g],c+[w,0,g],c+[w,0,-.15]]
    F_=[]
    for i in range(n_-1):
        for q in range(3): a,b=i*4+q,i*4+q+1;F_+=[[a,a+4,b+4],[a,b+4,b]]
    return np.array(P),np.array(F_)
for w,g,L_ in ((.62,.22,0),(.26,.42,1)):
    P,F_=tasma(C,w,g);m_=one(P,F_,'Spine1',None,None,KX.blisko(P));c=np.cross(P[F_[:,1]]-P[F_[:,0]],P[F_[:,2]]-P[F_[:,0]])[:,2].sum()
    if c<0: m_.F=m_.F[:,::-1]
    m_.W=wagi(P);zam.append((L_,m_))
brz=[]
for s in (-1,1):
    yy=np.linspace(YZ+.2,146.5,24);Q=np.array([[s*(wyc(0,v)+.75),v,0] for v in yy])
    for c in Q: c[2]=przod(c[0],c[1],.12)
    for _ in range(3): Q[1:-1]=.5*Q[1:-1]+.25*(Q[2:]+Q[:-2])
    for r_,L_,dx in ((.42,0,0),(.20,1,-.30)):
        P,F_,_=rurka(Q+[s*dx,0,.22*L_],r_,6);m_=one(P,F_,'Spine2',None,None,KX.blisko(P));m_.W=wagi(P);zam.append((L_,m_))
P,F_,_=rurka([[0,YZ+.2,C[0,2]+.5],[0,YZ-.9,C[1,2]+.62],[0,YZ-2.6,C[3,2]+.55]],.28,6);zam.append((1,one(P,F_,'Spine1',None,None,KX.blisko(P))));zam[-1][1].W=wagi(P)
# ---------- kaptur: szeroko rozłożony, otwarty z przodu
def kolnierz():
    k1,k2=70,20;o=[];A=np.linspace(.50,2*np.pi-.50,k1)
    for a in A:
        b=.5-.5*np.cos(a);e=min(1,(min(a-.5,2*np.pi-.5-a)/.75+.22));c=np.array([10.6*np.sin(a)*(1-.05*b),146.4+4.6*np.sin(a)**2*(1-.3*b)+2.4*b-4.4*(1-b)**3,-4.4+np.cos(a)*(11.5 if np.cos(a)>0 else 8.8)]);u=np.array([np.sin(a),0,np.cos(a)]);rr=(1.5+1.7*b+.6*np.sin(a)**2)*e**.6;rh=(2.7+1.5*b+1.3*np.sin(a)**2)*e**.6
        for t in np.linspace(0,2*np.pi,k2,endpoint=False): q=1+.08*np.sin(3*t+5*a)+.05*np.sin(8*a+t);o.append(c+u*np.cos(t)*rr*q+np.array([0,1,0])*np.sin(t)*rh*q+u*(.7+.6*b)*np.sin(t)*e)
    F_=[]
    for i in range(k1-1):
        for v in range(k2): F_+=[[i*k2+v,(i+1)*k2+v,(i+1)*k2+(v+1)%k2],[i*k2+v,(i+1)*k2+(v+1)%k2,i*k2+(v+1)%k2]]
    P=np.array(o);n0=len(P);P=np.vstack([P,P[:k2].mean(0),P[-k2:].mean(0)])
    for v in range(k2): F_+=[[n0,v,(v+1)%k2],[n0+1,(k1-1)*k2+(v+1)%k2,(k1-1)*k2+v]]
    F_=np.array(F_);m1=one(P,F_,'',None,{'Spine2':.82,'Neck':.18},KX.blisko(P));f=F_[len(F_)//2];T=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]);i=f[0]//k2
    if T@(P[f].mean(0)-P[i*k2:i*k2+k2].mean(0))<0: m1.F=m1.F[:,::-1]
    return m1
kap=[kolnierz(),KX.kaptur()[1]];kap[1].P=kap[1].P*[1.12,1,1]+[0,1.2,-3.0]
# ---------- dresy
j=base.cut(97.5-by_);j=j.cut(j.P[:,1]-11.5);j=j.sub();j.gladz(2);X,Y,Z_=j.P.T;s_=np.sign(X);lx=X-s_*(8+4*np.clip((98-Y)/88,0,1));inn=np.clip(-lx*s_/8,0,1)
of=.6+(1.25*(1-S(78,92,Y))+.5*G(Y,52,9))*S(14.5,17,Y)+1.3*G(Y,18,3);fo=.42*np.sin(Y*1.05+lx*.5+.8*np.sin(lx*.6))*G(Y,21,6)+.34*np.sin(Y*.9+lx*.7+1)*G(Y,54,7)+.3*np.cos(np.arctan2(lx,Z_+2)*5+s_)*G(Y,70,14)+.24*szum(j.P,.45,19)
j.P=j.P+j.N()*((of+fo*S(14.5,16.5,Y))*(1-.55*inn*S(60,80,Y)))[:,None];j.grubosc(.6);j.przodtyl((-28,28,6,100))
# ---------- białe buty, skarpety
sk=base.cut(15.5-by_);sk=sk.cut(sk.P[:,1]-6);sk=sk.sub();sk.P=sk.P+sk.N()*.45;f=base.cut(10.2-by_);bu=f.cut(f.P[:,1]-1.9);po=f.cut(2.1-f.P[:,1]);bu=bu.sub();X,Y,Z_=bu.P.T;bu.P=bu.P+bu.N()*(1.0+.55*G(Y,3,2)+.45*S(6,11,Z_)+.35*G(Y,10,1))[:,None];bu.grubosc(.6);bu.P[:,1]=np.maximum(bu.P[:,1],1.95);q=po.N();q[:,1]=0;q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9;po.P=po.P+q*1.95;po.P[:,1]=np.where(po.P[:,1]<1,-1.1,2.15);ranta(po,q)
g_=lambda m_:-7.0-m_.P[:,2]+.3*(m_.P[:,1]-5);pan=bu.cut(g_(bu));bia=bu.cut(-g_(bu));rece=base.cut(abs(bx_)-66)
# ---------- głowa
KY=kam.KY;KW=np.array([6.5,6.1,5.9,5.85,6.0,6.35,6.95,7.4,7.4,7.3,7.3,7.25,6.55,4.85,2.6,.02]);KF=np.array([1.6,2.3,3.2,5.4,8.0,8.95,9.0,8.7,8.4,8.2,8.8,8.6,7.3,5.0,2.3,-1.7]);KB=np.array([-10.8,-10.3,-10.0,-9.9,-10,-10.1,-10.5,-11.0,-11.5,-11.8,-11.8,-11.5,-10.3,-8.1,-5,-1.75]);KX.fW,KX.fF,KX.fB=PI(KY,KW),PI(KY,KF),PI(KY,KB)
def rzezba(x,y):
    a=abs(x);g=lambda v,m,s:np.exp(-((v-m)/s)**2/2);t=np.clip((165.6-y)/5.4,0,1)
    o=-1.05*g(a,3.1,1.3)*g(y,164.6,1.05)-.35*g(a,1.6,.6)*g(y,165.0,1.0)+.60*g(a,3.2,1.05)*g(y,164.45,.6)+.20*g(a,3.2,1.4)*g(y,165.2,.24)+.12*g(a,3.2,1.2)*g(y,163.2,.3)
    o=o+.72*g(a,3.0,2.3)*g(y,166.45,.7)-.12*g(a,0,.7)*g(y,166.5,.8)
    o=o+(.62+1.95*t**1.1)*(1-S(165.4,167.1,y))*S(158.9,160.0,y)*np.exp(-(a/(.82+.66*t))**2/1.6)+1.10*g(a,1.62,.5)*g(y,160.2,.6)+.50*g(a,0,1.0)*g(y,160.6,.7)
    o=o+.45*g(a,4.7,1.4)*g(y,161.9,1.3)-.20*g(a-2.1-(160.0-y)*.42,0,.3)*S(157.2,158,y)*(1-S(159.6,160.6,y))
    o=o+.50*g(a,0,2.0)*g(y,158.15,.34)+.72*g(a,0,1.75)*g(y,156.95,.46)-.46*g(a,0,2.2)*g(y-.02*a**2,157.6,.16)-.28*g(a,2.55,.45)*g(y,157.6,.45)-.42*g(a,0,1.8)*g(y,155.85,.42)+.50*g(a,0,1.9)*g(y,154.3,.9);return o
KX.rzezba=rzezba;YY_=kam.YY_;AA,Yg=np.meshgrid(A_,YY_);gx,gz=glowa(AA,Yg);HP=np.c_[gx.ravel(),Yg.ravel(),gz.ravel()];gl=one(HP,kam.HF,'Head',np.c_[(AA.ravel()/np.pi+1)/2,1-(Yg.ravel()-145)/31.5]);ne=1-S(148.5,153,HP[:,1]);gl.W[:]=0;gl.W[:,jn('Head')]=1-ne;gl.W[:,jn('Neck')]=ne;gl.D=KX.blisko(HP)*(.5*(1-S(156,162,HP[:,1])))[:,None,None];spojne(gl,np.array([0,163,-1.7]))
# ---------- włosy: maszynka, cieniowane boki
def linia(a): a=abs(a);return np.interp(a,[0,.4,.75,.95,1.06,1.2,1.42,1.75,2.1,2.6,np.pi],[170.5,170.5,170.3,169.7,167.6,165.4,163.6,164.6,160.8,158.2,157.8])
KX.linia=linia
def gest(a,y):
    """0 przy skórze po bokach i z tyłu, 1 na górze"""
    a=abs(a);bok=S(.85,1.15,a);return (1-bok)*S(-.15,.55,y-linia(a))+bok*S(0,1,(y-linia(a))/(171.0-linia(a)))**1.15
AG,TG=np.meshgrid(np.linspace(-np.pi,np.pi,97),np.linspace(0,1,26));y_0=np.interp(abs(AG),[0,.8,1.0,1.3,np.pi],[170.35,170.2,169.0,167.2,166.8]);yy=y_0+(176.45-y_0)*TG**.85;cx,cz=glowa(AG,yy);nr=np.c_[cx.ravel(),(yy.ravel()-165),cz.ravel()+1.7];nr/=np.linalg.norm(nr,axis=1,keepdims=True);P=np.c_[cx.ravel(),yy.ravel(),cz.ravel()];P=P+nr*(-.16+.34*gest(AG,yy).ravel()*S(0,2.2,(yy-y_0).ravel()))[:,None];i=np.array([a*97+b for a in range(25) for b in range(96)]);cap=one(P,np.r_[np.c_[i,i+1,i+98],np.c_[i,i+98,i+97]],'Head',np.c_[np.full(len(P),.3),np.full(len(P),.25)]);spojne(cap,np.array([0,166,-1.7]))
wl=[]
while len(wl)<4200:
    v=rng.normal(0,1,3);v/=np.linalg.norm(v);a=np.arctan2(v[0],v[2]);y0=165.2+11.2*v[1]
    if y0<linia(a)+.05 or y0>176.4: continue
    k=float(gest(np.array(a),np.array(y0)))
    if rng.random()>.25+k: continue
    x0,z0=glowa(np.array(a),np.array(y0));n_=np.array([float(x0),(y0-165.5)*1.1,float(z0)+1.7]);n_/=np.linalg.norm(n_);gr=float(S(168.2,171.2,y0));p0=np.array([float(x0),y0,float(z0)])+n_*(.0+.30*k*gr);d=n_+np.array([0,.1,.35])+rng.normal(0,.22,3);d/=np.linalg.norm(d);L_=(.10+.42*k)*rng.uniform(.8,1.2);t=np.linspace(0,1,3)[:,None];wl.append(wlos(p0+d*L_*t,.04+.03*k))
wlosy=zbior(wl)
# ---------- wąs, brwi, zarost
bl=[]
def na(x_,y_,k=0.):
    aa=np.linspace(0,1.45,220)*np.sign(x_ if x_ else 1);gx_,gz_=glowa(aa,np.full(220,y_));i=np.argmin(abs(gx_-x_));return np.array([gx_[i],y_,gz_[i]+k])
for _ in range(640):
    s=rng.choice([-1,1]);u=rng.uniform(0,1)**.9;xx=.12+3.35*u;top=159.42-.16*xx-.055*xx**2.0;sz_=.62*(1-.25*u)*(1-.55*np.exp(-(xx/.35)**2));y0=top-rng.uniform(0,sz_);p=na(s*xx,y0,.05);d=np.array([s*(.45+.35*u),-.85-.30*u,.22])+rng.normal(0,.16,3);d/=np.linalg.norm(d);L_=rng.uniform(.55,.95)*(1+.35*u);t=np.linspace(0,1,5)[:,None];C=p+d*L_*t;C[:,2]+=.16*np.sin(t[:,0]*np.pi*.8)
    for q in range(5): C[q,2]=max(C[q,2],na(C[q,0],C[q,1])[2]+.05)
    bl.append(wlos(C,rng.uniform(.06,.10)))
for _ in range(420):
    s=rng.choice([-1,1]);u=rng.uniform(0,1);xx=1.35+4.3*u;hw=.40*np.clip(1-((u-.42)/.72)**2,0,1)**.6;y0=166.15+.50*np.sin(u*2.2)-.22*u+rng.uniform(-hw,hw);p=na(s*xx,y0,.02);d=np.array([s*1.0,.42-.85*u,.25])+rng.normal(0,.2,3);d/=np.linalg.norm(d);t=np.linspace(0,1,4)[:,None];bl.append(wlos(p+d*rng.uniform(.4,.75)*t,rng.uniform(.035,.055)))
for _ in range(620):
    a=rng.normal(0,.36) if rng.random()<.75 else rng.uniform(-1.3,1.3)
    y0=rng.uniform(151.8,155.6-.1*abs(a));x0,z0=glowa(np.array(a),np.array(y0));o_=np.array([np.sin(a),0,np.cos(a)]);d=np.array([0,-1,0])+o_*.6+rng.normal(0,.25,3);d/=np.linalg.norm(d);t=np.linspace(0,1,3)[:,None];bl.append(wlos(np.array([float(x0),y0,float(z0)])+o_*.01+d*rng.uniform(.16,.34)*t,rng.uniform(.03,.05)))
for _ in range(34): xx=rng.uniform(-.7,.7);p=na(xx,155.95+rng.uniform(-.2,.15),.02);d=np.array([0,-1,.4])+rng.normal(0,.2,3);d/=np.linalg.norm(d);t=np.linspace(0,1,3)[:,None];bl.append(wlos(p+d*rng.uniform(.3,.5)*t,.045))
zar=zbior(bl)
# ---------- okulary: prostokątne ciemne szkła, złote druty
def plyta(P_,g):
    """wypukły kształt o grubości g"""
    import trimesh;m=trimesh.convex.convex_hull(np.vstack([P_,P_-[0,0,g]]));return np.array(m.vertices),np.array(m.faces)
OK_S,OK_D=[],[]
zf=9.75
for s in (-1,1):
    R_=[]
    for q in np.linspace(0,2*np.pi,40,endpoint=False): c_,s__=np.cos(q),np.sin(q);ex,ey=2.45*np.sign(c_)*abs(c_)**.42,1.36*np.sign(s__)*abs(s__)**.46;x_=s*3.35+ex;R_.append([x_,164.25+ey+.05*ex*s,zf-.052*x_**2])
    R_=np.array(R_);P,F_=plyta(R_,.10);OK_S.append(one(P,F_,'Head'));P,F_,_=rurka(np.vstack([R_,R_[:2]]),.085,6);OK_D.append(one(P,F_,'Head'))
    h1=np.array([s*5.8,165.05,zf-1.75]);Z2=[h1,[s*6.9,165.1,zf-2.3],[s*7.55,165.05,5.2],[s*7.75,164.9,1.5],[s*7.75,164.5,-2.4],[s*7.55,163.2,-4.2]];P,F_,_=rurka(np.array(Z2,float),[.12,.15,.13,.12,.14,.12],6);OK_D.append(one(P,F_,'Head'))
    P,F_,_=rurka([[s*1.02,164.2,zf-.1],[s*.95,163.6,zf-.5],[s*1.25,163.2,zf-1.0]],.07,5);OK_D.append(one(P,F_,'Head'))
P,F_,_=rurka([[-.95,164.85,zf-.05],[-.4,165.2,zf+.12],[.4,165.2,zf+.12],[.95,164.85,zf-.05]],.10,6);OK_D.append(one(P,F_,'Head'))
# ---------- tekstury
src=inspect.getsource(kam.tex_glowa)
def z(a,b):
    global src;assert a in src,a[:60];src=src.replace(a,b)
z("(224,170,150.)","(219,170,150.)");z("(206,112,102)","(204,124,114)");z(".58*g(ax,4.8,1.9)*g(Y,161.6,1.7)+.42*g(ax,0,1.4)*g(Y,160.9,.9)",".30*g(ax,4.4,1.9)*g(Y,161.4,1.8)+.36*g(ax,0,1.3)*g(Y,161.2,1.4)")
z("bg=gora(A)-Y;T=mix(T,c_,np.clip(S(-.7,.5,bg)*S(150.6,152,Y)*(abs(A)<1.75)*(.72+.28*(sz(R,R,1.,5)>-.2)),0,1))","kr_=sz(R,R,1.,5);T=mix(T,(122,98,86),np.clip((1-S(155.2,158.8,Y+.9*np.clip(.9-abs(A),0,1)))*S(150.4,152.6,Y)*(abs(A)<1.5)*(.16+.36*(kr_>.35))*(1-.6*fr*np.exp(-(ax/2.4)**2)*(Y>155.6)),0,1))")
z("fr*np.clip(np.maximum(ws,pd),0,1)*.8","fr*np.clip(1.15-abs(Y-(159.0-.16*ax-.06*ax**2))/.62,0,1)*(ax>.12)*(ax<3.3)*.72");z("c_=(112,74,54)","c_=(62,46,40)")
z("(66,82,96)","(46,38,36)");z("(126,152,168)","(84,70,62)");z("(104,76,56)","(66,50,43)");z("hw_=.44*","hw_=.56*")
z("ug=157.5+.045*ax**2;top=158.25+.06*g(ax,.6,.4)-.10*g(ax,0,.2)+.0*ax-.05*ax**2+.045*ax**2;dol=156.5+.105*ax**2.2","ug=157.6+.02*ax**2;top=158.38+.12*g(ax,.55,.35)-.12*g(ax,0,.2)-.075*ax**2;dol=156.42+.125*ax**2.2");z("(ax<2.95)","(ax<2.65)");z("(1-S(2.5,2.9,ax))","(1-S(2.1,2.6,ax))");z("(196,112,108)","(196,116,114)")
z("T=mix(T,(98,74,56),np.clip(fd*(.50+.38*(sz(R,R,1.1,11)>0))+S(-.5,.4,Y-L_)*.95,0,1))","gs_=gest(A,Y);T=mix(T,(52,42,38),np.clip(gs_*(.80+.20*(sz(R,R,1.1,11)>0))+S(0,.12,gs_)*.18*(sz(R,R,1.1,17)>.2),0,1))")
z("for mx,my in ((4.6,162.6),(-5.2,160.2),(3.9,159.6),(-4.4,168.2)): T=mix(T,(120,72,60),fr*(1-S(.07,.13,np.hypot(X-mx,Y-my))))","for mx,my in ((3.4,155.7),(2.7,155.4)): T=mix(T,(130,84,72),fr*(1-S(.06,.12,np.hypot(X-mx,Y-my))))")
exec(src)
def tex_bluza():
    X,Y=pole((-76,76,84,154),(2048,1024));ax=abs(X);o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(176,179,184.));r=np.random.default_rng(90+t);n=r.normal(0,1,(1024,2048)).astype(np.float32);mel=cv2.GaussianBlur(n,(0,0),sigmaX=5,sigmaY=.8);mel/=mel.std();f1,f2=sz(2048,1024,40,70+t),sz(2048,1024,9,72+t);T*=(1+.045*mel+.018*f1+.012*f2)[...,None];T*=(1-.10*np.clip(np.sin(Y*.72+X*.16+1.4*np.sin(X*.27)),0,1)*G(Y,101,8)*(ax<24)-.12*np.clip(np.sin(ax*1.15+.8*np.sin(Y*1.1)),0,1)*G(ax,60,6)*(Y>122))[...,None];cs=(130,133,139)
        T=mix(T,cs,np.clip(ln(ax-27-.06*(Y-140),.2)*(Y>118)*.8+ln(Y-93.8)*.9*(ax<30)+ln(ax-67)*.9*(Y>120),0,1));T*=(1-.06*(Y<93.8)*(np.sin(X*9)>0))[...,None];T*=(1-.06*(ax>67)*(Y>120)*(np.sin(Y*9)>0))[...,None]
        if t==0:
            kr=ax-(14.5-np.clip(Y-101,0,20)*.45);T=mix(T,cs,np.clip(ln(kr,.2)*((Y>94.5)&(Y<111))+ln(Y-111,.2)*(ax<10)*(ax>1),0,1)*.95);T=mix(T,(160,163,168),.4*np.exp(-np.clip(kr,0,9)/.8)*(kr>0)*((Y>94.5)&(Y<111)))
            b=Image.new('L',(420,180),0);D_=ImageDraw.Draw(b);ft=lambda q:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',q);D_.text((210,62),'SB LIFE',fill=255,font=ft(84),anchor='mm');D_.text((210,138),'STARE BIELSKO',fill=255,font=ft(46),anchor='mm');b=np.asarray(b.resize((112,48)))/255.
            for x_,y_ in ((11.5,134.5),): cx_,cy_=int((x_+76)/152*2048),int((154-y_)/70*1024);T[cy_-24:cy_+24,cx_-56:cx_+56]=mix(T[cy_-24:cy_+24,cx_-56:cx_+56],(34,38,54),b*.95)
        o.append(T)
    return img(np.hstack(o))
def tex_spodnie():
    X,Y=pole((-28,28,6,100),(1024,1536));ax=abs(X);o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(50,52,57.));c_=8.5+3.2*np.clip((98-Y)/88,0,1);T*=(1+.05*sz(1024,1536,30,80+t)+.03*sz(1024,1536,7,82+t)+.04*sz(1024,1536,.8,84+t))[...,None];T*=(1-.18*np.clip(np.sin(Y*1.05+(ax-c_)*.5),0,1)*G(Y,21,6)-.12*np.clip(np.sin(Y*.9+(ax-c_)*.7+1),0,1)*G(Y,54,7))[...,None];T=mix(T,(26,27,31),np.clip(ln(X,.16)*(Y>84)+ln(Y-14.4,.2)+ln(np.where(t==0,ax-15.5+(Y-82)*.25,9),.2)*(Y>80)*(Y<94),0,1)*.8);o.append(T)
    return img(np.hstack(o))
def wieksza(m_,k=1.045):
    c=np.array([0,150.,-3.5]);w=S(148.5,155,m_.P[:,1])[:,None];m_.P=m_.P+(m_.P-c)*(k-1)*w;return m_
def ucho_(s): m_=ucho(s);m_.P[:,0]+=s*.50;return m_
for m_ in [gl,cap,wlosy,zar]+OK_S+OK_D: wieksza(m_)
US=[wieksza(ucho_(s)) for s in (1,-1)]
BEZ='bez' in sys.argv
KX.NAZWA='Pepula';KX.KAW=[('Glowa',[gl]+US,tex_glowa(),None),('Bluza',[h],tex_bluza(),None),('Kaptur',kap,None,(172,175,180)),('Tshirt',[ts],None,(238,238,240)),('Zamek_tasma',[m for l,m in zam if l==0],None,(150,152,157)),('Lancuch',[m for l,m in zam if l==1],None,(170,164,150)),('Spodnie',[j],tex_spodnie(),None),('Skarpety',[sk],None,(226,227,230)),('Buty',[bia],None,(228,229,231)),('Buty_panele',[pan],None,(150,154,160)),('Podeszwa',[po],None,(240,239,235)),('Skora',[rece],None,(218,168,148)),('Wlosy',[cap,wlosy],tex_w((36,30,28),(26,21,19),(16,12,10)),None),('Zarost',[zar],tex_w((44,34,30),(34,26,22),(14,10,9)),None)]
if not BEZ: KX.KAW+=[('Okulary_szkla',OK_S,None,(20,22,27)),('Okulary_druty',OK_D,None,(196,172,120))]
if __name__=='__main__': KX.zapisz('/home/claude/post/pepula.glb',180)
