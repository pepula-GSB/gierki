import sys,inspect;sys.path.insert(0,'/home/claude/post')
import akt
from akt import *
import kam
from kam import wlos,zbior,rurka,tex_w
import akt as KX
from PIL import ImageDraw,ImageFont
rng=np.random.default_rng(1851)
STROJ=[a for a in sys.argv if a in 'ABC'][0] if any(a in 'ABC' for a in sys.argv) else 'A'
DL=dict(A=43.5,B=69.0,C=68.0)[STROJ]
B0=U+0*DG+0*DB;KX.B0=B0;bx_,by_,bz_=B0.T;base=M(B0,WD,np.stack([DG,DB],1),FU);ln=lambda d,w=.16:np.exp(-(d/w)**2)
def radial(m_,of,lim):
    X,Y,Z_=m_.P.T;nn=m_.N();rd=np.c_[X,0*X,(Z_+1.5)*1.15];rd/=np.linalg.norm(rd,axis=1,keepdims=True)+1e-9;q_=lim[:,None];nn=nn*(1-q_)+rd*q_;nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;m_.P=m_.P+nn*of[:,None]
# ---------- biały t-shirt (widać go w rozpięciu)
ts=base.cut(by_-(91.5 if STROJ=='C' else 112));ts=ts.cut(17-abs(ts.P[:,0]));ts=ts.cut(151-ts.P[:,1]);ts=ts.cut(np.maximum(146.2-ts.P[:,1],np.hypot(ts.P[:,0],ts.P[:,2]+3)-8.0));ts=ts.cut(ts.P[:,2]+3);ts=ts.sub();ts.gladz(2);ts.P=ts.P+ts.N()*(.75+.12*szum(ts.P,.5,5))[:,None];ts.brzegi(10);ts.grubosc(.35)
# ---------- bluza na zamek, rozpięta u góry
YZ=dict(A=999,B=137.0,C=20)[STROJ];wyc=(lambda X,Y:np.interp(Y,[137,141,147,151],[0,1.6,4.4,5.5])) if STROJ!='C' else (lambda X,Y:np.interp(Y,[86,100,120,136,147,151],[6.2,4.6,3.6,4.2,7.6,8.6]))
h=base.cut(by_-dict(A=90.6,B=91.5,C=86.5)[STROJ]);h=h.cut(DL-abs(h.P[:,0]));h=h.cut(151-h.P[:,1]);h=h.cut(np.maximum(146.8-h.P[:,1],np.hypot(h.P[:,0],h.P[:,2]+3)-dict(A=7.9,B=8.2,C=8.4)[STROJ]));h=h.sub();X,Y,Z_=h.P.T;h=h if STROJ=='A' else h.cut(np.where((Z_>0)&(Y>YZ),abs(X)-wyc(X,Y),np.where(Z_>0,np.hypot(X*.9,YZ-Y)+.02,9)));h.gladz(2);X,Y,Z_=h.P.T;ax=abs(X);arm=S(19,27,ax)*(Y>122);tor=1-arm
th_=np.arctan2(X,Z_+1.5);RX,RZ=dict(A=(17.7,11.2),B=(18.0,12.0),C=(18.8,12.4))[STROJ];cel=1/(abs(np.sin(th_)/RX)**2.5+abs(np.cos(th_)/RZ)**2.5+1e-9)**.4
luz=np.clip(cel-np.hypot(X,Z_+1.5),0,9)*(1-S(120,138,Y))*(1-(.16*(1-S(91,97,Y)) if STROJ=='B' else 0))
if STROJ=='A': of=1.15+tor*(1.5*S(3,10,Z_)*(1-S(92,112,Y))+luz+.35*(Y>96))+arm*(.35+2.1*S(24,42,ax));fo=tor*(.30*np.sin((Y*.5+abs(X+3)*.35)+1.2*np.sin(X*.2))*G(Y,112,14)+.20*szum(h.P,.45,13)+.38*np.cos(np.arctan2(X,Z_+2)*8)*(1-S(90,103,Y)))+arm*.28*np.sin(ax*.5+Z_*.8+Y*.5)
if STROJ=='B': of=1.45+tor*(luz+.4*(Y>96))+arm*(.75*S(19,27,ax)*(1-S(64.4,66.2,ax))+.55*G(ax,60,5)-.5*(ax>66));fo=tor*(.26*np.sin(Y*.72+X*.16+1.4*np.sin(X*.27))*G(Y,100,7)+.20*szum(h.P,.45,13))+arm*(.24*np.sin(ax*1.15+Z_*.5+.8*np.sin(Y*1.1))*G(ax,59,5)+.22*np.sin(ax*.95+Y*.8)*G(ax,45,5))
if STROJ=='C': of=1.75+tor*(luz+.3*(Y>96))+arm*(.55*S(19,27,ax)+.2*S(52,66,ax));fo=tor*(.26*szum(h.P,.4,13)+.35*np.cos(np.arctan2(X,Z_+2)*7)*(1-S(88,104,Y)))+arm*(.24*np.sin(ax*1.0+Z_*.5+.8*np.sin(Y*1.1))*G(ax,58,6)+.24*np.sin(ax*.95+Y*.8)*G(ax,45,5))
pk=0*X
radial(h,of+(fo*(1-S(66.5,67.5,ax)*arm)+pk)*S(93,95.5,Y),tor*(1-S(114,134,Y)));h.gladz(2,.4);X,Y,Z_=h.P.T;ax=abs(X);h.P[:,1]=Y-(1.9*S(10,20,ax)*(1-S(30,44,ax))*S(128,143,Y));
import scipy.sparse as sp
E=np.vstack([h.F[:,[0,1]],h.F[:,[1,2]],h.F[:,[2,0]]]);E=np.vstack([E,E[:,::-1]]);_,kl=np.unique(np.round(h.P,3),axis=0,return_inverse=True);kl=kl.ravel();nk=kl.max()+1;Q_=sp.csr_matrix((np.ones(len(kl)),(kl,np.arange(len(kl)))),(nk,len(kl)));Q_=sp.diags(1/np.asarray(Q_.sum(1)).ravel())@Q_;A_k=sp.csr_matrix((np.ones(len(E)),(kl[E[:,0]],kl[E[:,1]])),(nk,nk));A_k.data[:]=1;A_k=sp.diags(1/np.maximum(np.asarray(A_k.sum(1)).ravel(),1))@A_k
Wk=Q_@h.W;Pk=Q_@h.P;ak=abs(Pk[:,0]);mk=(S(6,15,ak)*(1-S(34,46,ak))*S(112,124,Pk[:,1]))[:,None]
for _ in range(60): Wk=Wk*(1-mk)+mk*(.4*Wk+.6*(A_k@Wk))

