import sys,inspect;sys.path.insert(0,'/home/claude/post')
import akt
from akt import *
import kam
from kam import wlos,zbior,rurka,tex_w
import akt as KX
rng=np.random.default_rng(1950)
B0=U+.62*DG+.62*DB;KX.B0=B0;bx_,by_,bz_=B0.T;base=M(B0,WD,np.stack([DG,DB],1),FU);g_s=lambda v,m,s:np.exp(-((v-m)/s)**2/2)
def petle(b):
    """krawędzie brzegowe ułożone w zamknięte pętle"""
    nx={a:c for a,c in b};o=[];left=set(nx)
    while left:
        s=left.pop();L=[s];q=nx[s]
        while q!=s and q in left: left.discard(q);L.append(q);q=nx[q]
        if len(L)>12: o.append(L)
    return o
def lamowka(m_,L,r,r2,k=10):
    """obszycie wzdłuż pętli, wagi z tkaniny"""
    C=m_.P[L].copy();W_=m_.W[L].copy();D_=m_.D[L].copy();N_=m_.N()[L]
    for _ in range(10): C=.4*C+.3*(np.roll(C,1,0)+np.roll(C,-1,0))
    T=np.roll(C,-1,0)-np.roll(C,1,0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;N_=N_-T*(N_*T).sum(1,keepdims=True);N_/=np.linalg.norm(N_,axis=1,keepdims=True)+1e-9;S_=np.cross(T,N_);n_=len(L)
    P=np.vstack([C+N_*(np.cos(t)*r+.15)+S_*np.sin(t)*r2 for t in np.linspace(0,2*np.pi,k,endpoint=False)]);F_=[]
    for q in range(k):
        for i in range(n_): a,b=q*n_+i,q*n_+(i+1)%n_;c,e=((q+1)%k)*n_+i,((q+1)%k)*n_+(i+1)%n_;F_+=[[a,b,e],[a,e,c]]
    m2=M(P,np.tile(W_,(k,1)),np.tile(D_,(k,1,1)),np.array(F_));c_=np.tile(C,(k,1));v=np.cross(P[m2.F[:,1]]-P[m2.F[:,0]],P[m2.F[:,2]]-P[m2.F[:,0]]);q_=(P-c_)[m2.F].mean(1)
    if (np.einsum('ij,ij->i',v,q_)>0).mean()<.5: m2.F=m2.F[:,::-1]
    return m2
# ---------- koszulka bez rękawów
h=base.cut(by_-87.6);Y=h.P[:,1];h=h.cut(14.8+19*(1-S(120,133,Y))-abs(h.P[:,0]));h=h.cut(151-h.P[:,1]);h=h.cut(np.maximum(144.6-h.P[:,1]-.0*h.P[:,2],np.hypot(h.P[:,0]*.92,(h.P[:,2]+3.2)*.86)-9.2));h=h.sub();h.gladz(3);X,Y,Z_=h.P.T;ax=abs(X);w_=1-S(124,134,Y)*S(10,14,ax)
of=.62+.28*w_+w_*(.8*(1-S(92,108,Y))+.35);fo=(.34*np.sin((Y*.5+abs(X+2)*.42)+1.2*np.sin(X*.2))*G(Y,104,13)+.22*szum(h.P,.5,3)+.38*np.cos(np.arctan2(X,Z_+2)*9)*(1-S(87,98,Y))+.26*np.sin(Y*.8-ax*.55)*G(ax,14,4)*G(Y,124,9))*w_
nn=h.N();rd=np.c_[X,0*X,(Z_+1.5)*1.15];rd/=np.linalg.norm(rd,axis=1,keepdims=True)+1e-9;q_=((1-S(90,104,Y)))[:,None];nn=nn*(1-q_)+rd*q_;nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;h.P=h.P+nn*(of+fo*.85)[:,None];h.gladz(1,.35);h.brzegi(12)
LP=petle(h.brzeg());LP=[L for L in LP if h.P[L][:,1].mean()>120];print('obszycia',[(len(L),h.P[L].mean(0).round(1).tolist()) for L in LP]);obs=[lamowka(h,L,.42,.95) for L in LP];lin=[lamowka(h,L,.50,.16,6) for L in LP]
for m_ in lin: m_.P+= -0*m_.P
h.grubosc(.45);h.przodtyl((-42,42,84,154))
# ---------- spodnie robocze
j=base.cut(97.5-by_);j=j.cut(j.P[:,1]-5.2);j=j.sub();j.gladz(2);X,Y,Z_=j.P.T;s_=np.sign(X);lx=X-s_*(8+4*np.clip((98-Y)/88,0,1));inn=np.clip(-lx*s_/8,0,1)
of=.6+1.5*(1-S(70,92,Y))*(1-.6*inn);fo=.42*np.sin(Y*1.1+lx*.5)*(1-S(13,26,Y))+.34*np.sin(Y*1.0+lx*.7+1)*G(Y,55,6)+.30*np.cos(np.arctan2(lx,Z_+2)*5+s_)*G(Y,68,18)+.24*szum(j.P,.45,9);j.P=j.P+j.N()*((of+fo)*(1-.5*inn*S(60,80,Y)))[:,None];j.grubosc(.7);j.przodtyl((-28,28,0,100))
# ---------- buty
f=base.cut(11.5-by_);bu=f.cut(f.P[:,1]-1.8);po=f.cut(2.0-f.P[:,1]);bu=bu.sub();X,Y,Z_=bu.P.T;bu.P=bu.P+bu.N()*(.95+.5*G(Y,3,2)+.4*S(6,11,Z_))[:,None];bu.grubosc(.5);q=po.N();q[:,1]=0;q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9;po.P=po.P+q*1.8;po.P[:,1]=np.where(po.P[:,1]<1,-1.0,2.05);ranta(po,q);bu.P[:,1]=np.maximum(bu.P[:,1],1.9)
# ---------- skóra: ręce, barki, dekolt
sk_=base.cut(np.maximum(abs(bx_)-10.5,by_-136));sk_=sk_.cut(np.maximum(148.6-sk_.P[:,1],abs(sk_.P[:,0])-11.5));sk_=sk_.sub();sk_.gladz(1,.4)
# ---------- głowa: szeroka, obwisłe policzki, podgardle
KY=kam.KY;KW=np.array([7.7,7.35,7.2,7.3,7.65,8.0,8.35,8.35,8.0,7.65,7.5,7.35,6.5,4.7,2.5,.02]);KF=np.array([3.4,4.9,6.3,7.5,8.2,8.75,8.95,8.8,8.5,8.3,8.75,8.45,7.1,4.8,2.2,-1.7]);KB=np.array([-11.3,-11.0,-10.9,-10.8,-10.8,-10.9,-11.1,-11.4,-11.7,-11.9,-11.9,-11.5,-10.2,-8,-5,-1.75]);KX.fW,KX.fF,KX.fB=PI(KY,KW),PI(KY,KF),PI(KY,KB);fW=KX.fW
def rzezba(x,y):
    a=abs(x);g=lambda v,m,s:np.exp(-((v-m)/s)**2/2);t=np.clip((165.4-y)/5.4,0,1)
    o=-1.10*g(a,3.15,1.3)*g(y,164.5,1.0)-.35*g(a,1.7,.6)*g(y,164.9,1.0)+.60*g(a,3.3,1.1)*g(y,164.3,.6)+.30*g(a,3.5,1.5)*g(y,165.15,.28)
    o=o+.55*g(a,3.3,1.2)*g(y,162.75,.42)-.20*g(a,3.4,1.3)*g(y,162.1,.22)                                # worki pod oczami
    o=o+.75*g(a,3.0,2.3)*g(y,166.5,.75)-.15*g(a,0,.7)*g(y,166.4,.8)
    o=o+(.55+2.0*t**1.0)*(1-S(165.2,166.9,y))*S(158.7,159.9,y)*np.exp(-(a/(.80+.92*t))**2/1.6)+1.35*g(a,1.75,.62)*g(y,160.1,.75)+.75*g(a,0,1.2)*g(y,160.5,.85)
    o=o+.80*g(a,4.9,1.7)*g(y,161.3,1.4)-.48*g(a-2.6-(160.2-y)*.40,0,.34)*S(155.8,157,y)*(1-S(159.8,160.8,y))+.60*g(a,5.0,1.4)*g(y,156.2,1.6)
    o=o+.55*g(a,0,2.4)*g(y,158.7,.8)+.46*g(a,0,1.7)*g(y,156.85,.42)-.40*g(a,0,2.4)*g(y+.05*a**2,157.5,.16)-.35*g(a,2.9,.5)*g(y,156.9,.55)-.38*g(a,0,1.9)*g(y,155.85,.42)+.45*g(a,0,1.8)*g(y,154.3,.9)
    o=o-.10*(g(y-.03*a**2,168.2,.13)+g(y-.025*a**2,169.1,.13)+g(y-.02*a**2,170.0,.13))*(a<4.6)-.35*g(y,152.6,.35)*(a<6)
    return o
KX.rzezba=rzezba;YY_=kam.YY_;AA,Yg=np.meshgrid(A_,YY_);gx,gz=glowa(AA,Yg);HP=np.c_[gx.ravel(),Yg.ravel(),gz.ravel()];gl=one(HP,kam.HF,'Head',np.c_[(AA.ravel()/np.pi+1)/2,1-(Yg.ravel()-145)/31.5]);ne=1-S(147.5,152.5,HP[:,1]);gl.W[:]=0;gl.W[:,jn('Head')]=1-ne;gl.W[:,jn('Neck')]=ne;gl.D=KX.blisko(HP)*(.5*(1-S(155,161,HP[:,1])))[:,None,None];spojne(gl,np.array([0,163,-1.7]))
# ---------- włosy: łysina z przodu, siwe długie boki i tył
hi=lambda a:np.interp(abs(a),[0,1.0,1.15,1.4,1.8,2.3,np.pi],[0,164,168.4,170.6,172.6,174.2,174.8])
lo=lambda a:np.interp(abs(a),[0,1.0,1.15,1.35,1.6,1.9,2.3,np.pi],[0,163.6,163.6,162.6,160.8,157.6,155.6,155.2])
def punkt(a,y):
    x0,z0=glowa(np.array(a),np.array(y));n_=np.array([float(x0),(y-165.2)*.95,float(z0)+1.7]);return np.array([float(x0),y,float(z0)]),n_/np.linalg.norm(n_)
cz=[]
for s in (0,):
    AG,TG=np.meshgrid(np.linspace(1.2,2*np.pi-1.2,81),np.linspace(0,1,20));Aw=np.where(AG>np.pi,AG-2*np.pi,AG);yy=lo(Aw)+(hi(Aw)-lo(Aw))*TG;cx,cz_=glowa(Aw,yy);nr=np.c_[cx.ravel(),(yy.ravel()-165)*.9,cz_.ravel()+1.7];nr/=np.linalg.norm(nr,axis=1,keepdims=True);e=(S(0,.16,TG)*(1-S(.82,1.,TG))*S(1.24+.10*np.sin(yy*2.1)+.05*np.sin(yy*5.3),1.62,abs(Aw))).ravel();P=np.c_[cx.ravel(),yy.ravel(),cz_.ravel()]+nr*(-.16+1.15*e*(1+.18*np.sin(yy.ravel()*1.3+AG.ravel()*14)))[:,None];i=np.array([a*81+b for a in range(19) for b in range(80)]);cap=one(P,np.r_[np.c_[i,i+1,i+82],np.c_[i,i+82,i+81]],'Head',np.c_[np.full(len(P),.5),np.full(len(P),.45)]);spojne(cap,np.array([0,164,-1.7]))
wl=[]
def pasmo(a,y0,L_,r,odst):
    """kosmyk: od skóry w dół, odgięty na zewnątrz, nie wchodzi w głowę ani szyję"""
    p,n_=punkt(a,y0);t=np.linspace(0,1,9)[:,None];o=np.array([np.sin(a),0,np.cos(a)]);d=np.array([0,-1.,0])+np.array([0,0,-1.])*(.30+.55*(abs(a)<1.45))*(abs(a)<2.2)+rng.normal(0,.16,3);d-=n_*(d@n_)*.8;d/=np.linalg.norm(d);C=p+n_*(.35+odst*np.sin(np.minimum(t*2.1,1.57)))+d*L_*t+np.array([0,-1.,0])*L_*.18*t**2+o*odst*.35*t;C+=np.outer(np.sin(t[:,0]*rng.uniform(2,6)+rng.uniform(0,6)),rng.normal(0,.22,3))*t
    for c in C:
        if c[1]>146:
            an=np.arctan2(c[0],c[2]+1.7);x1,z1=glowa(np.array(an),np.array(min(c[1],176.3)));q=np.hypot(c[0],c[2]+1.7);m=np.hypot(float(x1),float(z1)+1.7)+.18
            if q<m: c[0]*=m/q;c[2]=(c[2]+1.7)*m/q-1.7
    return wlos(C,r)
while len(wl)<980:
    a=(rng.uniform(1.12,np.pi) if rng.random()<.72 else rng.uniform(1.12,1.6))*rng.choice([-1,1]);y0=rng.uniform(float(lo(a))+.5,float(hi(a)))
    k=float(S(1.1,1.5,abs(a)));wl.append(pasmo(a,y0,rng.uniform(3.0,5.6)*(.55+.45*k)+(.8 if abs(a)>2 else 0),rng.uniform(.12,.22),rng.uniform(.5,1.5)*(.5+.5*k)))
for _ in range(150):          # rzadkie włosy na czubku, zaczesane do tyłu
    a=rng.uniform(-2.6,2.6);y0=rng.uniform(172.6,175.9);p,n_=punkt(a,y0);d=np.array([rng.normal(0,.25),.12,-1.]);d-=n_*(d@n_);d/=np.linalg.norm(d);t=np.linspace(0,1,7)[:,None];L_=rng.uniform(2.2,4.4);wl.append(wlos(p+d*L_*t-np.array([0,1,0])*.085*(L_*t)**2+n_*(.16+.5*np.sin(t*3.0)),rng.uniform(.05,.09)))
for _ in range(46):            # odstające pojedyncze
    a=rng.uniform(1.2,np.pi)*rng.choice([-1,1]);p,n_=punkt(a,rng.uniform(165,174));t=np.linspace(0,1,7)[:,None];d=n_+rng.normal(0,.35,3)+np.array([0,-.2,0]);d/=np.linalg.norm(d);L_=rng.uniform(2.2,3.6);wl.append(wlos(p+d*L_*t+np.array([0,-1,0])*1.1*t**2,.05))
wlosy=zbior(wl)
# ---------- wąs: gęsty, opadający
bl=[]
def na_twarzy(x_,y_,k=0.):
    aa=np.linspace(0,1.45,260)*np.sign(x_ if x_ else 1);gx_,gz_=glowa(aa,np.full(260,y_));i=np.argmin(abs(gx_-x_));return np.array([gx_[i],y_,gz_[i]+k])
for _ in range(620):
    s=rng.choice([-1,1]);u=rng.uniform(0,1);xx=.0+3.6*u;yt=159.45-.02*xx**2-.10*xx;y0=yt-rng.uniform(0,.75)*(1-.35*u);p=na_twarzy(s*xx,y0,.10+.55*np.sin(np.pi*min(1,.25+(yt-y0)))*(1-.45*u));d=np.array([s*(.06+.95*u**.7),-1.+.25*u,.20-.1*u])+rng.normal(0,.15,3);d/=np.linalg.norm(d);L_=rng.uniform(1.0,1.75)*(1+.25*u);t=np.linspace(0,1,6)[:,None];C=p+d*L_*t;C[:,2]+=.35*np.sin(t[:,0]*np.pi*.8)
    for q in range(6): C[q,2]=max(C[q,2],na_twarzy(C[q,0],C[q,1])[2]+.10)
    bl.append(wlos(C,rng.uniform(.11,.18)))
for _ in range(240):           # krzaczaste brwi
    s=rng.choice([-1,1]);u=rng.uniform(0,1);xx=1.5+4.0*u;p=na_twarzy(s*xx,166.45+.35*np.sin(u*2.4)-.35*u+rng.uniform(-.28,.28),.02);d=np.array([s*1.0,.35-.8*u,.35])+rng.normal(0,.25,3);d/=np.linalg.norm(d);t=np.linspace(0,1,4)[:,None];bl.append(wlos(p+d*rng.uniform(.5,1.0)*t,rng.uniform(.045,.075)))
was=zbior(bl)
# ---------- tekstury
src=inspect.getsource(kam.tex_glowa)
def z(a,b):
    global src;assert a in src,a[:60];src=src.replace(a,b)
z("(224,170,150.)","(222,163,141.)");z("(206,112,102)","(202,98,90)");z(".58*g(ax,4.8,1.9)*g(Y,161.6,1.7)+.42*g(ax,0,1.4)*g(Y,160.9,.9)",".50*g(ax,4.8,2.0)*g(Y,160.9,2.2)+.50*g(ax,0,1.7)*g(Y,160.9,1.3)")
z("bg=gora(A)-Y;T=mix(T,c_,np.clip(S(-.7,.5,bg)*S(150.6,152,Y)*(abs(A)<1.75)*(.72+.28*(sz(R,R,1.,5)>-.2)),0,1))","kr_=sz(R,R,1.,5);T=mix(T,(206,186,172),np.clip((1-S(156.5,159.5,Y))*S(150.4,152.6,Y)*(abs(A)<1.35)*(.08+.30*(kr_>.7)),0,1))")
z("fr*np.clip(np.maximum(ws,pd),0,1)*.8","fr*np.clip(ws,0,1)*.7");z("c_=(112,74,54)","c_=(214,196,178)");z("(196,112,108)","(198,108,102)")
z("(66,82,96)","(54,40,32)");z("(126,152,168)","(104,78,58)");z("(104,76,56)","(128,112,102)");z("lm*.8)","lm*.6)")
z("T=mix(T,(98,74,56),np.clip(fd*(.50+.38*(sz(R,R,1.1,11)>0))+S(-.5,.4,Y-L_)*.95,0,1))","T=mix(T,(216,200,188),np.clip(S(1.16,1.55,abs(A)+.05*sz(R,R,5,31))*S(-.8,.8,np.minimum(Y-lo(A),hi(A)-Y))*.75,0,1))")
z("for mx,my in ((4.6,162.6),(-5.2,160.2),(3.9,159.6),(-4.4,168.2)): T=mix(T,(120,72,60),fr*(1-S(.07,.13,np.hypot(X-mx,Y-my))))","""q=lambda c,w:np.exp(-(c/w)**2);zm=(146,84,74)
    T=mix(T,zm,fr*np.clip(.50*q(Y-(162.55+.11*(ax-3.3)**2),.10)*(abs(ax-3.3)<1.7)+.34*q(Y-(161.75+.10*(ax-3.5)**2),.10)*(abs(ax-3.5)<1.6)+.62*q(ax-(2.6+(160.2-Y)*.40),.15)*S(155.8,157,Y)*(1-S(159.8,160.8,Y)),0,1))
    for k_ in range(4): T=mix(T,zm,fr*.38*q((Y-164.3)-(ax-5.1)*(.55-.42*k_)-.05*np.sin(ax*3),.07)*S(5.0,5.3,ax)*(1-S(6.3,7.0,ax)))
    for yy_,f_ in ((168.2,.55),(169.1,.6),(170.0,.45)): T=mix(T,zm,fr*f_*q(Y-yy_-.03*ax**2+.10*np.sin(X*1.7+yy_),.075)*(1-S(3.4,4.8,ax)))
    r_=np.random.default_rng(8)
    for _ in range(26): mx,my,w=r_.uniform(-3.0,3.0),r_.uniform(167,176),r_.uniform(.08,.28);T=mix(T,(176,116,92),.45*(1-S(w*.6,w,np.hypot(A-mx*.5,(Y-my)*.14)*7)))
    T=mix(T,(232,176,154),.25*S(171,174.5,Y))""")
def linia(a): return np.full(np.shape(a),200.)
exec(src)
def tex_koszulka():
    X,Y=pole((-42,42,84,154),(1280,1024));ax=abs(X);o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(38,160,200.));f1,f2,f3=sz(1280,1024,46,60+t),sz(1280,1024,12,62+t),sz(1280,1024,.8,64+t);T*=(1+.035*f1+.020*f2+.018*f3)[...,None];T*=(1-.10*np.clip(np.sin((Y*.5+abs(X+2)*.42)+1.2*np.sin(X*.2)),0,1)*G(Y,104,13))[...,None];l_=lambda d,w=.13:np.exp(-(d/w)**2);T=mix(T,(24,112,148),.7*l_(Y-90.2)*(ax<40))
        if t==0: T=mix(T,(190,226,236),.8*(abs(X-9.5)<.55)*(abs(Y-132.5)<.16))
        o.append(T)
    return img(np.hstack(o))
