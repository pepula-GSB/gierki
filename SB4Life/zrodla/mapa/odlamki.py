# odłamki butelki: szyjka, dno i dwa kawałki ścianki (to samo szkło co butelka), środek każdego w (0,0,0)
import numpy as np,json,struct
R=3.36;T=.25;rng=np.random.default_rng(4)
def pas(a0,a1,z,r_in,r_out,S=10):
    """kawałek ścianki walca między kątami a0..a1, wysokości z[kąt] (dół, góra) — zamknięta bryła"""
    t=np.linspace(a0,a1,S);lo=np.interp(t,[a0,(a0+a1)/2,a1],z[0]);hi=np.interp(t,[a0,(a0+a1)/2,a1],z[1])
    P=[];F=[]
    for r in (r_out,r_in):
        for i in range(S): P+=[[r*np.cos(t[i]),r*np.sin(t[i]),lo[i]],[r*np.cos(t[i]),r*np.sin(t[i]),hi[i]]]
    P=np.array(P);n=2*S
    for i in range(S-1):
        a,b,c,d=2*i,2*i+1,2*i+2,2*i+3;F+=[[a,c,b],[b,c,d]];a,b,c,d=n+2*i,n+2*i+1,n+2*i+2,n+2*i+3;F+=[[a,b,c],[b,d,c]]
        F+=[[2*i,n+2*i,2*i+2],[2*i+2,n+2*i,n+2*i+2],[2*i+1,2*i+3,n+2*i+1],[2*i+3,n+2*i+3,n+2*i+1]]
    F+=[[0,1,n],[1,n+1,n],[2*S-2,n+2*S-2,2*S-1],[2*S-1,n+2*S-2,n+2*S-1]]
    return P,np.array(F)
def obrot(prof,S=14):
    prof=np.array(prof,float);t=np.linspace(0,2*np.pi,S+1)[:-1];P=np.array([[r*np.cos(a),r*np.sin(a),z] for z,r in prof for a in t]);F=[]
    for i in range(len(prof)-1):
        for j in range(S): a,b,c,d=i*S+j,i*S+(j+1)%S,(i+1)*S+j,(i+1)*S+(j+1)%S;F+=[[a,b,c],[b,d,c]]
    return P,np.array(F)
czesci={
 'Odlamek_szyjka':obrot([(17.6,1.9),(18.4,1.55),(19.1,1.38),(22.9,1.30),(23.15,1.46),(23.9,1.48),(24.25,1.36),(24.45,1.12),(24.4,.92),(23.6,.88),(18.6,1.2),(17.4,1.5)]),
 'Odlamek_dno':obrot([(2.6,3.0),(1.6,3.36),(.6,3.36),(.15,3.2),(0,2.7),(.2,1.2),(.35,0),(.6,0.01),(.6,2.9),(2.0,3.1)]),
 'Odlamek_a':pas(0,1.1,[[4,6,4.5],[9,11.5,8.5]],R-T,R),
 'Odlamek_b':pas(2.2,2.9,[[7,8.5,6],[13.5,12,14]],R-T,R),
}
RT=np.array([[1,0,0],[0,0,1],[0,-1,0.]]);D=bytearray();bv=[];ac=[];me=[];no=[]
def put(a,ty,ct,tg,mm=False):
    while len(D)%4: D.append(0)
    bv.append(dict(buffer=0,byteOffset=len(D),byteLength=a.nbytes,target=tg));D.extend(a.tobytes());d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=ty)
    if mm: d['min']=a.min(0).astype(float).tolist();d['max']=a.max(0).astype(float).tolist()
    ac.append(d);return len(ac)-1
for nm,(P,F) in czesci.items():
    P=P-(P.min(0)+P.max(0))/2;T_=P[F];fn=np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]);N=np.zeros_like(P)
    for k in range(3): np.add.at(N,F[:,k],fn)
    N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    me.append(dict(name=nm,primitives=[dict(attributes=dict(POSITION=put((P@RT.T*.01).astype('<f4'),'VEC3',5126,34962,True),NORMAL=put((N@RT.T).astype('<f4'),'VEC3',5126,34962)),indices=put(F.astype('<u4').reshape(-1,1),'SCALAR',5125,34963),material=0)]))
    no.append(dict(name=nm,mesh=len(me)-1))
mt=[dict(name='M_Butelka_Szklo',doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=[.048,.014,.003,1.],metallicFactor=0.,roughnessFactor=.07))]
while len(D)%4: D.append(0)
J=dict(asset=dict(version='2.0',generator='SB4Life'),scene=0,scenes=[dict(nodes=list(range(len(no))))],nodes=no,meshes=me,materials=mt,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=len(D))])
js=json.dumps(J,separators=(',',':')).encode();js+=b' '*(-len(js)%4);fn='/home/claude/sb/out/Przedmioty/SB4Life_Odlamki.glb'
open(fn,'wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(D))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(D))+b'BIN\0'+bytes(D));print(fn,[m['name'] for m in me])