for s_ in ('LeftUpLeg','RightUpLeg'): d_=Wk[:,jn(s_)]*(.15 if STROJ=='A' else .45)*(abs(Pk[:,0])<30);Wk[:,jn(s_)]-=d_;Wk[:,jn('Hips')]+=d_
mt_=((ak<24)*(1-S(118,130,Pk[:,1])))[:,None]
for _ in range(25): Wk=Wk*(1-mt_)+mt_*(.4*Wk+.6*(A_k@Wk))
def wagi(P,k=14):
    d=((P[:,None]-Pk[None])**2).sum(2);i=np.argsort(d,1)[:,:k];w=1/(np.take_along_axis(d,i,1)+.6);w/=w.sum(1,keepdims=True);q=(Wk[i]*w[...,None]).sum(1);return q/q.sum(1,keepdims=True)
h.W=Wk[kl];h.W/=h.W.sum(1,keepdims=True)
h.P[:,1]-=(4.6*(1-S(90.6,108,h.P[:,1])) if STROJ=='A' else 0);h.brzegi(12);HB=h.P.copy();h.grubosc(dict(A=.45,B=.6,C=.5)[STROJ]);h.przodtyl((-76,76,84,154))
# ---------- zamek: zapięty środek i dwa rozpięte brzegi
def przod(x_,y_,k): i=np.argsort((HB[:,0]-x_)**2+(HB[:,1]-y_)**2+(HB[:,2]<0)*1e4)[:5];return HB[i,2].max()+k
zam=[];yy=np.linspace(min(YZ,140)+.3,91.6,40);C=np.array([[0,v,przod(0,v,.18)] for v in yy]);C[1:-1,2]=.5*C[1:-1,2]+.25*(C[2:,2]+C[:-2,2]);C[1:-1,2]=.5*C[1:-1,2]+.25*(C[2:,2]+C[:-2,2])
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
def kolnierzyk(prof,a0,gap=0.,wn=.35):
    """kołnierz: przekrój (promień, wysokość) obwiedziony wokół szyi od a0 do 2pi-a0"""
    k1,k2=72,len(prof);o=[];A=np.linspace(a0,2*np.pi-a0,k1);prof=np.array(prof,float)
    for a in A:
        b=.5-.5*np.cos(a);f=.5+.5*np.cos(a)
        for r,y in prof: o.append([r*np.sin(a),y+1.0*np.sin(a)**2+1.3*b-gap*f**3,-3.4+np.cos(a)*r*(1.02 if np.cos(a)>0 else .86)])
    F_=[]
    for i in range(k1-1):
        for v in range(k2): F_+=[[i*k2+v,(i+1)*k2+v,(i+1)*k2+(v+1)%k2],[i*k2+v,(i+1)*k2+(v+1)%k2,i*k2+(v+1)%k2]]
    P=np.array(o)
    for e_,s_ in ((0,1),((k1-1)*k2,-1)):
        for v in range(1,k2-1): F_.append([e_,e_+v,e_+v+1][::s_])
    F_=np.array(F_);m1=one(P,F_,'',None,{'Spine2':1-wn,'Neck':wn},KX.blisko(P));f=F_[len(F_)//2];T=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]);i=f[0]//k2
    if T@(P[f].mean(0)-P[i*k2:i*k2+k2].mean(0))<0: m1.F=m1.F[:,::-1]
    return m1
def sciagacz():
    """ściągacz przy szyi: wałek od krawędzi koszulki do skóry"""
    q=(HB[:,1]>138)&(abs(HB[:,0])<14);e=h.brzeg();Q=HB[q];a=np.arctan2(Q[:,0],Q[:,2]+3.2);ob=np.linspace(0,2*np.pi,73)[:-1];E_=[]
    for t in ob:
        d=abs((a-t+np.pi)%(2*np.pi)-np.pi);i=np.where(d<.14)[0];r_=np.hypot(Q[i,0],Q[i,2]+3.2);E_.append(Q[i[np.argsort(r_)[:3]]].mean(0))
    E_=np.array(E_)
    for _ in range(8): E_=.5*E_+.25*(np.roll(E_,1,0)+np.roll(E_,-1,0))
    P=[];k2=8
    for c in E_:
        u=np.array([c[0],0,c[2]+3.2]);u/=np.linalg.norm(u)
        for r,y in ((.55,-.35),(.45,.35),(-.1,.85),(-1.1,1.25),(-2.2,1.25),(-2.5,.8),(-1.5,.35),(-.2,-.3)): P.append(c+u*r+[0,y,0])
    P=np.array(P);k1=len(E_);F_=[]
    for i in range(k1):
        for v in range(k2): a_,b_,c_,d_=i*k2+v,((i+1)%k1)*k2+v,((i+1)%k1)*k2+(v+1)%k2,i*k2+(v+1)%k2;F_+=[[a_,b_,c_],[a_,c_,d_]]
    F_=np.array(F_);m1=one(P,F_,'Spine2',None,None,KX.blisko(P));m1.W=wagi(P);f=F_[0];T=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]])
    if T@(P[f].mean(0)-P[:k2].mean(0))<0: m1.F=m1.F[:,::-1]
    return m1
