import sys;sys.path.insert(0,'/home/claude/post')
import akt
from akt import *
import akt as KX
rng=np.random.default_rng(182)
B0=U+.88*DG+.12*DB;KX.B0=B0;bx_,by_,bz_=B0.T;base=M(B0,WD,np.stack([DG,DB],1),FU)
# ---------- T-shirt
h=base.cut(by_-88.6);h=h.cut(37-abs(h.P[:,0]));h=h.cut(151-h.P[:,1]);h=h.cut(np.maximum(146.4-h.P[:,1],np.hypot(h.P[:,0],(h.P[:,2]+3)*1.0)-9.3));h=h.sub();h.gladz(3);X,Y,Z_=h.P.T;ax=abs(X);arm=S(19,27,ax)*(Y>122);tor=1-arm
of=1.35+tor*(.9*(1-S(92,108,Y))+.2)+arm*(.5+1.7*S(27,37,ax));fo=tor*(.30*np.sin((Y*.55+abs(X+3)*.35)+1.2*np.sin(X*.2))*G(Y,112,14)+.22*szum(h.P,.5,3)+.35*np.cos(np.arctan2(X,Z_+2)*9)*(1-S(88,100,Y)))+arm*.35*np.sin(ax*.5+Z_*.8+Y*.5)
nn=h.N();rd=np.c_[X,0*X,(Z_+1.5)*1.15];rd/=np.linalg.norm(rd,axis=1,keepdims=True)+1e-9;q_=(tor*(1-S(90,104,Y)))[:,None];nn=nn*(1-q_)+rd*q_;nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;h.P=h.P+nn*(of+fo*.8)[:,None];h.gladz(1,.35);h.brzegi(10);_b=np.unique(h.brzeg());_b=_b[(np.hypot(h.P[_b,0],h.P[_b,2]+3)<15)&(h.P[_b,1]>138)];KOL=h.P[_b].copy();h.grubosc(.45);h.przodtyl((-42,42,86,154))
# ---------- spodenki
j=base.cut(96.5-by_);j=j.cut(j.P[:,1]-60.5);j=j.sub();j.gladz(2);X,Y,Z_=j.P.T;s_=np.sign(X);cx=s_*(8+4*np.clip((98-Y)/88,0,1));lx=X-cx;inn=np.clip(-lx*s_/8,0,1)
of=.7+2.5*(1-S(60,88,Y))*(1-.75*inn);fo=.55*np.cos(np.arctan2(lx,Z_+2)*6+s_)*(1-S(62,84,Y))+.22*szum(j.P,.5,9);nn=j.N();nn[:,1]*=.3;j.P=j.P+nn*(of+fo*(1-.7*inn))[:,None];j.grubosc(.8)
# ---------- nogi, skarpety, buty, ręce
nogi=base.cut(70-by_);nogi=nogi.cut(nogi.P[:,1]-12);nogi=nogi.sub();nogi.gladz(1,.4);sk=base.cut(15.5-by_);sk=sk.cut(sk.P[:,1]-6);sk=sk.sub();sk.P=sk.P+sk.N()*(.45+.12*np.sin(sk.P[:,1]*4))[:,None];sk.grubosc(.4)
f=base.cut(10.2-by_);bu=f.cut(f.P[:,1]-1.9);po=f.cut(2.1-f.P[:,1]);bu=bu.sub();X,Y,Z_=bu.P.T;bu.P=bu.P+bu.N()*(.95+.55*G(Y,3,2)+.45*S(6,11,Z_)+.35*G(Y,10,1))[:,None];bu.grubosc(.6);bu.P[:,1]=np.maximum(bu.P[:,1],1.95);q=po.N();q[:,1]=0;q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9;po.P=po.P+q*(1.9+.25*np.sin(po.P[:,2]*2.2))[:,None];po.P[:,1]=np.where(po.P[:,1]<1,-1.1,2.15);ranta(po,q)
g_=lambda m_:np.maximum(m_.P[:,2]-10.5+.5*m_.P[:,1],-7.2-m_.P[:,2]+.35*(m_.P[:,1]-5))
pan=bu.cut(g_(bu));bia=bu.cut(-g_(bu))
rece=base.cut(abs(bx_)-31)
# ---------- głowa
KY=np.array([145,148,150.2,151.8,153.2,154.6,156.4,158.6,161,164,167,170,172.8,174.8,176,176.5]);KW=np.array([8.6,8.2,7.9,7.75,7.6,7.6,7.85,8.05,7.95,7.65,7.45,7.25,6.4,4.6,2.5,.02]);KF=np.array([2.6,3.6,5.0,6.9,8.4,9.1,9.2,9.0,8.6,8.3,8.8,8.5,7.2,4.9,2.2,-1.7]);KB=np.array([-11.4,-11.1,-10.9,-10.8,-10.8,-10.9,-11.1,-11.4,-11.7,-11.9,-11.9,-11.5,-10.2,-8,-5,-1.75])
KX.fW,KX.fF,KX.fB=PI(KY,KW),PI(KY,KF),PI(KY,KB);fW=KX.fW
def rzezba(x,y):
    a=abs(x);g=lambda v,m,s:np.exp(-((v-m)/s)**2/2);t=np.clip((165.6-y)/5.2,0,1)
    o=-.95*g(a,3.15,1.3)*g(y,164.6,1.0)-.3*g(a,1.7,.6)*g(y,164.9,1.0)+.60*g(a,3.3,1.1)*g(y,164.45,.6)+.10*g(a,3.3,1.4)*g(y,165.15,.2)+.16*g(a,3.3,1.2)*g(y,163.2,.28)
    o=o+.5*g(a,3.0,2.2)*g(y,166.7,.75);o=o+(.5+1.75*t**1.1)*(1-S(165.4,167,y))*S(159.2,160.3,y)*np.exp(-(a/(.78+.72*t))**2/1.6)+1.1*g(a,1.6,.55)*g(y,160.5,.65)+.45*g(a,0,1.0)*g(y,160.85,.7)
    o=o+.75*g(a,4.9,1.6)*g(y,161.6,1.3)-.28*g(a-2.3-(160.2-y)*.42,0,.3)*S(157.3,158,y)*(1-S(159.8,160.8,y))
    o=o+.40*g(a,0,2.0)*g(y,158.1,.34)+.62*g(a,0,1.7)*g(y,157.0,.42)-.42*g(a,0,2.4)*g(y-.045*a**2,157.55,.16)-.30*g(a,2.85,.45)*g(y,157.95,.45)-.35*g(a,0,1.9)*g(y,155.95,.42)+.35*g(a,0,2.0)*g(y,154.2,.9);return o