def tex_spodnie():
    X,Y=pole((-28,28,0,100),(1024,1536));ax=abs(X);o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(103,101,97.));c_=8.5+3.2*np.clip((98-Y)/88,0,1);T*=(1+.05*sz(1024,1536,30,80+t)+.03*sz(1024,1536,7,82+t)+.03*sz(1024,1536,.8,84+t))[...,None];T*=(1-.16*np.clip(np.sin(Y*1.1+(ax-c_)*.5),0,1)*(1-S(13,26,Y))-.12*np.clip(np.sin(Y+(ax-c_)*.7+1),0,1)*G(Y,55,8))[...,None];l_=lambda d,w=.16:np.exp(-(d/w)**2);T=mix(T,(62,61,59),np.clip(l_(ax-c_-6.6,.2)*(Y<92)+l_(X)*(Y>80)+l_(np.where(t==0,ax-15.5+(Y-82)*.25,9),.2)*(Y>80)*(Y<94),0,1)*.8);o.append(T)
    return img(np.hstack(o))
def uszy(s):
    m_=ucho(s);m_.P[:,0]+=s*.72;return m_
KX.NAZWA='Wladys';KX.KAW=[('Glowa',[gl,uszy(1),uszy(-1)],tex_glowa(),None),('Koszulka',[h],tex_koszulka(),None),('Obszycie',obs,None,(34,146,184)),('Obszycie_linia',lin,None,(20,52,76)),('Spodnie',[j],tex_spodnie(),None),('Buty',[bu],None,(62,50,42)),('Podeszwa',[po],None,(40,37,35)),('Skora',[sk_],None,(221,164,142)),('Wlosy',[cap,wlosy],tex_w((196,190,182),(40,42,44),(16,16,14)),None),('Was',[was],tex_w((196,182,164),(42,46,50),(12,14,16)),None)]
if __name__=='__main__': KX.zapisz('/home/claude/post/wladys.glb',175)