if STROJ=='A': kap=[sciagacz()]
if STROJ=='B': kap=[kolnierzyk([(8.6,143.6),(8.5,147.2),(8.2,150.6),(8.6,150.9),(9.1,150.6),(9.5,147.4),(9.9,143.6)],.34,3.2)]
if STROJ=='C': kap=[kolnierzyk([(8.4,144.8),(8.2,149.2),(8.5,150.3),(9.2,150.3),(12.6,145.6),(12.5,145.0),(11.9,145.0),(9.6,147.6),(9.3,144.6)],.52,4.4)]
# ---------- dresy
j=base.cut(97.5-by_);j=j.cut(j.P[:,1]-4.5);j=j.sub();j.gladz(2);X,Y,Z_=j.P.T;s_=np.sign(X);lx=X-s_*(8+4*np.clip((98-Y)/88,0,1));inn=np.clip(-lx*s_/8,0,1)
of=.6+.85*(1-S(74,90,Y))+.05*(1-S(6,34,Y));fo=.42*np.sin(Y*1.05+lx*.5+.8*np.sin(lx*.6))*G(Y,21,6)+.34*np.sin(Y*.9+lx*.7+1)*G(Y,54,7)+.3*np.cos(np.arctan2(lx,Z_+2)*5+s_)*G(Y,70,14)+.24*szum(j.P,.45,19)
j.P=j.P+j.N()*((of+fo*S(5,8,Y)*.8)*(1-.55*inn*S(60,80,Y)))[:,None];j.grubosc(.6);j.przodtyl((-28,28,6,100))
# ---------- białe buty, skarpety
sk=base.cut(15.5-by_);sk=sk.cut(sk.P[:,1]-6);sk=sk.sub();sk.P=sk.P+sk.N()*.45;f=base.cut(10.2-by_);bu=f.cut(f.P[:,1]-1.9);po=f.cut(2.1-f.P[:,1]);bu=bu.sub();X,Y,Z_=bu.P.T;bu.P=bu.P+bu.N()*(1.0+.55*G(Y,3,2)+.45*S(6,11,Z_)+.35*G(Y,10,1))[:,None];bu.grubosc(.6);bu.P[:,1]=np.maximum(bu.P[:,1],1.95);q=po.N();q[:,1]=0;q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9;po.P=po.P+q*1.95;po.P[:,1]=np.where(po.P[:,1]<1,-1.1,2.15);ranta(po,q)
g_=lambda m_:-7.0-m_.P[:,2]+.3*(m_.P[:,1]-5);pan=bu.cut(g_(bu));bia=bu.cut(-g_(bu));rece=base.cut(abs(bx_)-(39.5 if STROJ=='A' else 65.5));_q=(rece.P[:,0]<-50)&(rece.P[:,0]>-64);print('przedramie y',rece.P[_q,1].min(),rece.P[_q,1].max(),'z',rece.P[_q,2].min(),rece.P[_q,2].max());TAT=(0,float((rece.P[_q,1].min()+rece.P[_q,1].max())/2+.3));rece.przodtyl((-92,92,118,164))
# ---------- głowa
KY=kam.KY;KW=np.array([7.0,6.15,5.55,5.3,5.35,5.6,6.2,6.75,6.95,7.0,7.15,7.2,6.6,4.95,2.7,.02]);KF=np.array([1.3,2.0,2.9,5.0,7.7,8.8,8.8,8.4,8.15,8.05,8.65,8.55,7.4,5.1,2.3,-1.7]);KB=np.array([-12.0,-10.8,-9.8,-9.4,-9.5,-9.7,-10.2,-10.8,-11.4,-11.8,-11.8,-11.4,-10.2,-8.1,-5,-1.75]);KX.fW,KX.fF,KX.fB=PI(KY,KW),PI(KY,KF),PI(KY,KB)
def rzezba(x,y):
    a=abs(x);g=lambda v,m,s:np.exp(-((v-m)/s)**2/2);t=np.clip((165.8-y)/5.7,0,1)
    o=-1.15*g(a,3.1,1.35)*g(y,164.65,1.05)-.40*g(a,1.6,.6)*g(y,165.0,1.0)+.62*g(a,3.15,1.05)*g(y,164.5,.6)+.22*g(a,3.2,1.4)*g(y,165.25,.24)+.12*g(a,3.2,1.2)*g(y,163.2,.3)
    o=o+.80*g(a,2.9,2.3)*g(y,166.3,.65)-.12*g(a,0,.7)*g(y,166.4,.8)
    o=o+(.66+2.05*t**1.1)*(1-S(165.5,167.2,y))*S(158.7,159.8,y)*np.exp(-(a/(.66+.52*t))**2/1.6)+1.0*g(a,1.42,.45)*g(y,159.95,.56)+.62*g(a,0,.9)*g(y,160.3,.7)
    o=o+.46*g(a,4.5,1.3)*g(y,162.1,1.2)-.42*g(a,4.5,1.2)*g(y,158.8,1.5)-.24*g(a-1.95-(160.0-y)*.42,0,.3)*S(157.2,158,y)*(1-S(159.6,160.6,y))
    o=o-.15*g(a,0,.25)*g(y,159.1,.5)+.42*g(a,0,1.85)*g(y,158.05,.32)+.58*g(a,0,1.6)*g(y,156.95,.44)-.46*g(a,0,2.2)*g(y-.015*a**2,157.6,.16)-.28*g(a,2.45,.45)*g(y,157.55,.45)-.44*g(a,0,1.7)*g(y,155.8,.42)+.60*g(a,0,1.55)*g(y,154.2,.9);return o