KX.rzezba=rzezba
A0=A_;YY_=np.unique(np.r_[np.arange(145,153,.6),np.arange(153,168.6,.27),np.arange(168.6,176.5,.45),176.5]);AA,Yg=np.meshgrid(A0,YY_);gx,gz=glowa(AA,Yg);HP=np.c_[gx.ravel(),Yg.ravel(),gz.ravel()];kk=len(A0);i=np.arange((len(YY_)-1)*kk).reshape(-1,kk)[:,:-1].ravel();HF=np.r_[np.c_[i,i+1,i+kk+1],np.c_[i,i+kk+1,i+kk]]
gl=one(HP,HF,'Head',np.c_[(AA.ravel()/np.pi+1)/2,1-(Yg.ravel()-145)/31.5]);ne=1-S(148,152.5,HP[:,1]);gl.W[:]=0;gl.W[:,jn('Head')]=1-ne;gl.W[:,jn('Neck')]=ne;gl.D=blisko(HP)*(.5*(1-S(156,162,HP[:,1])))[:,None,None];spojne(gl,np.array([0,163,-1.7]))
# ---------- ściągacz i łańcuch
def pier(fi,te,f_,r1,r2,w2):
    o=[];K2=te
    for a in np.linspace(0,2*np.pi,fi,endpoint=False):
        c=f_(a);u=np.array([np.sin(a),0,np.cos(a)]);v=np.array([0,1,0])*.75+u*-.65;v/=np.linalg.norm(v);w=np.cross(np.cross(v,u),v);w/=np.linalg.norm(w)
        for t in np.linspace(0,2*np.pi,K2,endpoint=False): o.append(c+w*np.cos(t)*r1+v*np.sin(t)*r2)
    F_=[[i*K2+q,((i+1)%fi)*K2+q,((i+1)%fi)*K2+(q+1)%K2] for i in range(fi) for q in range(K2)]+[[i*K2+q,((i+1)%fi)*K2+(q+1)%K2,i*K2+(q+1)%K2] for i in range(fi) for q in range(K2)]
    P=np.array(o);m_=one(P,F_,'',None,w2,KX.blisko(P));T=np.cross(P[F_[0][1]]-P[F_[0][0]],P[F_[0][2]]-P[F_[0][0]])
    if T@(P[F_[0]].mean(0)-P[:K2].mean(0))<0: m_.F=m_.F[:,::-1]
    return m_
