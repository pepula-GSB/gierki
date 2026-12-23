# model gracza: to samo co NPC, ale szkielet bez skali w kości głównej i bez animacji
import json,struct,numpy as np,sys
def mat(n):
    if 'matrix' in n: return np.array(n['matrix'],float).reshape(4,4).T
    M=np.eye(4);q=n.get('rotation',[0,0,0,1]);x,y,z,w=q
    R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    M[:3,:3]=R*np.array(n.get('scale',[1,1,1]));M[:3,3]=n.get('translation',[0,0,0]);return M
def rob(imie):
    b=open('/home/claude/post/%s_s.glb'%imie,'rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);B=b[28+n:]
    CT={5121:np.uint8,5123:np.uint16,5125:np.uint32,5126:np.float32};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
    def get(i):
        a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);d=np.dtype(CT[a['componentType']]);c=NC[a['type']];st=v.get('byteStride',0)
        assert not st or st==d.itemsize*c; return np.frombuffer(B,d,a['count']*c,o).reshape(a['count'],c).copy()
    N=J['nodes'];par={c:i for i,x in enumerate(N) for c in x.get('children',[])}
    def W(i,f): return (W(par[i],f) if i in par else np.eye(4))@f(N[i])
    sk=J['skins'][0];jt=sk['joints'];ib=get(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype(float)
    C=np.array([W(j,mat)@ib[k] for k,j in enumerate(jt)]);print(imie,'odchylka macierzy',abs(C-C[0]).max(),'C',C[0].round(4).tolist(),'rodzic korzenia',par.get(jt[0]),N[0].get('name'),[N[i].get('name') for i in range(3)])
    Wold=[C[0]@np.linalg.inv(ib[k]) for k in range(len(jt))]      # poza, w której zrobiono skórę (T)
    # nowe węzły: bez skali, pozycje w metrach
    Wn=[]
    for M in Wold: U,_,V=np.linalg.svd(M[:3,:3]);Q=np.eye(4);Q[:3,:3]=U@V;Q[:3,3]=M[:3,3];Wn.append(Q)
    from scipy.spatial.transform import Rotation as Ro
    idx={j:k for k,j in enumerate(jt)};nod=[]
    for k,j in enumerate(jt):
        p=par.get(j);L=(np.linalg.inv(Wn[idx[p]]) if p in idx else np.eye(4))@Wn[k];q=Ro.from_matrix(L[:3,:3]).as_quat()
        x=dict(name=N[j]['name'],translation=[float(v) for v in L[:3,3]],rotation=[float(v) for v in q]);ch=[idx[c] for c in N[j].get('children',[]) if c in idx]
        if ch: x['children']=ch
        nod.append(x)
    out=bytearray();bv=[];ac=[]
    def put(arr,ct,ty,mm=False,tg=None):
        while len(out)%4: out.append(0)
        o=len(out);out.extend(arr.tobytes());v=dict(buffer=0,byteOffset=o,byteLength=arr.nbytes)
        if tg: v['target']=tg
        bv.append(v);a=dict(bufferView=len(bv)-1,componentType=ct,count=len(arr),type=ty)
        if mm: a.update(min=[float(x) for x in arr.min(0)],max=[float(x) for x in arr.max(0)])
        ac.append(a);return len(ac)-1
    c=C[0];L3=c[:3,:3];s=np.cbrt(np.linalg.det(L3));R3=L3/s;me=[]
    for m in J['meshes']:
        pr=[]
        for p in m['primitives']:
            A={}
            for k,i in p['attributes'].items():
                a=J['accessors'][i];v=get(i)
                if k=='POSITION': v=(v@L3.T+c[:3,3]).astype(np.float32)
                elif k=='NORMAL': v=(v@R3.T).astype(np.float32)
                A[k]=put(v,a['componentType'],a['type'],k=='POSITION',34962)
            q=dict(attributes=A,material=p['material'])
            if 'indices' in p: a=J['accessors'][p['indices']];q['indices']=put(get(p['indices']),a['componentType'],'SCALAR',False,34963)
            pr.append(q)
        me.append(dict(name='Gracz_'+imie.capitalize(),primitives=pr))
    for im in J.get('images',[]):
        v=J['bufferViews'][im['bufferView']];d=np.frombuffer(B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']],np.uint8)
        while len(out)%4: out.append(0)
        bv.append(dict(buffer=0,byteOffset=len(out),byteLength=len(d)));out.extend(d.tobytes());im['bufferView']=len(bv)-1
    I=put(np.array([np.linalg.inv(M).T.ravel() for M in Wn],np.float32),5126,'MAT4')
    nod.append(dict(name='Gracz_'+imie.capitalize(),mesh=0,skin=0))
    G=dict(asset=J['asset'],scene=0,scenes=[dict(nodes=[0,len(nod)-1])],nodes=nod,meshes=me,skins=[dict(joints=list(range(len(jt))),skeleton=0,inverseBindMatrices=I)],materials=J['materials'],accessors=ac,bufferViews=bv,buffers=[dict(byteLength=len(out))])
    for k in ('textures','images','samplers','extensionsUsed'): 
        if k in J: G[k]=J[k]
    assert par.get(jt[0]) not in idx
    h=json.dumps(G,separators=(',',':')).encode();h+=b' '*(-len(h)%4);out.extend(b'\0'*(-len(out)%4))
    f='/mnt/user-data/outputs/Import_postacie/Gracz_%s.glb'%imie.capitalize();open(f,'wb').write(b'glTF'+struct.pack('<II',2,28+len(h)+len(out))+struct.pack('<II',len(h),0x4E4F534A)+h+struct.pack('<II',len(out),0x4E4942)+bytes(out))
    P=np.concatenate([np.frombuffer(bytes(out),np.float32,ac[p['attributes']['POSITION']]['count']*3,bv[ac[p['attributes']['POSITION']]['bufferView']]['byteOffset']).reshape(-1,3) for p in me[0]['primitives']]);print(f,'wzrost',P.min(0).round(3),P.max(0).round(3),len(h)+len(out))
for i in (sys.argv[1:] or ['pepula','kamyk','bastula','sordyl','wladys']): rob(i)