KX.rzezba=rzezba;YY_=kam.YY_;AA,Yg=np.meshgrid(A_,YY_);gx,gz=glowa(AA,Yg);HP=np.c_[gx.ravel(),Yg.ravel(),gz.ravel()];gl=one(HP,kam.HF,'Head',np.c_[(AA.ravel()/np.pi+1)/2,1-(Yg.ravel()-145)/31.5]);ne=1-S(148.5,153,HP[:,1]);gl.W[:]=0;gl.W[:,jn('Head')]=1-ne;gl.W[:,jn('Neck')]=ne;gl.D=KX.blisko(HP)*(.5*(1-S(156,162,HP[:,1])))[:,None,None];spojne(gl,np.array([0,163,-1.7]))
# ---------- włosy: maszynka, cieniowane boki
def linia(a): a=abs(a);return np.interp(a,[0,.4,.72,.86,.95,1.1,1.36,1.5,1.75,2.1,2.6,np.pi],[171.5,171.45,171.2,170.4,168.4,166.6,164.4,163.4,164.6,160.8,157.8,157.2])
KX.linia=linia
def gest(a,y):
    """0 przy skórze po bokach i z tyłu, 1 na górze"""
    a=abs(a);bok=S(.80,1.05,a);return (1-bok)*S(-.15,.55,y-linia(a))+bok*S(0,1,(y-linia(a))/np.maximum(172.4-linia(a),1.2))**1.15
AG,TG=np.meshgrid(np.linspace(-np.pi,np.pi,97),np.linspace(0,1,26));y_0=np.interp(abs(AG),[0,.8,1.0,1.3,np.pi],[171.3,171.1,169.6,167.4,166.8]);yy=y_0+(176.45-y_0)*TG**.85;cx,cz=glowa(AG,yy);nr=np.c_[cx.ravel(),(yy.ravel()-165),cz.ravel()+1.7];nr/=np.linalg.norm(nr,axis=1,keepdims=True);P=np.c_[cx.ravel(),yy.ravel(),cz.ravel()];P=P+nr*(-.16+.34*gest(AG,yy).ravel()*S(0,2.2,(yy-y_0).ravel()))[:,None];i=np.array([a*97+b for a in range(25) for b in range(96)]);cap=one(P,np.r_[np.c_[i,i+1,i+98],np.c_[i,i+98,i+97]],'Head',np.c_[np.full(len(P),.3),np.full(len(P),.25)]);spojne(cap,np.array([0,166,-1.7]))
wl=[]
while len(wl)<4200:
    v=rng.normal(0,1,3);v/=np.linalg.norm(v);a=np.arctan2(v[0],v[2]);y0=165.2+11.2*v[1]
    if y0<linia(a)+.05 or y0>176.4: continue
    k=float(gest(np.array(a),np.array(y0)))
    if rng.random()>.25+k: continue
    x0,z0=glowa(np.array(a),np.array(y0));n_=np.array([float(x0),(y0-165.5)*1.1,float(z0)+1.7]);n_/=np.linalg.norm(n_);gr=float(S(168.2,171.2,y0));p0=np.array([float(x0),y0,float(z0)])+n_*(.0+.30*k*gr);d=n_+np.array([0,.1,.35])+rng.normal(0,.22,3);d/=np.linalg.norm(d);L_=(.12+.52*k)*rng.uniform(.8,1.2);t=np.linspace(0,1,3)[:,None];wl.append(wlos(p0+d*L_*t,.04+.03*k))
wlosy=zbior(wl)
# ---------- wąs, brwi, zarost
bl=[]
def na(x_,y_,k=0.):
    aa=np.linspace(0,1.45,220)*np.sign(x_ if x_ else 1);gx_,gz_=glowa(aa,np.full(220,y_));i=np.argmin(abs(gx_-x_));return np.array([gx_[i],y_,gz_[i]+k])
for _ in range(70):
    s=rng.choice([-1,1]);xx=.5+2.4*rng.uniform(0,1);p=na(s*xx,159.2-.12*xx-.08*xx**2+rng.uniform(-.35,.25),.0);d=np.array([s*.4,-.9,.3])+rng.normal(0,.2,3);d/=np.linalg.norm(d);t=np.linspace(0,1,3)[:,None];bl.append(wlos(p+d*rng.uniform(.08,.16)*t,rng.uniform(.015,.025)))
for _ in range(720):
    s=rng.choice([-1,1]);u=rng.uniform(0,1);xx=1.2+4.35*u;hw=.44*np.clip(1-((u-.40)/.78)**2,0,1)**.55;y0=166.12+.40*np.sin(u*2.3)-.26*u**2+rng.uniform(-hw,hw);p=na(s*xx,y0,.02);d=np.array([s*1.0,.36-.75*u,.22])+rng.normal(0,.18,3);d/=np.linalg.norm(d);t=np.linspace(0,1,4)[:,None];bl.append(wlos(p+d*rng.uniform(.38,.72)*t,rng.uniform(.034,.053)))
for _ in range(330):
    a=rng.normal(0,.36);y0=rng.uniform(151.9,154.6-.4*abs(a));x0,z0=glowa(np.array(a),np.array(y0));o_=np.array([np.sin(a),0,np.cos(a)]);d=np.array([0,-1,0])+o_*.5+rng.normal(0,.25,3);d/=np.linalg.norm(d);t=np.linspace(0,1,3)[:,None];bl.append(wlos(np.array([float(x0),y0,float(z0)])+d*rng.uniform(.08,.18)*t,rng.uniform(.016,.028)))
zar=zbior(bl)
# ---------- okulary: prostokątne ciemne szkła, złote druty
def plyta(P_,g):
    """wypukły kształt o grubości g"""
    import trimesh;m=trimesh.convex.convex_hull(np.vstack([P_,P_-[0,0,g]]));return np.array(m.vertices),np.array(m.faces)