_ka=np.arctan2(KOL[:,0],KOL[:,2]+3.6)
def szyja(a):
    w=np.exp(-(np.angle(np.exp(1j*(_ka-a)))/.16)**2);c=(KOL*w[:,None]).sum(0)/w.sum();return c+np.array([0,.35,0])
sc=pier(56,10,szyja,.5,1.25,{'Spine2':.8,'Neck':.2})
hs=h.P;hang=np.arctan2(hs[:,0],hs[:,2]+3.6)
O_=np.array([0,143.5,-3.6]);hd=hs-O_;hl=np.linalg.norm(hd,axis=1);hd=hd/hl[:,None]
def lan(a):
    e=np.interp(abs(a),[0,.5,1.0,1.5,2.2,np.pi],[-.22,-.08,.34,.66,.60,.52]);v=np.array([np.sin(a),e,np.cos(a)]);v/=np.linalg.norm(v);i=np.argsort(-(hd@v))[:10];return O_+v*(np.percentile(hl[i],70)+.45)
an=np.linspace(-np.pi,np.pi,96,endpoint=False);C=np.array([lan(a) for a in an])
for _ in range(8): C=.5*C+.25*(np.roll(C,1,0)+np.roll(C,-1,0))
for _ in range(3):
    for q in range(96): v=C[q]-O_;l=np.linalg.norm(v);v/=l;i=np.argsort(-(hd@v))[:5];C[q]=O_+v*max(l,hl[i].max()+.22)
    C=.6*C+.2*(np.roll(C,1,0)+np.roll(C,-1,0))
LP,LF,o=[],[],0
for i_ in range(96):
    a,b=C[i_],C[(i_+1)%96];t=(b-a);l=np.linalg.norm(t);t/=l;u=np.array([a[0],0,a[2]+3.6]);u/=np.linalg.norm(u);n_=np.cross(t,u);n_/=np.linalg.norm(n_);tw=.5*(-1)**i_;n2=n_*np.cos(tw)+u*np.sin(tw);u2=np.cross(t,n2)
    ring=[(a+b)/2+t*np.cos(q)*l*.78+n2*np.sin(q)*.34 for q in np.linspace(0,2*np.pi,9)];P,F_,_=rurka(ring,.12,4);LP.append(P);LF.append(F_+o);o+=len(P)
P=np.vstack(LP);lanc=one(P,np.vstack(LF),'Spine2',None,None,KX.blisko(P))
# ---------- włosy i broda z kosmyków
def linia(a): a=abs(a);return np.interp(a,[0,.45,.8,1.05,1.4,2.0,2.6,np.pi],[171.4,171.2,170.4,169.0,169.2,168.6,167.2,167.0])
KX.linia=linia
AG,TG=np.meshgrid(np.linspace(-np.pi,np.pi,73),np.linspace(0,1,20));yy=linia(AG)-.4+(176.45-linia(AG)+.4)*TG**.8;cx,cz=glowa(AG,yy);nr=np.c_[cx.ravel(),(yy.ravel()-165)*1.0,cz.ravel()+1.7];nr/=np.linalg.norm(nr,axis=1,keepdims=True);P=np.c_[cx.ravel(),yy.ravel(),cz.ravel()];P=P+nr*(.05+1.15*S(0,2.6,yy.ravel()-linia(AG).ravel())+.5*S(1,6,P[:,2]))[:,None];i=np.array([a*73+b for a in range(19) for b in range(72)]);cap=one(P,np.r_[np.c_[i,i+1,i+74],np.c_[i,i+74,i+73]],'Head',np.c_[np.full(len(P),.5),np.full(len(P),.3)]);spojne(cap,np.array([0,166,-1.7]))
def zbior(L):
    o=np.cumsum([0]+[len(w[0]) for w in L]);return one(np.vstack([w[0] for w in L]),np.vstack([w[1]+o[i] for i,w in enumerate(L)]),'Head',np.vstack([w[2] for w in L]))
def wlos(C,r,ns=3):
    t=np.linspace(0,1,len(C));P,F_,v=rurka(C,r*np.interp(t,[0,.3,.75,1],[.75,1,.8,.12]),ns);return P,F_,np.c_[np.full(len(P),rng.uniform(0,1)),.12+.85*v]
