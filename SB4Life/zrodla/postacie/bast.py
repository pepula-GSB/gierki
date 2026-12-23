import sys,inspect;sys.path.insert(0,'/home/claude/post')
import akt
from akt import *
import kam
from kam import pier,wlos,zbior,rurka,tex_w
import akt as KX
rng=kam.rng
B0=U+.82*DG+.18*DB;KX.B0=B0;bx_,by_,bz_=B0.T;base=M(B0,WD,np.stack([DG,DB],1),FU);ln=lambda d,w=.16:np.exp(-(d/w)**2)
# ---------- bluza
h=base.cut(by_-89.3);h=h.cut(70.5-abs(h.P[:,0]));h=h.cut(151-h.P[:,1]);h=h.cut(np.maximum(146.8-h.P[:,1],np.hypot(h.P[:,0],h.P[:,2]+3)-8.2));h=h.sub();h.gladz(2);X,Y,Z_=h.P.T;ax=abs(X);arm=S(19,27,ax)*(Y>122);tor=1-arm
of=1.4+tor*(1.1*G(Y,99,5)-.5*(1-S(93.5,96,Y))+.5)+arm*(1.5*S(24,34,ax)*(1-S(65.5,67.3,ax))+.7*G(ax,61,4.5)+.35*S(50,58,ax)*(ax<66))
fo=tor*(.36*np.sin(Y*.75+X*.18+1.4*np.sin(X*.27))*G(Y,101,8)+.24*szum(h.P,.5,3))+arm*(.40*np.sin(ax*1.25+Z_*.5+.8*np.sin(Y*1.1))*G(ax,60,6)+.34*np.sin(ax*.9+Y*.8)*G(ax,46,5)+.28*np.sin(ax*.8+Y*.8)*G(ax,24,6));pk=((ax<12)&(Z_>0)&(Y>95.5)&(Y<110))*.5
nn=h.N();rd=np.c_[X,0*X,(Z_+1.5)*1.15];rd/=np.linalg.norm(rd,axis=1,keepdims=True)+1e-9;q_=(tor*(1-S(92,102,Y)))[:,None];nn=nn*(1-q_)+rd*q_;nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;h.P=h.P+nn*(of+fo*S(94,96,Y)*(1-S(66.5,67.5,ax)*arm)+pk)[:,None];h.gladz(1,.35);h.grubosc(.9);h.przodtyl((-76,76,86,154))
# ---------- spodnie dresowe ze ściągaczem
j=base.cut(97.5-by_);j=j.cut(j.P[:,1]-12.5);j=j.sub();j.gladz(2);X,Y,Z_=j.P.T;s_=np.sign(X);lx=X-s_*(8+4*np.clip((98-Y)/88,0,1));inn=np.clip(-lx*s_/8,0,1)
of=.55+(1.5*(1-S(78,92,Y))+.5*G(Y,52,9))*S(15.5,18,Y)+1.5*G(Y,19,3);fo=.42*np.sin(Y*1.05+lx*.5+.8*np.sin(lx*.6))*G(Y,22,6)+.34*np.sin(Y*.9+lx*.7+1)*G(Y,54,7)+.3*np.cos(np.arctan2(lx,Z_+2)*5+s_)*G(Y,70,14)+.24*szum(j.P,.45,9)
j.P=j.P+j.N()*((of+fo*S(15.5,17.5,Y))*(1-.55*inn*S(60,80,Y)))[:,None];j.grubosc(.6);j.przodtyl((-28,28,8,100))
# ---------- buty trekkingowe
f=base.cut(15.5-by_);bu=f.cut(f.P[:,1]-2.2);po=f.cut(2.4-f.P[:,1]);bu=bu.sub();X,Y,Z_=bu.P.T;bu.P=bu.P+bu.N()*(1.05+.5*G(Y,3,2)+.5*S(6,11,Z_)+.35*G(Y,14.5,1.2))[:,None];bu.grubosc(.6);bu.P[:,1]=np.where(bu.P[:,1]<2.75,1.3,bu.P[:,1])
q=po.N();q[:,1]=0;q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9;po.P=po.P+q*(1.85+.35*(np.sin(po.P[:,2]*3)>0))[:,None];po.P[:,1]=np.where(po.P[:,1]<1.1,-1.2,2.45);ranta(po,q)
g_=lambda m_:np.minimum(7.4+.10*(m_.P[:,2]+4)-m_.P[:,1],13.2-m_.P[:,2]-.2*m_.P[:,1]+.8*abs(abs(m_.P[:,0])-12)*0);zam=bu.cut(g_(bu));cie=bu.cut(-g_(bu))
sznb=[];BV=bu.P
for s in (-1,1):
    def na(x_,y_): i=np.argsort((BV[:,0]-x_)**2+(BV[:,1]-y_)**2+(BV[:,2]<-6)*1e4)[:40];return BV[i[np.argmax(BV[i,2])]]
    for i_ in range(5):
        y0=8.3+1.2*i_
        for a,b in ((-1.9,1.9),(1.9,-1.9)):
            A,B_=na(s*12+a,y0),na(s*12+b,y0+1.3);t=np.linspace(0,1,6)[:,None];C=A+(B_-A)*t;C[:,2]+=.35+.35*np.sin(t[:,0]*np.pi);P,F_,_=rurka(C,.15,4);sznb.append(one(P,F_,('Left' if s>0 else 'Right')+'Foot',None,None,KX.blisko(P)))