OK_S,OK_D=[],[]
nl=np.array([0,.62,.78]);nl/=np.linalg.norm(nl);gl_u=np.array([0,nl[2],-nl[1]])
CL=lambda s:np.array([s*3.25,173.35,9.0])
for s in (-1,1):
    R_=np.array([CL(s)+np.array([s*0+2.45*np.cos(q),0,0])+gl_u*2.3*np.sin(q)-nl*.030*(2.45*np.cos(q)+s*3.25)**2 for q in np.linspace(0,2*np.pi,36,endpoint=False)]);import trimesh
    m=trimesh.convex.convex_hull(np.vstack([R_,R_-nl*.12]));OK_S.append(one(np.array(m.vertices),np.array(m.faces),'Head'));P,F_,_=rurka(np.vstack([R_,R_[:2]]),.15,7);OK_D.append(one(P,F_,'Head'))
    h1=CL(s)+np.array([s*2.45,0,0])+gl_u*.7-nl*.03*5.7**2;Z2=np.array([h1,h1+[s*.75,-.2,-1.1],[s*7.45,172.0,4.6],[s*7.95,169.9,1.0],[s*7.95,167.6,-2.2],[s*7.75,165.9,-4.0]]);P,F_,_=rurka(Z2,[.15,.17,.15,.14,.15,.13],6);OK_D.append(one(P,F_,'Head'))
bq=CL(1)-[2.45,0,0]+gl_u*.5;P,F_,_=rurka(np.array([bq-nl*.02,[.4,bq[1]+.35,bq[2]+.12],[-.4,bq[1]+.35,bq[2]+.12],bq*[-1,1,1]-nl*.02]),.14,6);OK_D.append(one(P,F_,'Head'))
# ---------- nerka na pasie i zegarek
from scipy.spatial import cKDTree
def r_kosz(a,y):
    q=HB[(abs(HB[:,1]-y)<2.2)&(abs(HB[:,0])<26)];b=np.arctan2(q[:,0],q[:,2]+1.5);d=abs((b-a+np.pi)%(2*np.pi)-np.pi);i=np.argsort(d+.05*abs(q[:,1]-y))[:8];return np.hypot(q[i,0],q[i,2]+1.5).max()
def obrecz(A,ys,off,zam=True):
    """pas wokół koszulki: kąty A, wysokości ys(a) (lista), odsunięcie off(a,k)"""
    R0=np.array([[r_kosz(a,y) for y in (97.,100.,103.)] for a in A]).max(1)
    for _ in range(4): R0=np.maximum(R0,.5*R0+.25*(np.roll(R0,1)+np.roll(R0,-1))) if zam else R0
    P=[];n=len(ys)
    for a,r in zip(A,R0):
        for k,y in enumerate(ys): q=r+off(a,k);P.append([q*np.sin(a),y+1.1*np.cos(a)*0-1.0*(1-np.cos(a))*-.5,q*np.cos(a)-1.5])
    F_=[];m=len(A)
    for i in range(m if zam else m-1):
        for k in range(n-1): p,q=i*n+k,((i+1)%m)*n+k;F_+=[[p,q,q+1],[p,q+1,p+1]]
    P=np.array(P);F_=np.array(F_);m1=one(P,F_,'Spine',None,None,KX.blisko(P));m1.W=wagi(P);c=np.cross(P[F_[:,1]]-P[F_[:,0]],P[F_[:,2]]-P[F_[:,0]]);ce=P[F_].mean(1)
    if (c*np.c_[ce[:,0],0*ce[:,0],ce[:,2]+1.5]).sum()<0: m1.F=m1.F[:,::-1]
    return m1
AP=np.linspace(0,2*np.pi,73)[:-1];kat=lambda a:abs((a+np.pi)%(2*np.pi)-np.pi);gr_=lambda a:1-float(S(.78,1.02,kat(a)))
YP=98.6;NER=[obrecz(AP,[YP-1.9,YP-2.0,YP-1.9,YP,YP+1.9,YP+2.0,YP+1.9],lambda a,k:[-.6,.35,.55,.6,.55,.35,-.6][k]),
 obrecz(np.linspace(-1.02,1.02,41),[YP-3.6,YP-3.9,YP-3.4,YP-1.6,YP+1.6,YP+3.2,YP+3.6,YP+3.3],lambda a,k:([-.4,.6,1.5,2.1,2.0,1.4,.6,-.4][k]+.25*np.sin(a*9)*(k in(3,4)))*(.35+.65*gr_(a)),False)]
PAS=[obrecz(np.linspace(-.62,.52,30),[YP+1.15,YP+1.15,YP+1.75,YP+1.75],lambda a,k:([1.9,2.28,2.24,1.8][k]+.25*np.sin(a*9)),False)]
P,F_,_=rurka([[-6.6,YP+.9,0],[-6.65,YP-.1,0],[-6.6,YP-1.0,0]],.16,6);P[:,2]+=np.interp(0,[0,1],[0,0])+max((m_.P[np.argsort((m_.P[:,0]+6.6)**2+(m_.P[:,1]-YP)**2+(m_.P[:,2]<0)*1e4)[:3],2].max() for m_ in NER))+.25;m_=one(P,F_,'Spine',None,None,KX.blisko(P));m_.W=wagi(P);PAS.append(m_)
sL=np.sign(P0[NM.index('LeftHand')][0]);xh=abs(P0[NM.index('LeftHand')][0])-4.2;qz=B0[(abs(B0[:,0]*sL-xh)<1.3)];cy_,cz_=(qz[:,1].min()+qz[:,1].max())/2,(qz[:,2].min()+qz[:,2].max())/2;ry_,rz_=(np.ptp(qz[:,1])/2+.28,np.ptp(qz[:,2])/2+.28);print('nadgarstek',xh,cy_,cz_,ry_,rz_)
ZEG=[];P=[];F_=[]
for i,q in enumerate(np.linspace(0,2*np.pi,32,endpoint=False)):
    for dx,k in ((-1.15,-.3),(-1.1,.12),(1.1,.12),(1.15,-.3)): P.append([sL*(xh+dx),cy_+(ry_+k)*np.sin(q),cz_+(rz_+k)*np.cos(q)])
for i in range(32):
    for k in range(3): p,q=i*4+k,((i+1)%32)*4+k;F_+=[[p,q,q+1],[p,q+1,p+1]]