wl=[]
for _ in range(9000):
    if len(wl)>=520: break
    v=rng.normal(0,1,3);v/=np.linalg.norm(v);a=np.arctan2(v[0],v[2]);y0=165.2+11.2*v[1]
    if y0<linia(a)+.1 or y0>176.4: continue
    x0,z0=glowa(np.array(a),np.array(y0));n_=np.array([float(x0),(y0-165.5)*1.1,float(z0)+1.7]);n_/=np.linalg.norm(n_);p0=np.array([float(x0),y0,float(z0)])+n_*.5;fr=float(S(0,7,p0[2]));d=np.array([.45,.1,-1.0])+rng.normal(0,.22,3);d-=n_*(d@n_);d/=np.linalg.norm(d);ln=rng.uniform(1.8,2.8)*(1+.55*fr)*(.55+.45*float(S(0,3,y0-linia(a))));t=np.linspace(0,1,6)[:,None]
    wl.append(wlos(p0+d*ln*t+n_*ln*(.62*fr+.30)*np.sin(t*2.2)*.75,rng.uniform(.26,.40)))
wlosy=zbior(wl)
def gora(a): a=abs(a);return np.interp(a,[0,.25,.42,.75,1.1,1.4,1.62],[155.75,155.9,157.2,157.6,158.6,161.2,163.4])          # górna krawędź brody
def grub(a,y): a=abs(a);return (2.5*np.exp(-(a/.62)**2)+.62*np.exp(-((a-.75)/.5)**2)+.12)*S(0,2.2,gora(a)-y)*(1-.0*a)
AG,TG=np.meshgrid(np.linspace(-1.6,1.6,61),np.linspace(0,1,20));yt=gora(AG);yb=np.interp(abs(AG),[0,.5,1.0,1.6],[151.4,151.6,152.6,155.5]);yy=yt+(yb-yt)*TG;cx,cz=glowa(AG,yy);gg=grub(AG,yy);dl=np.exp(-(AG/.62)**2);P=np.c_[(cx+np.sin(AG)*gg).ravel(),(yy-dl*2.9*TG**1.6-.5*gg*TG).ravel(),(cz+np.cos(AG)*gg*.85).ravel()];P+= .13*np.c_[np.sin(P[:,0]*5+P[:,1]),0*P[:,0],np.sin(P[:,0]*7)];
# spód brody zawija się pod szczękę
bt=P.reshape(20,61,3)[-1];und=np.stack([bt+(np.c_[bt[:,0]*.75,np.maximum(bt[:,1]+1.2,150.8),np.full(61,2.0)]-bt)*t for t in (.35,.7,1.)]);P=np.vstack([P,und.reshape(-1,3)]);i=np.array([a*61+b for a in range(22) for b in range(60)]);br=one(P,np.r_[np.c_[i,i+1,i+62],np.c_[i,i+62,i+61]],'Head',np.c_[np.full(len(P),.4),np.full(len(P),.28)]);spojne(br,np.array([0,155,0]))
bl=[]
for _ in range(900):
    a=rng.normal(0,.75) if rng.random()<.75 else rng.uniform(-1.45,1.45)
    if abs(a)>1.47: continue
    y0=rng.uniform(152,float(gora(a)));x0,z0=glowa(np.array(a),np.array(y0));g0=float(grub(np.array(a),np.array(y0)));tg=(float(gora(a))-y0)/max(float(gora(a))-151.5,1);p0=np.array([float(x0)+np.sin(a)*g0*.9,y0-float(np.exp(-(a/.62)**2))*2.9*max(tg,0)**1.6-.5*g0*tg,float(z0)+np.cos(a)*g0*.78]);ln=rng.uniform(.9,1.6)*(.55+1.15*np.exp(-(a/.6)**2));d=np.array([np.sin(a)*.32-.12*p0[0]*.2,-1.0,np.cos(a)*.30])+rng.normal(0,.2,3);d/=np.linalg.norm(d);t=np.linspace(0,1,6)[:,None];bo=rng.normal(0,.28,3);bl.append(wlos(p0+d*ln*t+bo*np.sin(t*np.pi)*.8+np.array([np.sin(a),0,np.cos(a)])*.25*np.sin(t*np.pi),rng.uniform(.11,.19)))
