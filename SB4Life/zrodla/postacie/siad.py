# Dokłada postaci drugą animację „Siedzi” (na krawędzi, nogi zwisają). Początek układu = krawędź siedziska, przód = +Z.
import json,struct,numpy as np
from scipy.spatial.transform import Rotation as Ro
def rx(a): return Ro.from_euler('x',a,degrees=True).as_matrix()
def ry(a): return Ro.from_euler('y',a,degrees=True).as_matrix()
def rz(a): return Ro.from_euler('z',a,degrees=True).as_matrix()
def mr(a,b):
    """najkrótszy obrót a na b"""
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);c=np.cross(a,b);s=np.linalg.norm(c);k=a@b
    if s<1e-9: return np.eye(3)
    return Ro.from_rotvec(c/s*np.arctan2(s,k)).as_matrix()
class Post:
    def __init__(s,f):
        b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];s.J=J=json.loads(b[20:20+n]);s.B=b[28+n:][:J['buffers'][0]['byteLength']]
        def acc(i):
            a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']];t={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']];w=np.dtype(t).itemsize*k;o=v.get('byteOffset',0)+a.get('byteOffset',0);q=v.get('byteStride') or w
            return np.frombuffer(s.B,np.uint8)[(o+np.arange(a['count'])[:,None]*q+np.arange(w)).ravel()].tobytes() if q!=w else s.B[o:o+w*a['count']],t,k
        s.acc=lambda i:(lambda r:np.frombuffer(r[0],r[1]).reshape(-1,r[2]))(acc(i))
        K=J['skins'][0];s.jn=K['joints'];s.nm=[J['nodes'][j]['name'].split(':')[-1].rsplit('_',1)[0] for j in s.jn];s.IB=s.acc(K['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype(float);s.G0=np.linalg.inv(s.IB)
        ix={j:i for i,j in enumerate(s.jn)};s.par=[-1]*len(s.jn)
        for i,j in enumerate(s.jn):
            for c in J['nodes'][j].get('children',[]):
                if c in ix: s.par[ix[c]]=i
        s.i={n:i for i,n in enumerate(s.nm)};s.V=[];s.W=[];s.JN=[]
        for p in J['meshes'][0]['primitives']:
            a=p['attributes'];w=s.acc(a['WEIGHTS_0']).astype(float);w=w/(255 if s.J['accessors'][a['WEIGHTS_0']]['componentType']==5121 else 1);s.V.append(s.acc(a['POSITION']).astype(float));s.W.append(w/w.sum(1,keepdims=True));s.JN.append(s.acc(a['JOINTS_0']).astype(int))
        s.V,s.W,s.JN=map(np.vstack,(s.V,s.W,s.JN));s.kol=sorted(range(len(s.jn)),key=lambda i:s.gl(i))
    def gl(s,i): return 0 if s.par[i]<0 else 1+s.gl(s.par[i])
    def start(s): s.G=s.G0.copy()
    def pod(s,i): return [k for k in range(len(s.jn)) if s._w(k,i)]
    def _w(s,k,i):
        while k>=0:
            if k==i: return True
            k=s.par[k]
        return False
    def obr(s,n,R):
        i=s.i[n];c=s.G[i][:3,3].copy();M=np.eye(4);M[:3,:3]=R;M[:3,3]=c-R@c
        for k in s.pod(i): s.G[k]=M@s.G[k]
    def prz(s,n,v):
        for k in s.pod(s.i[n]): s.G[k][:3,3]+=v
    def p(s,n): return s.G[s.i[n]][:3,3].copy()
    def cel(s,n,dz,v): s.obr(n,mr(s.p(dz)-s.p(n),np.array(v,float)))
    def ik(s,a,b,c,T,bieg):
        """ręka: bark a, łokieć b, dłoń c do punktu T; bieg – w którą stronę łokieć"""
        A=s.p(a);l1=np.linalg.norm(s.p(b)-A);l2=np.linalg.norm(s.p(c)-s.p(b));v=T-A;L=min(np.linalg.norm(v),(l1+l2)*.995);v/=np.linalg.norm(v);x=(l1*l1-l2*l2+L*L)/(2*L);h=np.sqrt(max(l1*l1-x*x,0));u=np.array(bieg,float);u-=v*(u@v);u/=np.linalg.norm(u);E=A+v*x+u*h;s.cel(a,b,E-A);s.cel(b,c,A+v*L-E)
    def skora(s):
        M=s.G@s.IB;v=np.c_[s.V,np.ones(len(s.V))];o=np.zeros((len(v),3))
        for k in range(4): o+=s.W[:,k:k+1]*np.einsum('nij,nj->ni',M[s.JN[:,k]],v)[:,:3]
        return o
    def lok(s):
        o=[]
        for i in range(len(s.jn)):
            M=s.G[i] if s.par[i]<0 else np.linalg.inv(s.G[s.par[i]])@s.G[i];k=np.cbrt(np.linalg.det(M[:3,:3]));o.append((M[:3,3],Ro.from_matrix(M[:3,:3]/k).as_quat()))
        return o
def poza(s,c,f):
    """c – ustawienia osoby, f – faza 0..1"""
    S=lambda k=1,o=0:np.sin(2*np.pi*(k*f+o));s.start();s.obr('Hips',rx(-c['odchyl']));s.obr('Spine',rx(c['garb']*.4+.5*S(2)));s.obr('Spine1',rx(c['garb']*.35+.7*S(2)));s.obr('Spine2',rx(c['garb']*.25))
    for k,(sd,z) in enumerate((('Left',1),('Right',-1))):
        a=np.radians(c['rozkrok']);g=np.radians(c['udo']);s.cel(sd+'UpLeg',sd+'Leg',[z*np.sin(a)*np.cos(g),-np.sin(g),np.cos(a)*np.cos(g)]);sw=np.radians(c['lydka'][k]+c['macha'][k]*S(2,.25*k));s.cel(sd+'Leg',sd+'Foot',[z*.04,-np.cos(sw),np.sin(sw)]);s.obr(sd+'Foot',rx(c['stopa']+3*S(2,.1+.25*k)))
    s.prz('Hips',np.array([0,c['dy'],c['dz']])-s.p('Hips')*[0,1,1])
    for k,(sd,z) in enumerate((('Left',1),('Right',-1))):
        t=c['reka'][k];U,K=s.p(sd+'UpLeg'),s.p(sd+'Leg')
        if t=='kolano': T=U+(K-U)*c['naudzie']+[-z*1.0,c['gruboscuda'],-4];b=[z*1.,-.15,-.5]
        else: T=np.array([z*c['szer'],5.5,c['dz']-13.]);b=[z*.5,0,-1.]
        s.ik(sd+'Arm',sd+'ForeArm',sd+'Hand',T,b);h=s.p(sd+'HandMiddle1')-s.p(sd+'Hand');s.obr(sd+'Hand',mr(h,np.array([z*.1,-.28,1.]) if t=='kolano' else np.array([z*.9,-.12,-.1 if t!='kolano' else 1.])))
        if t=='kolano':
            for q in ('Index','Middle','Ring','Pinky'): s.obr(sd+'Hand'+q+'1',rx(24));s.obr(sd+'Hand'+q+'2',rx(26))
    s.obr('Neck',rx(c['glowa']*.4));s.obr('Head',ry(c['patrz']+c['obrot']*S(1,c['faza']))@rx(c['glowa']*.6+2*S(1,.3)))
def stoj(s,c,f):
    """spokojne stanie: oddech, przenoszenie ciężaru, rozglądanie się"""
    S=lambda k=1,o=0:np.sin(2*np.pi*(k*f+o));s.start();w=1.1*S(1,c['faza'])
    s.obr('Spine',rx(c['sgarb']*.5+.4*S(2))@rz(-.5*w));s.obr('Spine1',rx(c['sgarb']*.5+.7*S(2)));s.obr('Spine2',rx(-.3*S(2)))
    st0={q:s.p(q+'Foot') for q in ('Left','Right')};s.prz('Hips',np.array([w,-.5,0]))
    for sd,z in (('Left',1),('Right',-1)):
        s.ik(sd+'UpLeg',sd+'Leg',sd+'Foot',np.array([z*c['stopy'],st0[sd][1],st0[sd][2]+c['krok']*z]),[z*.25,0,1.]);a=s.G[s.i[sd+'Foot']][:3,:3];R=s.G0[s.i[sd+'Foot']][:3,:3];k=np.cbrt(np.linalg.det(a));s.obr(sd+'Foot',ry(z*c['palce'])@(R/np.cbrt(np.linalg.det(R)))@np.linalg.inv(a/k))
    for k,(sd,z) in enumerate((('Left',1),('Right',-1))):
        t=c['dlon'][k];B=s.p('Hips')
        if t=='bok': T=np.array([B[0]+z*(c['bok']+.5*S(2)),84.,2.+1.0*S(1,.2*k)]);b=[z*.6,0,-1.]
        elif t=='biodro': T=np.array([B[0]+z*(c['bok']-5.),103.,1.5]);b=[z*1.,0,-.55]
        else: T=np.array([B[0]+z*6.5,104.,c['brzuch']+.5*S(2)]);b=[z*1.,-.3,-.35]
        s.ik(sd+'Arm',sd+'ForeArm',sd+'Hand',T,b);h=s.p(sd+'HandMiddle1')-s.p(sd+'Hand');s.obr(sd+'Hand',mr(h,np.array([0,-1.,.12] if t=='bok' else [-z*.55,-.25,.8] if t=='biodro' else [-z*1.,-.15,.25])))
        if t=='bok': s.obr(sd+'Hand',ry(-z*70))
        for q in ('Index','Middle','Ring','Pinky'):
            v=s.p(sd+'Hand'+q+'1')-s.p(sd+'Hand');o=np.cross(v,s.p(sd+'HandIndex1')-s.p(sd+'HandPinky1'));ax_=s.p(sd+'HandPinky1')-s.p(sd+'HandIndex1');ax_/=np.linalg.norm(ax_);g=18 if t=='bok' else 12;s.obr(sd+'Hand'+q+'1',Ro.from_rotvec(ax_*np.radians(g*z)).as_matrix());s.obr(sd+'Hand'+q+'2',Ro.from_rotvec(ax_*np.radians(g*1.3*z)).as_matrix())
    s.obr('Neck',rx(2));s.obr('Head',ry(c['obrot']*1.4*S(1,c['faza']))@rx(2+2*S(1,.3)))
def idz(s,c,f,amp=1.):
    """krok w miejscu; f – faza 0..1, S – droga stopy w podporze (jednostki modelu), podpora 60% cyklu"""
    S=c['krokS']*amp;wz=lambda o=0:np.sin(2*np.pi*(f+o));cz=lambda k=1,o=0:np.cos(2*np.pi*(k*f+o));s.start();st0={q:s.p(q+'Foot') for q in ('Left','Right')}
    s.obr('Hips',ry(-c['biodra']*amp*cz())@rz(c['bujanie']*amp*wz())@rx(c['pochyl']))
    s.obr('Spine',ry(c['biodra']*.9*amp*cz())@rz(-c['bujanie']*.9*amp*wz())@rx(c['sgarb']*.5));s.obr('Spine1',ry(c['biodra']*.55*amp*cz())@rz(-c['bujanie']*.25*amp*wz())@rx(c['sgarb']*.5));s.obr('Spine2',ry(c['biodra']*.35*amp*cz()))
    s.prz('Hips',np.array([c['kolysz']*amp*wz(),-(1.2+c['opad']*amp)-c['skok']*amp*cz(2,-.04),0]));bl=[]
    sm=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
    for sd,z,o in (('Left',1,0.),('Right',-1,.5)):
        p=(f+o)%1;A0=st0[sd];hy=A0[1]+1.
        def podpora(p):
            th=-c['pieta']*amp*(1-sm(0,.10,p))+c['palec']*amp*sm(.36,.60,p)**1.3;zz=S*(.5-p/.6);of=np.array([0,-hy,-4.]) if th<0 else np.array([0,-hy,9.5]);piv=np.array([0,0,zz])+of;a=piv+rx(th)@(-of);return np.array([0,a[1]+0.,a[2]]),th
        if p<.6: a,th=podpora(p)
        else:
            u=(p-.6)/.4;a0,t0=podpora(.6);a1,t1=podpora(0.);v=S/.6*.4;h=np.array([2*u**3-3*u**2+1,u**3-2*u**2+u,-2*u**3+3*u**2,u**3-u**2]);a=a0*h[0]+a1*h[2]+np.array([0,0,-v*.55])*(h[1]+h[3]);a[1]=a0[1]*(1-sm(0,.8,u))+a1[1]*sm(.2,1,u)+c['stopaH']*amp*np.sin(np.pi*u)**1.2;th=t0*(1-sm(0,.55,u))+t1*sm(.45,1.,u)
        up=np.interp(p,np.linspace(0,1,33),c['_lift'])*amp if '_lift' in c else 0.;X=z*c['stopyI']+0*z;T=np.array([X,A0[1]+a[1]+up,A0[2]+a[2]]);s.ik(sd+'UpLeg',sd+'Leg',sd+'Foot',T,[z*np.sin(np.radians(c['palce'])),0,1.]);bl.append(np.linalg.norm(s.p(sd+'Foot')-T))
        q=s.G[s.i[sd+'Foot']][:3,:3];R=s.G0[s.i[sd+'Foot']][:3,:3];s.obr(sd+'Foot',ry(z*c['palce'])@rx(th)@(R/np.cbrt(np.linalg.det(R)))@np.linalg.inv(q/np.cbrt(np.linalg.det(q))))
        if .36<p<.72: s.obr(sd+'ToeBase',rx(-th*.8))
    for sd,z,o in (('Left',1,.5),('Right',-1,0.)):
        sh=s.p(sd+'Arm');R_=np.linalg.norm(s.p(sd+'ForeArm')-sh)+np.linalg.norm(s.p(sd+'Hand')-s.p(sd+'ForeArm'));ph=np.radians(c['receA']+c['receS']*amp*cz(1,o+.02));r=R_*(.965-.05*(1+np.sin(ph*2.2))/2);T=sh+np.array([0,-np.cos(ph)*r,np.sin(ph)*r]);T[0]=z*c['bok']+c['kolysz']*amp*wz()*.6;s.ik(sd+'Arm',sd+'ForeArm',sd+'Hand',T,[z*.45,0,-1.])
        v=s.p(sd+'Hand')-s.p(sd+'ForeArm');v/=np.linalg.norm(v);h=s.p(sd+'HandMiddle1')-s.p(sd+'Hand');s.obr(sd+'Hand',mr(h,v+np.array([-z*.12,0,.12])));s.obr(sd+'Hand',ry(-z*70))
        ax_=s.p(sd+'HandPinky1')-s.p(sd+'HandIndex1');ax_/=np.linalg.norm(ax_)
        for q in ('Index','Middle','Ring','Pinky'): s.obr(sd+'Hand'+q+'1',Ro.from_rotvec(ax_*np.radians(26*z)).as_matrix());s.obr(sd+'Hand'+q+'2',Ro.from_rotvec(ax_*np.radians(34*z)).as_matrix())
    s.obr('Neck',rx(-c['pochyl']*.5));s.obr('Head',rx(-c['pochyl']*.4+1.2*cz(2,.1)));return bl
def wyrownaj(s,c):
    """podnosi stopę tam, gdzie podeszwa wchodziłaby w ziemię"""
    s.start();g=s.skora()[:,1].min();m=[(sum(s.W[:,q]*np.isin(s.JN[:,q],[s.i[sd+n] for n in ('Foot','ToeBase','Toe_End')]) for q in range(4))>.6) for sd in ('Left',)][0];L=np.zeros(33)
    for _ in range(3):
        c['_lift']=L.copy()
        for i in range(32): idz(s,c,i/32);e=s.skora()[m][:,1].min()-g;p=i/32;L[i]+= -e if (p<.6 or e<0) else 0
        L[32]=L[0]
    c['_lift']=L;print('wyrownanie',np.round(L[::4],1))
CH0=dict(krokS=66,TI=1.02,biodra=6,bujanie=2.5,kolysz=1.4,opad=1.6,skok=1.5,pochyl=3,pieta=20,palec=36,stopaH=5,stopyI=8.5,receA=2,receS=24,tempo=1.,proby=0,strona=1)
CHOD=dict(pck=dict(CH0,krokS=67,TI=1.04,bujanie=3.0,kolysz=1.9,stopyI=10,receS=22,pochyl=1),matew=dict(CH0,krokS=68,TI=1.0,bujanie=2.2,kolysz=1.2,stopyI=8,receS=26,pochyl=2,strona=-1),pepula=dict(CH0,krokS=64,TI=1.06,biodra=8,bujanie=3.4,kolysz=2.3,stopyI=11,receS=25,pochyl=0),sordyl=dict(CH0),kamyk=dict(CH0,tempo=1.15,strona=-1,krokS=60,TI=1.14,bujanie=3.6,kolysz=2.6,stopyI=12,receS=19,biodra=7,pochyl=1),bastula=dict(CH0,proby=1,tempo=1.05,krokS=58,TI=.96,bujanie=4,kolysz=2.4,stopyI=11.5,receS=22,biodra=8,pochyl=2),wladys=dict(CH0,tempo=1.45,krokS=46,TI=1.24,bujanie=5.2,kolysz=3.8,stopyI=12.5,receS=13,biodra=5,pochyl=5,pieta=10,palec=22,stopaH=3.5,opad=2.2,skok=1.1))
def spacer(s,c,skm,trasa,zt,fps=15,stoiA=4.,stoiB=5.):
    """cała trasa w jednej animacji: stoi, idzie, obraca się, wraca. trasa – punkty (x wschód, y północ) w m; początek układu = pierwszy punkt"""
    P=np.array(trasa,float)
    for _ in range(4): P=np.vstack([P[:1],np.vstack([np.vstack([.75*a+.25*b,.25*a+.75*b]) for a,b in zip(P[:-1],P[1:])]),P[-1:]])
    l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=l[-1];v=c['krokS']*skm/(.6*c['TI']);pt=lambda d:np.array([np.interp(d,l,P[:,0]),np.interp(d,l,P[:,1])])
    def kier(d,z): a,b=pt(max(0,d-.45)),pt(min(L,d+.45));e=(b-a)*z;return np.arctan2(e[0],-e[1])
    r=1.0;tw=L/v+r;tn=2.8;T=stoiA+stoiB+2*tw+2*tn;N=int(round(T*fps))+1;t=np.linspace(0,T,N);fa=0.;d=0.;K=[];h=s.i['Hips'];z0=zt(*P[0]);sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1));Gr=s.G0[0];dt=T/(N-1);slad=[]
    for i,x in enumerate(t):
        x=x%T;w=0.;ob=0.
        if x<stoiA: d,th=0.,kier(0,1)
        elif x<stoiA+tw: u=x-stoiA;w=sm(u/r)*sm((tw-u)/r);d=min(L,v*(max(0,u-r/2) if u>r else u*u/(2*r)))if u<tw-r else L-v*(tw-u)**2/(2*r);th=kier(d,1)
        elif x<stoiA+tw+stoiB: d,th=L,kier(L,1)
        elif x<stoiA+tw+stoiB+tn: q=(x-stoiA-tw-stoiB)/tn;d=L;th=kier(L,1)+np.pi*sm(q);ob=np.sin(np.pi*q)**.6
        elif x<stoiA+2*tw+stoiB+tn: u=x-stoiA-tw-stoiB-tn;w=sm(u/r)*sm((tw-u)/r);q=min(L,v*(max(0,u-r/2) if u>r else u*u/(2*r))) if u<tw-r else L-v*(tw-u)**2/(2*r);d=L-q;th=kier(d,1)+np.pi
        else: q=(x-stoiA-2*tw-stoiB-tn)/tn;d=0.;th=kier(0,1)+np.pi+np.pi*sm(q);ob=np.sin(np.pi*q)**.6
        fa+=dt/c['TI']*max(w,.8*ob);stoj(s,c,(x/6.)%1.);A=s.lok();am=max(w,.28*ob)
        if am>1e-3:
            idz(s,c,fa%1.,max(.05,am));B=s.lok();g=min(1.,max(w,ob)*1.6);C=[]
            for (p1,q1),(p2,q2) in zip(A,B): q2=q2 if q1@q2>0 else -q2;q=q1*(1-g)+q2*g;C.append((p1*(1-g)+p2*g,q/np.linalg.norm(q)))
            A=C
        p=pt(d);M=np.eye(4);M[:3,:3]=ry(np.degrees(th));M[:3,3]=np.array([p[0]-P[0][0],zt(*p)-z0,-(p[1]-P[0][1])])/skm
        H=np.eye(4);H[:3,:3]=Ro.from_quat(A[h][1]).as_matrix();H[:3,3]=A[h][0];R0=Gr.copy();k=np.cbrt(np.linalg.det(R0[:3,:3]));H=np.linalg.inv(R0)@M@R0@H;A=list(A);A[h]=(H[:3,3],Ro.from_matrix(H[:3,:3]/np.cbrt(np.linalg.det(H[:3,:3]))).as_quat());K.append(A);slad.append((*p,th))
    print('spacer',round(L,1),'m',round(T,1),'s',N,'klatek');return t.astype('<f4'),K,T