P=np.array(P);F_=np.array(F_);c=np.cross(P[F_[:,1]]-P[F_[:,0]],P[F_[:,2]]-P[F_[:,0]]);ce=P[F_].mean(1);F_=F_ if (c[:,1]*(ce[:,1]-cy_)+c[:,2]*(ce[:,2]-cz_)).sum()>0 else F_[:,::-1];JL='LeftForeArm';ZEG.append(one(P,F_,JL))
def kostka(c,h,r=.35):
    import trimesh;P=np.array([[a*(h[0]-r*(e==0)),b*(h[1]-r*(e==1)),q*(h[2]-r*(e==2))] for a in (-1,1) for b in (-1,1) for q in (-1,1) for e in range(3)]);m=trimesh.convex.convex_hull(P+np.array(c));return np.array(m.vertices),np.array(m.faces)
P,F_=kostka([sL*xh,cy_+ry_+.35,cz_],(1.75,.42,1.5));ZEG.append(one(P,F_,JL));P,F_=kostka([sL*xh,cy_+ry_+.76,cz_],(1.5,.05,1.25),.03);EKR=[one(P,F_,JL)]
# ---------- tekstury
src=inspect.getsource(kam.tex_glowa)
def z(a,b):
    global src;assert a in src,a[:60];src=src.replace(a,b)
z("fr*.35*(np.exp(-((Y-169.3","fr*.0*(np.exp(-((Y-169.3")
z("(224,170,150.)","(222,172,148.)");z("(206,112,102)","(204,124,114)");z(".58*g(ax,4.8,1.9)*g(Y,161.6,1.7)+.42*g(ax,0,1.4)*g(Y,160.9,.9)",".20*g(ax,4.4,1.9)*g(Y,161.4,1.8)+.36*g(ax,0,1.1)*g(Y,160.8,1.2)")
z("bg=gora(A)-Y;T=mix(T,c_,np.clip(S(-.7,.5,bg)*S(150.6,152,Y)*(abs(A)<1.75)*(.72+.28*(sz(R,R,1.,5)>-.2)),0,1))","kr_=sz(R,R,1.,5);T=mix(T,(122,98,86),np.clip((1-S(155.2,158.8,Y+.9*np.clip(.9-abs(A),0,1)))*S(150.4,152.6,Y)*(1-S(.7,1.35,abs(A)))*(.10+.26*(kr_>.35))*(1-.6*fr*np.exp(-(ax/2.4)**2)*(Y>155.6)),0,1))")
z("fr*np.clip(np.maximum(ws,pd),0,1)*.8","fr*np.clip(1.1-abs(Y-(159.1-.14*ax-.07*ax**2))/.62,0,1)*(ax<3.1)*(.10+.16*(sz(R,R,1.,51)>.2))");z("c_=(112,74,54)","c_=(96,72,62)")
z("(66,82,96)","(44,34,28)");z("(126,152,168)","(96,70,50)");z("(104,76,56)","(50,36,31)");z("hw_=.44*","hw_=.47*");z("b=(ax-1.5)/4.2;sr=166.35+.42*np.sin(np.clip(b,0,1)*2.2)","b=(ax-1.2)/4.35;sr=166.12+.40*np.sin(np.clip(b,0,1)*2.3)-.26*np.clip(b,0,1)**2")
z("ug=157.5+.045*ax**2;top=158.25+.06*g(ax,.6,.4)-.10*g(ax,0,.2)+.0*ax-.05*ax**2+.045*ax**2;dol=156.5+.105*ax**2.2","ug=157.6+.02*ax**2;top=158.18+.10*g(ax,.55,.35)-.10*g(ax,0,.2)-.095*ax**2;dol=156.52+.15*ax**2.2");z("(ax<2.95)","(ax<2.65)");z("(1-S(2.5,2.9,ax))","(1-S(2.1,2.6,ax))");z("(196,112,108)","(190,112,106)")
z("T=mix(T,(98,74,56),np.clip(fd*(.50+.38*(sz(R,R,1.1,11)>0))+S(-.5,.4,Y-L_)*.95,0,1))","gs_=gest(A,Y);T=mix(T,(50,40,35),np.clip(gs_*(.80+.20*(sz(R,R,1.1,11)>0))+S(0,.12,gs_)*.18*(sz(R,R,1.1,17)>.2),0,1))")
z("for mx,my in ((4.6,162.6),(-5.2,160.2),(3.9,159.6),(-4.4,168.2)): T=mix(T,(120,72,60),fr*(1-S(.07,.13,np.hypot(X-mx,Y-my))))","for mx,my in ((-3.6,168.6),(5.0,160.0)): T=mix(T,(150,98,82),fr*(1-S(.06,.12,np.hypot(X-mx,Y-my))))")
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
def nadruk():
    """własny nadruk: graffiti SB 4LIFE z poświatą, grzbiet gór i podpis"""
    k=4;W_,H_=384,300;w,h=W_*k,H_*k;DUZY=1.36;ft=lambda q,n='DejaVuSans-BoldOblique':ImageFont.truetype('/usr/share/fonts/truetype/dejavu/%s.ttf'%n,q)
    maska=Image.new('L',(w,h),0);r=np.random.default_rng(4);x=int(.045*w)
    for i,c in enumerate('SB 4LIFE'):
        if c==' ': x+=34;continue
        f=ft(int(330+30*np.sin(i*2.1)));L=Image.new('L',(520,620),0);ImageDraw.Draw(L).text((260,310),c,fill=255,font=f,anchor='mm',stroke_width=9,stroke_fill=255);L=L.rotate([7,-6,0,8,-5,6,-8,5][i],resample=Image.BICUBIC)
        b=L.getbbox();L=L.crop(b);L=L.resize((int(L.width*.83),int(L.height*(1.28+.12*np.sin(i*1.7)))),Image.BICUBIC);y=int(.31*h-L.height/2+18*np.sin(i*1.9));maska.paste(255,(x,y),L);x+=int(L.width*.93)
    bb=maska.getbbox();m2=Image.new('L',(w,h),0);m2.paste(maska.crop(bb),((w-bb[2]+bb[0])//2,bb[1]));lit=np.asarray(m2)/255.
    def roz(m,q): return cv2.dilate(m.astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(q*2+1,q*2+1)))
    def prz(m,dx,dy): return cv2.warpAffine(m.astype(np.float32),np.float32([[1,0,dx],[0,1,dy]]),(w,h))
    obr=np.maximum(roz(lit,11),prz(roz(lit,11),16,20));biel=roz(obr,12);glow=np.clip(cv2.GaussianBlur(biel,(0,0),34)*1.15,0,1)
    yy,xx=np.mgrid[:h,:w];g=np.clip((yy/h-.12)/.38,0,1)[...,None];gora=np.array([250,236,120.])*(1-np.clip(g*2,0,1))+np.array([248,150,60.])*np.clip(g*2,0,1);kol=gora*(1-np.clip(g*2-1,0,1))+np.array([226,56,92.])*np.clip(g*2-1,0,1)
    kol=kol+(255-kol)*(.75*((np.sin(xx*.010+yy*.021)>.93)))[...,None]
    R_=np.zeros((h,w,3))+np.array([150,205,255.]);A_=glow*.55
    def na_(m,c):
        nonlocal R_,A_
        m=np.clip(m,0,1);R_=R_*(1-m[...,None])+np.asarray(c,float)*m[...,None];A_=np.maximum(A_,m)
    na_(biel,(250,252,255));na_(obr,(18,24,62));na_(lit,kol)
    # grzbiet gór pod napisem
    X_=np.linspace(0,1,w);gr=.80-.135*np.exp(-((X_-.40)/.10)**2)-.10*np.exp(-((X_-.60)/.085)**2)-.06*np.exp(-((X_-.25)/.07)**2)-.05*np.exp(-((X_-.76)/.07)**2)-.006*np.sin(X_*70)-.004*np.sin(X_*131);ok=np.clip(np.minimum(X_-.13,.87-X_)/.02,0,1);gm=((yy/h>gr)&(yy/h<.80)&(ok>0)).astype(np.float32);na_(roz(gm,9),(250,252,255));na_(gm,(18,24,62));na_(gm*((yy/h)<gr+.026),(248,150,60))
    n=Image.new('L',(w,h),0);D_=ImageDraw.Draw(n);D_.text((w/2,h*.885),'STARE BIELSKO',fill=255,font=ft(104,'DejaVuSans-Bold'),anchor='mm');na_(np.asarray(n)/255.,(250,252,255))
    z_=lambda a:cv2.resize(a.astype(np.float32),(int(W_*DUZY),int(H_*DUZY)),interpolation=cv2.INTER_AREA);return z_(R_),z_(A_)
def tex_rece():
    """skóra rąk; na prawym przedramieniu dwa własne tatuaże: jaszczurka i piórko"""
    X,Y=pole((-92,92,118,164),(2048,512));o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(220,170,146.));T*=(1+.02*sz(2048,512,20,7+t))[...,None]
        if 0:
            k=3;im=Image.new('L',(2048*k,512*k),0);D_=ImageDraw.Draw(im);P=lambda x,y:((x+92)/184*2048*k,(164-y)/46*512*k);C=TAT[1]
            def lin(L_,g_): D_.line([P(*p) for p in L_],fill=255,width=int(g_*2048*k/184),joint='curve')
            x0=-50.5;q=np.linspace(0,1,20);B_=[(x0-5.2*v,C+.55*np.sin(v*7)) for v in q]
            for a,b_,g_ in zip(B_[:-1],B_[1:],.75*np.sin(np.linspace(.35,np.pi*.98,19))): lin([a,b_],max(.12,g_))
            c=P(x0+.35,C+.1);D_.ellipse([c[0]-18*k/1.6,c[1]-9*k/1.6,c[0]+18*k/1.6,c[1]+9*k/1.6],fill=255)
            for v,s_ in ((.2,1),(.25,-1),(.55,1),(.6,-1)): a=B_[int(v*19)];lin([a,(a[0]-.2,a[1]+s_*.8),(a[0]+.6,a[1]+s_*1.25)],.16)
            x1=-58.2;lin([(x1,C+.7),(x1-3.2,C+.2),(x1-6.2,C-.7)],.13)
            for v in np.linspace(.08,.92,15):
                a=(x1-6.2*v,C+.7-1.4*v*(.7+.3*v));L_=1.15*np.sin(np.pi*min(1,.25+v*.8))
                for s_ in (1,-1): lin([a,(a[0]-.75,a[1]+s_*L_)],.09)
            m_=np.asarray(im.resize((2048,512),Image.LANCZOS))/255.;T=mix(T,(62,66,72),m_*.86)
        o.append(T)
    return img(np.hstack(o))