# ---------- dłonie
rece=base.cut(abs(bx_)-66)
# ---------- głowa
KY=kam.KY;KW=np.array([6.9,6.6,6.4,6.3,6.3,6.5,7.05,7.45,7.55,7.4,7.3,7.15,6.3,4.6,2.5,.02]);KF=np.array([1.8,2.6,3.7,5.6,7.9,8.75,8.8,8.6,8.35,8.2,8.7,8.5,7.2,4.9,2.2,-1.7]);KB=np.array([-10.8,-10.3,-10.1,-10,-10.1,-10.2,-10.6,-11.1,-11.6,-11.9,-11.9,-11.5,-10.2,-8,-5,-1.75]);KX.fW,KX.fF,KX.fB=PI(KY,KW),PI(KY,KF),PI(KY,KB)
def rzezba(x,y):
    a=abs(x);g=lambda v,m,s:np.exp(-((v-m)/s)**2/2);t=np.clip((165.5-y)/5.0,0,1)
    o=-.95*g(a,3.05,1.3)*g(y,164.5,1.0)-.3*g(a,1.6,.6)*g(y,164.9,1.0)+.58*g(a,3.15,1.05)*g(y,164.4,.6)+.14*g(a,3.15,1.3)*g(y,165.0,.22)+.12*g(a,3.15,1.2)*g(y,163.25,.28)
    o=o+.62*g(a,2.9,2.2)*g(y,166.3,.7);o=o+(.45+1.75*t**1.15)*(1-S(165.2,166.8,y))*S(159.5,160.5,y)*np.exp(-(a/(.68+.60*t))**2/1.6)+.95*g(a,1.42,.46)*g(y,160.75,.55)+.45*g(a,0,.9)*g(y,161.1,.65)
    o=o+.62*g(a,4.7,1.6)*g(y,161.4,1.4)-.24*g(a-2.0-(160.2-y)*.42,0,.3)*S(157.3,158,y)*(1-S(159.8,160.8,y))
    o=o+.34*g(a,0,1.9)*g(y,158.15,.30)+.48*g(a,0,1.6)*g(y,157.15,.38)-.40*g(a,0,2.2)*g(y-.02*a**2,157.62,.15)-.28*g(a,2.6,.45)*g(y,157.75,.45)-.35*g(a,0,1.8)*g(y,156.05,.42)+.42*g(a,0,1.8)*g(y,154.5,.9);return o
KX.rzezba=rzezba;gx,gz=glowa(kam.AA,kam.Yg) if 0 else (None,None)
YY_=kam.YY_;AA,Yg=np.meshgrid(A_,YY_);gx,gz=glowa(AA,Yg);HP=np.c_[gx.ravel(),Yg.ravel(),gz.ravel()];gl=one(HP,kam.HF,'Head',np.c_[(AA.ravel()/np.pi+1)/2,1-(Yg.ravel()-145)/31.5]);ne=1-S(148.5,153,HP[:,1]);gl.W[:]=0;gl.W[:,jn('Head')]=1-ne;gl.W[:,jn('Neck')]=ne;gl.D=KX.blisko(HP)*(.6*(1-S(156,162,HP[:,1])))[:,None,None];spojne(gl,np.array([0,163,-1.7]))
# ---------- kaptur: stojący, z wycięciem w V z przodu
def kolo(a):
    b=.5-.5*np.cos(a);return np.array([9.0*np.sin(a)*(1-.06*b),147.6+4.0*np.sin(a)**2*(1-.35*b)+2.2*b-1.9*(1-b)**4,-4.2+np.cos(a)*(10.9 if np.cos(a)>0 else 8.4)])
