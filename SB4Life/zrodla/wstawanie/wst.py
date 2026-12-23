# wstawanie NPC po przewróceniu: z pleców (Wstaje_plecy) i z brzucha (Wstaje_brzuch). Pliki SB4Life_<imię>.glb (szkielet w cm).
# Układ: y w górę, z = przód, x = lewa. Na plecach głowa jest z tyłu (−z), na brzuchu z przodu (+z). Na końcu biodra stoją nad (0,0).
import sys,json,struct,numpy as np
exec(open('/home/claude/post/siad.py').read().split('def poza(')[0])
from scipy.interpolate import PchipInterpolator as PCH
FPS=30
def kr(K): K=np.array(K,float);f=PCH(K[:,0],K[:,1:]);return lambda t:f(min(max(t,K[0,0]),K[-1,0]))
A_=dict(
 plecy=dict(DL=2.6,
  A=kr([(0,-90),(.4,-90),(1.0,-88),(1.5,-32),(2.1,-6),(2.6,0)]),
  B=kr([(0,0),(.4,0),(1.0,78),(1.5,48),(2.1,12),(2.6,0)]),
  HY=kr([(0,.125),(.4,.125),(1.0,.13),(1.5,.46),(2.1,.86),(2.6,1.0)]),
  HZ=kr([(0,-.40),(.4,-.40),(1.0,-.38),(1.5,-.12),(2.1,-.02),(2.6,0)]),
  FL=kr([(0,.13,.60),(.4,.13,.60),(1.0,.14,.22),(1.5,.13,.06),(2.1,.12,.03),(2.6,.11,.02)]),
  FR=kr([(0,.13,.60),(.5,.13,.60),(1.1,.15,.32),(1.5,.13,-.02),(2.1,.12,.0),(2.6,.11,.0)]),
  WL=kr([(0,0),(.7,0),(1.1,1),(2.6,1)]),WR=kr([(0,0),(.8,0),(1.2,1),(2.6,1)]),
  PLL=kr([(0,0,1,1),(2.6,0,.3,1)]),PLR=kr([(0,0,1,1),(2.6,0,.3,1)]),
  HL=kr([(0,.36,.07,-.42),(.4,.36,.07,-.42),(.8,.36,.07,-.72),(1.1,.36,.07,-.72),(1.5,.30,.10,.28),(2.1,.30,.55,.10),(2.6,.25,.92,.03)]),
  HR=kr([(0,.36,.07,-.42),(.4,.36,.07,-.42),(.85,.36,.07,-.70),(1.1,.34,.08,-.68),(1.5,.22,.50,.22),(2.1,.30,.60,.08),(2.6,.25,.92,.03)]),
  PA=kr([(0,1,0,0),(.8,.4,0,-1),(1.1,.4,0,-1),(1.5,1,0,-.4),(2.6,.3,0,-1)]),
  NE=kr([(0,0),(.4,0),(1.0,12),(1.5,-14),(2.6,0)])),
 brzuch=dict(DL=2.8,
  A=kr([(0,90),(.4,90),(1.0,86),(1.5,74),(2.0,24),(2.8,0)]),
  B=kr([(0,0),(.4,0),(1.0,-34),(1.5,0),(2.0,6),(2.8,0)]),
  HY=kr([(0,.14),(.4,.14),(1.0,.20),(1.5,.56),(2.0,.64),(2.8,1.0)]),
  HZ=kr([(0,.40),(.4,.40),(1.0,.38),(1.5,.10),(2.0,.05),(2.8,0)]),
  FL=kr([(0,.13,-.60),(1.0,.13,-.60),(1.5,.15,-.45),(1.75,.14,-.1),(2.0,.13,.24),(2.5,.12,.08),(2.8,.11,.02)]),
  FR=kr([(0,.13,-.60),(1.0,.13,-.60),(1.5,.15,-.45),(2.0,.14,-.42),(2.45,.12,.0),(2.8,.11,0)]),
  WL=kr([(0,0),(1.5,0),(1.9,1),(2.8,1)]),WR=kr([(0,0),(2.1,0),(2.45,1),(2.8,1)]),
  PLL=kr([(0,0,-.2,1),(2.8,0,.3,1)]),PLR=kr([(0,0,-.2,1),(2.8,0,.3,1)]),
  HL=kr([(0,.36,.07,.40),(.4,.36,.07,.40),(.75,.30,.07,.82),(1.5,.30,.07,.80),(1.75,.28,.30,.55),(2.0,.16,.52,.30),(2.8,.25,.92,.03)]),
  HR=kr([(0,.36,.07,.40),(.4,.36,.07,.40),(.75,.30,.07,.82),(1.5,.30,.07,.80),(1.8,.30,.30,.45),(2.0,.25,.48,.18),(2.8,.25,.92,.03)]),
  PA=kr([(0,1,0,0),(.75,1,.2,-.4),(1.5,1,.2,-.4),(2.0,1,0,-.6),(2.8,.3,0,-1)]),
  NE=kr([(0,-35),(.4,-35),(1.0,-28),(1.5,-30),(2.0,-5),(2.8,0)])))