def tex_gora():
    """góra: A – czarny t-shirt, B – bluza dresowa, C – flanela"""
    X,Y=pole((-76,76,84,154),(2048,1024));ax=abs(X);o=[]
    for t in (0,1):
        r=np.random.default_rng(90+t);n=r.normal(0,1,(1024,2048)).astype(np.float32);f1,f2=sz(2048,1024,40,70+t),sz(2048,1024,9,72+t);dr=cv2.GaussianBlur(n,(0,0),.8);dr/=dr.std()
        if STROJ=='A': T=np.full((*X.shape,3),(128,112,106.));T*=(1+.022*f1+.015*f2+.03*dr)[...,None];T=mix(T,(98,84,79),np.clip(ln(Y-88.4,.2)*(ax<30)*.8+ln(ax-41.4,.2)*(Y>120)*.8,0,1))
        if STROJ=='B':
            T=np.full((*X.shape,3),(31,45,78.));T*=(1+.04*f1+.025*f2+.03*dr)[...,None]
            g_=132.5-.10*ax;jas=np.clip((Y-g_)/.12,0,1)*(ax<25.5);T=mix(T,(226,226,222),jas*.98);T=mix(T,(196,44,48),np.clip(1-abs(Y-g_+.55)/.45,0,1)**.3*(ax<25.5))
            for y_ in (143.9,141.2): T=mix(T,(228,228,224),np.clip((.62-abs(Y-y_))/.1,0,1)*(ax>25.5)*(ax<65.4))
            cs=(20,28,50);T=mix(T,cs,np.clip(ln(ax-25.5,.18)*(Y>122)*.7+ln(Y-95.6)*.9*(ax<30)+ln(ax-65.6)*.9*(Y>120),0,1));T*=(1-.12*(Y<95.6)*(np.sin(X*9)>0))[...,None];T*=(1-.12*(ax>65.6)*(Y>120)*(np.sin(Y*9)>0))[...,None]
            if t==0:
                for s_ in (-1,1): q=abs((X*s_-11.5)*.94+(Y-103)*.34);l=abs((Y-103)*.94-(X*s_-11.5)*.34);T=mix(T,(226,226,222),np.clip((.22-q)/.1,0,1)*(l<6)*.9)
        if STROJ=='C':
            T=np.full((*X.shape,3),(150,36,38.));pas=lambda v,p,w,o_=0:np.clip((w-abs((v+o_)%p-p/2))/.12,0,1);u=np.where(ax>24,Y,X);v=np.where(ax>24,X,Y)
            T=mix(T,(34,32,38),pas(u,9,2.1)*.62);T=mix(T,(34,32,38),pas(v,9,2.1)*.62);T=mix(T,(226,214,196),pas(u,9,.17,4.5)*.75);T=mix(T,(226,214,196),pas(v,9,.17,4.5)*.75);T*=(1+.03*f1+.02*f2+.05*dr)[...,None];cs=(70,20,24)
            T=mix(T,cs,np.clip(ln(ax-24,.18)*(Y>122)*.7+ln(ax-64.5,.2)*.8*(Y>120)+ln(Y-87.6,.2)*.6*(ax<30),0,1))
            if t==0: kr=np.maximum(abs(ax-12.4)-4.4,abs(Y-127.5)-4.8);T=mix(T,cs,np.clip(1-abs(kr)/.22,0,1)*.9);T=mix(T,(236,228,214),(np.hypot(ax-12.4,Y-130.8)<.45)*.95)
        if 0:
            N_,ml=nadruk();hh,ww=ml.shape;x_,y_=0,123.0;cx_,cy_=int((x_+76)/152*2048),int((154-y_)/70*1024);a,b_=cy_-hh//2,cx_-ww//2;T[a:a+hh,b_:b_+ww]=mix(T[a:a+hh,b_:b_+ww],N_,0*ml) if 0 else T[a:a+hh,b_:b_+ww]*(1-ml[...,None])+N_*ml[...,None]
        o.append(T)
    return img(np.hstack(o))