def kaptur2():
    k1,k2=72,20;o=[]
    for a in np.linspace(0,2*np.pi,k1,endpoint=False):
        b=.5-.5*np.cos(a);c=kolo(a);u=np.array([np.sin(a),0,np.cos(a)]);rr=1.35+1.6*b+.5*np.sin(a)**2;rh=2.5+1.3*b+1.0*np.sin(a)**2
        for t in np.linspace(0,2*np.pi,k2,endpoint=False): q=1+.07*np.sin(3*t+5*a)+.05*np.sin(8*a+t);o.append(c+u*np.cos(t)*rr*q+np.array([0,1,0])*np.sin(t)*rh*q+u*(.55+.5*b)*np.sin(t))
    F_=np.array([[i*k2+v,((i+1)%k1)*k2+v,((i+1)%k1)*k2+(v+1)%k2] for i in range(k1) for v in range(k2)]+[[i*k2+v,((i+1)%k1)*k2+(v+1)%k2,i*k2+(v+1)%k2] for i in range(k1) for v in range(k2)]);P=np.array(o);m1=one(P,F_,'',None,{'Spine2':.8,'Neck':.2},KX.blisko(P));T=np.cross(P[F_[0][1]]-P[F_[0][0]],P[F_[0][2]]-P[F_[0][0]])
    if T@(P[F_[0]].mean(0)-P[:k2].mean(0))<0: m1.F=m1.F[:,::-1]
    return m1
kap=[kaptur2(),KX.kaptur()[1]];kap[1].P+=[0,1.0,-2.6]
ks=[];HP_=h.P
for s,dl in ((1,17.5),(-1,16)):
    yy=np.linspace(146.2,146.2-dl,18);C=np.array([[s*(2.5+.30*np.sin((v-140)*.35)+.05*(146.2-v)),v,0] for v in yy])
    for c in C: i=np.argsort((HP_[:,0]-c[0])**2+(HP_[:,1]-c[1])**2+(HP_[:,2]<0)*1e4)[:4];c[2]=HP_[i,2].max()+.38
    C[:4,2]=np.maximum(C[:4,2],[8.7,8.6,8.2,7.4]);C[1:-1,2]=.5*C[1:-1,2]+.25*(C[2:,2]+C[:-2,2]);P,F_,_=rurka(C,.36,6);ks.append(one(P,F_,'Spine2',None,None,KX.blisko(P)));P,F_,_=rurka([C[-1]+[0,.2,0],C[-1]-[0,1.7,0]],.42,6);ks.append(one(P,F_,'Spine2',None,None,KX.blisko(P)))
# ---------- włosy: krótkie, zaczesane do przodu
def linia(a): a=abs(a);return np.interp(a,[0,.35,.7,.98,1.2,1.42,1.75,2.1,2.6,np.pi],[170.1,169.9,169.5,168.2,165.6,164.6,165.2,162.2,159.6,159.2])
KX.linia=linia;AG,TG=np.meshgrid(np.linspace(-np.pi,np.pi,73),np.linspace(0,1,22));yy=linia(AG)-.3+(176.45-linia(AG)+.3)*TG**.8;cx,cz=glowa(AG,yy);nr=np.c_[cx.ravel(),(yy.ravel()-165),cz.ravel()+1.7];nr/=np.linalg.norm(nr,axis=1,keepdims=True);P=np.c_[cx.ravel(),yy.ravel(),cz.ravel()];P=P+nr*(.04+.25*S(0,2,yy.ravel()-linia(AG).ravel())+.75*S(167.5,171,yy.ravel()))[:,None];i=np.array([a*73+b for a in range(21) for b in range(72)]);cap=one(P,np.r_[np.c_[i,i+1,i+74],np.c_[i,i+74,i+73]],'Head',np.c_[np.full(len(P),.4),np.full(len(P),.22)]);spojne(cap,np.array([0,166,-1.7]))
wl=[]
for _ in range(20000):
    if len(wl)>=820: break
    v=rng.normal(0,1,3);v/=np.linalg.norm(v);a=np.arctan2(v[0],v[2]);y0=165.2+11.2*v[1]
    if y0<linia(a)+.1 or y0>176.4: continue
    x0,z0=glowa(np.array(a),np.array(y0));n_=np.array([float(x0),(y0-165.5)*1.1,float(z0)+1.7]);n_/=np.linalg.norm(n_);gr=float(S(167.5,171.5,y0));p0=np.array([float(x0),y0,float(z0)])+n_*(.15+.75*gr);d=np.array([.22,-.35-.5*(1-gr),1.0*gr+.15])+rng.normal(0,.20,3);d-=n_*(d@n_);d/=np.linalg.norm(d)+1e-9;L_=rng.uniform(1.7,2.6)*gr+rng.uniform(.7,1.1)*(1-gr);t=np.linspace(0,1,6)[:,None];C=p0+d*L_*t+n_*L_*(.20*np.sin(t*2.6)-.18*t**2)+n_*.1
    e=1-((C-[0,165.2,-1.7])**2/np.array([7.6,11.4,10.4])**2).sum(1);fx=e>-.02;C[fx]+=n_*.25
    if C[:,2].max()>5.5: C[:,1]=np.maximum(C[:,1],168.7+.25*np.sin(C[:,0]*2.2))
    wl.append(wlos(C,rng.uniform(.24,.36)*(.55+.45*gr)))