TORS=('Hips','Spine','Spine1','Spine2','Neck','Head','LeftShoulder','RightShoulder','LeftUpLeg','RightUpLeg')
def przygotuj(s):
    U=s.G0[s.i['Hips']][1,3]/1.04*1.0;L=np.linalg.norm(s.G0[s.i['LeftUpLeg']][:3,3]-s.G0[s.i['LeftFoot']][:3,3])
    tj=[s.i[n] for n in TORS];dom=s.JN[np.arange(len(s.JN)),s.W.argmax(1)];idx=np.where(np.isin(dom,tj))[0][::7]
    return dict(H=s.G0[s.i['Hips']][1,3],L=L,y0=min(s.G0[s.i['LeftFoot']][1,3],s.G0[s.i['RightFoot']][1,3]),idx=idx)
def tors_min(s,idx):
    M=s.G@s.IB;v=np.c_[s.V[idx],np.ones(len(idx))];o=np.zeros(len(idx))
    for k in range(4): o+=s.W[idx,k]*np.einsum('nij,nj->ni',M[s.JN[idx,k]],v)[:,1]
    return o.min()
def klatka(s,P,K,t):
    s.start();FR0={sd:s.G[s.i[sd+'Foot']][:3,:3].copy() for sd in ('Left','Right')};nr=lambda M:M/np.cbrt(np.linalg.det(M))
    H,L=P['H'],P['L'];hb=s.p('Hips');a=float(K['A'](t)[0]);b=float(K['B'](t)[0])
    s.prz('Hips',np.array([0,K['HY'](t)[0]*H-hb[1],K['HZ'](t)[0]*L-hb[2]]));s.obr('Hips',rx(a))
    for n,k in (('Spine',.4),('Spine1',.35),('Spine2',.25)): s.obr(n,rx(b*k))
    m=tors_min(s,P['idx'])
    if m<0: s.prz('Hips',np.array([0,-m,0]))
    for sd,z,F,Wf,Pl in (('Left',1,K['FL'],K['WL'],K['PLL']),('Right',-1,K['FR'],K['WR'],K['PLR'])):
        fx,fz=F(t);T=np.array([z*fx*L,P['y0'],fz*L]);s.ik(sd+'UpLeg',sd+'Leg',sd+'Foot',T,Pl(t))
        G=nr(s.G[s.i[sd+'Foot']][:3,:3]);R=nr(FR0[sd]);w=float(Wf(t)[0]);Q=Ro.from_matrix(R@np.linalg.inv(G)).as_rotvec()*w;s.obr(sd+'Foot',Ro.from_rotvec(Q).as_matrix())
    for sd,z,Hd in (('Left',1,K['HL']),('Right',-1,K['HR'])):
        hx,hy,hz=Hd(t);px,py,pz=K['PA'](t);s.ik(sd+'Arm',sd+'ForeArm',sd+'Hand',np.array([z*hx*L,hy*L,hz*L]),[z*px,py,pz])
        ax=s.p(sd+'HandPinky1')-s.p(sd+'HandIndex1');ax/=np.linalg.norm(ax)
        for f in ('Index','Middle','Ring','Pinky'):
            for k_,w in (('1',14),('2',18),('3',10)): s.obr(sd+'Hand'+f+k_,Ro.from_rotvec(ax*np.radians(w*z)).as_matrix())
    ne=float(K['NE'](t)[0]);s.obr('Neck',rx(ne*.5));s.obr('Head',rx(ne*.5))
def dopisz(f,o):
    s=Post(f);P=przygotuj(s);J=s.J;B=bytearray(s.B)
    for nazwa,K in (('Wstaje_plecy',A_['plecy']),('Wstaje_brzuch',A_['brzuch'])):
        N=int(round(K['DL']*FPS))+1;t=np.linspace(0,K['DL'],N).astype('<f4');KK=[]
        for x in t: klatka(s,P,K,float(x));KK.append(s.lok())
        J['animations']=[a for a in J['animations'] if a['name']!=nazwa]
        def put(a,ty):
            while len(B)%4: B.append(0)
            J['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes));B.extend(a.tobytes());d=dict(bufferView=len(J['bufferViews'])-1,componentType=5126,count=len(a),type=ty)
            if ty=='SCALAR': d.update(min=[float(a.min())],max=[float(a.max())])
            J['accessors'].append(d);return len(J['accessors'])-1
        ti=put(t,'SCALAR');sa=[];ch=[]
        for i,j in enumerate(s.jn):
            if s.par[i]<0: continue
            Q=np.array([k[i][1] for k in KK])
            for r in range(1,N):
                if Q[r]@Q[r-1]<0: Q[r]*=-1
            for arr,ty,pa in ((Q,'VEC4','rotation'),(np.array([k[i][0] for k in KK]),'VEC3','translation')): sa.append(dict(input=ti,output=put(arr.astype('<f4'),ty),interpolation='LINEAR'));ch.append(dict(sampler=len(sa)-1,target=dict(node=j,path=pa)))
        J['animations'].append(dict(name=nazwa,samplers=sa,channels=ch))
    while len(B)%4: B.append(0)
    J['buffers'][0]['byteLength']=len(B);js=json.dumps(J,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(o,'wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(B))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(B))+b'BIN\0'+bytes(B))
    print(o.split('/')[-1],'L=%.0f H=%.0f'%(P['L'],P['H']),[a['name'] for a in J['animations']])
if __name__=='__main__':
    for k in (sys.argv[1:] or ['Kamyk']): dopisz('/mnt/user-data/outputs/Import_postacie/SB4Life_%s.glb'%k,'/home/claude/wst/SB4Life_%s.glb'%k)