for _ in range(330):           # wąs i podkowa do brody
    s=rng.choice([-1,1]);u=rng.uniform(0,1)**.9
    if u<.62: xx=u/.62*2.9+.1;yy=159.15-.07*xx**1.6+rng.uniform(-.32,.30);d=np.array([s*1.0,-.28-.16*xx,.12])
    else: v=(u-.62)/.38;xx=3.05+.25*np.sin(v*3)+rng.uniform(-.28,.3);yy=158.6-v*2.6;d=np.array([s*.15,-1,.05])
    z=float(fF(np.array(yy)) if 0 else 0);aa=np.linspace(0,1.4,200);gx_,gz_=glowa(aa*s,np.full(200,yy));i=np.argmin(abs(abs(gx_)-xx));p0=np.array([gx_[i],yy,gz_[i]+.10]);d=d+rng.normal(0,.12,3);d/=np.linalg.norm(d);ln=rng.uniform(.6,1.05);t=np.linspace(0,1,5)[:,None];C=p0+d*ln*t;C[:,2]+=.26*np.sin(t[:,0]*np.pi)
    for q in range(5): i=np.argmin(abs(gx_-C[q,0]));C[q,2]=max(C[q,2],gz_[i]+.08-.10*(q==4))
    bl.append(wlos(C,rng.uniform(.10,.16)))
broda=zbior(bl)
# ---------- tekstury
def tex_glowa():
    R=2048;a=(np.arange(R)+.5)/R*2*np.pi-np.pi;y=145+31.5*(1-(np.arange(R)+.5)/R);A,Y=np.meshgrid(a,y);X,Zq=glowa(A,Y);ax=abs(X);fr=np.cos(A)>0;g=lambda v,m,s:np.exp(-((v-m)/s)**2/2);T=np.full((R,R,3),(224,170,150.));n1,n2=sz(R,R,14,1),sz(R,R,1.3,2);T+=n1[...,None]*[2.4,3.,2.8]+n2[...,None]*1.5
    T=mix(T,(206,112,102),fr*(.58*g(ax,4.8,1.9)*g(Y,161.6,1.7)+.42*g(ax,0,1.4)*g(Y,160.9,.9)+.18*g(ax,0,4)*g(Y,168.6,1.3)));T=mix(T,(150,98,90),fr*(.36*g(ax,1.8,.35)*g(Y,165,.7)+.36*g(ax,3.3,1.4)*g(Y,163.35,.28)+.30*g(ax,3.3,1.5)*g(Y,165.55,.26)+.20*g(ax,1.75,.15)*S(161,163,Y)*(1-S(164.3,165.6,Y))+.34*g(ax,2.25,.15)*g(Y,160.5,.5)))
    T=mix(T,(70,32,28),fr*np.clip(1.05*g(ax,.92,.36)*g(Y,159.72,.19),0,.85));T=mix(T,(170,112,100),fr*.35*(np.exp(-((Y-169.3-.04*X)/.06)**2)+np.exp(-((Y-168.4+.03*X)/.05)**2))*(ax<4.2))
    c_=(112,74,54);bg=gora(A)-Y;T=mix(T,c_,np.clip(S(-.7,.5,bg)*S(150.6,152,Y)*(abs(A)<1.75)*(.72+.28*(sz(R,R,1.,5)>-.2)),0,1));ws=S(.62,.25,abs(Y-159.05+.07*ax**1.6)) if 0 else np.clip(1.25-abs(Y-159.05+.07*ax**1.6)/.5,0,1)*(ax<3.4);pd=np.clip(1.2-abs(ax-3.15)/.5,0,1)*(Y<159)*(Y>155.5);T=mix(T,c_,fr*np.clip(np.maximum(ws,pd),0,1)*.8)
    ug=157.5+.045*ax**2;top=158.25+.06*g(ax,.6,.4)-.10*g(ax,0,.2)+.0*ax-.05*ax**2+.045*ax**2;dol=156.5+.105*ax**2.2;lm=S(-.10,.12,np.minimum(top-Y,Y-dol))*fr*(ax<2.95);T=mix(T,(196,112,108),lm*.8);T=mix(T,(214,138,130),lm*.5*g(Y,156.95,.2)*g(ax,0,1.3));T=mix(T,(84,38,38),fr*g(Y,ug,.07)*(1-S(2.5,2.9,ax))*.95)
    e=ax-3.3;gp=164.86+.02*e-.17*e**2-.03*e**3;dp=164.02+.09*e**2;em=S(-.03,.04,np.minimum(gp-Y,Y-dp))*fr*(abs(e)<1.6);ir=np.hypot(e+.02,Y-164.5);T=mix(T,(226,218,212),em);T=mix(T,(66,82,96),em*(1-S(.56,.62,ir)));T=mix(T,(126,152,168),em*(1-S(.44,.52,ir))*(.75+.25*np.sin(np.arctan2(Y-164.5,e)*17)));T=mix(T,(14,14,16),em*(1-S(.2,.24,ir)));T=mix(T,(60,50,50),em*.5*np.clip((Y-gp+.34)/.34,0,1));T=mix(T,(250,250,250),em*(1-S(.08,.12,np.hypot(X-np.sign(X)*3.3-.18,Y-164.68))));T=mix(T,(198,130,122),em*(1-S(.1,.22,np.hypot(e+1.48,Y-164.4))))
    T=mix(T,(62,42,36),np.clip(np.exp(-((Y-gp-.04)/.07)**2)*(abs(e)<1.64)*fr,0,1)*.9);T=mix(T,(150,92,84),fr*.55*np.exp(-((Y-dp+.05)/.07)**2)*(abs(e)<1.5));T=mix(T,(146,92,82),fr*.6*np.exp(-((Y-gp-.42+.03*e**2)/.08)**2)*(abs(e)<1.6))
    b=(ax-1.5)/4.2;sr=166.35+.42*np.sin(np.clip(b,0,1)*2.2);hw_=.44*np.clip(1-((b-.4)/.72)**2,0,1)**.6;bm=S(0,.24,hw_-abs(Y-sr))*(b>-.03)*(b<1.03)*fr;T=mix(T,(104,76,56),np.clip(bm*(.66+.3*np.sin((ax*.8-(Y-sr)*.9)*22+2.2*sz(R,R,8,7))),0,1))
    L_=linia(A);fd=S(161.5,169,Y)*(abs(A)>1.12)*np.where(abs(A)<1.3,S(1.12,1.3,abs(A)),1);T=mix(T,(98,74,56),np.clip(fd*(.50+.38*(sz(R,R,1.1,11)>0))+S(-.5,.4,Y-L_)*.95,0,1))
    for mx,my in ((4.6,162.6),(-5.2,160.2),(3.9,159.6),(-4.4,168.2)): T=mix(T,(120,72,60),fr*(1-S(.07,.13,np.hypot(X-mx,Y-my))))
    T[int(R*.975):,:int(R*.06)]=np.array([206,140,126.]);w0,w1=int(.02*R),int(.05*R);T[int(R*.975):,w0:w1]=np.array([168,94,84.])+np.linspace(0,1,w1-w0)[:,None]*[50,58,52];return img(T)