def tex_spodnie():
    X,Y=pole((-28,28,6,100),(1024,1536));ax=abs(X);o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(40,36,38.));c_=8.5+3.2*np.clip((98-Y)/88,0,1);T*=(1+.05*sz(1024,1536,30,80+t)+.03*sz(1024,1536,7,82+t)+.04*sz(1024,1536,.8,84+t))[...,None];T*=(1-.18*np.clip(np.sin(Y*1.05+(ax-c_)*.5),0,1)*G(Y,21,6)-.12*np.clip(np.sin(Y*.9+(ax-c_)*.7+1),0,1)*G(Y,54,7))[...,None];T*=(1+.05*np.sin((X+Y)*22)*.5+.06*sz(1024,1536,.8,91+t))[...,None];T=mix(T,(62,57,59),np.clip(.30*np.exp(-((ax-c_)/3.4)**2)*(1-G(Y,20,8)*.4),0,1));T=mix(T,(20,18,20),np.clip(ln(X,.16)*(Y>84)+ln(Y-6.4,.2)+ln(ax-(17.6-.0*Y),.14)*(Y<88)*.0+ln(np.where(t==0,ax-15.5+(Y-82)*.25,9),.2)*(Y>80)*(Y<94),0,1)*.8);o.append(T)
    return img(np.hstack(o))
def wieksza(m_,k=1.045):
    c=np.array([0,150.,-3.5]);w=S(148.5,155,m_.P[:,1])[:,None];m_.P=m_.P+(m_.P-c)*(k-1)*w;return m_
def ucho_(s): m_=ucho(s);m_.P[:,0]+=s*(.45+.10*np.clip(-2.2-m_.P[:,2],0,3));return m_
for m_ in [gl,cap,wlosy,zar]+OK_S+OK_D: wieksza(m_)
US=[wieksza(ucho_(s)) for s in (1,-1)]
BEZ='bez' in sys.argv
KX.NAZWA='Matew';KX.KAW=[('Glowa',[gl]+US,tex_glowa(),None),('Gora',[h],tex_gora(),None),('Kolnierz',kap,None,dict(A=(120,104,98),B=(31,45,78),C=(140,34,37))[STROJ]),*([] if STROJ=='A' else [('Tshirt',[ts],None,(238,238,240))]),*([('Zamek_tasma',[m for l,m in zam if l==0],None,(24,34,60)),('Lancuch',[m for l,m in zam if l==1],None,(170,170,172))] if STROJ=='B' else []),('Spodnie',[j],tex_spodnie(),None),('Skarpety',[sk],None,(226,227,230)),('Buty',[bia],None,(228,229,231)),('Buty_panele',[pan],None,(150,154,160)),('Podeszwa',[po],None,(240,239,235)),('Skora',[rece],tex_rece(),None),('Wlosy',[cap,wlosy],tex_w((38,29,25),(30,22,18),(18,13,11)),None),('Zarost',[zar],tex_w((42,31,27),(28,21,18),(14,10,9)),None)]
KX.KAW+=[('Nerka',NER,None,(26,26,29)),('Nerka_pasek',PAS,None,(188,190,194)),('Zegarek',ZEG,None,(24,24,27)),('Zegarek_ekran',EKR,None,(8,9,12))]
if not BEZ: KX.KAW+=[('Okulary_szkla',OK_S,None,(38,42,48)),('Okulary_druty',OK_D,None,(22,20,20))]
if __name__=='__main__': KX.zapisz('/home/claude/post/matew.glb',185)