def zrob(f,o,c,N=41,T=4.,trasa=None,H=None):
    s=Post(f);c=dict(c)
    # wysokość bioder: najniższy punkt ud i pośladków ma leżeć na betonie
    c.update(dy=0,dz=0,gruboscuda=8);poza(s,c,0);v=s.skora();z=s.p('Leg' if 'Leg' in s.i else 'LeftLeg')[2];w=np.zeros(len(v));ud=[s.i[n] for n in ('Hips','LeftUpLeg','RightUpLeg')]
    for k in range(4): w+=s.W[:,k]*np.isin(s.JN[:,k],ud)
    m=(w>.8)&(v[:,2]<z-9);c['dz']=-(z-c['zwis']);c['dy']=-np.percentile(v[m][:,1],1.5)-.4;pu=(w>.8)&(v[:,2]>z*.55)&(v[:,2]<z*.8);c['gruboscuda']=float(np.percentile(v[pu][:,1],97))-float((s.p('LeftUpLeg')*.33+s.p('LeftLeg')*.67)[1])+3.5
    t=np.linspace(0,T,N).astype('<f4');K=[]
    for x in t: poza(s,c,float(x)/T);K.append(s.lok())
    T2=6.;t2=np.linspace(0,T2,61).astype('<f4');K2=[]
    for x in t2: stoj(s,c,float(x)/T2);K2.append(s.lok())
    c.update(CHOD[f.split('.')[0]]);wyrownaj(s,c);SP=[]
    if trasa: SP=[spacer(s,c,abs(s.J['nodes'][0]['matrix'][0]),*trasa)[:2]]
    n3=33;t3=np.linspace(0,c['TI'],n3).astype('<f4');K3=[];bl=[]
    for i in range(n3): bl.append(idz(s,c,(i/(n3-1))%1.));K3.append(s.lok())
    skm=abs(J0['nodes'][0]['matrix'][0]) if (J0:=s.J) else 0;print('chod',f,'predkosc m/s',round(c['krokS']*skm/(.6*c['TI']),2),'blad stop cm',np.max(bl).round(2))
    (ta,KA),(tb,KB),Dp=skoki(s,c,H/skm)
    # pętla na rampie: siedzi, zeskakuje, postoi, wskakuje
    fp=12;PET=[];Ls=[];Lt=[]
    for i in range(int(T*fp)): poza(s,c,(i/fp/T)%1);Ls.append(s.lok())
    for i in range(int(T2*fp)): stoj(s,c,(i/fp/T2)%1);s.prz('Hips',Dp);Lt.append(s.lok())
    PET=Ls*7+KB[:-1:2]+Lt+KA[:-1:2];PET.append(PET[0]);tr=np.arange(len(PET)).astype('<f4')/fp
    poza(s,c,0);v=s.skora();print(f,'biodra',round(c['dy'],1),'zakres',v.min(0).round(),v.max(0).round(),'udo',round(c['gruboscuda'],1))
    J=s.J;B=bytearray(s.B)
    def put(a,ty):
        while len(B)%4: B.append(0)
        J['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes));B.extend(a.tobytes());d=dict(bufferView=len(J['bufferViews'])-1,componentType=5126,count=len(a),type=ty)
        if ty=='SCALAR': d.update(min=[float(a.min())],max=[float(a.max())])
        J['accessors'].append(d);return len(J['accessors'])-1
    def anim(nazwa,t,K):
        N=len(K);ti=put(t,'SCALAR');sa=[];ch=[]
        for i,j in enumerate(s.jn):
            if s.par[i]<0: continue
            q=np.array([k[i][1] for k in K])
            for r in range(1,N):
                if q[r]@q[r-1]<0: q[r]*=-1
            sa.append(dict(input=ti,output=put(q.astype('<f4'),'VEC4'),interpolation='LINEAR'));ch.append(dict(sampler=len(sa)-1,target=dict(node=j,path='rotation')))
            if s.nm[i]=='Hips' or i==s.kol[1]: sa.append(dict(input=ti,output=put(np.array([k[i][0] for k in K]).astype('<f4'),'VEC3'),interpolation='LINEAR'));ch.append(dict(sampler=len(sa)-1,target=dict(node=j,path='translation')))
            else:                       # stałe przesunięcie kości, jak w bindzie
                sa.append(dict(input=ti,output=put(np.array([k[i][0] for k in K]).astype('<f4'),'VEC3'),interpolation='LINEAR'));ch.append(dict(sampler=len(sa)-1,target=dict(node=j,path='translation')))
        return dict(name=nazwa,samplers=sa,channels=ch)
    J['animations']=J['animations'][:1];J['animations'][0]['name']='Gotowy_do_bojki';J['animations']+=[anim('Siedzi',t,K),anim('Stoi',t2,K2),anim('Idzie',t3,K3),anim('Siada',ta,KA),anim('Zeskakuje',tb,KB),anim('Rampa',tr,PET)]+[anim('Spacer',a,b) for a,b in SP];J['buffers'][0]['byteLength']=len(B)
    while len(B)%4: B.append(0)
    J['buffers'][0]['byteLength']=len(B);js=json.dumps(J,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(o,'wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(B))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(B))+b'BIN\0'+bytes(B))
W0=dict(odchyl=6,garb=20,rozkrok=20,udo=4,lydka=(4,-3),macha=(5,4),stopa=14,zwis=8,reka=('kolano','kolano'),naudzie=.66,szer=34,glowa=4,patrz=0,obrot=10,faza=0,sgarb=4,stopy=12,krok=1.5,palce=9,bok=27,brzuch=24,dlon=('bok','bok'))
KTO=dict(pck=dict(W0,rozkrok=22,garb=18,odchyl=8,patrz=10,obrot=12,faza=.5,reka=('beton','kolano'),szer=40,bok=29),matew=dict(W0,rozkrok=18,garb=24,odchyl=4,patrz=-8,obrot=12,faza=.15,bok=27,macha=(7,6)),pepula=dict(W0,rozkrok=23,garb=16,odchyl=9,patrz=-12,obrot=16,faza=.8,reka=('kolano','beton'),szer=44,bok=33,stopy=14,sgarb=1,dlon=('bok','bok')),wladys=dict(W0,dlon=('biodro','bok'),sgarb=7,stopy=13,bok=29,rozkrok=24,garb=20,odchyl=8,patrz=8,obrot=16,macha=(2,2),faza=.45,naudzie=.72),sordyl=dict(W0,bok=26,reka=('beton','kolano'),patrz=-20,garb=12,odchyl=10,lydka=(8,0),szer=40),kamyk=dict(W0,bok=32,stopy=15,rozkrok=25,patrz=20,garb=22,macha=(3,3),faza=.3,obrot=14),bastula=dict(W0,bok=33,stopy=14,dlon=('bok','bok'),rozkrok=17,patrz=2,obrot=24,macha=(11,10),lydka=(10,2),garb=16,faza=.6,szer=38))
from scipy.interpolate import PchipInterpolator as PCH
def skoki(s,c,H,fps=24):
    """H – wysokość siedziska nad ziemią w jednostkach modelu. Zwraca Siada i Zeskakuje; układ jak w Siedzi (krawędź = 0)"""
    sm=lambda a,b,v:float(np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1)));nog=('UpLeg','Leg','Foot')
    stoj(s,c,0.);g=s.skora()[:,1].min();v=s.skora();tul=(abs(v[:,0])<20)&(v[:,1]>84)&(v[:,1]<128);zf=-v[tul][:,2].min()+2.5;D=np.array([0,-H-g,zf])
    hs=s.p('Hips')+D;ST={(sd,n):s.p(sd+n)+D for sd in ('Left','Right') for n in nog+('Hand','ForeArm')};FR={sd:s.G[s.i[sd+'Foot']][:3,:3].copy() for sd in ('Left','Right')};dl=np.linalg.norm(s.p('LeftLeg')-s.p('LeftUpLeg'))+np.linalg.norm(s.p('LeftFoot')-s.p('LeftLeg'))
    def A_stoi():
        stoj(s,c,0.);s.prz('Hips',D);return s.lok()
    poza(s,c,0.);SI={(sd,n):s.p(sd+n) for sd in ('Left','Right') for n in nog+('Hand','ForeArm')};SF={sd:s.G[s.i[sd+'Foot']][:3,:3].copy() for sd in ('Left','Right')};LS=s.lok();LT=A_stoi();dy,dz=c['dy'],c['dz'];zl=-11.
    def mieszaj(A,B,g):
        o=[]
        for (p1,q1),(p2,q2) in zip(A,B): q2=q2 if q1@q2>0 else -q2;q=q1*(1-g)+q2*g;o.append((p1*(1-g)+p2*g,q/np.linalg.norm(q)))
        return o
    def klatka(hp,lean,w,rece,wr,glowa,pal,mach,bok=0.):
        """hp biodra, lean pochylenie, w 0=nogi na ziemi 1=zwisają, rece – cele dłoni, wr 0..1 jak mocno oparte"""
        s.start();s.obr('Hips',rx(lean*.45));s.obr('Spine',rx(lean*.25)@rz(bok));s.obr('Spine1',rx(lean*.2));s.obr('Spine2',rx(lean*.1));s.prz('Hips',hp-s.p('Hips'))
        for k,(sd,z) in enumerate((('Left',1),('Right',-1))):
            U=s.p(sd+'UpLeg');T=ST[sd,'Foot'].copy();T[1]=max(T[1]+pal*.12,U[1]-dl*.985);s.ik(sd+'UpLeg',sd+'Leg',sd+'Foot',T,[z*.3,0,1.]);d1,d2=s.p(sd+'Leg')-U,s.p(sd+'Foot')-s.p(sd+'Leg')
            a=np.radians(c['rozkrok']);e=np.radians(c['udo']);sw=np.radians(c['lydka'][k]+mach*(1 if k else -.7));e1=np.array([z*np.sin(a)*np.cos(e),-np.sin(e),np.cos(a)*np.cos(e)]);e2=np.array([z*.04,-np.cos(sw),np.sin(sw)]);m=lambda p,q:(p/np.linalg.norm(p))*(1-w)+q*w
            s.cel(sd+'UpLeg',sd+'Leg',m(d1,e1));s.cel(sd+'Leg',sd+'Foot',m(d2,e2));q=s.G[s.i[sd+'Foot']][:3,:3];nr=lambda M:M/np.cbrt(np.linalg.det(M));r1,r2=Ro.from_matrix(rx(pal)@nr(FR[sd])),Ro.from_matrix(nr(SF[sd]));R=(r1*Ro.from_rotvec((r1.inv()*r2).as_rotvec()*w)).as_matrix();s.obr(sd+'Foot',R@np.linalg.inv(nr(q)))
        for k,(sd,z) in enumerate((('Left',1),('Right',-1))):
            s.ik(sd+'Arm',sd+'ForeArm',sd+'Hand',rece[k],[z*(.55+.3*wr),.1*wr,-1.]);v=s.p(sd+'Hand')-s.p(sd+'ForeArm');v/=np.linalg.norm(v);h=s.p(sd+'HandMiddle1')-s.p(sd+'Hand');s.obr(sd+'Hand',mr(h,v*(1-wr)+np.array([z*.55,-.12,.75])*wr))
            q=s.p(sd+'HandIndex1')-s.p(sd+'HandPinky1');n=np.cross(s.p(sd+'HandMiddle1')-s.p(sd+'Hand'),q)*z       # dłoń płasko na betonie
            if n@np.array([0,1,0])<0: n=-n
            ax_=s.p(sd+'HandMiddle1')-s.p(sd+'Hand');ax_/=np.linalg.norm(ax_);u=np.array([0,1.,0])-ax_*ax_[1];n=n-ax_*(n@ax_);s.obr(sd+'Hand',Ro.from_rotvec(Ro.from_matrix(mr(n,u)).as_rotvec()*wr).as_matrix())
        s.obr('Neck',rx(-lean*.35));s.obr('Head',ry(glowa)@rx(-lean*.35))
        return s.lok()
    te=c['tempo'];kr=lambda K:(lambda K:PCH(K[:,0],K[:,1:]))(np.array(K,float));Pe=[np.array([z*(c['bok']+1.),4.6,-6.5]) for z in (1,-1)];Pd=[np.array([z*(c['bok']+3.),4.6,-24.]) for z in (1,-1)]
    ys,zs=hs[1],hs[2];o=c['proby']*1.05
    # --- siadanie
    K=[(0,ys,zs,0),(.55,ys-1.5,zs-1,9),(.95,ys-15,zs-1.5,24)]
    for n in range(c['proby']): b=1.05*n;K+=[(1.22+b,ys+3.5,zs-1.5,12),(1.42+b,ys+15,zs-2,18),(1.66+b,ys-4,zs-1,16),(2.0+b,ys-(15+3*(n+1)),zs-1.5,27)]
    K+=[(1.20+o,ys+3.5,zs-2,12),(1.46+o,max(dy+7,ys+12),zs-7,26),(1.72+o,dy,zl,24),(1.84+o,dy+.5,zl,20),(2.15+o,dy,zl,16),(2.40+o,dy+2.4,(zl+dz)/2,20),(2.68+o,dy,dz,14),(3.5+o,dy,dz,8)]
    f=kr(K);T=3.5+o;N=int(round(T*te*fps))+1;A1=[]
    for x in np.linspace(0,T,N):
        hy,hz,le=f(x);u=x-o;w=sm(1.24,1.60,u);wr=sm(.25,.55,x)*(1-sm(2.75,3.2,u));rc=[]
        for k,sd in enumerate(('Left','Right')):
            a=ST[sd,'Hand'];p=a+(Pe[k]-a)*sm(.12,.55,x)+np.array([0,9.,0])*np.sin(np.pi*np.clip((x-.12)/.43,0,1));q=sm(2.12,2.42,u);p=p+(Pd[k]-Pe[k])*q+np.array([0,4.,0])*np.sin(np.pi*np.clip((u-2.12)/.3,0,1));q=sm(2.72,3.3,u);p=p+(SI[sd,'Hand']-p)*q+np.array([0,7.,3.])*np.sin(np.pi*np.clip((u-2.72)/.58,0,1));rc.append(p)
        skok=max([np.sin(np.pi*np.clip((x-1.22-1.05*n)/.42,0,1)) for n in range(c['proby'])]+[0.]);pal=34*sm(1.02,1.24,u)*(1-sm(1.3,1.5,u))+30*skok+8*sm(.95,1.,x)*0
        L=klatka(np.array([0,hy,hz]),le,w,rc,wr,32*np.sin(np.pi*np.clip((x-.05)/.75,0,1))*c['strona'],pal,26*np.exp(-max(0,u-1.6)*1.7)*np.sin(max(0,u-1.5)*7.5)*w,0)
        L=mieszaj(L,LT,1-sm(0,.3,x));L=mieszaj(L,LS,sm(T-.75,T,x));A1.append(L)
    t1=np.linspace(0,T*te,N).astype('<f4')
    # --- zeskok
    Pf=[np.array([z*(c['bok']+1.),4.6,-10.]) for z in (1,-1)];yl=ys-17
    K=[(0,dy,dz,8),(.5,dy,dz,14),(.78,dy+2.2,(dz+zl)/2,20),(1.05,dy,zl,22),(1.3,dy+1.5,-4,26),(1.5,dy+1.,zs-9,24),(1.72,max(ys+1,dy-22),zs-1,18),(1.95,yl,zs+1,27),(2.3,ys-5,zs,12),(2.75,ys,zs,2),(3.1,ys,zs,0)]
    f=kr(K);T=3.1;N=int(round(T*te*fps))+1;A2=[]
    for x in np.linspace(0,T,N):
        hy,hz,le=f(x);w=1-sm(1.18,1.66,x);wr=sm(.15,.5,x)*(1-sm(1.5,1.75,x));rc=[]
        for k,(sd,z) in enumerate((('Left',1),('Right',-1))):
            a=SI[sd,'Hand'];p=a+(Pd[k]-a)*sm(.05,.45,x)+np.array([0,7.,0])*np.sin(np.pi*np.clip((x-.05)/.4,0,1));q=sm(.78,1.05,x);p=p+(Pf[k]-Pd[k])*q+np.array([0,3.5,0])*np.sin(np.pi*q);b=np.array([z*(c['bok']+16),hy+14,hz+10]);p=p+(b-p)*sm(1.45,1.75,x);p=p+(ST[sd,'Hand']-p)*sm(1.95,2.6,x);rc.append(p)
        L=klatka(np.array([0,hy,hz]),le,w,rc,wr,0,30*sm(1.4,1.6,x)*(1-sm(1.72,1.86,x)),-14*np.sin(np.pi*np.clip((x-.5)/.6,0,1)))
        L=mieszaj(L,LS,1-sm(0,.4,x));L=mieszaj(L,LT,sm(T-.6,T,x));A2.append(L)
    t2=np.linspace(0,T*te,N).astype('<f4');return (t1,A1),(t2,A2),D
def teren():
    Z=np.load('/home/claude/sb/prev.npz')['Z'];S=252
    def zt(x,y): i,j=int(np.floor(x+S)),int(np.floor(y+S));a,b=x+S-i,y+S-j;return float(Z[j,i]*(1-a)*(1-b)+Z[j,i+1]*a*(1-b)+Z[j+1,i]*(1-a)*b+Z[j+1,i+1]*a*b)+.055
    return zt
if __name__=='__main__':
    TRASY=dict(wladys=([(-15.2,19.1),(-19.0,19.4),(-22.4,18.9),(-25.1,19.8),(-26.5,21.0)],teren()))
    import sys
    for k,c in KTO.items():
        if len(sys.argv)>1 and k not in sys.argv[1:]: continue
        zrob(k+'.glb',k+'_s.glb',c,trasa=TRASY.get(k),H=dict(kamyk=1.116,bastula=1.147,sordyl=1.181).get(k,1.14))
