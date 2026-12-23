# pusta butelka 0,5 l (typowa brązowa, bez kapsla), środek układu w miejscu chwytu (8 cm nad dnem)
import numpy as np,json,struct
# profil zewnętrzny (z, r) w cm od dna do wylotu, potem wnętrze szyjki
Z=[(0.35,0),(0.2,1.2),(0.0,2.7),(0.15,3.2),(0.6,3.36),(13.2,3.36),(14.4,3.22),(15.6,2.82),(16.9,2.2),(18.1,1.62),(19.1,1.38),(22.9,1.30),(23.15,1.46),(23.9,1.48),(24.25,1.36),(24.45,1.12),(24.4,0.92),(23.6,0.88),(21.0,0.95)]
ET=(3.6,11.4,3.385)        # etykieta: od, do, promień
S=64;H0=8.0
def obrot(prof,a0=0,a1=2*np.pi,zamk=True):
    prof=np.array(prof,float);t=np.linspace(a0,a1,S+1)[:-1 if zamk else None];n=len(t)
    P=np.array([[r*np.cos(a),r*np.sin(a),z-H0] for z,r in prof for a in t])
    F=[]
    for i in range(len(prof)-1):
        for j in range(n if zamk else n-1):
            a,b,c,d=i*n+j,i*n+(j+1)%n,(i+1)*n+j,(i+1)*n+(j+1)%n;F+=[[a,b,c],[b,d,c]]
    return P,np.array(F)
def normalne(P,F):
    N=np.zeros_like(P);T=P[F];fn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])
    for k in range(3): np.add.at(N,F[:,k],fn)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def rozdziel(prof):   # ostre krawędzie: osobne pasy, żeby normalne się nie rozmywały na wylocie i dnie
    return prof
szk=obrot(Z);z0,z1,r=ET;et=obrot([(z0-.02,r-.03),(z0,r),(z1,r),(z1+.02,r-.03)])
RT=np.array([[1,0,0],[0,0,1],[0,-1,0.]])
D=bytearray();bv=[];ac=[]
def put(a,ty,ct,tg,mm=False):
    while len(D)%4: D.append(0)
    bv.append(dict(buffer=0,byteOffset=len(D),byteLength=a.nbytes,target=tg));D.extend(a.tobytes());d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=ty)
    if mm: d['min']=a.min(0).astype(float).tolist();d['max']=a.max(0).astype(float).tolist()
    ac.append(d);return len(ac)-1
pr=[]
for i,(P,F) in enumerate((szk,et)):
    N=normalne(P,F);uv=np.c_[np.arctan2(P[:,1],P[:,0])/(2*np.pi)+.5,(P[:,2]+H0)/24.5]
    pr.append(dict(attributes=dict(POSITION=put((P@RT.T*.01).astype('<f4'),'VEC3',5126,34962,True),NORMAL=put((N@RT.T).astype('<f4'),'VEC3',5126,34962),TEXCOORD_0=put(uv.astype('<f4'),'VEC2',5126,34962)),indices=put(F.astype('<u4').reshape(-1,1),'SCALAR',5125,34963),material=i))
mt=[dict(name='M_Butelka_Szklo',doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=[.048,.014,.003,1.],metallicFactor=0.,roughnessFactor=.07)),
    dict(name='M_Butelka_Etykieta',pbrMetallicRoughness=dict(baseColorFactor=[.46,.37,.22,1.],metallicFactor=0.,roughnessFactor=.75))]
while len(D)%4: D.append(0)
J=dict(asset=dict(version='2.0',generator='SB4Life'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name='Butelka',mesh=0)],meshes=[dict(name='Butelka',primitives=pr)],materials=mt,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=len(D))])
js=json.dumps(J,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
fn='/home/claude/sb/out/Przedmioty/SB4Life_Butelka.glb'
open(fn,'wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(D))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(D))+b'BIN\0'+bytes(D))
print(fn,'trójkąty',sum(len(F) for _,F in (szk,et)))