wlosy=zbior(wl)
bl=[]
for _ in range(620):
    a=rng.normal(0,.34) if rng.random()<.8 else rng.uniform(-1.2,1.2)
    if abs(a)>1.25: continue
    y0=rng.uniform(151.8,155.7-.2*abs(a));x0,z0=glowa(np.array(a),np.array(y0));o_=np.array([np.sin(a),0,np.cos(a)]);p0=np.array([float(x0),y0,float(z0)])+o_*.02;L_=rng.uniform(.35,.8)*(.45+.75*np.exp(-(a/.4)**2));d=np.array([0,-1,0])+o_*.45+rng.normal(0,.22,3);d/=np.linalg.norm(d);t=np.linspace(0,1,4)[:,None];bl.append(wlos(p0+d*L_*t,rng.uniform(.06,.10)))
zar=zbior(bl)
# ---------- tekstury
src=inspect.getsource(kam.tex_glowa)
def z(a,b):
    global src;assert a in src,a[:60];src=src.replace(a,b)
z("(224,170,150.)","(228,178,158.)");z("fr*.35*(np.exp(-((Y-169.3","fr*.0*(np.exp(-((Y-169.3");z(".58*g(ax,4.8,1.9)","(.50)*g(ax,4.6,1.9)")
z("bg=gora(A)-Y;T=mix(T,c_,np.clip(S(-.7,.5,bg)*S(150.6,152,Y)*(abs(A)<1.75)*(.72+.28*(sz(R,R,1.,5)>-.2)),0,1))","kr_=sz(R,R,1.,5);T=mix(T,(136,98,78),np.clip(S(156.2,155.0,Y*0+Y)*0+(1-S(154.6,156.6,Y+.6*np.clip(1.0-abs(A),0,1)))*S(150.2,152.4,Y)*(abs(A)<1.45)*(.26+.34*(kr_>.3))+np.exp(-(A/.36)**2)*(1-S(155.0,156.0,Y))*S(151,152.6,Y)*.45,0,1))")
z("fr*np.clip(np.maximum(ws,pd),0,1)*.8","fr*np.clip(np.maximum(ws,pd*.8),0,1)*(.16+.22*(kr_>.2))");z("c_=(112,74,54)","c_=(132,92,72)")
z("ug=157.5+.045*ax**2;top=158.25+.06*g(ax,.6,.4)-.10*g(ax,0,.2)+.0*ax-.05*ax**2+.045*ax**2;dol=156.5+.105*ax**2.2","ug=157.62+.02*ax**2;top=158.2+.08*g(ax,.55,.35)-.10*g(ax,0,.2)-.055*ax**2;dol=156.72+.11*ax**2.2");z("(ax<2.95)","(ax<2.7)");z("(1-S(2.5,2.9,ax))","(1-S(2.2,2.65,ax))");z("lm*.8)","lm*.66)");z("(196,112,108)","(196,120,112)")
z("e=ax-3.3;gp=164.86","e=ax-3.15;gp=164.76");z("dp=164.02+.09*e**2","dp=164.04+.085*e**2");z("np.sign(X)*3.3","np.sign(X)*3.15");z("sr=166.35+.42*np.sin","sr=166.05+.34*np.sin");z("(104,76,56)","(112,82,62)");z("np.interp","np.interp") if "np.interp" in src else None
z("fd=S(161.5,169,Y)","fd=S(160.0,164.5,Y+3.5*(abs(A)>1.9))");z("(98,74,56)","(104,78,60)");z("for mx,my in ((4.6,162.6),(-5.2,160.2),(3.9,159.6),(-4.4,168.2))","for mx,my in ((-4.9,159.4),)")
exec(src)
def tex_bluza():
    X,Y=pole((-76,76,86,154),(2048,1024));ax=abs(X);o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(203,175,139.));f1,f2,f3=sz(2048,1024,40,70+t),sz(2048,1024,9,72+t),sz(2048,1024,.8,74+t);T*=(1+.030*f1+.016*f2+.018*f3)[...,None];T*=(1-.10*np.clip(np.sin(Y*.75+X*.18+1.4*np.sin(X*.27)),0,1)*G(Y,101,8)*(ax<24)-.13*np.clip(np.sin(ax*1.25+.8*np.sin(Y*1.1)),0,1)*G(ax,60,6)*(Y>122))[...,None];cs=(156,129,97)
        T=mix(T,cs,np.clip(ln(ax-20.5-.06*(Y-140),.2)*(Y>118)*.8+ln(Y-94.6)*.9*(ax<28)+ln(ax-67)*.9*(Y>120),0,1));T*=(1-.07*(Y<94.6)*(np.sin(X*9)>0))[...,None];T*=(1-.07*(ax>67)*(Y>120)*(np.sin(Y*9)>0))[...,None]
        if t==0:
            kr=np.where(Y>101,ax-(12.5-(Y-101)*.62),ax-12.5);T=mix(T,cs,np.clip(ln(kr,.2)*((Y>95)&(Y<110))+ln(Y-110,.2)*(ax<6.9),0,1)*.95);T=mix(T,(166,132,94),.4*np.exp(-np.clip(kr,0,9)/.8)*(kr>0)*((Y>95)&(Y<110)))
            b=Image.new('L',(260,160),0);from PIL import ImageDraw,ImageFont;ImageDraw.Draw(b).text((130,80),'SB',fill=255,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',128),anchor='mm');b=np.asarray(b.resize((66,62)))/255.;cx_,cy_=int((9.5+76)/152*2048),int((154-133)/68*1024);T[cy_-31:cy_+31,cx_-33:cx_+33]=mix(T[cy_-31:cy_+31,cx_-33:cx_+33],(52,42,36),b*.95)
        nd=S(.75,1.15,sz(2048,1024,11,90+t)+.35*sz(2048,1024,4,92+t))*S(49,52,ax)*(1-S(63,65.5,ax))*(Y>120)*(X>0);T=mix(T,(58,60,84),nd*.85);o.append(T)
    return img(np.hstack(o))
def tex_spodnie():
    X,Y=pole((-28,28,8,100),(1024,1536));ax=abs(X);o=[]
    for t in (0,1):
        T=np.full((*X.shape,3),(200,172,137.));c_=8.5+3.2*np.clip((98-Y)/88,0,1);T*=(1+.030*sz(1024,1536,30,80+t)+.018*sz(1024,1536,7,82+t)+.018*sz(1024,1536,.8,84+t))[...,None];T*=(1-.12*np.clip(np.sin(Y*1.05+(ax-c_)*.5),0,1)*G(Y,22,6)-.08*np.clip(np.sin(Y*.9+(ax-c_)*.7+1),0,1)*G(Y,54,7))[...,None];T=mix(T,(152,120,84),np.clip(ln(X,.16)*(Y>84)+ln(Y-15.4,.2)+ln(np.where(t==0,ax-15.5+(Y-82)*.25,9),.2)*(Y>80)*(Y<94),0,1)*.8);T*=(1-.07*(Y<15.4)*(np.sin(X*9)>0))[...,None];o.append(T)
    return img(np.hstack(o))
def wieksza(m_,k=1.075):
    c=np.array([0,150.,-3.5]);w=S(148.5,155,m_.P[:,1])[:,None];m_.P=m_.P+(m_.P-c)*(k-1)*w;return m_
uszy=[]
for s in (1,-1): m_=ucho(s);m_.P[:,0]+=s*.42;uszy.append(m_)
tg=tex_glowa();GL=[wieksza(m_) for m_ in (gl,*uszy)];WL=[wieksza(cap),wieksza(wlosy)];ZA=[wieksza(zar)]
KX.NAZWA='Bastula';KX.KAW=[('Glowa',GL,tg,None),('Bluza',[h],tex_bluza(),None),('Kaptur',kap,None,(201,173,137)),('Sznurki',ks,None,(24,24,28)),('Spodnie',[j],tex_spodnie(),None),('Buty',[cie],None,(44,43,44)),('Buty_panele',[zam],None,(128,116,100)),('Sznurowki',sznb,None,(208,200,184)),('Podeszwa',[po],None,(38,37,38)),('Skora',[rece],None,(227,176,156)),('Wlosy',WL,tex_w((74,55,41),(64,52,40),(40,33,24)),None),('Zarost',ZA,tex_w((92,62,46),(60,42,32),(30,22,16)),None)]
if __name__=='__main__': KX.zapisz('/home/claude/post/bastula.glb',160)
