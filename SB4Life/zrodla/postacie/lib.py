import json,struct,numpy as np,cv2
SRC='/mnt/user-data/uploads/8116ab42-male.glb'
b=open(SRC,'rb').read();L=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+L]);B=b[28+L:]
def acc(i):
    a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']];t={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']];o=v.get('byteOffset',0)+a.get('byteOffset',0);w=np.dtype(t).itemsize*n;s=v.get('byteStride') or w
    return np.frombuffer(b''.join(B[o+s*k:o+s*k+w] for k in range(a['count'])),t).reshape(-1,n)
p=J['meshes'][0]['primitives'][0];at=p['attributes'];V=acc(at['POSITION']).astype(float);N=acc(at['NORMAL']).astype(float);F=acc(p['indices']).reshape(-1,3).astype(int);JN=acc(at['JOINTS_0']).astype(int);W=acc(at['WEIGHTS_0']).astype(float);W/=W.sum(1,keepdims=True)
SK=J['skins'][0];NM=[J['nodes'][j]['name'].split(':')[-1].rsplit('_',1)[0] for j in SK['joints']];IBM=acc(SK['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype(float);P0=np.array([np.linalg.inv(m)[:3,3] for m in IBM])
def wg(*k): s=np.array([any(n==q for q in k) for n in NM]);return (W*s[JN]).sum(1)
def rend(V,F,yaw=0,w=460,h=900,cx=0,H=215,x0=None,pitch=0.,y0=95):
    a=np.radians(yaw);R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);q=V@R.T;k=h/H;s=2;T=q[F];n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    im=np.full((h*s,w*s,3),(236,232,228),np.uint8);l=np.array([.35,.5,.8]);l/=np.linalg.norm(l);c=np.clip(n@l,0,1)*.75+.25
    P=np.stack([(T[...,0]-cx)*k*s+w*s/2,(y0+H/2-T[...,1]-0)*k*s],-1);P=(P*16).astype(np.int32);vis=n[:,2]>0
    for i in np.argsort(T[...,2].mean(1)):
        if vis[i]: g=c[i];cv2.fillConvexPoly(im,P[i],(int(150*g+20),int(178*g+20),int(205*g+25)),cv2.LINE_8,4)
    return cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)