def tex_tshirt():
    X,Y=pole((-42,42,86,154),(1280,1024));ax=abs(X);o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(214,215,221.));f1,f2,f3=sz(1280,1024,46,60+t),sz(1280,1024,12,62+t),sz(1280,1024,.8,64+t);T*=(1+.014*f1+.010*f2+.010*f3)[...,None];T*=(1-.035*np.clip(np.sin((Y*.55+abs(X+3)*.35)+1.2*np.sin(X*.2)),0,1)*G(Y,112,14))[...,None];ln=lambda d,w=.13:np.exp(-(d/w)**2);T=mix(T,(176,178,188),.55*np.clip(ln(ax-20.5-.06*(Y-140))*(Y>116)+ln(Y-91.2)*(ax<30)+ln(ax-36.0)*(Y>110),0,1));o.append(T)
    return img(np.hstack(o))
def tex_w(c0,c1,c2): v=np.linspace(0,1,64)[:,None,None];u=np.linspace(0,1,32)[None,:,None];return img(np.broadcast_to(np.array(c0,float)+v*np.array(c1)+u*v*np.array(c2),(64,32,3)))
def uszy(s):
    m_=ucho(s);m_.P[:,0]+=s*.62;return m_
KX.NAZWA='Kamyk';KX.KAW=[('Glowa',[gl,uszy(1),uszy(-1)],tex_glowa(),None),('Koszulka',[h],tex_tshirt(),None),('Sciagacz',[sc],None,(214,215,221)),('Spodenki',[j],None,(27,27,30)),('Skora',[rece,nogi],None,(223,169,149)),('Skarpety',[sk],None,(150,153,162)),('Buty',[bia],None,(226,228,231)),('Buty_panele',[pan],None,(172,178,188)),('Podeszwa',[po],None,(238,237,232)),('Wlosy',[cap,wlosy],tex_w((74,54,40),(74,62,48),(44,36,26)),None),('Broda',[br,broda],tex_w((70,44,31),(66,45,32),(48,35,26)),None),('Lancuch',[lanc],None,(188,190,196))]
if __name__=='__main__': KX.zapisz('/home/claude/post/kamyk.glb',182)
